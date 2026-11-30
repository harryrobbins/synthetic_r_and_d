#!/usr/bin/env python3
"""Assemble Veltrane Phase 3 brief.json files from per-programme parts.

Inputs (all under this directory):
  context.json                 {"<fy>": {"company_context": str, "adviser_style": str}}
  parts/<fy>/<programme_id>.json
      {"overviews": {"<project_id>": "100-200 words"},
       "aif": {"<project_id>": {programme, field_science_technology, dates, people,
               baseline_facts, advance_facts, uncertainties, work_chronology,
               outcome_and_boundary, era_notes, writer_only_plant, writer_only_hard_negative}}}

Usage:  python3 build.py            # build every year whose parts are all present
        python3 build.py --check 2018   # validate one year's available parts, write nothing
A year is written to ../<fy>/brief.json only when complete and valid.
"""
import json, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))  # data/large_cohort
SPEC = json.load(open(os.path.join(ROOT, "spec.json")))
CO = [c for c in SPEC["companies"] if c["slug"] == "veltrane"][0]
YEARS = {y["fy"]: y for y in CO["years"]}

OLD = r"\b(MERIDIAN|SENTINEL|KESTREL|LANTERN|HALCYON)\b"
# (regex, first FY in which it may appear)
ERA = [
    (r"\bcovid|\bpandemic|sars-cov|coronavirus|lockdown", 2020),
    (r"BULWARK-19", 2020), (r"ORIFLAMME", 2020), (r"COPPICE", 2021),
    (r"\bATRIUM\b", 2019), (r"TAMARISK", 2018), (r"CANDLEWICK", 2018),
    (r"KINGFISHER", 2023),
    (r"\bBERT\b", 2019), (r"AlphaFold", 2019), (r"\btransformer", 2018),
    (r"protein language model|\bESM-?\d", 2021),
    (r"large language model|\bLLMs?\b|foundation model|generative AI|ChatGPT|GPT-4|diffusion model", 2023),
    (r"merged scheme", 2025),
]
AIF_KEYS = ["programme", "field_science_technology", "dates", "people", "baseline_facts", "advance_facts",
            "uncertainties", "work_chronology", "outcome_and_boundary", "era_notes",
            "writer_only_plant", "writer_only_hard_negative"]
COUNTS = {"baseline_facts": (5, 8), "advance_facts": (3, 6), "uncertainties": (3, 5),
          "work_chronology": (5, 9), "outcome_and_boundary": (3, 5)}


def words(s):
    return len(s.split())


def text_checks(fy, where, text, errs):
    if "£" in text:
        errs.append(f"{where}: contains £")
    if re.search(OLD, text, re.I):
        errs.append(f"{where}: old name {re.search(OLD, text, re.I).group(0)}")
    for rx, first in ERA:
        m = re.search(rx, text, re.I)
        if m and fy < first:
            errs.append(f"{where}: anachronism '{m.group(0)}' (allowed from FY{first})")


def load_parts(fy):
    d = os.path.join(HERE, "parts", str(fy))
    parts = {}
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".json"):
                parts[f[:-5]] = json.load(open(os.path.join(d, f)))
    return parts


def validate_aif(fy, p, a, errs):
    pid = p["project_id"]
    w = f"FY{fy} {pid} aif"
    missing = [k for k in AIF_KEYS if k not in a]
    if missing:
        errs.append(f"{w}: missing keys {missing}")
        return
    extra = [k for k in a if k not in AIF_KEYS]
    if extra:
        errs.append(f"{w}: unexpected keys {extra}")
    for k, (lo, hi) in COUNTS.items():
        n = len(a[k])
        if not lo <= n <= hi:
            errs.append(f"{w}: {k} has {n} items, need {lo}-{hi}")
    if words(a["field_science_technology"]) > 35:
        errs.append(f"{w}: field_science_technology over 35 words")
    if not a["people"]:
        errs.append(f"{w}: no people")
    for u in a["uncertainties"]:
        if set(u) != {"uncertainty", "why_not_readily_deducible"}:
            errs.append(f"{w}: bad uncertainty keys {sorted(u)}")
    for c in a["work_chronology"]:
        if set(c) != {"date", "activity", "result"}:
            errs.append(f"{w}: bad chronology keys {sorted(c)}")
        elif not re.fullmatch(r"[A-Z][a-z]+ \d{4}", c["date"]) and not re.fullmatch(r"(Q[1-4]|H[12]) \d{4}", c["date"]):
            errs.append(f"{w}: chronology date not 'Month YYYY': {c['date']}")
    plant, hn = p.get("plant"), p.get("hard_negative")
    if plant and not a["writer_only_plant"]:
        errs.append(f"{w}: spec plant {plant} but writer_only_plant empty")
    if not plant and a["writer_only_plant"]:
        errs.append(f"{w}: writer_only_plant set but no spec plant")
    if hn and not a["writer_only_hard_negative"]:
        errs.append(f"{w}: spec hard negative {hn} but writer_only_hard_negative empty")
    if not hn and a["writer_only_hard_negative"]:
        errs.append(f"{w}: writer_only_hard_negative set but no spec hard negative")
    text_checks(fy, w, json.dumps(a, ensure_ascii=False), errs)


def build(fy, write=True, partial=False):
    y = YEARS[fy]
    parts = load_parts(fy)
    ctx = json.load(open(os.path.join(HERE, "context.json"))).get(str(fy)) if os.path.exists(
        os.path.join(HERE, "context.json")) else None
    errs, missing = [], []
    ov_by, aif_by = {}, {}
    for prog, part in parts.items():
        for pid, t in part.get("overviews", {}).items():
            ov_by[pid] = t
        for pid, a in part.get("aif", {}).items():
            aif_by[pid] = a
    overviews, aifs = [], []
    for p in y["top20_projects"]:
        pid = p["project_id"]
        if pid not in ov_by:
            missing.append(f"overview {pid} ({p['programme_id']})")
        else:
            t = ov_by[pid]
            n = words(t)
            if not 100 <= n <= 200:
                errs.append(f"FY{fy} {pid} overview: {n} words, need 100-200")
            text_checks(fy, f"FY{fy} {pid} overview", t, errs)
            overviews.append({"rank": p["rank"], "project_id": pid, "name": p["name"], "value": p["value"],
                              "programme_id": p["programme_id"], "overview": t})
        if p["rank"] <= 10:
            if pid not in aif_by:
                missing.append(f"aif {pid} ({p['programme_id']})")
            else:
                a = aif_by[pid]
                validate_aif(fy, p, a, errs)
                aifs.append({"rank": p["rank"], "project_id": pid, "project_name": p["name"], "value": p["value"],
                             **{k: a.get(k) for k in AIF_KEYS}})
    spec_ids = {p["project_id"] for p in y["top20_projects"]}
    for pid in set(ov_by) | set(aif_by):
        if pid not in spec_ids:
            errs.append(f"FY{fy}: part has project {pid} not in spec top 20")
    for pid in aif_by:
        if pid in spec_ids and [p for p in y["top20_projects"] if p["project_id"] == pid][0]["rank"] > 10:
            errs.append(f"FY{fy}: aif given for {pid} which is outside ranks 1-10")
    if ctx is None:
        missing.append("context")
    else:
        n = words(ctx["company_context"])
        if not 150 <= n <= 250:
            errs.append(f"FY{fy} company_context {n} words, need 150-250")
        text_checks(fy, f"FY{fy} context", ctx["company_context"] + " " + ctx["adviser_style"], errs)
    if errs or missing or not write:
        return errs, missing
    brief = {"claim_id": y["claim_id"], "fy": fy, "period": f"{y['period_start']} to {y['period_end']}",
             "company_context": ctx["company_context"], "adviser": CO["adviser_name"],
             "adviser_style": ctx["adviser_style"], "overviews": overviews, "aif_briefs": aifs}
    assert len(overviews) == 20 and len(aifs) == 10
    outdir = os.path.join(ROOT, "companies", "veltrane", str(fy))
    os.makedirs(outdir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=outdir, suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(brief, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, os.path.join(outdir, "brief.json"))
    json.load(open(os.path.join(outdir, "brief.json")))
    return [], []


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--check":
        fy = int(sys.argv[2])
        errs, missing = build(fy, write=False)
        print("\n".join(errs) or f"FY{fy}: no errors in available parts")
        print(f"FY{fy} still missing: {missing}" if missing else f"FY{fy}: complete")
        sys.exit(1 if errs else 0)
    for fy in sorted(YEARS):
        errs, missing = build(fy)
        if errs:
            print(f"FY{fy}: ERRORS\n  " + "\n  ".join(errs))
        elif missing:
            print(f"FY{fy}: waiting for {len(missing)}: {', '.join(missing[:6])}{' ...' if len(missing) > 6 else ''}")
        else:
            print(f"FY{fy}: written companies/veltrane/{fy}/brief.json")
