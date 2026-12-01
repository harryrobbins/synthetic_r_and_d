# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph>=0.4", "jinja2>=3.1", "numpy>=1.26", "markdown>=3.5"]
# ///
"""Run the ten use-case queries against the knowledge graph and render the caseworker site.

    uv run kg/export.py            -> caseworker/site/ (static: open index.html, or `uv run kg/serve.py`)

Everything on the pages comes from SPARQL over kg/out/store: the worklist from Q01, each case page from Q00 and
Q02-Q10 (with the claim substituted for $claim), the rule catalogue and ontology pages from the graph itself.
Each panel carries the query text that produced it. No ground truth is read.
"""
import json
import re
import shutil
import time
from collections import Counter, defaultdict
from pathlib import Path

import pyoxigraph as ox
from jinja2 import Environment, FileSystemLoader, select_autoescape

import search_index
from concept_view import ConceptData
from evidence import evidence_for, legal_links, render_pack

ROOT = Path(__file__).resolve().parents[1]
KG = ROOT / "kg"
SITE = ROOT / "caseworker" / "site"
TPL = ROOT / "caseworker" / "templates"
STATIC = ROOT / "caseworker" / "static"
ID = "https://rdtax.example/id/"
SEV_W = {1: 1, 2: 3, 3: 6}
SEV_LABEL = {1: "Note", 2: "Medium", 3: "High"}
CHALLENGES = {  # order shown in the UI
    "DoubleCounting": "Same R&D or costs claimed twice",
    "NotRD": "Work that is not R&D",
    "Unoriginal": "Advance not new",
    "IneligibleCosts": "Ineligible costs",
    "InflatedCosts": "Inflated or unexplained costs",
    "SchemeProcedure": "Wrong scheme or invalid claim",
    "Entitlement": "Who is entitled to claim",
    "Connected": "Connected parties",
    "SharedText": "Text shared with another company's return",
    "AgentPattern": "Agent and process signals",
    "Underclaim": "Possible underclaim",
}
SCHEME_LABEL = {"eris": "ERIS (R&D-intensive SME)", "merged-profit": "Merged scheme, profit-making",
                "merged-loss": "Merged scheme, loss-making", "sme-profit": "Legacy SME scheme, profit-making",
                "sme-loss": "Legacy SME scheme, loss-making", "rdec": "RDEC (large company)"}
VALIDITY_RULES = {"R23", "R24", "R25"}
USE_CASES = [  # id, anchor, title, query files
    ("Q1", "summary", "Summary and triage", ["Q00_findings", "Q01_worklist"]),
    ("Q2", "connections", "Connected parties", ["Q02_connections"]),
    ("Q3", "same-work", "Same work claimed twice", ["Q03_same_work"]),
    ("Q4", "is-it-rd", "Is it R&D?", ["Q04_is_it_rd"]),
    ("Q5", "originality", "Is the advance new?", ["Q05_originality"]),
    ("Q6", "costs", "Cost eligibility", ["Q06_costs", "Q06b_staff"]),
    ("Q7", "benchmarks", "Cost benchmarking", ["Q07_benchmarks"]),
    ("Q8", "scheme", "Scheme and procedure", ["Q08_scheme"]),
    ("Q9", "history", "History: amendments and years", ["Q09_history"]),
    ("Q10", "agent", "Agent portfolio", ["Q10_agent"]),
]
FIELD_LABELS = {"field_science_technology": "Field of science or technology", "knowledge_at_start": "Knowledge at the start (baseline)",
                "advance_sought": "Advance sought", "uncertainties": "Scientific or technological uncertainties",
                "work_to_overcome_uncertainties": "Work done to overcome the uncertainties"}
NODE_COLOURS = {"Company": "#257de0", "Person": "#f47230", "Address": "#00b894", "BankAccount": "#f2a600",
                "Identifier": "#ee7fac", "TaxAgent": "#008a17", "RDClaim": "#6a4ce2"}


def val(v):
    if v is None:
        return None
    if isinstance(v, ox.Literal):
        dt = v.datatype.value if v.datatype else ""
        if dt.endswith(("#integer", "#int", "#long")):
            return int(v.value)
        if dt.endswith(("#decimal", "#double", "#float")):
            return float(v.value)
        if dt.endswith("#boolean"):
            return v.value == "true"
        return v.value
    return v.value


class KGraph:
    def __init__(self):
        self.store = ox.Store.read_only(str(KG / "out" / "store"))
        self.queries = {}
        for p in sorted((KG / "queries").glob("Q*.rq")):
            text = p.read_text()
            meta = dict(re.findall(r"#\s*@(\w+)\s+(.*)", text))
            self.queries[p.stem] = {"text": text, **meta}

    def run(self, name, claim=None):
        q = self.queries[name]["text"]
        if claim:
            q = q.replace("$claim", f"<{ID}claim/{claim}>")
        res = self.store.query(q)
        cols = [v.value for v in res.variables]
        return [{c: val(r[c]) for c in cols} for r in res]

    def select(self, q):
        q = "PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n" + q
        res = self.store.query(q)
        cols = [v.value for v in res.variables]
        return [{c: val(r[c]) for c in cols} for r in res]


def money(v):
    if v is None or v == "":
        return "–"
    try:
        v = float(v)
    except (TypeError, ValueError):
        return str(v)
    return ("-£" if v < 0 else "£") + f"{abs(v):,.0f}"


def pct(v, digits=0):
    if v is None:
        return "–"
    return f"{float(v) * 100:.{digits}f}%"


def nicemsg(m):
    m = re.sub(r"£(\d{4,})", lambda x: "£" + f"{int(x.group(1)):,}", m or "")
    m = re.sub(r"\b(\d{4}-\d{2}-\d{2})\b", lambda x: ukdate(x.group(1)), m)
    for k, v in {"paye reference": "PAYE reference", "vat number": "VAT number", "email domain": "e-mail domain",
                 "Connected epw": "Connected staff provider (EPW)", "contracted out rd": "contracted-out R&D",
                 "externally provided workers": "externally provided workers", "cloud computing": "data and cloud"}.items():
        m = m.replace(k, v)
    return m.replace("_", " ")


def ukdate(d):
    if not d:
        return "–"
    try:
        y, mo, da = str(d)[:10].split("-")
        months = "January February March April May June July August September October November December".split()
        return f"{int(da)} {months[int(mo) - 1]} {y}"
    except ValueError:
        return str(d)


PACKS = {p.stem: ROOT / json.loads(p.read_text())["_source_pack"] for p in sorted((KG / "data" / "packs").glob("*.json"))}


def build_case(kg, cid, row, all_scores):
    f = kg.run("Q00_findings", cid)
    for x in f:
        x["msg"] = nicemsg(x["msg"])
        x["samples"] = [s for s in (x.get("samples") or "").split(" ||| ") if s]
    by_uc = defaultdict(list)
    for x in f:
        for uc in (x["usecases"] or "").split():
            by_uc[uc].append(x)
    by_ch = defaultdict(list)
    for x in f:
        by_ch[x["challenge"]].append(x)
    validity = [x for x in f if x["rid"] in VALIDITY_RULES and x["sev"] == 3]
    asks, seen_r = [], set()
    for x in sorted(f, key=lambda x: (-x["sev"], x["rid"])):
        if x["rid"] not in seen_r and x.get("ask"):
            seen_r.add(x["rid"])
            asks.append({"rid": x["rid"], "title": x["title"], "ask": x["ask"], "sev": x["sev"]})
    at_stake = {}
    for x in f:
        if x.get("value") and x["value"] > 0:
            at_stake[(x["rid"], x["msg"])] = x["value"]
    value_in_question = min(sum(at_stake.values()), float(row["qe"] or 0)) if at_stake else None

    # project texts
    texts = kg.select(f"""SELECT ?i ?name ?code ?field ?text ?spend WHERE {{ <{ID}claim/{cid}> rdt:hasProject ?p . ?p rdt:projectIndex ?i ; rdfs:label ?name .
        OPTIONAL {{ ?p rdt:projectCode ?code }} OPTIONAL {{ ?p rdt:projectSpend ?spend }}
        ?p rdt:hasStatement ?s . ?s rdt:aifField ?field ; rdt:text ?text }} ORDER BY ?i""")
    projects = {}
    for t in texts:
        p = projects.setdefault(t["i"], {"index": t["i"], "name": t["name"], "code": t["code"], "spend": t["spend"], "fields": {}})
        p["fields"][t["field"]] = t["text"]
    projects = [projects[k] for k in sorted(projects)]
    evidence_for(kg, cid, f, PACKS.get(cid) if cid in PACKS and PACKS[cid].exists() else None, projects, FIELD_LABELS)
    for p in projects:
        p["ordered"] = [(FIELD_LABELS[k], p["fields"].get(k, "")) for k in FIELD_LABELS]

    # Q2 network
    edges = kg.run("Q02_connections", cid)
    nodes = {}
    elist = []
    for e in edges:
        for k, lab, typ in ((e["s"], e["sLabel"], e["sType"]), (e["o"], e["oLabel"], e["oType"])):
            if k not in nodes:
                nodes[k] = {"id": k, "label": lab, "type": typ or "Company"}
        elist.append({"s": e["s"], "o": e["o"], "rel": e["rel"]})
    # identifiers (tickets, invoices) with the same neighbours collapse into one node, so the picture stays readable
    nbrs = defaultdict(set)
    for e in elist:
        nbrs[e["s"]].add(e["o"])
        nbrs[e["o"]].add(e["s"])
    groups = defaultdict(list)
    for k, n in nodes.items():
        if n["type"] == "Identifier":
            groups[frozenset(nbrs[k])].append(k)
    for i, (nb, ids) in enumerate(groups.items()):
        if len(ids) < 3:
            continue
        gid = f"refs-{i}"
        labels = sorted(nodes[k]["label"] for k in ids)
        nodes[gid] = {"id": gid, "label": f"{len(ids)} shared references ({', '.join(labels[:3])}…)", "type": "Identifier",
                      "members": labels}
        for k in ids:
            del nodes[k]
        new = []
        for e in elist:
            s_, o_ = (gid if e["s"] in ids else e["s"]), (gid if e["o"] in ids else e["o"])
            new.append({**e, "s": s_, "o": o_})
        elist = [dict(t) for t in {tuple(sorted(e.items())) for e in new}]
    company_iri = kg.select(f"SELECT ?co WHERE {{ <{ID}claim/{cid}> rdt:claimant ?co }}")[0]["co"]
    if company_iri in nodes:
        nodes[company_iri]["centre"] = True
    others = sorted({n["label"] for k, n in nodes.items() if n["type"] == "Company" and k != company_iri
                     and any(e["rel"] == "also linked to" and e["o"] == k for e in elist)})
    net = {"nodes": list(nodes.values()), "edges": elist}

    # Q3 same work: best match per (project, other claim), drop wording variants of the same other claim id family
    sw = kg.run("Q03_same_work", cid)
    seen = set()
    same = []
    for r in sw:
        key = (r["project"], r["ocompany"].replace(" Ltd", ""), r["opname"])
        if key in seen:
            continue
        seen.add(key)
        same.append(r)
    for r in same[:12]:
        r["otext"] = (kg.select(f"""SELECT ?t WHERE {{ ?c rdt:claimId "{r['ocid']}" ; rdt:hasProject ?p . ?p rdfs:label ?n ;
            rdt:hasStatement ?s . ?s rdt:aifField "advance_sought" ; rdt:text ?t . FILTER(?n = {json.dumps(r['opname'])}) }} LIMIT 1""") or [{"t": ""}])[0]["t"]
    staff_over = [x for x in f if x["rid"] in ("R06", "R05")]

    # Q4
    rd = kg.run("Q04_is_it_rd", cid)
    for r in rd:
        areas = []
        for part in (r["areas"] or "").split("|"):
            if "=" in part:
                a, n = part.rsplit("=", 1)
                areas.append((a, int(n)))
        tot = sum(n for _, n in areas) or 1
        r["area_list"] = sorted([(a, n, n / tot) for a, n in areas], key=lambda x: -x[1])
        r["outside_share"] = sum(n for a, n in areas if a.startswith("Business")) / tot if areas else None
        r["checks"] = rd_checks(r)

    # Q5
    orig = kg.run("Q05_originality", cid)
    o5 = defaultdict(lambda: {"earlier": [], "concepts": []})
    for r in orig:
        d = o5[(r["project"], r["pname"])]
        if r["kind"] == "earlier advance" and len(d["earlier"]) < 4 and (r["score"] or 0) >= 0.35:
            d["earlier"].append(r)
        elif r["kind"] == "concept":
            d["concepts"].append(r)
    originality = [{"project": k[0], "pname": k[1], **v} for k, v in sorted(o5.items())]

    # Q6
    c6 = kg.run("Q06_costs", cid)
    lines = sorted([r for r in c6 if r["kind"] == "line"], key=lambda r: -(r["amount"] or 0))
    details = [r for r in c6 if r["kind"] == "detail"]
    suppliers = [r for r in c6 if r["kind"] == "supplier"]
    details_total = sum(r["amount"] or 0 for r in details)
    resources = [r for r in c6 if r["kind"] == "resource"]
    staff = kg.run("Q06b_staff", cid)
    staff_rows = [s for s in staff if s.get("role") or s.get("name")]
    staff_claimed = staff[0]["claimed"] if staff else None
    staff_expected = staff[0]["expected"] if staff else None

    # Q7
    bench = kg.run("Q07_benchmarks", cid)
    for b in bench:
        b["is_share"] = b["metric"].startswith("share_")
        b["is_ratio"] = b["metric"] == "qe_to_turnover"
        b["label"] = {"qe_to_turnover": "Qualifying expenditure as a multiple of turnover", "qe_per_head": "Qualifying expenditure per employee",
                      "staff_cost_per_rd_fte": "Staff cost per R&D full-time equivalent"}.get(
            b["metric"], {"share_staffing_costs": "Share of claim: staff", "share_externally_provided_workers": "Share of claim: externally provided workers",
             "share_contracted_out_rd": "Share of claim: contracted-out R&D", "share_consumables": "Share of claim: consumables",
             "share_software": "Share of claim: software", "share_cloud_computing": "Share of claim: data and cloud"}.get(b["metric"], b["metric"]))

    # Q8
    s8 = (kg.run("Q08_scheme", cid) or [{}])[0]
    # Q9
    h9 = kg.run("Q09_history", cid)
    versions = [r for r in h9 if r["kind"] == "claim"]
    cost_changes = [r for r in h9 if r["kind"] == "cost change"]
    continuations = [r for r in h9 if r["kind"] == "continuation"]
    # Q10
    a10 = kg.run("Q10_agent", cid)
    agent = a10[0]["agent"] if a10 else None
    clients = {}
    for r in a10:
        c = clients.setdefault(r["ocid"], {**r, "shared": r.get("shared")})
        if r.get("shared"):
            c["shared"] = r["shared"]
    clients = sorted(clients.values(), key=lambda r: (-(r["high"] or 0), -(r["nf"] or 0)))
    agent_stats = None
    if clients:
        sc = [all_scores.get(c["ocid"], 0) for c in clients]
        agent_stats = {"n": len(clients), "median_score": sorted(sc)[len(sc) // 2],
                       "corpus_median": sorted(all_scores.values())[len(all_scores) // 2],
                       "with_high": sum(1 for c in clients if c["high"])}

    score = all_scores.get(cid, 0)
    rank = 1 + sum(1 for v in all_scores.values() if v > score)
    return {
        "cid": cid, "row": row, "findings": f, "by_uc": by_uc,
        "by_ch": sorted([(k, CHALLENGES[k], by_ch[k]) for k in CHALLENGES if by_ch.get(k)],
                        key=lambda t: -max(x["sev"] for x in t[2])),
        "validity": validity, "asks": asks, "value_in_question": value_in_question,
        "scheme_label": SCHEME_LABEL.get(row["scheme"], row["scheme"]),
        "score": score, "rank": rank, "n_cases": len(all_scores), "projects": projects,
        "net": net, "linked_companies": others, "same": same[:12], "staff_over": staff_over,
        "rd": rd, "originality": originality, "lines": lines, "details": details, "suppliers": suppliers, "details_total": details_total, "resources": resources,
        "staff_rows": staff_rows, "staff_claimed": staff_claimed, "staff_expected": staff_expected,
        "bench": bench, "s8": s8, "s8_checks": scheme_checks(s8), "versions": versions,
        "cost_changes": cost_changes, "continuations": continuations, "agent": agent,
        "clients": clients[:25], "agent_stats": agent_stats,
    }


def rd_checks(r):
    """Turn the machine reading into a checklist: (test, status, text, quote). status: ok | warn | unknown."""
    out = []
    os_ = r.get("outside_share")
    out.append(("Advance is in science or technology (DSIT para 15A; Frascati FORD 1-4)",
                "warn" if (os_ or 0) >= 0.4 else ("ok" if os_ is not None else "unknown"),
                f"{(os_ or 0) * 100:.0f}% of the concepts in the advance and uncertainties are business, law or society" if os_ is not None
                else "No linked concepts in these statements", None))
    t = r.get("advType")
    out.append(("Seeks an advance in overall knowledge or capability (DSIT paras 6-9; Frascati: novel)",
                "ok" if t == "scientific_or_technological" else ("warn" if t in ("commercial_or_product", "aesthetic_or_ux") else "unknown"),
                (t or "not assessed").replace("_", " "), r.get("advQ")))
    t = r.get("uncType")
    out.append(("Scientific or technological uncertainty, not readily deducible (DSIT para 13; Frascati: uncertain)",
                "ok" if t == "technological" else ("warn" if t in ("commercial_time_or_budget", "routine_engineering") else "unknown"),
                (t or "not assessed").replace("_", " "), r.get("uncQ")))
    t = r.get("baseSpec")
    out.append(("Baseline describes the state of the art (DSIT paras 6, 20, 22)",
                "ok" if t == "specific" else ("warn" if t == "generic" else "unknown"), t or "not assessed", r.get("baseQ")))
    t = r.get("sysEv")
    out.append(("Systematic investigation (Frascati: systematic, creative)",
                "ok" if t == "strong" else ("warn" if t == "none" else "unknown"), t or "not assessed", r.get("sysQ")))
    out.append(("Not mainly the adoption of someone else's product (DSIT paras 9, 22)",
                "warn" if r.get("thirdParty") else "ok", "third-party product or model at the core" if r.get("thirdParty") else "no sign", r.get("thirdQ")))
    out.append(("Competent professional: named in the return (DSIT paras 20, 23; CIRD81300: a bare assertion is not enough)",
                "info" if r.get("cp") else "unknown", r.get("cp") or "not named in the data", None))
    return out


def scheme_checks(s):
    if not s:
        return []
    out = []
    start = s.get("start") or ""
    merged = start >= "2024-04-01"
    sch = s.get("scheme") or ""
    expected = "merged scheme or ERIS" if merged else "legacy SME scheme or RDEC"
    right = (merged and (sch.startswith("merged") or sch in ("eris", "rdec"))) or (not merged and not sch.startswith("merged") and sch != "eris")
    out.append(("Scheme matches the accounting period", "ok" if right else "warn",
                f"Period starts {ukdate(start)}, so {expected}; claimed: {SCHEME_LABEL.get(sch, sch)}"))
    if sch == "eris":
        p = s.get("profit")
        out.append(("ERIS: trading loss (CTA 2009 s.1044, Condition E)", "ok" if (p is not None and p < 0) else "warn",
                    f"Trading result {money(p)}"))
        i = s.get("intensity")
        ia = s.get("intensityAcc")
        st = "unknown" if i is None else ("warn" if i < 0.33 else "ok")
        txt = f"Stated {pct(i, 1)}" if i is not None else "Not stated in the return"
        if ia is not None:
            txt += f"; estimated from turnover less profit {pct(ia, 1)} (other income and connected payments are not known)"
        out.append(("ERIS: R&D intensity at least 30% (s.1045ZA)", st, txt))
    nd, dl, ns = s.get("ndate"), s.get("ndeadline"), s.get("nstatus")
    needs = s.get("first") is True and start >= "2023-04-01"
    if ns == "submitted" and nd:
        out.append(("Claim notification within 6 months of the period end (s.1042C, s.1045A)",
                    "ok" if nd <= dl else "warn", f"Filed {ukdate(nd)}; deadline {ukdate(dl)}"))
    elif needs:
        out.append(("Claim notification within 6 months of the period end (s.1042C, s.1045A)", "warn",
                    f"First claim; notification recorded as '{(ns or 'unknown').replace('_', ' ')}'; deadline {ukdate(dl)}"))
    else:
        out.append(("Claim notification within 6 months of the period end (s.1042C, s.1045A)",
                    "info" if ns == "not_required" else ("ok" if ns == "submitted" else "unknown"),
                    ("Not required: " if ns == "not_required" else "") + (s.get("nstated") or (ns or "unknown").replace("_", " ")) + f" (deadline {ukdate(dl)})"))
    out.append(("Amendments allowed until (FA 1998 Sch. 18 para 83E)", "info", ukdate(s.get("adeadline"))))
    return out


def main():
    t0 = time.time()
    kg = KGraph()
    env = Environment(loader=FileSystemLoader(str(TPL)), autoescape=select_autoescape(["html"]))
    env.filters.update(money=money, pct=pct, ukdate=ukdate, nicemsg=nicemsg,
                       fieldname=lambda k: FIELD_LABELS.get(k, k), sevlabel=lambda s: SEV_LABEL.get(s, s),
                       challenge=lambda k: CHALLENGES.get(k, k), tojson=lambda v: json.dumps(v), legal=legal_links)
    meta = json.loads((KG / "out" / "build_meta.json").read_text())
    env.globals.update(build=meta, challenges=CHALLENGES, use_cases=USE_CASES, queries=kg.queries,
                       node_colours=NODE_COLOURS, sev_label=SEV_LABEL)

    # empty the site folder rather than replace it: a container (deploy/) bind-mounts this folder, and a deleted and
    # recreated folder would leave it serving an empty directory until restarted
    SITE.mkdir(parents=True, exist_ok=True)
    for child in SITE.iterdir():
        shutil.rmtree(child) if child.is_dir() and not child.is_symlink() else child.unlink()
    (SITE / "case").mkdir(parents=True)
    shutil.copytree(STATIC, SITE / "static")
    explorer = ROOT / "fingerprint" / "wikiconcepts" / "explorer"
    if explorer.exists():   # the 3-D concept map, opened from each case page's concept section
        shutil.copytree(explorer, SITE / "explorer", ignore=shutil.ignore_patterns("README.md"))
    cv = ConceptData()

    # findings index -> triage scores
    fr = kg.select("""SELECT ?cid ?rid ?sev ?ch WHERE { ?f a rdt:Finding ; rdt:aboutClaim/rdt:claimId ?cid ; rdt:rule ?r .
        ?r rdt:ruleId ?rid ; rdt:severity ?sev ; rdt:addresses ?c . BIND(STRAFTER(STR(?c), "#") AS ?ch) }""")
    per = defaultdict(dict)
    counts = defaultdict(Counter)
    chs = defaultdict(set)
    for r in fr:
        per[r["cid"]][r["rid"]] = r["sev"]
        counts[r["cid"]][r["sev"]] += 1
        chs[r["cid"]].add(r["ch"])
    wl = kg.run("Q01_worklist")
    scores = {r["cid"]: sum(SEV_W[s] for s in per[r["cid"]].values()) for r in wl}
    titles = {r["rid"]: r["t"] for r in kg.select("SELECT ?rid ?t WHERE { ?r a rdt:RiskRule ; rdt:ruleId ?rid ; rdfs:label ?t }")}
    for r in wl:
        cid = r["cid"]
        r["score"] = scores[cid]
        r["high"], r["medium"], r["note"] = counts[cid][3], counts[cid][2], counts[cid][1]
        top = sorted(per[cid].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        r["reasons"] = [(rid, titles.get(rid, rid), sev) for rid, sev in top]
        r["challenge_list"] = [c for c in CHALLENGES if c in chs[cid]]
    links = defaultdict(set)
    for r in kg.select("""SELECT DISTINCT ?a ?b WHERE { ?f rdt:aboutClaim/rdt:claimId ?a ; rdt:relatedClaim/rdt:claimId ?b ; rdt:rule/rdt:ruleId ?rid .
            FILTER(?rid IN ("R01", "R03", "R04", "R05", "R06", "R07")) }"""):
        links[r["a"]].add(r["b"])
    sup = {r["a"]: r["b"] for r in kg.select("SELECT ?a ?b WHERE { ?x rdt:claimId ?a ; rdt:supersedes/rdt:claimId ?b }")}
    for r in wl:
        r["scheme_label"] = SCHEME_LABEL.get(r["scheme"], r["scheme"])
        r["linked"] = sorted(links[r["cid"]])[:4]
        r["amends"] = sup.get(r["cid"])
    wl.sort(key=lambda r: (-r["score"], r["cid"]))
    (SITE / "index.html").write_text(env.get_template("worklist.html").render(rows=wl, page="worklist", n_dc=sum("DoubleCounting" in r["challenge_list"] for r in wl)))

    for_index = {}
    for r in wl:
        case = build_case(kg, r["cid"], r, scores)
        case["concepts"] = cv.case(r["cid"])
        case["has_pack"] = r["cid"] in PACKS and PACKS[r["cid"]].exists()
        for_index[r["cid"]] = {"projects": case["projects"], "findings": search_index.findings_for_index(case["findings"]),
                               "value_in_question": case["value_in_question"], "has_pack": case["has_pack"]}
        if case["has_pack"]:
            (SITE / "case" / f"{r['cid']}-pack.html").write_text(env.get_template("pack.html").render(
                c=case, body=render_pack(PACKS[r["cid"]]), src=str(PACKS[r["cid"]].relative_to(ROOT)), page="case", root="../"))
        (SITE / "case" / f"{r['cid']}.html").write_text(env.get_template("case.html").render(c=case, page="case", root="../"))

    rules = kg.select("""SELECT ?rid ?t ?sev ?ch (GROUP_CONCAT(DISTINCT ?u; separator=", ") AS ?uc) ?legal ?ex ?ask ?file (COUNT(DISTINCT ?f) AS ?n) (COUNT(DISTINCT ?cl) AS ?nc) WHERE {
        ?r a rdt:RiskRule ; rdt:ruleId ?rid ; rdfs:label ?t ; rdt:severity ?sev ; rdt:addresses ?c ; rdt:useCase ?u ; rdt:legalBasis ?legal ;
           rdt:explanation ?ex ; rdt:sparqlFile ?file . OPTIONAL { ?r rdt:informationRequest ?ask } BIND(STRAFTER(STR(?c), "#") AS ?ch)
        OPTIONAL { ?f rdt:rule ?r ; rdt:aboutClaim ?cl } } GROUP BY ?rid ?t ?sev ?ch ?legal ?ex ?ask ?file ORDER BY ?rid""")
    for r in rules:
        r["sparql"] = (KG / "rules" / r["file"]).read_text()
    (SITE / "rules.html").write_text(env.get_template("rules.html").render(rules=rules, page="rules"))

    classes = kg.select("""SELECT ?c ?label ?comment ?legal ?fr ?parent WHERE { ?c a <http://www.w3.org/2002/07/owl#Class> ; rdfs:label ?label .
        FILTER(STRSTARTS(STR(?c), "https://rdtax.example/ontology#"))
        OPTIONAL { ?c rdfs:comment ?comment } OPTIONAL { ?c rdt:legalBasis ?legal } OPTIONAL { ?c rdt:frascatiRef ?fr }
        OPTIONAL { ?c rdfs:subClassOf ?p . ?p rdfs:label ?parent } } ORDER BY ?label""")
    counts_by_class = {r["c"]: r["n"] for r in kg.select("SELECT ?c (COUNT(?x) AS ?n) WHERE { ?x a ?c } GROUP BY ?c")}
    for c in classes:
        c["n"] = counts_by_class.get(c["c"], 0)
    criteria = kg.select("""SELECT ?label ?def ?fr ?legal WHERE { ?c a rdt:RDCriterion ; <http://www.w3.org/2004/02/skos/core#prefLabel> ?label .
        OPTIONAL { ?c <http://www.w3.org/2004/02/skos/core#definition> ?def } OPTIONAL { ?c rdt:frascatiRef ?fr } OPTIONAL { ?c rdt:legalBasis ?legal } }""")
    areas = kg.select("""SELECT ?a ?label ?out (GROUP_CONCAT(DISTINCT CONCAT(?code, " ", ?fl); separator="; ") AS ?ford) (COUNT(DISTINCT ?con) AS ?nc) WHERE {
        ?a a rdt:TechnologyArea ; <http://www.w3.org/2004/02/skos/core#prefLabel> ?label ; rdt:outsideTaxScience ?out ; rdt:areaToFord ?f .
        ?f rdt:fordCode ?code ; <http://www.w3.org/2004/02/skos/core#prefLabel> ?fl . OPTIONAL { ?con rdt:inArea ?a } } GROUP BY ?a ?label ?out ORDER BY ?a""")
    (SITE / "ontology.html").write_text(env.get_template("ontology.html").render(classes=classes, criteria=criteria, areas=areas, page="ontology"))
    (SITE / "concepts.html").write_text(env.get_template("concepts.html").render(d=cv.site_page(), page="concepts"))
    (SITE / "query.html").write_text(env.get_template("query.html").render(page="query"))
    (SITE / "about.html").write_text(env.get_template("about.html").render(page="about", n_cases=len(wl),
                                                                         n_findings=len(fr)))
    (SITE / "data").mkdir(exist_ok=True)
    for src in ("data/sic/sic2007.json", "data/sic/wikidata_nace.json"):   # sources the concepts page cites
        if (ROOT / src).exists():
            shutil.copy(ROOT / src, SITE / "data" / Path(src).name)
    (SITE / "data" / "worklist.json").write_text(json.dumps(
        [{k: r[k] for k in ("cid", "company", "start", "end", "scheme", "qe", "benefit", "cohort", "agent", "score", "high",
                            "medium", "note", "challenge_list")} for r in wl], indent=0))
    index = search_index.build(kg, wl, for_index, cv, titles, CHALLENGES, SCHEME_LABEL, FIELD_LABELS)
    search_index.write(SITE, index)
    vec = search_index.write_vectors(kg, SITE / "data")
    print(f"search index: {len(index['returns'])} returns, {len(index['concepts'])} concepts; vectors: {vec}")
    print(f"exported {len(wl)} cases, {len(fr)} findings, {len(rules)} rules in {time.time() - t0:.0f}s -> {SITE}")


if __name__ == "__main__":
    main()
