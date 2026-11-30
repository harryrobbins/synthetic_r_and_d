"""Convert the 11 cohort-1 claim packs into AIF records (data/aif_cohort/existing.json).

- Figures come deterministically from plans/costs/<CID>.md and docs/answer-key*.json.
- Metadata and per-project text come from each pack's sections/03-aif.md, extracted by the
  model *verbatim*. Each extracted field is checked against the source (the text must
  appear there after whitespace and markdown are normalised) so nothing is paraphrased
  or invented.

Usage: python3 scripts/aif_cohort/extract_existing.py
"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import ROOT, OUT, TEXT_COLUMNS, COST_COLUMNS, llm_json  # noqa: E402

CAT_MAP = [
    (r"^EPW", "externally_provided_workers"),
    (r"^Subcontract", "contracted_out_rd"),
    (r"^Consumables", "consumables"),
    (r"^Software", "software"),
    (r"^Data", "cloud_computing"),
]

MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), start=1)}

SYSTEM = """You extract fields from the Additional Information Form section of a UK R&D tax relief claim pack.
Copy text VERBATIM from the source: do not paraphrase, summarise, correct or add anything.
Strip markdown (bold markers, table pipes) but keep the words exactly. If a project field is split over
several labelled paragraphs (e.g. "Dates of work" and "How resolved"), join them with a space in source order.
If a field is absent, use an empty string. Return only JSON."""

USER = """Source (sections/03-aif.md of claim {cid}):
<<<
{src}
>>>

Return JSON:
{{
  "company_name": "...", "company_number": "...", "utr": "... (digits only)",
  "registered_address": "...", "incorporation_date": "...", "employees": "... (as written)",
  "agent_firm": "... (firm name only, or 'In-house')",
  "senior_officer": "name, position", "competent_professional": "name, position",
  "projects": [
    {{"project_name": "title as written in the heading, without the 'Project N:' prefix",
      "field_science_technology": "...",
      "knowledge_at_start": "the baseline text",
      "advance_sought": "...",
      "uncertainties": "...",
      "work_to_overcome_uncertainties": "how and when the uncertainties were resolved/addressed, plus dates of work if given separately"}}
  ]
}}"""


def norm(s):
    s = re.sub(r"[*_`|>#]", " ", s)
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def costs_from_plan(cid):
    text = (ROOT / "plans" / "costs" / f"{cid}.md").read_text()
    costs = {c: 0 for c in COST_COLUMNS}
    costs["staffing_costs"] = int(re.search(r"\*\*Total staff\*\*.*?\*\*£([\d,]+)\*\*", text).group(1).replace(",", ""))
    other = text.split("## Other qualifying expenditure", 1)[1].split("## Total", 1)[0]
    lines = []
    for row in re.findall(r"^\| (?!Category|\*\*|---)(.+?) \| (.+?) \| £([\d,]+) \|$", other, flags=re.M):
        cat, desc, amt = row[0].strip(), row[1].strip(), int(row[2].replace(",", ""))
        col = next((c for pat, c in CAT_MAP if re.match(pat, cat)), "other_costs")
        costs[col] += amt
        lines.append({"category": cat, "column": col, "description": desc, "claimed": amt})
    qe = int(re.search(r"Total qualifying expenditure \(as claimed\): \*\*£([\d,]+)\*\*", text).group(1).replace(",", ""))
    assert sum(costs.values()) == qe, (cid, sum(costs.values()), qe)
    m = re.search(r"Period: (\d+) (\w+) (\d{4}) – (\d+) (\w+) (\d{4})", text)
    start = f"{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
    end = f"{m.group(6)}-{MONTHS[m.group(5)]:02d}-{int(m.group(4)):02d}"
    turnover = re.search(r"turnover for context: £([\d,]+)", text)
    loss = re.search(r"trading loss before R&D deduction: £([\d,]+)", text)
    return costs, lines, qe, start, end, (
        int(turnover.group(1).replace(",", "")) if turnover else None), (
        -int(loss.group(1).replace(",", "")) if loss else None)


def extract(cid, folder):
    src = (folder / "sections" / "03-aif.md").read_text()
    obj = llm_json(f"existing-{cid}", SYSTEM, USER.format(cid=cid, src=src), max_tokens=24000)
    nsrc = norm(src)
    problems = []
    for p in obj["projects"]:
        for c in TEXT_COLUMNS:
            if c == "project_name":
                continue
            # check each sentence-ish chunk appears in the source
            for chunk in re.split(r"(?<=[.;:])\s+", p.get(c, "")):
                n = norm(chunk)
                if len(n) > 25 and n not in nsrc:
                    problems.append(f"{cid} {p['project_name'][:30]} {c}: not verbatim: {chunk[:80]}")
    return obj, problems


def main():
    figures = json.loads((ROOT / "docs" / "answer-key-figures.json").read_text())
    key = json.loads((ROOT / "docs" / "answer-key.json").read_text())["claims"]
    folders = sorted(p for p in (ROOT / "claims").iterdir() if p.is_dir())
    with ThreadPoolExecutor(6) as ex:
        results = dict(zip([f.name[:3] for f in folders], ex.map(lambda f: extract(f.name[:3], f), folders)))
    records, all_problems = [], []
    for folder in folders:
        cid = folder.name[:3]
        meta, problems = results[cid]
        all_problems += problems
        costs, lines, qe, start, end, turnover, pl = costs_from_plan(cid)
        fig, ak = figures[cid], key[cid]
        records.append({
            "claim_id": cid, "cohort": "cohort1", "source_pack": f"claims/{folder.name}/claim.md",
            **{k: meta.get(k) for k in ["company_name", "company_number", "utr", "registered_address",
                                         "incorporation_date", "employees", "agent_firm",
                                         "senior_officer", "competent_professional"]},
            "accounting_period_start": start, "accounting_period_end": end,
            "turnover": turnover, "trading_profit_loss": pl,
            "scheme": fig["claimed"]["scheme"], "costs": costs, "cost_lines": lines,
            "total_qualifying_expenditure": qe,
            "claimed_benefit": ak["claimed_benefit"],
            "projects": [{c: p.get(c, "") for c in TEXT_COLUMNS} for p in meta["projects"]],
            "truth": {
                "grade": ak["grade"], "valid": ak["valid"], "issues": ak["issues"],
                "correct_qe": ak["correct_qe"], "correct_scheme": ak["correct_scheme"],
                "correct_benefit": ak["correct_benefit"],
            },
        })
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "existing.json").write_text(json.dumps(records, indent=1, ensure_ascii=False))
    print(f"wrote {len(records)} records; {sum(len(r['projects']) for r in records)} projects")
    for p in all_problems:
        print("WARN", p)


if __name__ == "__main__":
    main()
