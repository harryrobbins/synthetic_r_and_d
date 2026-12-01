"""Machine reading of each claim's AIF project text against the R&D tests and the cost rules.

    python3 kg/assess_aif.py [--only N010 FER-2019] [--workers 8]

Reads   data/aif_cohort/claims.jsonl (tool-visible) and data/large_cohort/companies/*/*/aif.json
Writes  kg/data/assess/<claim_id>.json       per project: indicators with verbatim quotes
        kg/data/assess_raw/<claim_id>.json   provenance of the LLM call

For each project the model reports, each with a short verbatim quote from the text:
  - advance_type        scientific_or_technological | commercial_or_product | aesthetic_or_ux | unclear
  - uncertainty_type    technological | commercial_time_or_budget | routine_engineering | unclear
  - baseline_specificity specific | generic   (does the baseline describe the field's state of the art?)
  - systematic_evidence strong | some | none
  - third_party_integration  the core of the work is adopting/configuring a vendor product or third-party model
  - customer_directed   the work is done for a named customer who specifies or owns it
  - continues_after_resolution  the text describes deployment, rollout, production or scale-up after the
                        uncertainty was resolved
  - resources           cost-bearing items the text describes (staff, workers from a provider, subcontractors,
                        materials, software, data, cloud, equipment) with a concern if the text itself suggests
                        a rule problem: production_or_live, sold_to_customers, overseas, capital_asset, dividend,
                        general_business_software, customer_owned

These are indicators for a caseworker, not decisions. Quotes are checked to appear in the text (whitespace and
case normalised); an indicator whose quote is not found is downgraded to `unclear` / dropped and counted.
The organiser-only fields (truth, plants, revision) are never read.
"""
import argparse
import concurrent.futures as cf
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
from common import llm_json  # noqa: E402

OUT = ROOT / "kg" / "data" / "assess"
RAW = ROOT / "kg" / "data" / "assess_raw"
MODEL = "gemini/gemini-3.7-flash"
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]

SYSTEM = """You are an experienced HMRC R&D tax specialist reading the project descriptions in an R&D Additional
Information Form. You apply the DSIT Guidelines on the meaning of R&D for tax purposes:
- an advance must be in overall knowledge or capability in science or technology, not the company's own knowledge,
  and not a commercial, product, aesthetic or user-experience improvement;
- scientific or technological uncertainty means a competent professional could not readily know or deduce whether or
  how it could be achieved; uncertainty about time, budget, market or business success does not count, nor does
  routine engineering using established methods;
- R&D ends when the uncertainty is resolved; later deployment, rollout or production is not R&D.
You are careful and fair: good claims exist and should be read as such. Every judgement must carry a short quote
copied exactly from the text (8-30 words). Return only JSON."""

USER = """Company sector: {sector}. Accounting period: {period}.
For each project below, return:
{{"projects": [{{"index": int,
  "advance_type": "scientific_or_technological"|"commercial_or_product"|"aesthetic_or_ux"|"unclear", "advance_quote": str,
  "uncertainty_type": "technological"|"commercial_time_or_budget"|"routine_engineering"|"unclear", "uncertainty_quote": str,
  "baseline_specificity": "specific"|"generic", "baseline_quote": str,
  "systematic_evidence": "strong"|"some"|"none", "systematic_quote": str,
  "third_party_integration": bool, "third_party_quote": str|null,
  "customer_directed": bool, "customer_quote": str|null,
  "continues_after_resolution": bool, "after_resolution_quote": str|null,
  "resources": [{{"item": str, "category": "staff"|"epw"|"subcontract"|"consumables"|"software"|"data_cloud"|"equipment"|"other",
                  "concern": "none"|"production_or_live"|"sold_to_customers"|"overseas"|"capital_asset"|"dividend"|"general_business_software"|"customer_owned",
                  "quote": str}}],
  "summary": str (one neutral sentence: what the project tries to do)}}]}}

List resources only where the text describes them (at most 8 per project). Use concern "none" unless the text itself
gives a reason to doubt the cost qualifies.

PROJECTS:
{projects}"""


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def records():
    for line in open(ROOT / "data/aif_cohort/claims.jsonl"):
        r = json.loads(line)
        yield r["claim_id"], r.get("sector") or "not stated", \
            f'{r["accounting_period_start"]} to {r["accounting_period_end"]}', r["projects"]
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    for c in spec["companies"]:
        for y in c["years"]:
            p = ROOT / "data/large_cohort/companies" / c["slug"] / str(y["fy"]) / "aif.json"
            if p.exists():
                rows = json.loads(p.read_text())
                rows = rows.get("projects", rows) if isinstance(rows, dict) else rows
                yield y["claim_id"], c["sector"], f'{y["period_start"]} to {y["period_end"]}', rows


def render(projects):
    out = []
    for i, p in enumerate(projects):
        out.append(f"### Project {i}: {p.get('project_name', '')}\n" +
                   "\n".join(f"[{f}] {p.get(f, '')}" for f in FIELDS))
    return "\n\n".join(out)


def check(n):
    def _check(obj):
        ps = obj.get("projects")
        if not isinstance(ps, list) or len(ps) != n:
            raise ValueError(f"expected {n} projects")
    return _check


def verify(obj, projects):
    bad = 0
    for a in obj["projects"]:
        i = a.get("index", 0)
        text = norm(" ".join(str(projects[i].get(f, "")) for f in FIELDS)) if 0 <= i < len(projects) else ""
        for key, flag, fallback in [("advance_quote", "advance_type", "unclear"),
                                    ("uncertainty_quote", "uncertainty_type", "unclear"),
                                    ("third_party_quote", "third_party_integration", False),
                                    ("customer_quote", "customer_directed", False),
                                    ("after_resolution_quote", "continues_after_resolution", False)]:
            q = a.get(key)
            if q and norm(q) not in text:
                a[key + "_unverified"] = q
                a[key] = None
                # a positive flag with no checkable quote is not kept
                if a.get(flag) not in ("scientific_or_technological", "technological"):
                    a[flag] = fallback
                bad += 1
        keep = []
        for r in a.get("resources", []):
            if r.get("quote") and norm(r["quote"]) in text:
                keep.append(r)
            else:
                bad += 1
        a["resources"] = keep
    obj["_unverified"] = bad
    return obj


def run(item):
    cid, sector, period, projects = item
    obj = llm_json(cid, SYSTEM, USER.format(sector=sector, period=period, projects=render(projects)),
                   model=MODEL, max_tokens=16000, check=check(len(projects)), raw_dir=RAW)
    obj = verify(obj, projects)
    (OUT / f"{cid}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False))
    return cid, len(projects), obj["_unverified"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    items = [r for r in records() if not a.only or r[0] in a.only]
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(run, it): it[0] for it in items}
        for f in cf.as_completed(futs):
            try:
                print(*f.result(), flush=True)
            except Exception as e:
                print(futs[f], "FAILED", e, flush=True)


if __name__ == "__main__":
    main()
