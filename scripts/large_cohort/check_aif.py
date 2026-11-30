"""Validate cohort-4 AIF output files (companies/<slug>/<fy>/aif.json) against their brief.

Checks per project: required keys; project ids/names match the brief; field text copied; each long field is
300-500 words (warn outside 270-560); no £ amounts; no meta language; era anachronisms for the FY.

Usage: python3 scripts/large_cohort/check_aif.py [path/to/aif.json ...]   (default: all)
Exit 1 if any hard failure.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data" / "large_cohort" / "companies"
LONG = ["knowledge_at_start", "advance_sought", "uncertainties", "work_to_overcome_uncertainties"]
KEYS = ["project_id", "project_name", "field_science_technology"] + LONG
META = re.compile(r"\b(synthetic|fictional|fictitious|test data|hackathon|planted|overclaim\w*|red flag|"
                  r"ineligible|not eligible|questionable)\b", re.I)
# term -> earliest period-end year it may appear in
ERA = {r"\bLLMs?\b": 2020, r"large language model": 2020, r"ChatGPT": 2023, r"GPT-4": 2023, r"generative AI": 2022,
       r"\bGenAI\b": 2023, r"foundation model": 2022, r"\bagentic\b": 2024, r"\bAI agents?\b": 2024,
       r"retrieval[- ]augmented": 2021, r"\bRAG\b": 2022, r"diffusion model": 2022, r"\bBERT\b": 2019,
       r"\btransformer (model|architecture|network)s?": 2018, r"\bCOVID|SARS-CoV-2|coronavirus pandemic": 2020,
       r"\bNFTs?\b": 2021, r"metaverse": 2021, r"\bMLOps\b": 2019, r"Open RAN|O-RAN": 2019,
       r"\bchiplets?\b": 2019, r"5G NR": 2018, r"\bfine-tun\w+ (an? )?LLM": 2023, r"vector database": 2022,
       r"prompt engineering": 2022, r"\bLoRA\b": 2022}


def words(s):
    return len(re.findall(r"\b\w[\w'-]*\b", s or ""))


def check(path):
    hard, warn = [], []
    fy = int(path.parent.name)
    brief = json.loads((path.parent / "brief.json").read_text())
    bmap = {b["project_id"]: b for b in brief["aif_briefs"]}
    try:
        rows = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return [f"invalid JSON: {e}"], []
    if isinstance(rows, dict):
        rows = rows.get("projects", [])
    if len(rows) != len(bmap):
        hard.append(f"{len(rows)} rows, brief has {len(bmap)}")
    for r in rows:
        pid = r.get("project_id")
        missing = [k for k in KEYS if not str(r.get(k, "")).strip()]
        if missing:
            hard.append(f"{pid}: missing {missing}")
        if pid not in bmap:
            hard.append(f"{pid}: not in brief")
            continue
        if r.get("field_science_technology", "").strip() != bmap[pid]["field_science_technology"].strip():
            warn.append(f"{pid}: field text not copied exactly")
        for k in LONG:
            n = words(r.get(k, ""))
            if n < 270 or n > 560:
                hard.append(f"{pid}.{k}: {n} words")
            elif n < 300 or n > 500:
                warn.append(f"{pid}.{k}: {n} words")
        text = " ".join(str(r.get(k, "")) for k in KEYS)
        if re.search(r"£\s?\d", text):
            hard.append(f"{pid}: quotes £ amounts")
        m = META.search(text)
        if m:
            hard.append(f"{pid}: meta language '{m.group(0)}'")
        for pat, first in ERA.items():
            if fy < first and re.search(pat, text, re.I):
                hard.append(f"{pid}: anachronism /{pat}/ in FY{fy} (earliest {first})")
    return hard, warn


def main():
    paths = [Path(p).resolve() for p in sys.argv[1:]] or sorted(BASE.glob("*/*/aif.json"))
    bad = 0
    for p in paths:
        hard, warn = check(p)
        status = "FAIL" if hard else ("warn" if warn else "ok")
        bad += bool(hard)
        print(f"{status:4s} {p.relative_to(ROOT)}" + ("".join(f"\n     ! {h}" for h in hard)) +
              ("".join(f"\n     ~ {w}" for w in warn[:5])))
    print(f"{len(paths)} files, {bad} failing")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
