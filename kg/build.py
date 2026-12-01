# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph>=0.4", "numpy>=1.26"]
# ///
"""Build the R&D tax knowledge graph from the tool-visible data, then run the risk rules.

    uv run kg/build.py            # build kg/out/graph.nq.gz and the on-disk store kg/out/store
    uv run kg/build.py --no-embed # skip the embedding API (uses the cache only; missing texts get no vectors)

Inputs (tool-visible only; never ground_truth.csv, claims_full.jsonl, or the large cohort's truth/plant fields):
  data/aif_cohort/claims.jsonl                171 AIF returns
  data/large_cohort/spec.json + companies/*/*/aif.json   88 large-company returns (claim metadata and AIF rows)
  kg/data/packs/*.json                        parties extracted from the 71 long-form packs (extract_packs.py)
  kg/data/assess/*.json                       machine reading of each project (assess_aif.py)
  fingerprint/wikiconcepts/concepts.jsonl + explorer/data/graph.json   Wikipedia concepts and their areas
  kg/ontology/*.ttl                           ontology, FORD fields
  kg/rules/R*.rq                              risk rules (SPARQL INSERT with a metadata header)

Analytics that SPARQL is poor at (embeddings, nearest neighbours, robust z-scores, text overlap) are computed here
and written into the graph as plain facts (SimilarityLink, Benchmark, staffCostExpected ...). The rules then read
those facts. Every rule hit becomes an rdt:Finding with its evidence, so the UI and the evaluation read one source.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import sqlite3
import statistics
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np
import pyoxigraph as ox

ROOT = Path(__file__).resolve().parents[1]
KG = ROOT / "kg"
OUT = KG / "out"
RDT = "https://rdtax.example/ontology#"
ID = "https://rdtax.example/id/"
FORD = "https://rdtax.example/ford/"
AREA = "https://rdtax.example/area/"
XSD = "http://www.w3.org/2001/XMLSchema#"
RDF_TYPE = ox.NamedNode("http://www.w3.org/1999/02/22-rdf-syntax-ns#type")
RDFS_LABEL = ox.NamedNode("http://www.w3.org/2000/01/rdf-schema#label")
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]
STMT_CLASS = dict(zip(FIELDS, ["FieldStatement", "Baseline", "AdvanceSought", "TechnologicalUncertainty",
                               "SystematicWork"]))
COST_CLASS = {"staffing_costs": "StaffingCost", "externally_provided_workers": "EPWCost",
              "contracted_out_rd": "ContractedOutCost", "consumables": "ConsumablesCost", "software": "SoftwareCost",
              "cloud_computing": "DataCloudCost", "other_costs": "OtherCost",
              # large cohort names
              "staff": "StaffingCost", "epw": "EPWCost", "subcontract": "ContractedOutCost", "cloud": "DataCloudCost"}
COST_NORM = {"staff": "staffing_costs", "epw": "externally_provided_workers", "subcontract": "contracted_out_rd",
             "cloud": "cloud_computing"}
# Agent identities (names only; the generator's other agent attributes are not used)
AGENT_NAMES = {"AGT-01": "Halden Moor LLP", "AGT-02": "Pellow & Strand Chartered Accountants",
               "AGT-03": "Kittering R&D Advisory Ltd", "AGT-04": "Cardine Tax LLP",
               "AGT-05": "Orrin Technical Claims Ltd", "AGT-06": "Vantrell Innovation Ltd",
               "AGT-07": "Brightwater Relief Partners Ltd", "AGT-08": "Claimwise Innovation Ltd",
               "AGT-09": "Northgate Grant & Tax Ltd", "AGT-10": "Mereworth Accountancy",
               "AGT-11": "In-house (finance team)", "AGT-12": "Tessaly Consulting LLP"}


# ------------------------------------------------------------------------------------------------ helpers
def N(s):
    return ox.NamedNode(s)


def R(local):
    return N(RDT + local)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:80] or "x"


def lit(v, dtype=None):
    if dtype:
        return ox.Literal(str(v), datatype=N(XSD + dtype))
    if isinstance(v, bool):
        return ox.Literal(v)
    if isinstance(v, int):
        return ox.Literal(str(v), datatype=N(XSD + "integer"))
    if isinstance(v, float):
        return ox.Literal(repr(round(v, 6)), datatype=N(XSD + "decimal")) if np.isfinite(v) else ox.Literal("NaN")
    return ox.Literal(str(v))


def person_key(name):
    n = re.sub(r"\(.*?\)", "", name or "")
    n = re.sub(r"^\s*(mr|mrs|ms|miss|dr|prof|professor|sir)\.?\s+", "", n.strip(), flags=re.I)
    n = n.split(",")[0]
    return re.sub(r"[^a-z]+", " ", n.lower()).strip()


def org_key(name):
    n = re.sub(r"\(.*?\)", "", (name or "").lower())
    n = re.sub(r"\b(ltd|limited|llp|plc|group|holdings?|uk|the|&|and)\b", " ", n)
    return re.sub(r"[^a-z0-9]+", " ", n).strip()


def addr_key(a):
    a = (a or "").lower()
    return re.sub(r"[^a-z0-9]+", " ", a).strip()


def shingles(t, k=3):
    w = re.findall(r"\w+", (t or "").lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jaccard(a, b):
    a, b = shingles(a), shingles(b)
    return len(a & b) / max(1, len(a | b))


def nic(salary, period_end):
    """Employer Class 1 secondary NIC: 13.8% above £9,100 to 5 Apr 2025; 15% above £5,000 after."""
    if period_end <= "2025-04-05":
        return round(max(0, salary - 9_100) * 0.138)
    return round(max(0, salary - 5_000) * 0.15)


def add_months(iso, n):
    d = date.fromisoformat(iso)
    y, m = divmod(d.month - 1 + n, 12)
    import calendar
    day = min(d.day, calendar.monthrange(d.year + y, m + 1)[1])
    return date(d.year + y, m + 1, day).isoformat()


class G:
    """Small wrapper that collects quads."""

    def __init__(self):
        self.q = []
        self.labelled = set()

    def add(self, s, p, o):
        if o is None or (isinstance(o, str) and not o.strip()):
            return
        if not isinstance(o, (ox.NamedNode, ox.Literal, ox.BlankNode)):
            o = lit(o)
        self.q.append(ox.Quad(s, p, o, ox.DefaultGraph()))

    def a(self, s, cls):
        self.add(s, RDF_TYPE, R(cls))

    def label(self, s, text):
        """First label wins, so a person or company keeps one name however many spellings the packs use."""
        if s not in self.labelled and text and str(text).strip():
            self.labelled.add(s)
            self.add(s, RDFS_LABEL, lit(str(text).strip()))


# ------------------------------------------------------------------------------------------------ embeddings
class Embedder:
    MODEL = "openai/text-embedding-3-small"

    def __init__(self, path, allow_api=True):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS e (k TEXT PRIMARY KEY, v BLOB)")
        self.allow = allow_api
        self.calls = 0

    def key(self, t):
        return hashlib.sha1((self.MODEL + "\n" + t).encode()).hexdigest()

    def get(self, texts):
        keys = [self.key(t) for t in texts]
        have = {}
        for i in range(0, len(keys), 500):
            chunk = keys[i:i + 500]
            for k, v in self.db.execute(f"SELECT k, v FROM e WHERE k IN ({','.join('?' * len(chunk))})", chunk):
                have[k] = np.frombuffer(v, dtype=np.float32)
        todo = [(k, t) for k, t in zip(keys, texts) if k not in have]
        todo = list(dict(todo).items())
        if todo and self.allow:
            env = load_env()
            base = env["LITELLM_PROXY_API_BASE"].rstrip("/")
            for i in range(0, len(todo), 96):
                batch = todo[i:i + 96]
                body = json.dumps({"model": self.MODEL, "input": [t[:24000] for _, t in batch]}).encode()
                req = urllib.request.Request(base + "/embeddings", data=body, headers={
                    "Authorization": "Bearer " + env["LITELLM_PROXY_API_KEY"], "Content-Type": "application/json"})
                for attempt in range(4):
                    try:
                        data = json.loads(urllib.request.urlopen(req, timeout=120).read())
                        break
                    except Exception as e:  # noqa: BLE001
                        if attempt == 3:
                            raise
                        time.sleep(3 * (attempt + 1))
                self.calls += 1
                for (k, _), d in zip(batch, sorted(data["data"], key=lambda d: d["index"])):
                    v = np.asarray(d["embedding"], dtype=np.float32)
                    have[k] = v
                    self.db.execute("INSERT OR REPLACE INTO e VALUES (?, ?)", (k, v.tobytes()))
                self.db.commit()
        return [have.get(k) for k in keys]


def load_env():
    env = dict(os.environ)
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


# ------------------------------------------------------------------------------------------------ load inputs
def load_claims():
    """Normalise both cohorts into one list of claim dicts."""
    claims = []
    for line in open(ROOT / "data/aif_cohort/claims.jsonl"):
        r = json.loads(line)
        r["source"] = "aif_cohort"
        r["agent_key"] = r.get("agent_id") or None
        claims.append(r)
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    skipped = []
    for c in spec["companies"]:
        for y in c["years"]:
            p = ROOT / "data/large_cohort/companies" / c["slug"] / str(y["fy"]) / "aif.json"
            if not p.exists():
                skipped.append(y["claim_id"])
                continue
            rows = json.loads(p.read_text())
            rows = rows.get("projects", rows) if isinstance(rows, dict) else rows
            top = {t["project_id"]: t for t in y["top20_projects"]}
            projects = []
            for r in rows:
                t = top.get(r["project_id"], {})
                projects.append({**r, "programme_id": t.get("programme_id"), "spend": t.get("value"),
                                 "status": t.get("status")})
            f = y["financials"]
            claims.append({
                "claim_id": y["claim_id"], "source": "large_cohort", "cohort": "large", "version": 1,
                "company_name": c["name"], "company_number": c["company_number"], "utr": c["utr"],
                "sector": c["sector"], "sic_code": c["sic"], "size": "large", "fy": y["fy"],
                "accounting_period_start": y["period_start"], "accounting_period_end": y["period_end"],
                "scheme": y["scheme"], "costs": {COST_NORM.get(k, k): v for k, v in y["cost_categories"].items()},
                "total_qualifying_expenditure": y["qe"], "claimed_benefit": y["credit"], "n_projects": y["n_projects"],
                "turnover": f.get("turnover_gbp"), "headcount": f.get("headcount"),
                "rd_headcount": f.get("rd_headcount"), "profit_before_tax": f.get("profit_before_tax_gbp"),
                "top10_share": y["top10_share"], "agent_key": "ADV-" + c["adviser"], "agent_name": c["adviser_name"],
                "event": y.get("event") or "", "projects": projects, "postcode": c.get("postcode"),
            })
    if skipped:   # a return in the spec with no AIF file would otherwise vanish without a word
        print(f"WARNING: {len(skipped)} large-cohort returns in spec.json have no aif.json and are left out: "
              f"{', '.join(skipped)}", file=sys.stderr)
    return claims


def load_dir(d):
    out = {}
    for p in sorted((KG / "data" / d).glob("*.json")):
        out[p.stem] = json.loads(p.read_text())
    return out


# ------------------------------------------------------------------------------------------------ build
def build(args):
    t0 = time.time()
    claims = load_claims()
    packs, assess = load_dir("packs"), load_dir("assess")
    by_id = {c["claim_id"]: c for c in claims}
    g = G()
    stats = {}

    # registry of companies by number and by normalised name (to resolve suppliers / employers named in packs)
    company_by_key = {}
    for c in claims:
        company_by_key.setdefault(org_key(c["company_name"]), c["company_number"])

    for c in claims:  # claimant companies are named from their own return, before any pack mentions them
        g.label(N(ID + "company/" + slug(c["company_number"])), c["company_name"])

    def company_node(number=None, name=None):
        if number:
            return N(ID + "company/" + slug(number))
        k = org_key(name)
        if k in company_by_key:
            return N(ID + "company/" + slug(company_by_key[k]))
        node = N(ID + "org/" + slug(k))
        g.a(node, "Company")
        g.label(node, name.strip())
        g.add(node, R("normalisedName"), k)
        return node

    def person_node(name, context=""):
        k = person_key(name)
        if not k or len(k.split()) < 2:
            return None
        node = N(ID + "person/" + slug(k))
        g.a(node, "Person")
        g.label(node, re.sub(r"\s*,.*$", "", re.sub(r"^\s*(Mr|Mrs|Ms|Miss)\.?\s+", "", name)).strip())
        g.add(node, R("normalisedName"), k)
        return node

    def address_node(a):
        k = addr_key(a)
        if not k:
            return None
        node = N(ID + "address/" + hashlib.sha1(k.encode()).hexdigest()[:12])
        g.a(node, "Address")
        g.label(node, a.strip())
        m = re.search(r"\bZZ\d{1,2} ?\d[A-Z]{2}\b", a or "")
        if m:
            g.add(node, R("postcode"), m.group(0))
        return node

    def ident_node(kind, value):
        v = re.sub(r"\s+", "", str(value)).upper()
        if len(v) < 4:
            return None
        node = N(ID + "ident/" + slug(kind) + "/" + slug(v))
        g.a(node, "Identifier")
        g.label(node, str(value).strip())
        g.add(node, R("identifierKind"), kind)
        return node

    for c in claims:
        cid = c["claim_id"]
        cl = N(ID + "claim/" + cid)
        start, end = c["accounting_period_start"], c["accounting_period_end"]
        sch = c["scheme"]
        if sch == "eris":
            cls = "ERISClaim"
        elif sch.startswith("merged"):
            cls = "MergedSchemeClaim"
        elif sch == "rdec" and start >= "2024-04-01":
            cls = "MergedSchemeClaim"
        elif sch == "rdec":
            cls = "RDECClaim"
        else:
            cls = "LegacySMEClaim"
        g.a(cl, "RDClaim")
        g.a(cl, cls)
        g.add(cl, R("claimId"), cid)
        g.label(cl, f'{cid} {c["company_name"]} ({start[:7]} to {end[:7]})')
        g.add(cl, R("cohort"), c.get("cohort"))
        g.add(cl, R("dataSource"), c["source"])
        g.add(cl, R("schemeCode"), sch)
        g.add(cl, R("version"), int(c.get("version") or 1))
        g.add(cl, R("periodStart"), lit(start, "date"))
        g.add(cl, R("periodEnd"), lit(end, "date"))
        if c.get("fy"):
            g.add(cl, R("financialYear"), int(c["fy"]))
        g.add(cl, R("notificationDeadline"), lit(add_months(end, 6), "date"))
        g.add(cl, R("amendmentDeadline"), lit(add_months(end, 24), "date"))
        for k, p in [("turnover", "turnover"), ("trading_profit_loss", "tradingProfitLoss"),
                     ("total_qualifying_expenditure", "totalQualifyingExpenditure"),
                     ("total_relevant_expenditure", "totalRelevantExpenditure"), ("rd_intensity", "rdIntensity"),
                     ("claimed_benefit", "claimedBenefit"), ("profit_before_tax", "profitBeforeTax"),
                     ("top10_share", "top10Share")]:
            if c.get(k) not in (None, ""):
                g.add(cl, R(p), float(c[k]))
        for k, p in [("headcount", "headcount"), ("rd_headcount", "rdHeadcount"), ("n_projects", "nProjects"),
                     ("days_before_amendment_deadline", "daysBeforeAmendmentDeadline")]:
            if c.get(k) not in (None, ""):
                g.add(cl, R(p), int(float(c[k])))
        if c.get("employees") and not c.get("headcount"):
            g.add(cl, R("headcount"), int(re.sub(r"\D", "", str(c["employees"])) or 0))
        for k, p in [("fee_basis", "feeBasis"), ("submission_date", "submissionDate"), ("event", "corporateEvent"),
                     ("product_or_platform", "productOrPlatform")]:
            if c.get(k):
                g.add(cl, R(p), lit(c[k], "date") if k == "submission_date" else c[k])
        for k, p in [("repayment_account_changed", "repaymentAccountChanged"),
                     ("first_time_claimant", "firstTimeClaimant")]:
            if c.get(k) is not None:
                g.add(cl, R(p), bool(c[k]))
        if c.get("supersedes"):
            g.add(cl, R("supersedes"), N(ID + "claim/" + c["supersedes"]))
        if c.get("variant_of") and c["variant_of"] != cid:
            g.add(cl, R("wordingVariantOf"), N(ID + "claim/" + c["variant_of"]))

        # company
        co = company_node(c["company_number"])
        g.a(co, "Company")
        g.label(co, c["company_name"])
        g.add(co, R("companyNumber"), c["company_number"])
        g.add(co, R("utr"), str(c["utr"]))
        g.add(co, R("normalisedName"), org_key(c["company_name"]))
        for k, p in [("sector", "sector"), ("sic_code", "sicCode"), ("size", "sizeBand")]:
            if c.get(k):
                g.add(co, R(p), str(c[k]))
        g.add(cl, R("claimant"), co)

        # agent(s)
        pk = packs.get(cid, {})
        agent_name = (c.get("agent_name") or AGENT_NAMES.get(c.get("agent_key") or "")
                      or c.get("agent_firm") or (pk.get("agent") or {}).get("firm"))
        if agent_name:
            ak = c.get("agent_key") or "firm-" + slug(org_key(agent_name))
            ag = N(ID + "agent/" + slug(ak))
            g.a(ag, "TaxAgent")
            g.label(ag, agent_name.split(",")[0].strip())
            g.add(cl, R("preparedBy"), ag)
            if (pk.get("agent") or {}).get("address"):
                g.add(ag, R("hasAddress"), address_node(pk["agent"]["address"]))
        for other in c.get("agents_listed") or []:
            if other != c.get("agent_key"):
                g.add(cl, R("agentsListed"), N(ID + "agent/" + slug(other)))

        # notification
        nt = N(ID + "notification/" + cid)
        status, ndate = None, None
        cn = c.get("claim_notification")
        if pk.get("claim_notification"):
            status = pk["claim_notification"].get("status")
            ndate = pk["claim_notification"].get("date")
            g.add(nt, R("quote"), pk["claim_notification"].get("quote"))
        if cn:
            status = "not_required" if cn.startswith("not required") else (
                "submitted" if cn.startswith("filed") else status)
            g.add(nt, R("statedAs"), cn)
        if status:
            g.a(nt, "ClaimNotification")
            g.add(cl, R("hasNotification"), nt)
            g.add(nt, R("notificationStatus"), status)
            if ndate and re.match(r"\d{4}-\d\d-\d\d$", ndate):
                g.add(nt, R("notificationDate"), lit(ndate, "date"))
        if pk.get("first_claim") is not None and c.get("first_time_claimant") is None:
            g.add(cl, R("firstTimeClaimant"), bool(pk["first_claim"]))

        # parties from the pack (or the AIF row for cohort 1)
        so = (pk.get("senior_officer") or {}).get("name") or c.get("senior_officer")
        if so and (p := person_node(so)):
            g.add(cl, R("seniorOfficer"), p)
        cp = (pk.get("competent_professional") or {}).get("name") or c.get("competent_professional")
        if cp and (p := person_node(cp)):
            g.add(cl, R("competentProfessional"), p)
        for d in pk.get("directors") or []:
            if (p := person_node(d)):
                g.add(co, R("director"), p)
        comp = pk.get("company") or {}
        for a in {comp.get("registered_office") or c.get("registered_address"), comp.get("trading_address")}:
            if a and "as registered" not in a.lower() and (an := address_node(a)):
                g.add(co, R("hasAddress"), an)
        if comp.get("bank_sort_code") and comp.get("bank_account_ending"):
            sc = re.sub(r"\D", "", comp["bank_sort_code"])
            ae = re.sub(r"\D", "", comp["bank_account_ending"])[-4:]
            b = N(ID + f"bank/{sc}-{ae}")
            g.a(b, "BankAccount")
            g.label(b, f"sort code {comp['bank_sort_code']}, account ending {ae}")
            g.add(co, R("hasBankAccount"), b)
        for k in ("vat_number", "paye_reference", "phone", "email_domain", "website"):
            if k == "phone" and re.match(r"^\s*01632\s?960", str(comp.get(k) or "")):
                continue  # Ofcom drama range: placeholder numbers, shared by many unrelated packs
            if comp.get(k) and (i := ident_node(k, comp[k])):
                g.add(co, R("hasIdentifier"), i)
        for o in pk.get("owners") or []:
            on = company_node(o.get("company_number"), o["name"]) if o.get("kind") == "company" else person_node(o["name"])
            if on:
                g.add(co, R("ownedBy"), on)
        for rc in pk.get("related_companies") or []:
            rn = company_node(None, rc["name"]) if not rc.get("company_number") else company_node(rc["company_number"])
            if rn != co:
                g.add(co, R("relatedCompany"), rn)
        for ref in pk.get("references") or []:
            if (i := ident_node(ref.get("kind", "other"), ref.get("value", ""))):
                g.add(cl, R("hasIdentifier"), i)
                g.add(i, R("context"), ref.get("context"))

        # costs (statutory categories)
        for k, v in (c.get("costs") or {}).items():
            cn_ = N(ID + f"cost/{cid}/{k}")
            g.a(cn_, "CostLine")
            g.a(cn_, COST_CLASS.get(k, "OtherCost"))
            g.add(cn_, R("category"), COST_NORM.get(k, k))
            g.add(cn_, R("amount"), float(v or 0))
            g.add(cl, R("hasCostLine"), cn_)
        # detailed lines from the pack: suppliers, countries, connection
        for j, line in enumerate(pk.get("cost_lines") or []):
            dn = N(ID + f"costdetail/{cid}/{j}")
            g.a(dn, "CostDetail")
            g.add(cl, R("hasCostDetail"), dn)
            g.add(dn, R("category"), line.get("category"))
            g.add(dn, R("description"), line.get("description"))
            if line.get("amount") is not None:
                g.add(dn, R("amount"), float(line["amount"]))
            if line.get("country"):
                g.add(dn, R("country"), line["country"])
            if line.get("supplier"):
                g.add(dn, R("supplier"), company_node(None, line["supplier"]))
        for kind in ("subcontractors", "epw_providers"):
            for j, s in enumerate(pk.get(kind) or []):
                sn = N(ID + f"supply/{cid}/{kind}/{j}")
                g.a(sn, "SupplyArrangement")
                g.add(sn, R("arrangementType"), "subcontract" if kind == "subcontractors" else "epw")
                g.add(sn, R("supplier"), company_node(None, s["name"]))
                g.add(sn, R("description"), s.get("description"))
                if s.get("amount") is not None:
                    g.add(sn, R("amount"), float(s["amount"]))
                if s.get("country"):
                    g.add(sn, R("country"), s["country"])
                if s.get("connected") is not None:
                    g.add(sn, R("connectedSupplier"), bool(s["connected"]))
                g.add(cl, R("hasSupplyArrangement"), sn)
        for j, cu in enumerate(pk.get("contracted_out_by_customer") or []):
            g.add(cl, R("workForCustomer"), company_node(None, cu["customer"]))

        # staff: the AIF row's table (roles), and the pack's named schedule
        staff_rows = []
        for j, s in enumerate(c.get("staff") or []):
            staff_rows.append(("aif", j, s.get("role"), None, s.get("salary"), s.get("rd_pct"), None, None, None))
        for j, s in enumerate(pk.get("staff") or []):
            staff_rows.append(("pack", j, s.get("role"), s.get("name"), s.get("salary"), s.get("rd_pct"),
                               s.get("claimed"), s.get("employer"), s.get("seconded_from")))
        expected = 0
        for src, j, role, name, salary, pct, claimed, employer, seconded in staff_rows:
            sn = N(ID + f"staff/{cid}/{src}/{j}")
            g.a(sn, "StaffAllocation")
            g.add(cl, R("hasStaffAllocation"), sn)
            g.add(sn, R("role"), role)
            g.add(sn, R("listedIn"), src)
            if salary is not None:
                g.add(sn, R("salary"), float(salary))
            if pct is not None:
                g.add(sn, R("rdShare"), float(pct))
            if claimed is not None:
                g.add(sn, R("amount"), float(claimed))
            if name and (p := person_node(name)):
                g.add(sn, R("worker"), p)
            if employer:
                g.add(sn, R("employer"), company_node(None, employer))
            if seconded:
                g.add(sn, R("secondedFrom"), company_node(None, seconded))
            if src == "aif" and salary is not None and pct is not None:
                expected += round((salary + nic(salary, end) + round(salary * .05)) * pct)
        if c.get("staff"):
            g.add(cl, R("staffCostExpected"), float(expected))

        # accounts cross-check for the ERIS intensity denominator
        if c.get("turnover") not in (None, "") and c.get("trading_profit_loss") not in (None, ""):
            implied = float(c["turnover"]) - float(c["trading_profit_loss"])
            if implied > 0:
                g.add(cl, R("impliedTotalExpenditure"), implied)
                g.add(cl, R("rdIntensityFromAccounts"), float(c["total_qualifying_expenditure"]) / implied)

        # projects
        for i, p in enumerate(c["projects"]):
            pn = N(ID + f"project/{cid}/{i}")
            g.a(pn, "RDProject")
            g.add(cl, R("hasProject"), pn)
            g.add(pn, R("projectIndex"), i)
            g.label(pn, p.get("project_name") or f"Project {i + 1}")
            if p.get("project_id"):
                g.add(pn, R("projectCode"), p["project_id"])
            if p.get("programme_id"):
                prog = N(ID + "programme/" + slug(p["programme_id"]))
                g.a(prog, "Programme")
                g.label(prog, p["programme_id"])
                g.add(pn, R("partOfProgramme"), prog)
            if p.get("status"):
                g.add(pn, R("projectStatus"), p["status"])
            spend = p.get("spend")
            if spend is None and c.get("project_spend") and i < len(c["project_spend"]):
                spend = c["project_spend"][i]
            if spend is not None:
                g.add(pn, R("projectSpend"), float(spend))
            for f in FIELDS:
                sn = N(ID + f"stmt/{cid}/{i}/{f}")
                g.a(sn, "AIFStatement")
                g.a(sn, STMT_CLASS[f])
                g.add(pn, R("hasStatement"), sn)
                g.add(sn, R("aifField"), f)
                g.add(sn, R("text"), p.get(f) or "")
            # machine reading
            a = next((x for x in (assess.get(cid) or {}).get("projects", []) if x.get("index") == i), None)
            if a:
                an = N(ID + f"assess/{cid}/{i}")
                g.a(an, "ProjectAssessment")
                g.add(pn, R("hasAssessment"), an)
                for k, prop in [("advance_type", "advanceType"), ("uncertainty_type", "uncertaintyType"),
                                ("baseline_specificity", "baselineSpecificity"),
                                ("systematic_evidence", "systematicEvidence"), ("summary", "summary"),
                                ("advance_quote", "advanceQuote"), ("uncertainty_quote", "uncertaintyQuote"),
                                ("baseline_quote", "baselineQuote"), ("systematic_quote", "systematicQuote"),
                                ("third_party_quote", "thirdPartyQuote"), ("customer_quote", "customerQuote"),
                                ("after_resolution_quote", "afterResolutionQuote")]:
                    if a.get(k):
                        g.add(an, R(prop), str(a[k]))
                for k, prop in [("third_party_integration", "thirdPartyIntegration"),
                                ("customer_directed", "customerDirected"),
                                ("continues_after_resolution", "continuesAfterResolution")]:
                    g.add(an, R(prop), bool(a.get(k)))
                for j, rm in enumerate(a.get("resources") or []):
                    rn = N(ID + f"resource/{cid}/{i}/{j}")
                    g.a(rn, "ResourceMention")
                    g.add(pn, R("mentionsResource"), rn)
                    g.add(rn, R("item"), rm.get("item"))
                    g.add(rn, R("category"), rm.get("category"))
                    g.add(rn, R("concern"), rm.get("concern") or "none")
                    g.add(rn, R("quote"), rm.get("quote"))
    stats["claims"] = len(claims)

    # year-on-year links for the large cohort (same company, consecutive FY) and project continuations
    by_company = {}
    for c in claims:
        if c.get("fy"):
            by_company.setdefault(c["company_number"], []).append(c)
    proj_index = {}
    for cs in by_company.values():
        cs.sort(key=lambda c: c["fy"])
        for prev, cur in zip(cs, cs[1:]):
            g.add(N(ID + "claim/" + cur["claim_id"]), R("previousYearClaim"), N(ID + "claim/" + prev["claim_id"]))
        for c in cs:
            for i, p in enumerate(c["projects"]):
                proj_index.setdefault(p.get("project_id"), []).append((c["fy"], c["claim_id"], i, p))
    n_cont = 0
    for pid, occ in proj_index.items():
        occ.sort(key=lambda x: x[0])
        for (fy0, c0, i0, p0), (fy1, c1, i1, p1) in zip(occ, occ[1:]):
            a, b = N(ID + f"project/{c1}/{i1}"), N(ID + f"project/{c0}/{i0}")
            g.add(a, R("continues"), b)
            g.add(a, R("baselineJaccardPrev"), jaccard(p0["knowledge_at_start"], p1["knowledge_at_start"]))
            g.add(a, R("advanceJaccardPrev"), jaccard(p0["advance_sought"], p1["advance_sought"]))
            g.add(a, R("uncertaintyJaccardPrev"), jaccard(p0["uncertainties"], p1["uncertainties"]))
            n_cont += 1
        g.add(N(ID + f"project/{occ[-1][1]}/{occ[-1][2]}"), R("yearsClaimed"), len({o[0] for o in occ}))
        for fy, c_, i_, _ in occ:
            g.add(N(ID + f"project/{c_}/{i_}"), R("yearsClaimedToDate"), len({o[0] for o in occ if o[0] <= fy}))
    stats["project_continuations"] = n_cont

    # corporate events (acquisitions, disposals) that name another claimant company
    first_word = {c["company_number"]: c["company_name"].split()[0] for c in claims if c.get("fy")}
    for c in claims:
        ev = c.get("event") or ""
        for num, w in first_word.items():
            if num != c["company_number"] and re.search(rf"\b{re.escape(w)}\b", ev):
                ce = N(ID + f"event/{c['claim_id']}")
                g.a(ce, "CorporateEvent")
                g.label(ce, ev)
                g.add(ce, R("eventPeriodStart"), lit(c["accounting_period_start"], "date"))
                g.add(ce, R("party"), N(ID + "company/" + slug(c["company_number"])))
                g.add(ce, R("party"), N(ID + "company/" + slug(num)))
                g.add(N(ID + "company/" + slug(c["company_number"])), R("relatedCompany"), N(ID + "company/" + slug(num)))

    # amendment deltas (resubmission vs the claim it supersedes)
    for c in claims:
        o = by_id.get(c.get("supersedes") or "")
        if not o:
            continue
        cl = N(ID + "claim/" + c["claim_id"])
        qe0, qe1 = float(o["total_qualifying_expenditure"]), float(c["total_qualifying_expenditure"])
        g.add(cl, R("qeChangePct"), (qe1 - qe0) / qe0 if qe0 else 0.0)
        b0, b1 = float(o["claimed_benefit"]), float(c["claimed_benefit"])
        g.add(cl, R("benefitChangePct"), (b1 - b0) / b0 if b0 else 0.0)
        text0 = " ".join(p.get(f, "") for p in o["projects"] for f in FIELDS)
        text1 = " ".join(p.get(f, "") for p in c["projects"] for f in FIELDS)
        g.add(cl, R("textJaccardVsSuperseded"), jaccard(text0, text1))
        g.add(cl, R("projectCountChange"), len(c["projects"]) - len(o["projects"]))
        if o.get("agent_key") != c.get("agent_key"):
            g.add(cl, R("agentChanged"), True)
        for k in set(o["costs"]) | set(c["costs"]):
            v0, v1 = float(o["costs"].get(k) or 0), float(c["costs"].get(k) or 0)
            if v0 != v1:
                d = N(ID + f"delta/{c['claim_id']}/{k}")
                g.a(d, "CostChange")
                g.add(cl, R("hasCostChange"), d)
                g.add(d, R("category"), k)
                g.add(d, R("before"), v0)
                g.add(d, R("after"), v1)
                g.add(d, R("ratio"), (v1 / v0) if v0 else 99.0)
        s0, s1 = o.get("staff") or [], c.get("staff") or []
        if s0 and s1 and len(s0) == len(s1):
            m0 = statistics.mean(s["rd_pct"] for s in s0)
            m1 = statistics.mean(s["rd_pct"] for s in s1)
            g.add(cl, R("meanRdShareChange"), m1 - m0)
        if o.get("total_relevant_expenditure") and c.get("total_relevant_expenditure"):
            g.add(cl, R("treChangePct"), (float(c["total_relevant_expenditure"]) - float(o["total_relevant_expenditure"]))
                  / float(o["total_relevant_expenditure"]))

    locations_into(g, claims, stats)
    concepts_into(g, claims, stats)
    industry_into(g, claims, stats)
    similarity_into(g, claims, args, stats)
    benchmarks_into(g, claims, stats)
    phrases_into(g, claims, stats)
    print(f"built {len(g.q):,} quads in {time.time() - t0:.0f}s", stats, flush=True)
    return g, stats


OVERSEAS = ["Poland", "Wroclaw", "Wrocław", "Krakow", "Kraków", "Warsaw", "Gdansk", "India", "Bangalore", "Bengaluru", "Pune",
            "Hyderabad", "Chennai", "Mumbai", "Delhi", "Germany", "Munich", "Berlin", "Stuttgart", "Aachen", "Dresden",
            "France", "Paris", "Toulouse", "Grenoble", "Netherlands", "Eindhoven", "Delft", "Amsterdam", "Belgium",
            "Leuven", "Spain", "Barcelona", "Madrid", "Portugal", "Lisbon", "Porto", "Italy", "Milan", "Turin",
            "Ireland", "Dublin", "Cork", "Sweden", "Stockholm", "Finland", "Helsinki", "Denmark", "Copenhagen",
            "Norway", "Switzerland", "Zurich", "Basel", "Austria", "Vienna", "Czech Republic", "Prague", "Brno",
            "Romania", "Bucharest", "Cluj", "Hungary", "Budapest", "Ukraine", "Kyiv", "Estonia", "Tallinn",
            "United States", "USA", "California", "Boston", "Texas", "Seattle", "New York", "Canada", "Toronto",
            "Montreal", "China", "Shenzhen", "Shanghai", "Beijing", "Japan", "Tokyo", "South Korea", "Seoul",
            "Taiwan", "Hsinchu", "Singapore", "Israel", "Tel Aviv", "Vietnam", "Philippines", "Manila", "Malaysia",
            "Australia", "Sydney", "Melbourne", "South Africa", "Cape Town", "Egypt", "Brazil", "Mexico", "Argentina"]
OVERSEAS_RE = re.compile(r"\b(" + "|".join(re.escape(x) for x in OVERSEAS) + r")\b")


def locations_into(g, claims, stats):
    """Places outside the UK named in a project's 'work' or 'knowledge' text, with the sentence, as Location nodes.
    The narrative rarely says whether the people there are employees (not restricted) or contractors/EPWs
    (restricted from April 2024), so this only prompts the question."""
    n = 0
    for c in claims:
        for i, p in enumerate(c["projects"]):
            text = " ".join(str(p.get(f, "")) for f in FIELDS[1:])
            seen = set()
            for m in OVERSEAS_RE.finditer(text):
                place = m.group(1)
                if place in seen:
                    continue
                seen.add(place)
                lo = text.rfind(".", 0, m.start()) + 1
                hi = text.find(".", m.end())
                sent = text[lo:hi + 1 if hi > 0 else None].strip()
                # skip literature/benchmark references ("published in Germany", "a US study")
                if re.search(r"\b(published|study|studies|paper|literature|standard|regulat|market|customers? in)\b", sent, re.I):
                    continue
                ln = N(ID + f"place/{c['claim_id']}/{i}/{slug(place)}")
                g.a(ln, "LocationMention")
                g.add(N(ID + f"project/{c['claim_id']}/{i}"), R("mentionsLocation"), ln)
                g.add(ln, R("place"), place)
                g.add(ln, R("quote"), sent[:400])
                n += 1
    stats["overseas_location_mentions"] = n


def concepts_into(g, claims, stats):
    """Wikipedia concepts named in each AIF statement (all 259 returns), with area and document frequency."""
    gj = json.loads((ROOT / "fingerprint/wikiconcepts/explorer/data/graph.json").read_text())
    cols = gj["cols"]
    node = {r[cols.index("id")]: dict(zip(cols, r)) for r in gj["nodes"]}
    claim_ids = {c["claim_id"] for c in claims}
    df = {}
    rows = [json.loads(line) for f in ("concepts.jsonl", "concepts_large.jsonl")
            if (ROOT / "fingerprint/wikiconcepts" / f).exists()
            for line in open(ROOT / "fingerprint/wikiconcepts" / f)]
    for r in rows:
        for m in r["mentions"]:
            if m.get("page_id") and m.get("how") in ("unambiguous", "embedding"):
                df.setdefault(m["page_id"], set()).add(r["claim_id"])
    seen = set()
    n = 0
    for r in rows:
        if r["claim_id"] not in claim_ids:
            continue
        for m in r["mentions"]:
            pid = m.get("page_id")
            if not pid or m.get("how") not in ("unambiguous", "embedding"):
                continue
            info = node.get(pid)
            cn = N(ID + f"concept/{pid}")
            if pid not in seen:
                seen.add(pid)
                g.a(cn, "Concept")
                g.label(cn, m["title"])
                g.add(cn, R("wikipediaPageId"), int(pid))
                g.add(cn, R("documentFrequency"), len(df.get(pid, ())))
                if info:
                    g.add(cn, R("inArea"), N(AREA + str(info["area"])))
                    g.add(cn, R("description"), info.get("desc"))
                    g.add(cn, R("generic"), bool(info.get("generic")))
                    g.add(cn, R("pagerank"), float(info["pr"]))
            st = N(ID + f"stmt/{r['claim_id']}/{r['project']}/{m['field']}")
            g.add(st, R("mentions"), cn)
            n += 1
    stats["concepts"] = len(seen)
    stats["concept_mentions"] = n


def industry_into(g, claims, stats):
    """UK SIC 2007 codes (ONS) as nodes, each company's registered code and its own trade description, and how the
    work claimed fits them (computed by fingerprint/wikiconcepts/explore.py over all 731 codes)."""
    ex = ROOT / "fingerprint/wikiconcepts/explorer/data"
    if not (ex / "sic.json").exists():
        stats["industry"] = "skipped: run explore.py build"
        return
    gj = json.loads((ex / "graph.json").read_text())
    pid_of = [r[gj["cols"].index("id")] for r in gj["nodes"]]
    title_of = [r[0] for r in gj["nodes"]]
    kj = json.loads((ex / "claims.json").read_text())
    sic = {x["code"]: x for x in json.loads((ex / "sic.json").read_text())["codes"]}
    secs = kj["sections"]
    by_claim = {c["id"]: c for c in kj["claims"]}
    made = set()

    def concept(u):
        cn = N(ID + f"concept/{pid_of[u]}")
        g.a(cn, "Concept")
        g.label(cn, title_of[u])
        return cn

    def code_node(code):
        node = N(ID + f"sic/{code}")
        if code in made or code not in sic:
            return node
        made.add(code)
        x = sic[code]
        g.a(node, "IndustryCode")
        g.label(node, f"{code} {x['title']}")
        g.add(node, R("code"), code)
        if x.get("section"):
            g.add(node, R("sicSection"), x["section"])
        if x.get("division"):
            g.add(node, R("sicDivision"), x["division"])
        for u in list(secs.get("SIC:" + code, {}).get("w", {}))[:15]:
            g.add(node, R("aboutConcept"), concept(int(u)))
        for w in x.get("wikidata", []):
            if w.get("node") is not None:
                g.add(node, R("wikidataArticle"), concept(w["node"]))
        return node

    n_fit = 0
    pct = sorted(c["fit"]["reg"]["rank"] for c in kj["claims"] if c.get("fit", {}).get("reg"))
    for c in claims:
        k = by_claim.get(c["claim_id"])
        if not k or not k.get("fit"):
            continue
        cl = N(ID + "claim/" + c["claim_id"])
        co = N(ID + "company/" + slug(c["company_number"]))
        fit = k["fit"]
        f = N(ID + f"industryfit/{c['claim_id']}")
        g.a(f, "IndustryFit")
        g.add(cl, R("hasIndustryFit"), f)
        for b in fit["best"][:3]:
            g.add(f, R("bestFitCode"), code_node(b["code"]))
        if fit.get("reg"):
            reg = fit["reg"]
            g.add(co, R("registeredActivity"), code_node(reg["code"]))
            g.add(f, R("registeredCodeRank"), int(reg["rank"]))
            g.add(f, R("registeredRankPercentile"), round(sum(r < reg["rank"] for r in pct) / len(pct), 3))
            g.add(f, R("textFit"), float(reg["text"]))
            best_sec = sic.get(fit["best"][0]["code"], {}).get("section")
            g.add(f, R("sameSection"), best_sec == sic.get(reg["code"], {}).get("section"))
        if fit.get("trade"):
            g.add(co, R("tradeDescription"), fit["trade"]["quote"])
            g.add(f, R("tradeFitPercentile"), float(fit["trade"]["claim_fit_pct"]))
        n_fit += 1
    stats["industry_codes"] = len(made)
    stats["industry_fits"] = n_fit


def similarity_into(g, claims, args, stats):
    """Embed every project (per field), then write cross-claim nearest neighbours as SimilarityLinks."""
    emb = Embedder(KG / "cache" / "embeddings.sqlite", allow_api=not args.no_embed)
    keys, texts = [], []
    for c in claims:
        for i, p in enumerate(c["projects"]):
            for f in FIELDS:
                t = (p.get(f) or "").strip()
                if t:
                    keys.append((c["claim_id"], i, f))
                    texts.append(t)
    vecs = emb.get(texts)
    stats["embedding_api_calls"] = emb.calls
    V = {}
    for k, v in zip(keys, vecs):
        if v is not None:
            V[k] = v / np.linalg.norm(v)
    # per-field corpus centring, then project vector = mean of its centred field vectors
    centred = {}
    for f in FIELDS:
        ks = [k for k in V if k[2] == f]
        if not ks:
            continue
        M = np.stack([V[k] for k in ks])
        M = M - M.mean(0)
        M /= np.linalg.norm(M, axis=1, keepdims=True)
        centred.update({k: M[j] for j, k in enumerate(ks)})
    pkeys = sorted({(k[0], k[1]) for k in centred})
    comp = {c["claim_id"]: c["company_number"] for c in claims}

    def matrix(fields):
        rows = []
        for ck, i in pkeys:
            vs = [centred[(ck, i, f)] for f in fields if (ck, i, f) in centred]
            v = np.mean(vs, 0) if vs else np.zeros(next(iter(centred.values())).shape)
            rows.append(v / (np.linalg.norm(v) or 1))
        return np.stack(rows)

    owner = np.array([comp[c] for c, _ in pkeys])
    cid_arr = np.array([c for c, _ in pkeys])
    n_links = 0
    for method, fields, k_top in [("embedding-project", FIELDS[1:], 6), ("embedding-baseline", ["knowledge_at_start"], 3),
                                  ("embedding-advance", ["advance_sought"], 3)]:
        M = matrix(fields)
        S = M @ M.T
        other_claim = cid_arr[:, None] != cid_arr[None, :]
        cross_co = owner[:, None] != owner[None, :]
        tri = S[np.triu_indices(len(pkeys), 1)][cross_co[np.triu_indices(len(pkeys), 1)]]
        qs = np.sort(tri)
        stats[f"{method}_p99"] = round(float(np.percentile(tri, 99)), 3)
        stats[f"{method}_p999"] = round(float(np.percentile(tri, 99.9)), 3)
        for a in range(len(pkeys)):
            cand = np.where(other_claim[a])[0]
            order = cand[np.argsort(-S[a, cand])][:k_top]
            for b in order:
                ln = N(ID + f"sim/{method}/{pkeys[a][0]}/{pkeys[a][1]}/{pkeys[b][0]}/{pkeys[b][1]}")
                g.a(ln, "SimilarityLink")
                g.add(ln, R("source"), N(ID + f"project/{pkeys[a][0]}/{pkeys[a][1]}"))
                g.add(ln, R("target"), N(ID + f"project/{pkeys[b][0]}/{pkeys[b][1]}"))
                g.add(ln, R("method"), method)
                g.add(ln, R("score"), float(S[a, b]))
                g.add(ln, R("percentile"), float(np.searchsorted(qs, S[a, b]) / len(qs)))
                g.add(ln, R("crossCompany"), bool(owner[a] != owner[b]))
                n_links += 1
    stats["similarity_links"] = n_links

    # claim-level: the mean of a claim's project vectors; top neighbours, and an agent house-style signal
    M = matrix(FIELDS[1:])
    cids = sorted({c for c, _ in pkeys})
    C = np.stack([M[[j for j, (c, _) in enumerate(pkeys) if c == cid]].mean(0) for cid in cids])
    C /= np.linalg.norm(C, axis=1, keepdims=True)
    S = C @ C.T
    cco = np.array([comp[c] for c in cids])
    tri = S[np.triu_indices(len(cids), 1)][(cco[:, None] != cco[None, :])[np.triu_indices(len(cids), 1)]]
    qs = np.sort(tri)
    for a, ca in enumerate(cids):
        order = [b for b in np.argsort(-S[a]) if b != a][:8]
        for b in order:
            ln = N(ID + f"sim/embedding-claim/{ca}/{cids[b]}")
            g.a(ln, "SimilarityLink")
            g.add(ln, R("source"), N(ID + "claim/" + ca))
            g.add(ln, R("target"), N(ID + "claim/" + cids[b]))
            g.add(ln, R("method"), "embedding-claim")
            g.add(ln, R("score"), float(S[a, b]))
            g.add(ln, R("percentile"), float(np.searchsorted(qs, S[a, b]) / len(qs)))
            g.add(ln, R("crossCompany"), bool(cco[a] != cco[b]))
            g.add(ln, R("textJaccard"), jaccard(
                " ".join(p.get(f, "") for p in next(c for c in claims if c["claim_id"] == ca)["projects"] for f in FIELDS),
                " ".join(p.get(f, "") for p in next(c for c in claims if c["claim_id"] == cids[b])["projects"] for f in FIELDS)))


def phrases_into(g, claims, stats):
    """Exact passages shared between claims of different companies: 8-word phrases that occur in at most three
    companies' claims (so templates every pack shares do not count). Packs are compared with packs, AIF text with AIF text."""
    def sh(t, k=8):
        w = re.findall(r"[a-z0-9]+", t.lower())
        return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}

    n = 0
    for kind, threshold, sel in [("pack", 60, lambda c: c.get("source_pack")), ("aif", 4, lambda c: c["source"] == "aif_cohort")]:
        S, texts = {}, {}
        for c in claims:
            if not sel(c):
                continue
            text = (ROOT / c["source_pack"]).read_text() if kind == "pack" else \
                " ".join(p.get(f, "") for p in c["projects"] for f in FIELDS)
            S[c["claim_id"]] = (c["company_number"], sh(text))
            texts[c["claim_id"]] = text
        owners = {}
        for co, ss in S.values():
            for x in ss:
                owners.setdefault(x, set()).add(co)
        rare = {k: {x for x in ss if len(owners[x]) <= 3} for k, (_, ss) in S.items()}
        ids = sorted(S)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if S[a][0] == S[b][0]:
                    continue
                common = rare[a] & rare[b]
                k = len(common)
                if k >= threshold:
                    ta = texts[a]
                    words = re.findall(r"[a-z0-9]+", ta.lower())
                    hit = [i for i in range(len(words) - 7) if " ".join(words[i:i + 8]) in common]
                    runs, start, prev = [], None, None
                    for i in hit:
                        if start is None or i > prev + 1:
                            if start is not None:
                                runs.append((start, prev + 8))
                            start = i
                        prev = i
                    if start is not None:
                        runs.append((start, prev + 8))
                    runs.sort(key=lambda r: -(r[1] - r[0]))
                    samples = [" ".join(words[s:e]) for s, e in runs[:3]]
                    for x, y in ((a, b), (b, a)):
                        ln = N(ID + f"sim/shared-phrases-{kind}/{x}/{y}")
                        g.a(ln, "SimilarityLink")
                        g.add(ln, R("source"), N(ID + "claim/" + x))
                        g.add(ln, R("target"), N(ID + "claim/" + y))
                        g.add(ln, R("method"), f"shared-phrases-{kind}")
                        g.add(ln, R("score"), float(k))
                        g.add(ln, R("crossCompany"), True)
                        for smp in samples:
                            g.add(ln, R("samplePassage"), smp[:400])
                        n += 1
    stats["shared_phrase_links"] = n


def benchmarks_into(g, claims, stats):
    """Cost-mix and cost-per-head benchmarks against peers (same sector if 8+ peers, else same size band)."""
    cats = ["staffing_costs", "externally_provided_workers", "contracted_out_rd", "consumables", "software",
            "cloud_computing"]
    rows = []
    for c in claims:
        if c.get("variant_of") and c["variant_of"] != c["claim_id"]:
            continue  # wording variants would double-weight their source in the peer group
        qe = float(c["total_qualifying_expenditure"]) or 1
        m = {f"share_{k}": float(c["costs"].get(k) or 0) / qe for k in cats}
        hc = c.get("rd_headcount") or c.get("headcount")
        try:
            hc = float(re.sub(r"[^\d.]", "", str(hc))) if hc not in (None, "") else None
        except ValueError:
            hc = None
        if hc:
            m["qe_per_head"] = qe / hc
        if c.get("staff"):
            m["staff_cost_per_rd_fte"] = float(c["costs"].get("staffing_costs") or 0) / max(
                0.1, sum(s["rd_pct"] for s in c["staff"]))
        if c.get("turnover"):
            m["qe_to_turnover"] = qe / max(1.0, float(c["turnover"]))
        rows.append((c, m))

    def peers_of(c):
        if c.get("sector"):
            same = [m for x, m in rows if x.get("sector") == c.get("sector") and x["claim_id"] != c["claim_id"]]
            if len(same) >= 8:
                return f"sector: {c['sector']}", same
        if c.get("size"):
            return f"size: {c['size']}", [m for x, m in rows if x.get("size") == c["size"] and x["claim_id"] != c["claim_id"]]
        return "all SME claims", [m for x, m in rows if x.get("size") != "large" and x["claim_id"] != c["claim_id"]]

    n = 0
    for c in claims:
        m = next((m for x, m in rows if x["claim_id"] == c["claim_id"]), None)
        if m is None:  # wording variant: benchmark it like its source
            qe = float(c["total_qualifying_expenditure"]) or 1
            m = {f"share_{k}": float(c["costs"].get(k) or 0) / qe for k in cats}
        group, peers = peers_of(c)
        for metric, val in m.items():
            vals = [p[metric] for p in peers if metric in p]
            if len(vals) < 6:
                continue
            med = statistics.median(vals)
            mad = statistics.median([abs(v - med) for v in vals]) * 1.4826
            spread = max(mad, 0.02 if metric.startswith("share_") else abs(med) * 0.1, 1e-9)
            z = (val - med) / spread
            bn = N(ID + f"bench/{c['claim_id']}/{metric}")
            g.a(bn, "Benchmark")
            g.add(N(ID + "claim/" + c["claim_id"]), R("hasBenchmark"), bn)
            g.add(bn, R("metric"), metric)
            g.add(bn, R("value"), float(val))
            g.add(bn, R("peerMedian"), float(med))
            g.add(bn, R("robustZ"), float(z))
            g.add(bn, R("peerGroup"), group)
            g.add(bn, R("peerCount"), len(vals))
            n += 1
    stats["benchmarks"] = n


# ------------------------------------------------------------------------------------------------ rules
def parse_rule(path):
    text = path.read_text()
    meta = {}
    for line in text.splitlines():
        m = re.match(r"#\s*@(\w+)\s+(.*)", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    meta["sparql"] = text
    meta["file"] = path.name
    return meta


def run_rules(store):
    for p in sorted((KG / "rules").glob("D*.rq")):  # derived facts the rules rely on
        store.update(p.read_text())
    rules = [parse_rule(p) for p in sorted((KG / "rules").glob("R*.rq"))]
    counts = {}
    for r in rules:
        rn = N(ID + "rule/" + r["id"])
        q = [ox.Quad(rn, RDF_TYPE, R("RiskRule"), ox.DefaultGraph()),
             ox.Quad(rn, R("ruleId"), lit(r["id"]), ox.DefaultGraph()),
             ox.Quad(rn, RDFS_LABEL, lit(r["title"]), ox.DefaultGraph()),
             ox.Quad(rn, R("severity"), lit(int(r["severity"])), ox.DefaultGraph()),
             *[ox.Quad(rn, R("useCase"), lit(u), ox.DefaultGraph()) for u in r["usecase"].split()],
             ox.Quad(rn, R("informationRequest"), lit(r.get("ask", "")), ox.DefaultGraph()),
             ox.Quad(rn, R("legalBasis"), lit(r["legal"]), ox.DefaultGraph()),
             ox.Quad(rn, R("explanation"), lit(r.get("explain", "")), ox.DefaultGraph()),
             ox.Quad(rn, R("addresses"), R(r["challenge"]), ox.DefaultGraph()),
             ox.Quad(rn, R("sparqlFile"), lit(r["file"]), ox.DefaultGraph())]
        store.extend(q)
        before = len(list(store.quads_for_pattern(None, R("rule"), rn)))
        t = time.time()
        store.update(r["sparql"])
        after = len(list(store.quads_for_pattern(None, R("rule"), rn)))
        counts[r["id"]] = (after - before, round(time.time() - t, 2))
    return counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-embed", action="store_true")
    args = ap.parse_args()
    g, stats = build(args)
    OUT.mkdir(parents=True, exist_ok=True)
    store_dir = OUT / "store"
    if store_dir.exists():
        import shutil
        shutil.rmtree(store_dir)
    store = ox.Store(str(store_dir))
    for ttl in sorted((KG / "ontology").glob("*.ttl")):
        store.load(path=str(ttl), format=ox.RdfFormat.TURTLE)
    store.extend(g.q)
    counts = run_rules(store)
    for k, (n, s) in counts.items():
        print(f"  {k}: {n} findings ({s}s)")
    store.flush()
    with gzip.open(OUT / "graph.nq.gz", "wb") as f:
        store.dump(f, format=ox.RdfFormat.N_QUADS)
    n = len(store)
    meta = {"built": time.strftime("%Y-%m-%dT%H:%M:%S"), "triples": n, "stats": stats,
            "rules": {k: v[0] for k, v in counts.items()}}
    (OUT / "build_meta.json").write_text(json.dumps(meta, indent=1))
    print(f"store: {n:,} triples -> {store_dir}")


if __name__ == "__main__":
    main()
