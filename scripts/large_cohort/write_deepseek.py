"""Cohort 4 Phase 4 (DeepSeek half): write AIF rows for company-years assigned to `deepseek` in spec.json.

One proxy call per project (10 per company-year), all in parallel. Each call gets the shared writer brief as the
system prompt and that year's company context plus the single project brief as the user prompt. Every call is
cached with its full request in data/large_cohort/raw/ (provenance), and retried if a long field falls outside
270-560 words or uses meta language. Output: companies/<slug>/<fy>/aif.json

Usage: python3 scripts/large_cohort/write_deepseek.py [--only slug[,slug]] [--workers 60]
"""
import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
from common import llm_json  # noqa: E402

BASE = ROOT / "data" / "large_cohort"
MODEL = "deepseek/deepseek-v4-flash"
LONG = ["knowledge_at_start", "advance_sought", "uncertainties", "work_to_overcome_uncertainties"]
META = re.compile(r"\b(synthetic test data|fictional|fictitious|hackathon|planted|overclaim\w*|questionable)\b", re.I)


def words(s):
    return len(re.findall(r"\b\w[\w'-]*\b", s or ""))


def check(obj):
    for k in ["project_id", "project_name", "field_science_technology"] + LONG:
        if not str(obj.get(k, "")).strip():
            raise ValueError(f"missing {k}")
    for k in LONG:
        n = words(obj[k])
        if not 270 <= n <= 560:
            raise ValueError(f"{k} has {n} words")
    text = " ".join(str(v) for v in obj.values())
    if re.search(r"£\s?\d", text) or META.search(text):
        raise ValueError("money or meta language")


def write_project(system, brief, b):
    user = (f"Company context for this claim ({brief['claim_id']}, period {brief['period']}):\n{brief['company_context']}\n\n"
            f"Adviser: {brief['adviser']}. Style: {brief['adviser_style']}\n\n"
            f"Project brief (JSON):\n{json.dumps(b, indent=1, ensure_ascii=False)}\n\n"
            "Write the AIF entry for this project. Each of the four long fields must be 300-500 words. Return ONLY the JSON object.")
    return llm_json(f"{brief['claim_id']}-{b['project_id']}", system, user, model=MODEL, max_tokens=24000, attempts=5,
                    check=check, raw_dir=BASE / "raw",
                    meta={"phase": 4, "writer": "deepseek", "claim_id": brief["claim_id"], "project_id": b["project_id"],
                          "rank": b["rank"]})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=60)
    args = ap.parse_args()
    only = set(filter(None, args.only.split(",")))
    spec = json.loads((BASE / "spec.json").read_text())
    system = (BASE / "briefs" / "_writer-brief.md").read_text()
    jobs, years = [], []
    for c in spec["companies"]:
        if only and c["slug"] not in only:
            continue
        for y in c["years"]:
            if y["writer"] != "deepseek":
                continue
            bp = BASE / "companies" / c["slug"] / str(y["fy"]) / "brief.json"
            if not bp.exists():
                print(f"skip {c['slug']} {y['fy']}: no brief.json yet")
                continue
            brief = json.loads(bp.read_text())
            years.append((bp.parent, brief))
            jobs += [(brief, b) for b in brief["aif_briefs"]]
    print(f"{len(jobs)} project calls for {len(years)} company-years")
    failed = []

    def run(job):
        brief, b = job
        try:
            return (brief["claim_id"], b["project_id"]), write_project(system, brief, b)
        except Exception as e:
            failed.append(f"{brief['claim_id']} {b['project_id']}: {e}")
            return (brief["claim_id"], b["project_id"]), None

    with ThreadPoolExecutor(args.workers) as ex:
        results = dict(ex.map(run, jobs))
    for d, brief in years:
        rows = [results.get((brief["claim_id"], b["project_id"])) for b in brief["aif_briefs"]]
        if all(rows):
            for r, b in zip(rows, brief["aif_briefs"]):
                r["project_id"], r["project_name"] = b["project_id"], b["project_name"]
                r["field_science_technology"] = b["field_science_technology"]
            (d / "aif.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
            (d / "writer.json").write_text(json.dumps({"writer": "deepseek", "model": MODEL}))
    for f in failed:
        print("FAILED", f)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
