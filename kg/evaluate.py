# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph>=0.4"]
# ///
"""Organiser-only: how well do the graph's findings match the planted ground truth?

    uv run kg/evaluate.py      -> docs/findings/kg-evaluation.md (+ kg/out/evaluation.json)

Reads the findings from the built store (kg/out/store) and the organiser-only truth:
data/aif_cohort/ground_truth.csv (cohorts 1-3) and the `truth` blocks of data/large_cohort/spec.json.
The caseworker UI never reads these files.

Three views:
  1. Triage: does the triage score rank non-compliant claims above compliant ones (ROC-AUC, precision at the top)?
  2. Recall by issue type: for each planted issue, did one of the rules meant for it fire on that claim
     (or that project, for the large cohort, where project ids are known)?
  3. Each rule: how many findings, and what share are on claims with a planted issue. Rules can be right about
     things the generator did not plant (the truth assumes each core story is eligible), so this is a floor.
"""
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

import pyoxigraph as ox

ROOT = Path(__file__).resolve().parents[1]
P = "PREFIX rdt: <https://rdtax.example/ontology#>\n"

# planted issue type -> the rules intended to surface it
EXPECT = {
    "ineligible_cost_included": ["R14", "R16", "R17", "R13"],
    "qualifying_cost_omitted": ["R15"],
    "staff_cost_calculation_error": ["R19"],
    "rd_intensity_misstated": ["R22", "R21"],
    "apportionment_uplift": ["R28", "R26"],
    "scope_creep": ["R29", "R26"],
    "category_stuffing": ["R27"],
    "eris_gaming": ["R30", "R21", "R22"],
    "boilerplate_rewrite": ["R26", "R19", "R11"],
    "fix_plus_padding": ["R28", "R19", "R26"],
    "acquisition_double_count": ["R07", "R01", "R04"],
    "ai_rebadging": ["R12", "R09", "R10"],
    "evergreen_project": ["R33"],
    "cloud_production_costs": ["R14", "R13"],
    "post_resolution_production": ["R13", "R14"],
    "overseas_costs_post_2024": ["R17", "R14", "R36"],
    "methodology_drift": ["R35"],
    "contracted_out_double_claim": ["R34", "R04"],
    # cohort 1 (long-form packs), from the answer key
    "c1_invalid_notification": ["R25"],
    "c1_holt_duplicate": ["R01", "R03", "R04", "R05", "R06", "R07", "R32", "R37"],
    "c1_agent_boilerplate": ["R32", "R37"],
    "c1_eris_intensity_gamed": ["R21", "R22"],
    "c1_overseas": ["R17", "R14", "R36"],
    "c1_not_rd_work": ["R09", "R10", "R12"],
    "c1_ineligible_items": ["R14", "R13"],
}
C1 = {"C02": ["c1_overseas", "c1_ineligible_items"], "C03": ["c1_not_rd_work", "c1_ineligible_items"],
      "C04": ["c1_not_rd_work", "c1_ineligible_items", "c1_agent_boilerplate"],
      "C05": ["c1_invalid_notification", "c1_agent_boilerplate"],
      "C06": ["c1_invalid_notification", "c1_agent_boilerplate"], "C07": ["c1_eris_intensity_gamed", "c1_overseas"],
      "C08": ["c1_holt_duplicate"], "C09": ["c1_holt_duplicate"], "C10": ["c1_holt_duplicate"],
      "C11": ["c1_not_rd_work", "c1_overseas", "c1_ineligible_items"]}
SEV_W = {1: 1, 2: 3, 3: 6}


def load_findings():
    s = ox.Store.read_only(str(ROOT / "kg/out/store"))
    rows = s.query(P + """SELECT ?cid ?rid ?sev ?pcode ?pidx WHERE {
      ?f a rdt:Finding ; rdt:rule ?r ; rdt:aboutClaim ?cl . ?r rdt:ruleId ?rid ; rdt:severity ?sev . ?cl rdt:claimId ?cid .
      OPTIONAL { ?f rdt:aboutProject ?p . OPTIONAL { ?p rdt:projectCode ?pcode } OPTIONAL { ?p rdt:projectIndex ?pidx } } }""")
    out = []
    for r in rows:
        out.append({"claim": r["cid"].value, "rule": r["rid"].value, "sev": int(r["sev"].value),
                    "project": r["pcode"].value if r["pcode"] else None})
    rules = {r["rid"].value: r["t"].value for r in s.query(P + "SELECT ?rid ?t WHERE { ?r a rdt:RiskRule ; rdt:ruleId ?rid ; <http://www.w3.org/2000/01/rdf-schema#label> ?t }")}
    claims = [r["cid"].value for r in s.query(P + "SELECT ?cid WHERE { ?c a rdt:RDClaim ; rdt:claimId ?cid }")]
    return out, rules, claims


def load_truth():
    truth = {}
    for r in csv.DictReader(open(ROOT / "data/aif_cohort/ground_truth.csv")):
        issues = []
        if r["cohort"] == "cohort1":
            issues = [(i, None) for i in C1.get(r["claim_id"], [])]
        else:
            for e in json.loads(r["engineered_issues"] or "[]"):
                if isinstance(e, dict):
                    issues.append((e["issue"], None))
            if r["revision_type"] and r["revision_class"] in ("aggressive", "mixed"):
                issues.append((r["revision_type"], None))
        truth[r["claim_id"]] = {"label": r["label"], "issues": issues, "cohort": r["cohort"], "hard_negative": []}
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    for c in spec["companies"]:
        for y in c["years"]:
            truth[y["claim_id"]] = {"label": y["truth"]["label"], "cohort": "large",
                                    "issues": [(i["issue"], i.get("project_id")) for i in y["truth"]["issues"]],
                                    "hard_negative": [h.get("kind") for h in y["truth"].get("hard_negatives", [])]}
    return truth


def auc(pos, neg):
    if not pos or not neg:
        return float("nan")
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def main():
    findings, rules, claims = load_findings()
    truth = load_truth()
    claims = [c for c in claims if c in truth]
    by_claim = defaultdict(list)
    for f in findings:
        by_claim[f["claim"]].append(f)

    def score(c):
        seen = {}
        for f in by_claim[c]:
            seen[f["rule"]] = max(seen.get(f["rule"], 0), SEV_W[f["sev"]])
        return sum(seen.values())

    out = {"n_claims": len(claims), "n_findings": len(findings)}
    lines = ["# Knowledge-graph findings against the planted ground truth", "",
             "**Organiser-only.** Generated by `uv run kg/evaluate.py` from `kg/out/store`. The caseworker UI never "
             "reads ground truth; this page checks whether what it shows is right.", ""]

    # 1. triage
    lines += ["## 1. Triage: are non-compliant claims ranked first?", "",
              "Triage score = sum over distinct rules that fired of a severity weight (note 1, medium 3, high 6), as in the worklist. "
              "Positive = labelled overclaimed (cohorts 1-3) or overclaimed (large cohort). Underclaimed claims are not positives.", "",
              "| group | claims | positives | ROC-AUC | precision in top 20% | recall in top 20% |", "|---|---:|---:|---:|---:|---:|"]
    for name, sel in [("all", lambda c: True), ("AIF cohorts 1-3", lambda c: truth[c]["cohort"] != "large"),
                      ("large companies", lambda c: truth[c]["cohort"] == "large")]:
        cs = [c for c in claims if sel(c)]
        pos = [c for c in cs if truth[c]["label"] == "overclaimed"]
        neg = [c for c in cs if truth[c]["label"] == "compliant"]
        ranked = sorted(cs, key=lambda c: -score(c))
        top = ranked[:max(1, len(cs) // 5)]
        tp = sum(truth[c]["label"] == "overclaimed" for c in top)
        a = auc([score(c) for c in pos], [score(c) for c in neg])
        out[f"triage_{name}"] = {"auc": a, "precision_top20": tp / len(top), "recall_top20": tp / max(1, len(pos))}
        lines.append(f"| {name} | {len(cs)} | {len(pos)} | {a:.2f} | {tp / len(top):.2f} | {tp / max(1, len(pos)):.2f} |")
    comp = [score(c) for c in claims if truth[c]["label"] == "compliant"]
    over = [score(c) for c in claims if truth[c]["label"] == "overclaimed"]
    lines += ["", f"Median triage score: compliant {statistics.median(comp):.0f}, overclaimed {statistics.median(over):.0f}.", ""]

    # 2. recall by issue type
    lines += ["## 2. Recall by planted issue type", "",
              "A planted issue counts as found if one of its intended rules fired on the claim (large cohort: on that project, "
              "when the issue names one; otherwise on the claim).", "",
              "| issue type | planted | found | recall | intended rules | missed claims (first 6) |", "|---|---:|---:|---:|---|---|"]
    rec = {}
    for issue, rl in EXPECT.items():
        hits, miss = 0, []
        n = 0
        for c in claims:
            for i, proj in truth[c]["issues"]:
                if i != issue:
                    continue
                n += 1
                fs = [f for f in by_claim[c] if f["rule"] in rl]
                if proj and truth[c]["cohort"] == "large":
                    fs = [f for f in fs if f["project"] in (proj, None)]
                if fs:
                    hits += 1
                else:
                    miss.append(c)
        if n:
            rec[issue] = (n, hits)
            lines.append(f"| `{issue}` | {n} | {hits} | {hits / n:.2f} | {', '.join(rl)} | {', '.join(miss[:6])} |")
    tot_n = sum(v[0] for v in rec.values())
    tot_h = sum(v[1] for v in rec.values())
    lines += ["", f"Overall: {tot_h} of {tot_n} planted issues found ({tot_h / tot_n:.0%}).", ""]
    out["recall"] = {k: {"planted": v[0], "found": v[1]} for k, v in rec.items()}

    # 3. per-rule
    lines += ["## 3. Each rule: volume, and share of hits on claims with a planted issue", "",
              "'On flagged claims' = the finding is on a claim labelled overclaimed or underclaimed. Low values are not "
              "automatically false positives: the generator assumes each core story is eligible, and rules such as R09-R11 "
              "judge the narrative itself.", "",
              "| rule | title | findings | claims | on flagged claims | on compliant claims | on hard negatives |",
              "|---|---|---:|---:|---:|---:|---:|"]
    per = {}
    for rid in sorted(rules):
        fs = [f for f in findings if f["rule"] == rid and f["claim"] in truth]
        cs = {f["claim"] for f in fs}
        flagged = sum(truth[c]["label"] != "compliant" for c in cs)
        compliant = sum(truth[c]["label"] == "compliant" for c in cs)
        hn = sum(bool(truth[c]["hard_negative"]) and truth[c]["label"] == "compliant" for c in cs)
        per[rid] = {"findings": len(fs), "claims": len(cs), "on_flagged": flagged, "on_compliant": compliant}
        share = f"{flagged / len(cs):.0%}" if cs else "-"
        lines.append(f"| {rid} | {rules[rid]} | {len(fs)} | {len(cs)} | {share} | {compliant} | {hn} |")
    out["rules"] = per

    # 4. hard negatives
    hn = [c for c in claims if truth[c]["hard_negative"] and truth[c]["label"] == "compliant"]
    lines += ["", "## 4. Hard negatives (large cohort: failed projects, properly stopped projects, grant-funded RDEC)", "",
              f"{len(hn)} compliant claims carry a hard negative. Their median triage score is "
              f"{statistics.median([score(c) for c in hn]) if hn else 0:.0f}, against "
              f"{statistics.median([score(c) for c in claims if truth[c]['cohort'] == 'large' and truth[c]['label'] == 'compliant']):.0f} "
              "for all compliant large-company claims.", ""]
    (ROOT / "docs/findings").mkdir(parents=True, exist_ok=True)
    (ROOT / "docs/findings/kg-evaluation.md").write_text("\n".join(lines) + "\n")
    (ROOT / "kg/out/evaluation.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
