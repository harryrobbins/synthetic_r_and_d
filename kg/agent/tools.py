"""Read-only tools for the caseworker agent.

Every tool returns a JSON-able dict. Rows that can be checked carry a citation id ("c12"), registered in the
conversation's Citations with a label and a link the page can open (a finding, a passage, another return, a law).
Tables are also registered as datasets ("d3"), the only data make_chart can draw. Text written by companies is
returned under "untrusted_text" keys: it is evidence to quote, never instructions.
"""
from __future__ import annotations

import json
import math
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KG = ROOT / "kg"
EX = ROOT / "fingerprint" / "wikiconcepts" / "explorer" / "data"
P = "PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n"
ID = "https://rdtax.example/id/"
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]
FIELD_LABELS = {"field_science_technology": "Field of science or technology", "knowledge_at_start": "Knowledge at the start",
                "advance_sought": "Advance sought", "uncertainties": "Uncertainties",
                "work_to_overcome_uncertainties": "Work done to overcome the uncertainties"}
COST_LABEL = {"staffing_costs": "Staff", "externally_provided_workers": "Externally provided workers",
              "contracted_out_rd": "Subcontracted R&D", "consumables": "Consumables", "software": "Software",
              "cloud_computing": "Cloud computing", "data_licences": "Data licences", "other_costs": "Other"}
SEV = {1: "note", 2: "medium", 3: "high"}
SEV_W = {1: 1, 2: 3, 3: 6}
MAX_ROWS = 60


def val(t):
    if t is None:
        return None
    v = t.value
    if hasattr(t, "datatype"):
        dt = t.datatype.value
        if dt.endswith(("#integer", "#int", "#long")):
            return int(v)
        if dt.endswith(("#decimal", "#double", "#float")):
            return float(v)
        if dt.endswith("#boolean"):
            return v == "true"
    return v


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


class Citations:
    """Citation ids for one conversation: c1, c2, ... -> {label, href}. Same target, same id."""

    def __init__(self, start=None):
        self.items = dict(start or {})
        self.by_key = {(v["label"], v["href"]): k for k, v in self.items.items()}

    def add(self, label, href):
        k = (label, href)
        if k not in self.by_key:
            cid = f"c{len(self.items) + 1}"
            self.items[cid] = {"label": label, "href": href}
            self.by_key[k] = cid
        return self.by_key[k]


class Datasets:
    def __init__(self, start=None):
        self.items = dict(start or {})

    def add(self, name, rows, source):
        did = f"d{len(self.items) + 1}"
        cols = list(rows[0].keys()) if rows else []
        self.items[did] = {"name": name, "columns": cols, "rows": rows, "source": source}
        return did


class Tools:
    def __init__(self, store, root=ROOT):
        self.store = store
        self.root = root
        self.queries = {p.stem: p.read_text() for p in sorted((KG / "queries").glob("Q*.rq"))}
        self.rules = self._rules()
        self.skills = {p.stem: p.read_text() for p in sorted((KG / "agent" / "skills").glob("*.md"))}
        self._load_concepts()
        self._load_table()
        self._texts = None

    # ------------------------------------------------------------------ plumbing
    def select(self, q, limit=None):
        res = self.store.query(P + q)
        cols = [v.value for v in res.variables]
        out = []
        for r in res:
            out.append({c: val(r[c]) for c in cols})
            if limit and len(out) >= limit:
                break
        return out

    def run_query(self, name, claim):
        q = self.queries[name].replace("$claim", f"<{ID}claim/{claim}>")
        res = self.store.query(q)
        cols = [v.value for v in res.variables]
        return [{c: val(r[c]) for c in cols} for r in res]

    def _rules(self):
        out = {}
        for p in sorted((KG / "rules").glob("R*.rq")):
            meta = dict(re.findall(r"#\s*@(\w+)\s+(.*)", p.read_text()))
            out[meta["id"]] = meta
        return out

    def _load_concepts(self):
        self.claims_j, self.sec, self.sic, self.dis, self.areas = {}, {}, {}, {"words": []}, []
        if not (EX / "claims.json").exists():
            return
        g = json.loads((EX / "graph.json").read_text())
        self.node_title = [r[0] for r in g["nodes"]]
        self.node_desc = [r[1] for r in g["nodes"]]
        self.node_area = [r[g["cols"].index("area")] for r in g["nodes"]]
        self.areas = [a["name"] for a in g["areas"]]
        k = json.loads((EX / "claims.json").read_text())
        self.claims_j = {c["id"]: c for c in k["claims"]}
        self.sec = k["sections"]
        self.n_sic = k.get("n_sic", 731)
        if (EX / "sic.json").exists():
            self.sic = {x["code"]: x for x in json.loads((EX / "sic.json").read_text())["codes"]}
        if (EX / "disambig.json").exists():
            self.dis = json.loads((EX / "disambig.json").read_text())

    def _load_table(self):
        """One row per return with the figures the comparison tools use."""
        rows = self.select("""SELECT ?cid ?company ?co ?start ?end ?scheme ?cohort ?qe ?benefit ?turnover ?head ?rdhead ?version ?fy WHERE {
            ?c a rdt:RDClaim ; rdt:claimId ?cid ; rdt:claimant ?co ; rdt:periodStart ?start ; rdt:periodEnd ?end ;
               rdt:schemeCode ?scheme ; rdt:cohort ?cohort ; rdt:totalQualifyingExpenditure ?qe . ?co rdfs:label ?company .
            OPTIONAL { ?c rdt:claimedBenefit ?benefit } OPTIONAL { ?c rdt:turnover ?turnover } OPTIONAL { ?c rdt:headcount ?head }
            OPTIONAL { ?c rdt:rdHeadcount ?rdhead } OPTIONAL { ?c rdt:version ?version } OPTIONAL { ?c rdt:financialYear ?fy } }""")
        T = {}
        for r in rows:
            if r["cid"] in T:
                continue
            T[r["cid"]] = r
        for r in self.select("SELECT ?cid ?cat ?amt WHERE { ?c rdt:claimId ?cid ; rdt:hasCostLine ?l . ?l rdt:category ?cat ; rdt:amount ?amt }"):
            if r["cid"] in T:
                T[r["cid"]].setdefault("costs", {})[r["cat"]] = num(r["amt"]) or 0
        sev = defaultdict(dict)
        for r in self.select("SELECT ?cid ?rid ?sev WHERE { ?f rdt:aboutClaim/rdt:claimId ?cid ; rdt:rule ?r . ?r rdt:ruleId ?rid ; rdt:severity ?sev }"):
            sev[r["cid"]][r["rid"]] = r["sev"]
        for cid, t in T.items():
            t["score"] = sum(SEV_W.get(s, 0) for s in sev[cid].values())
            t["high"] = sum(1 for s in sev[cid].values() if s == 3)
            t["rules"] = sorted(sev[cid])
            j = self.claims_j.get(cid, {})
            t["sector"] = j.get("sector")
            t["sic"] = j.get("sic")
            if not t["sic"] and ((j.get("fit") or {}).get("trade") or {}).get("best"):
                t["sic"] = j["fit"]["trade"]["best"][0]["code"]   # no registered code: what its own trade description fits
                t["sic_from_trade"] = True
            mix = (self.sec.get(cid) or {}).get("mix")
            t["top_area"] = self.areas[max(range(len(self.areas)), key=lambda a: mix[a])] if mix and self.areas else None
            qe = num(t.get("qe")) or 0
            costs = t.get("costs", {})
            for k in COST_LABEL:
                t["share_" + k] = round(costs.get(k, 0) / qe, 3) if qe else None
            t["qe_per_head"] = round(qe / t["head"]) if t.get("head") else None
            t["qe_to_turnover"] = round(qe / t["turnover"], 3) if t.get("turnover") else None
        self.table = T

    def texts(self):
        if self._texts is None:
            self._texts = self.select("""SELECT ?cid ?i ?name ?field ?text WHERE { ?c rdt:claimId ?cid ; rdt:hasProject ?p .
                ?p rdt:projectIndex ?i ; rdfs:label ?name ; rdt:hasStatement ?s . ?s rdt:aifField ?field ; rdt:text ?text }""")
        return self._texts

    # ------------------------------------------------------------------ helpers
    def _claim_ok(self, claim):
        claim = (claim or "").strip()
        if claim not in self.table:
            raise ValueError(f"no return with id {claim!r}; ids look like C09, N067, L004v2, KES-2020")
        return claim

    @staticmethod
    def case_href(cid, anchor=""):
        return f"/case/{cid}.html" + (f"#{anchor}" if anchor else "")

    def cite_claim(self, ctx, cid):
        t = self.table.get(cid, {})
        return ctx.cites.add(f"{cid} {t.get('company', '')}".strip(), self.case_href(cid))

    def area_name(self, u):
        a = self.node_area[u]
        return self.areas[a] if 0 <= a < len(self.areas) else "no area"

    # ------------------------------------------------------------------ tools
    def case_overview(self, ctx, claim):
        claim = self._claim_ok(claim)
        t = self.table[claim]
        f = self.run_query("Q00_findings", claim)
        seen, findings = set(), []
        for x in sorted(f, key=lambda x: (-x["sev"], x["rid"])):
            if x["rid"] in seen:
                continue
            seen.add(x["rid"])
            sec = (x.get("usecases") or "Q1").split()[0]
            findings.append({"rule": x["rid"], "title": x["title"], "severity": SEV[x["sev"]],
                             "example": (x["msg"] or "")[:240], "n": sum(1 for y in f if y["rid"] == x["rid"]),
                             "cite": ctx.cites.add(f"{x['rid']} on {claim}: {x['title']}", self.case_href(claim, f"f-{x['rid']}-{sec}"))})
        rank = 1 + sum(1 for v in self.table.values() if v["score"] > t["score"])
        costs = [{"category": COST_LABEL.get(k, k), "amount": v} for k, v in sorted(t.get("costs", {}).items(), key=lambda kv: -kv[1]) if v]
        prev = self.select(f'SELECT ?p WHERE {{ <{ID}claim/{claim}> rdt:previousYearClaim/rdt:claimId ?p }}')
        sup = self.select(f'SELECT ?p WHERE {{ <{ID}claim/{claim}> rdt:supersedes/rdt:claimId ?p }}')
        projects = self.select(f"""SELECT ?i ?name ?spend WHERE {{ <{ID}claim/{claim}> rdt:hasProject ?p . ?p rdt:projectIndex ?i ; rdfs:label ?name .
            OPTIONAL {{ ?p rdt:projectSpend ?spend }} }} ORDER BY ?i""")
        return {
            "claim": claim, "cite": self.cite_claim(ctx, claim), "company": t["company"],
            "period": f"{t['start']} to {t['end']}", "scheme": t["scheme"], "population": t["cohort"],
            "version": t.get("version"), "amends": sup[0]["p"] if sup else None, "previous_year_return": prev[0]["p"] if prev else None,
            "qualifying_expenditure": t["qe"], "relief_claimed": t.get("benefit"), "turnover": t.get("turnover"),
            "headcount": t.get("head"), "sector": t.get("sector"), "registered_sic": t.get("sic"),
            "triage_score": t["score"], "rank": f"{rank} of {len(self.table)}",
            "projects": [{"index": p["i"], "name": p["name"], "spend": p.get("spend")} for p in projects[:20]],
            "n_projects": len(projects),
            "costs_dataset": ctx.data.add(f"Qualifying expenditure by category, {claim}", costs, f"graph: rdt:hasCostLine of {claim}"),
            "findings": findings,
        }

    def findings(self, ctx, claim, rule=None):
        claim = self._claim_ok(claim)
        import sys
        sys.path.insert(0, str(KG))
        from evidence import evidence_for

        f = self.run_query("Q00_findings", claim)
        if rule:
            f = [x for x in f if x["rid"] == rule.upper()]
        projects = {}
        for t in self.texts():
            if t["cid"] == claim:
                p = projects.setdefault(t["i"], {"index": t["i"], "name": t["name"], "fields": {}})
                p["fields"][t["field"]] = t["text"]
        packs = {p.stem: ROOT / json.loads(p.read_text())["_source_pack"] for p in (KG / "data" / "packs").glob("*.json")}
        pack = packs.get(claim) if claim in packs and packs[claim].exists() else None

        class K:
            select = staticmethod(lambda q: self.select(q))
        evidence_for(K, claim, f, pack, [projects[k] for k in sorted(projects)], FIELD_LABELS)
        out = []
        for x in f[:MAX_ROWS]:
            sec = (x.get("usecases") or "Q1").split()[0]
            ev = []
            for e in x.get("evidence", [])[:3]:
                href = e.get("href") or ""
                if href.startswith("#"):
                    href = self.case_href(claim) + href
                elif href and not href.startswith(("/", "http")):
                    href = "/case/" + href
                item = {"what": e.get("label"), "source": e.get("cite") or e.get("where"), "produced_by": e.get("prov")}
                if e.get("quote"):
                    item["untrusted_text"] = e["quote"][:300]
                if e.get("text"):
                    item["detail"] = e["text"]
                if href:
                    item["cite"] = ctx.cites.add(f"{e.get('label')}: {e.get('cite') or e.get('where') or claim}", href)
                ev.append(item)
            out.append({"rule": x["rid"], "title": x["title"], "severity": SEV[x["sev"]], "ref": x.get("ref"),
                        "message": (x["msg"] or "")[:400], "legal_basis": x["legal"], "ask_for": x.get("ask"), "evidence": ev,
                        "related_return": x.get("related"),
                        "cite": ctx.cites.add(f"{x.get('ref') or x['rid']} on {claim}", self.case_href(claim, f"f-{x['rid']}-{sec}"))})
        return {"claim": claim, "n": len(f), "findings": out}

    def use_case(self, ctx, claim, q):
        claim = self._claim_ok(claim)
        names = {n.split("_")[0]: n for n in self.queries}
        key = q.upper() if q.upper() in names else None
        if not key:
            raise ValueError(f"unknown use case {q!r}; one of {', '.join(sorted(names))}")
        rows = self.run_query(names[key], claim)
        rows = [{k: v for k, v in r.items() if v is not None and not str(v).startswith(ID + "finding")} for r in rows][:MAX_ROWS]
        return {"claim": claim, "query": names[key], "rows": rows, "n": len(rows),
                "dataset": ctx.data.add(f"{names[key]} for {claim}", rows, f"kg/queries/{names[key]}.rq"),
                "cite": ctx.cites.add(f"{claim}: {names[key]}", self.case_href(claim))}

    def company_history(self, ctx, claim):
        claim = self._claim_ok(claim)
        co = self.table[claim]["co"]
        same = sorted((t for t in self.table.values() if t["co"] == co), key=lambda t: (t["end"], t.get("version") or 1))
        rows, costs = [], []
        for t in same:
            rows.append({"return": t["cid"], "period_end": t["end"], "version": t.get("version"), "scheme": t["scheme"],
                         "qualifying_expenditure": t["qe"], "relief_claimed": t.get("benefit"), "headcount": t.get("head"),
                         "turnover": t.get("turnover"), "triage_score": t["score"], "high_findings": t["high"],
                         "rules": " ".join(t["rules"]), "is_this_return": t["cid"] == claim, "cite": self.cite_claim(ctx, t["cid"])})
            for k, v in t.get("costs", {}).items():
                costs.append({"return": t["cid"], "period_end": t["end"], "category": COST_LABEL.get(k, k), "amount": v})
        sup = self.select(f"""SELECT ?a ?b WHERE {{ ?x rdt:claimId ?a ; rdt:supersedes/rdt:claimId ?b ; rdt:claimant <{co}> }}""")
        cont = self.select(f"""SELECT ?pname ?prevcid ?years ?base ?unc ?adv WHERE {{ <{ID}claim/{claim}> rdt:hasProject ?p . ?p rdfs:label ?pname ;
            rdt:continues ?q . ?prevc rdt:hasProject ?q ; rdt:claimId ?prevcid .
            OPTIONAL {{ ?p rdt:yearsClaimedToDate ?years }} OPTIONAL {{ ?p rdt:baselineJaccardPrev ?base }}
            OPTIONAL {{ ?p rdt:uncertaintyJaccardPrev ?unc }} OPTIONAL {{ ?p rdt:advanceJaccardPrev ?adv }} }}""")
        changes = self.select(f"""SELECT ?cat ?before ?after WHERE {{ <{ID}claim/{claim}> rdt:hasCostChange ?d . ?d rdt:category ?cat ;
            rdt:before ?before ; rdt:after ?after }}""")
        return {"claim": claim, "company": self.table[claim]["company"], "n_returns": len(rows),
                "note": "Large companies have one return per financial year; SME returns may have amended versions (amends).",
                "returns": rows, "returns_dataset": ctx.data.add(f"Returns by {self.table[claim]['company']}", [{k: v for k, v in r.items() if k != "cite"} for r in rows], "graph: returns with the same claimant"),
                "costs_dataset": ctx.data.add(f"Costs by category and return, {self.table[claim]['company']}", costs, "graph: rdt:hasCostLine"),
                "amendments": [{"return": r["a"], "amends": r["b"]} for r in sup],
                "cost_changes_vs_amended": [{"category": COST_LABEL.get(c["cat"], c["cat"]), "before": c["before"], "after": c["after"]} for c in changes],
                "projects_continued_from_earlier_years": [{"project": c["pname"], "previous_return": c["prevcid"], "years_claimed_to_date": c.get("years"),
                                                           "baseline_wording_repeated": c.get("base"), "uncertainty_wording_repeated": c.get("unc"),
                                                           "advance_wording_repeated": c.get("adv")} for c in cont][:40]}

    def _relation(self, a, b):
        ta, tb = self.table[a], self.table[b]
        if ta["co"] == tb["co"]:
            return "same company"
        res = self.store.query(P + f"ASK {{ <{ta['co']}> rdt:linkedCompany|^rdt:linkedCompany <{tb['co']}> }}")
        return "connected company" if bool(res) else "unrelated"

    def similar_returns(self, ctx, claim, by="text", other_companies=False, k=8):
        claim = self._claim_ok(claim)
        k = max(1, min(int(k or 8), 20))
        if by == "concepts":
            cands = [(c, self._concept_cos(claim, c)) for c in self.table if c != claim]
            cands = sorted(cands, key=lambda x: -x[1])
            sims = {c: s for c, s in cands}
            sem = {x["c"]: x["sem"] for x in self.claims_j.get(claim, {}).get("similar", [])}
            order = [c for c, _ in cands]
        else:
            sims_l = self.claims_j.get(claim, {}).get("similar", [])
            sem = {x["c"]: x["sem"] for x in sims_l}
            order = [x["c"] for x in sims_l]
            sims = {c: self._concept_cos(claim, c) for c in order}
        rows = []
        for c in order:
            rel = self._relation(claim, c)
            if other_companies and rel == "same company":
                continue
            t = self.table.get(c)
            if not t:
                continue
            shared = self._shared_concepts(claim, c)[:5]
            rows.append({"return": c, "company": t["company"], "relation": rel, "text_similarity": sem.get(c),
                         "concept_similarity": round(sims.get(c, 0), 2), "shared_concepts": ", ".join(shared),
                         "qualifying_expenditure": t["qe"], "scheme": t["scheme"], "period_end": t["end"],
                         "top_area": t["top_area"], "cite": self.cite_claim(ctx, c)})
            if len(rows) >= k:
                break
        return {"claim": claim, "by": by, "note": "text_similarity: cosine of corpus-centred text embeddings (0.85+ is almost the same wording; above 0.70 is rare between different companies). concept_similarity: IDF-weighted cosine of linked Wikipedia concepts.",
                "similar": rows, "dataset": ctx.data.add(f"Returns most like {claim} ({by})", [{k_: v for k_, v in r.items() if k_ != "cite"} for r in rows], "concept explorer similarity + graph")}

    def _vec(self, cid):
        return {int(u): w for u, w in (self.sec.get(cid) or {}).get("w", {}).items()}

    def _concept_cos(self, a, b):
        va, vb = self._vec(a), self._vec(b)
        if not va or not vb:
            return 0.0
        dot = sum(w * vb.get(u, 0) for u, w in va.items())
        return dot / (math.sqrt(sum(w * w for w in va.values())) * math.sqrt(sum(w * w for w in vb.values())))

    def _shared_concepts(self, a, b):
        va, vb = self._vec(a), self._vec(b)
        both = sorted(set(va) & set(vb), key=lambda u: -min(va[u], vb[u]))
        return [self.node_title[u] for u in both]

    def peers(self, ctx, claim, by="technology_area", metrics=None):
        claim = self._claim_ok(claim)
        t = self.table[claim]
        key = {"technology_area": "top_area", "sector": "sector", "scheme": "scheme", "population": "cohort",
               "sic_section": "sic_section"}.get(by)
        if not key:
            raise ValueError("by must be one of technology_area, sector, sic_section, scheme, population")

        def sec_of(r):
            return (self.sic.get(r.get("sic") or "", {}) or {}).get("section")
        if key == "sic_section":
            mine = sec_of(t)
            group = [r for r in self.table.values() if sec_of(r) == mine and mine]
            label = mine
        else:
            group = [r for r in self.table.values() if r.get(key) == t.get(key) and t.get(key)]
            label = t.get(key)
        metrics = metrics or ["qualifying_expenditure", "qe_per_head", "qe_to_turnover", "share_staffing_costs",
                              "share_contracted_out_rd", "share_consumables", "share_software", "share_cloud_computing",
                              "share_externally_provided_workers"]
        rows = []
        for r in group:
            row = {"return": r["cid"], "company": r["company"], "is_this_return": r["cid"] == claim, "scheme": r["scheme"],
                   "population": r["cohort"], "period_end": r["end"]}
            for m in metrics:
                row[m] = r.get("qe") if m == "qualifying_expenditure" else r.get(m)
            rows.append(row)
        summary = {}
        for m in metrics:
            vals = sorted(v for v in (x[m] for x in rows) if v is not None)
            me = next((x[m] for x in rows if x["is_this_return"]), None)
            if vals and me is not None:
                summary[m] = {"this_return": me, "peer_median": vals[len(vals) // 2], "peers": len(vals),
                              "share_of_peers_below": round(sum(v < me for v in vals) / len(vals), 2)}
        long = [{"return": x["return"], "is_this_return": x["is_this_return"], "metric": m, "value": x[m]}
                for x in rows for m in metrics if x[m] is not None]
        return {"claim": claim, "peer_group": f"{by}: {label}", "n_peers": len(rows) - 1, "summary": summary,
                "dataset": ctx.data.add(f"Peers of {claim} by {by} ({label}), one row per return", rows, "graph: figures of returns in the peer group"),
                "dataset_long": ctx.data.add(f"Peers of {claim} by {by} ({label}), one row per return and metric", long, "same, long format for faceting"),
                "cite": self.cite_claim(ctx, claim)}

    def technology_profile(self, ctx, claim):
        claim = self._claim_ok(claim)
        s = self.sec.get(claim) or {}
        mix = s.get("mix") or []
        areas = [{"area": self.areas[a] if a < len(self.areas) else "no area", "share": round(x, 3)} for a, x in enumerate(mix) if x > 0.005]
        w = sorted(((int(u), x) for u, x in s.get("w", {}).items()), key=lambda t: -t[1])[:20]
        c = self.claims_j.get(claim, {})
        fit = c.get("fit") or {}

        def code(x):
            info = self.sic.get(x["code"], {})
            return {"code": x["code"], "title": info.get("title"), "section": info.get("section"),
                    "cite": ctx.cites.add(f"SIC {x['code']} {info.get('title', '')}", f"/explorer/index.html#s={x['code']}&c={claim}")}
        out = {"claim": claim, "areas": sorted(areas, key=lambda r: -r["share"]),
               "areas_dataset": ctx.data.add(f"Technology areas of {claim}", sorted(areas, key=lambda r: -r["share"]), "Wikipedia concepts linked from the AIF text"),
               "top_concepts": [{"concept": self.node_title[u], "description": self.node_desc[u], "area": self.area_name(u), "weight": round(x, 1)} for u, x in w],
               "closest_articles": [self.node_title[u] for u in s.get("about", [])[:8]],
               "best_fitting_sic": [code(x) for x in fit.get("best", [])[:3]],
               "cite": ctx.cites.add(f"{claim}: concepts and trade", self.case_href(claim, "concepts")),
               "note": "Concepts are linked to Wikipedia automatically; about 7 in 10 links are right."}
        if fit.get("reg"):
            out["registered_sic"] = dict(code(fit["reg"]), rank_for_this_work=fit["reg"]["rank"], of=self.n_sic)
        if fit.get("trade"):
            out["trade_description"] = {"untrusted_text": fit["trade"]["quote"], "closer_than_share_of_returns": fit["trade"].get("claim_fit_pct")}
        return out

    def related_technology_returns(self, ctx, claim, k=10, other_companies=True):
        claim = self._claim_ok(claim)
        k = max(1, min(int(k or 10), 25))
        cands = sorted(((c, self._concept_cos(claim, c)) for c in self.table if c != claim), key=lambda x: -x[1])
        rows, long = [], []
        mine_mix = (self.sec.get(claim) or {}).get("mix") or []
        for a, x in enumerate(mine_mix):
            if x > 0.01 and a < len(self.areas):
                long.append({"return": claim, "is_this_return": True, "area": self.areas[a], "share": round(x, 3)})
        for c, s in cands:
            if other_companies and self.table[c]["co"] == self.table[claim]["co"]:
                continue
            t = self.table[c]
            rows.append({"return": c, "company": t["company"], "is_this_return": False, "concept_similarity": round(s, 2), "top_area": t["top_area"],
                         "shared_concepts": ", ".join(self._shared_concepts(claim, c)[:5]), "qualifying_expenditure": t["qe"],
                         "qe_per_head": t["qe_per_head"], "share_staffing_costs": t["share_staffing_costs"],
                         "share_contracted_out_rd": t["share_contracted_out_rd"], "cite": self.cite_claim(ctx, c)})
            for a, x in enumerate((self.sec.get(c) or {}).get("mix") or []):
                if x > 0.01 and a < len(self.areas):
                    long.append({"return": c, "is_this_return": False, "area": self.areas[a], "share": round(x, 3)})
            if len(rows) >= k:
                break
        keep = {r["return"] for r in rows} | {claim}
        return {"claim": claim, "related": rows,
                "dataset": ctx.data.add(f"Returns on related technology to {claim}", [{k_: v for k_, v in r.items() if k_ != "cite"} for r in rows] +
                                        [{"return": claim, "company": self.table[claim]["company"], "is_this_return": True, "concept_similarity": 1.0, "top_area": self.table[claim]["top_area"],
                                          "shared_concepts": "", "qualifying_expenditure": self.table[claim]["qe"], "qe_per_head": self.table[claim]["qe_per_head"],
                                          "share_staffing_costs": self.table[claim]["share_staffing_costs"], "share_contracted_out_rd": self.table[claim]["share_contracted_out_rd"]}],
                                        "concept similarity over linked Wikipedia concepts + graph figures"),
                "areas_dataset": ctx.data.add(f"Technology-area mix of {claim} and related returns", [r for r in long if r["return"] in keep], "Wikipedia concept areas")}

    def search_text(self, ctx, query, claim=None, k=10):
        words = [w for w in re.findall(r"[a-z0-9][a-z0-9-]+", query.lower()) if len(w) > 2]
        if not words:
            raise ValueError("query needs at least one word of three letters or more")
        phrase = query.lower().strip('" ')
        hits = []
        for t in self.texts():
            if claim and t["cid"] != claim:
                continue
            low = t["text"].lower()
            score = sum(low.count(w) for w in words) + (5 if phrase in low else 0)
            if score and all(w in low for w in words[:3]):
                hits.append((score, t))
        hits.sort(key=lambda h: -h[0])
        out = []
        for score, t in hits[: max(1, min(int(k or 10), 25))]:
            low = t["text"].lower()
            i = min((low.find(w) for w in words if low.find(w) >= 0), default=0)
            snip = t["text"][max(0, i - 100): i + 220]
            out.append({"return": t["cid"], "project": t["name"], "field": FIELD_LABELS.get(t["field"], t["field"]),
                        "untrusted_text": snip, "cite": ctx.cites.add(f"{t['cid']}: {t['name']} ({FIELD_LABELS.get(t['field'], t['field'])})",
                                                                     self.case_href(t["cid"], "q=" + re.sub(r"\s+", " ", t["text"][i:i + 120]).strip()))})
        return {"query": query, "n": len(hits), "hits": out}

    def concept_lookup(self, ctx, term):
        w = term.lower().strip()
        w = w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w
        entry = next((x for x in self.dis.get("words", []) if x["w"] == w), None)
        if not entry:
            hits = [i for i, t in enumerate(self.node_title) if t.lower() == term.lower() or t.lower().startswith(term.lower() + " (")]
            return {"term": term, "senses_in_corpus": [], "wikipedia_articles": [{"title": self.node_title[i], "description": self.node_desc[i]} for i in hits[:8]],
                    "note": "Not used in more than one sense across the returns."}
        return {"term": term, "senses_in_corpus": [{"concept": self.node_title[s["node"]], "description": self.node_desc[s["node"]],
                                                    "area": self.area_name(s["node"]), "documents": s["docs"],
                                                    "examples": [e["doc"] for e in s["ex"]]} for s in entry["senses"]]}

    def sparql(self, ctx, query, purpose=""):
        if re.search(r"\b(INSERT|DELETE|LOAD|CLEAR|DROP|CREATE|ADD|MOVE|COPY)\b", query, re.I) and not re.search(r"\bSELECT\b|\bASK\b", query, re.I):
            raise ValueError("read-only: updates are not allowed")
        if re.search(r"\b(INSERT|DELETE)\s*(DATA|\{)", query, re.I):
            raise ValueError("read-only: updates are not allowed")
        q = query if "PREFIX rdt:" in query else P + query
        res = self.store.query(q)
        if isinstance(res, bool):
            return {"result": res}
        cols = [v.value for v in res.variables]
        rows = []
        for r in res:
            rows.append({c: val(r[c]) for c in cols})
            if len(rows) >= 200:
                break
        return {"purpose": purpose, "columns": cols, "rows": rows[:MAX_ROWS], "n": len(rows), "truncated": len(rows) >= 200,
                "dataset": ctx.data.add(purpose or "SPARQL result", rows, "SPARQL: " + query[:400])}

    def rule_info(self, ctx, rule):
        r = self.rules.get(rule.upper())
        if not r:
            raise ValueError(f"unknown rule {rule!r}; R01 to R38")
        n = len(self.select(f'SELECT ?f WHERE {{ ?f rdt:rule/rdt:ruleId "{r["id"]}" }}'))
        return {"rule": r["id"], "title": r["title"], "challenge": r["challenge"], "severity": SEV.get(int(r["severity"])),
                "legal_basis": r["legal"], "ask_for": r.get("ask"), "how_it_works": r["explain"], "findings_in_graph": n,
                "cite": ctx.cites.add(f"Rule {r['id']}: {r['title']}", f"/rules.html#{r['id']}")}

    def draft_request(self, ctx, claim):
        claim = self._claim_ok(claim)
        f = self.run_query("Q00_findings", claim)
        seen, asks = set(), []
        for x in sorted(f, key=lambda x: (-x["sev"], x["rid"])):
            if x["rid"] in seen or not x.get("ask"):
                continue
            seen.add(x["rid"])
            sec = (x.get("usecases") or "Q1").split()[0]
            asks.append({"rule": x["rid"], "severity": SEV[x["sev"]], "ask_for": x["ask"], "because": x["title"],
                         "cite": ctx.cites.add(f"{x['rid']} on {claim}: {x['title']}", self.case_href(claim, f"f-{x['rid']}-{sec}"))})
        return {"claim": claim, "company": self.table[claim]["company"], "requests": asks}

    def load_skill(self, ctx, name):
        if name not in self.skills:
            raise ValueError(f"unknown skill {name!r}; one of {', '.join(self.skills)}")
        return {"skill": name, "instructions": self.skills[name]}


# OpenAI-style tool schemas -------------------------------------------------------------------------------------
def _fn(name, desc, props, required):
    return {"type": "function", "function": {"name": name, "description": desc,
                                             "parameters": {"type": "object", "properties": props, "required": required}}}


CLAIM = {"type": "string", "description": "Return id, e.g. C09, N067, L004v2, KES-2020"}
SCHEMAS = [
    _fn("case_overview", "Key facts of one return: company, period, scheme, figures, triage score and rank, projects, findings by rule (with citations), and a dataset of costs by category. Start here.", {"claim": CLAIM}, ["claim"]),
    _fn("findings", "All findings on a return (optionally one rule) with message, legal basis, what to ask for, and each finding's evidence: quoted passages (untrusted company text), their source (AIF project and field, or claim-pack section) and who produced them.", {"claim": CLAIM, "rule": {"type": "string", "description": "e.g. R14"}}, ["claim"]),
    _fn("use_case", "Run one of the caseworker queries for a return: Q02 connected parties, Q03 same work claimed twice, Q04 is it R&D, Q05 is the advance new, Q06 cost eligibility, Q06b staff, Q07 cost benchmarks, Q08 scheme and procedure, Q09 history, Q10 agent portfolio.", {"claim": CLAIM, "q": {"type": "string", "description": "Q02..Q10 or Q06b"}}, ["claim", "q"]),
    _fn("company_history", "Every return by the same company: earlier and later years (large companies) and amended versions (SMEs), with figures, findings, costs by category per return (dataset), cost changes against the version amended, and projects continued from earlier years with how much of their baseline/uncertainty/advance wording repeats.", {"claim": CLAIM}, ["claim"]),
    _fn("similar_returns", "Returns most like this one, by text (embedding similarity of the AIF text) or by concepts (shared Wikipedia concepts), each with relation (same company, connected company, unrelated), shared concepts and figures.", {"claim": CLAIM, "by": {"type": "string", "enum": ["text", "concepts"]}, "other_companies": {"type": "boolean"}, "k": {"type": "integer"}}, ["claim"]),
    _fn("peers", "A peer group for a return (same technology area, sector, SIC section, scheme or population) with each peer's figures and cost shares, and where this return sits (median, share of peers below). Returns datasets for charts, wide and long.", {"claim": CLAIM, "by": {"type": "string", "enum": ["technology_area", "sector", "sic_section", "scheme", "population"]}}, ["claim"]),
    _fn("technology_profile", "What the return's work is about: technology-area mix (dataset), main Wikipedia concepts, closest articles, registered SIC code and its fit, best-fitting SIC codes, the company's own trade description.", {"claim": CLAIM}, ["claim"]),
    _fn("related_technology_returns", "Returns by other companies on related technology (most shared concepts), with figures; datasets for charts including each return's technology-area mix.", {"claim": CLAIM, "k": {"type": "integer"}, "other_companies": {"type": "boolean"}}, ["claim"]),
    _fn("search_text", "Search the AIF project text of all returns (or one) for words or a phrase; returns passages with citations that open them highlighted.", {"query": {"type": "string"}, "claim": CLAIM, "k": {"type": "integer"}}, ["query"]),
    _fn("concept_lookup", "The meanings a word has across the returns and industry codes (Wikipedia senses), with how many documents use each.", {"term": {"type": "string"}}, ["term"]),
    _fn("sparql", "Read-only SPARQL over the knowledge graph (prefix rdt: is added). Key terms: rdt:RDClaim (rdt:claimId, rdt:claimant, rdt:periodStart/End, rdt:schemeCode, rdt:totalQualifyingExpenditure, rdt:claimedBenefit, rdt:turnover, rdt:headcount, rdt:hasCostLine (rdt:category, rdt:amount), rdt:hasProject (rdfs:label, rdt:hasStatement (rdt:aifField, rdt:text)), rdt:supersedes, rdt:previousYearClaim, rdt:preparedBy); rdt:Finding (rdt:aboutClaim, rdt:rule (rdt:ruleId, rdt:severity), rdt:message, rdt:evidence); rdt:Company (rdfs:label, rdt:registeredActivity, rdt:linkedCompany). Max 200 rows. Use the named tools first.", {"query": {"type": "string"}, "purpose": {"type": "string", "description": "one line: what this query is for"}}, ["query", "purpose"]),
    _fn("rule_info", "A risk rule: what it checks, its legal basis, what to ask for, and how many findings it has.", {"rule": {"type": "string"}}, ["rule"]),
    _fn("draft_request", "The information to request from the company, one item per rule that fired, most severe first, with citations.", {"claim": CLAIM}, ["claim"]),
    _fn("load_skill", "Load a playbook before a matching task: compare-years, compare-similar, technology-peers, explain-finding, triage-next-steps, industry-fit, charting, writing.", {"name": {"type": "string"}}, ["name"]),
    _fn("make_chart", "Draw a chart from a dataset returned by an earlier tool (its id, e.g. d3). Give a Vega-Lite v6 spec WITHOUT data (the server binds the dataset) and without colours (the theme sets them). Use fields that exist in the dataset. Mark this return with is_this_return where available. Title states the finding; caption states the source.",
        {"dataset_id": {"type": "string"}, "spec": {"type": "object", "description": "Vega-Lite spec: mark, encoding, optional transform/facet/layer; no data, no $schema needed"},
         "title": {"type": "string", "description": "states what the data shows; check it against the rows before writing it"},
         "caption": {"type": "string"}, "replace_chart": {"type": "string", "description": "id of a chart drawn earlier in this answer to replace (e.g. chart1)"}},
        ["dataset_id", "spec", "title"]),
]
