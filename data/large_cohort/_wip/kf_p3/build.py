"""Kestrelfall phase-3 brief builder. Usage: python3 build.py <fy> [<fy> ...]
Reads fy<fy>.py (CONTEXT, ADVISER_STYLE, OVERVIEWS, AIF) next to this file, merges spec ranks/values/names,
validates, writes data/large_cohort/companies/kestrelfall/<fy>/brief.json."""
import json, re, sys, runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path("/var/web/r_and_d")
SPEC = json.load(open(ROOT / "data/large_cohort/spec.json"))
CO = [c for c in SPEC["companies"] if c["slug"] == "kestrelfall"][0]
PROG = {p["id"]: p for p in json.load(open(ROOT / "data/large_cohort/companies/kestrelfall/bible.json"))["programmes"]}

BANNED = [  # (term regex, first FY allowed)
    (r"\bLLMs?\b|large language model", 2020), (r"\btransformer", 2020), (r"\bBERT\b", 2020),
    (r"ChatGPT|chat assistant", 2024), (r"\bagentic\b|AI agents?", 2025), (r"diffusion model|latent diffusion", 2023),
    (r"generative AI|GenAI|gen-AI", 2023), (r"COVID|pandemic|lockdown", 2020), (r"hardware ray[- ]tracing|ray-tracing hardware|RT cores", 2019),
    (r"Kubernetes", 2018), (r"next-gen(eration)? console", 2020), (r"Gaussian splat", 2024), (r"\bNFT", 2021),
    (r"metaverse", 2021), (r"GDPR", 2017), (r"\bRAG\b|retrieval-augmented", 2023), (r"Wierzbicki|Venkataraman", 9999),
]
wc = lambda s: len(re.findall(r"\S+", s))

def text_of(o):
    if isinstance(o, str): return o
    if isinstance(o, list): return " ".join(text_of(x) for x in o)
    if isinstance(o, dict): return " ".join(text_of(v) for k, v in o.items() if k != "era_notes")
    return ""

def build(fy):
    y = [y for y in CO["years"] if y["fy"] == fy][0]
    d = runpy.run_path(str(HERE / f"fy{fy}.py"))
    errs = []
    top = y["top20_projects"]
    ov, aif = d["OVERVIEWS"], d["AIF"]
    out = {"claim_id": y["claim_id"], "fy": fy, "period": f'{y["period_start"]} to {y["period_end"]}',
           "company_context": d["CONTEXT"].strip(), "adviser": CO["adviser_name"], "adviser_style": d["ADVISER_STYLE"].strip(),
           "overviews": [], "aif_briefs": []}
    n = wc(out["company_context"])
    if not 150 <= n <= 250: errs.append(f"context words {n}")
    for p in top:
        t = ov.get(p["project_id"])
        if not t: errs.append(f"missing overview {p['project_id']}"); continue
        n = wc(t)
        if not 100 <= n <= 200: errs.append(f"overview {p['project_id']} words {n}")
        out["overviews"].append({"rank": p["rank"], "project_id": p["project_id"], "name": p["name"], "value": p["value"],
                                 "programme_id": p["programme_id"], "overview": t.strip()})
    extra = set(ov) - {p["project_id"] for p in top}
    if extra: errs.append(f"extra overviews {extra}")
    for p in [p for p in top if p["detailed_aif"]]:
        a = aif.get(p["project_id"])
        if not a: errs.append(f"missing aif {p['project_id']}"); continue
        pid = p["project_id"]
        prog = a.get("programme") or (f'{PROG[p["programme_id"]]["name"]}: {PROG[p["programme_id"]]["technology"]}' if p["programme_id"] else "Stand-alone project")
        b = {"rank": p["rank"], "project_id": pid, "project_name": a.get("project_name", p["name"]), "value": p["value"],
             "programme": prog, "field_science_technology": a["field"], "dates": a["dates"], "people": a["people"],
             "baseline_facts": a["baseline"], "advance_facts": a["advance"],
             "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in a["uncertainties"]],
             "work_chronology": [{"date": dt, "activity": ac, "result": r} for dt, ac, r in a["chronology"]],
             "outcome_and_boundary": a["outcome"], "era_notes": a["era_notes"],
             "writer_only_plant": a.get("plant"), "writer_only_hard_negative": a.get("hard_negative")}
        for k, lo, hi in [("baseline_facts", 5, 8), ("advance_facts", 3, 6), ("uncertainties", 3, 5), ("work_chronology", 5, 9), ("outcome_and_boundary", 3, 5)]:
            if not lo <= len(b[k]) <= hi: errs.append(f"{pid} {k} count {len(b[k])}")
        if wc(b["field_science_technology"]) > 35: errs.append(f"{pid} field too long")
        if "£" in text_of(b) or "£" in out["company_context"]: errs.append(f"{pid} contains £")
        if bool(p["plant"]) != bool(b["writer_only_plant"]): errs.append(f"{pid} plant mismatch")
        if bool(p["hard_negative"]) != bool(b["writer_only_hard_negative"]): errs.append(f"{pid} hard-negative mismatch")
        out["aif_briefs"].append(b)
    if len(out["overviews"]) != 20 or len(out["aif_briefs"]) != 10: errs.append("counts")
    full = text_of({k: v for k, v in out.items()})
    for rx, first in BANNED:
        if fy < first:
            for m in re.finditer(rx, full, re.I):
                errs.append(f"era: '{m.group(0)}' in FY{fy}: ...{full[max(0,m.start()-60):m.end()+30]}...")
    if errs:
        print(f"FY{fy} FAIL"); [print("  ", e) for e in errs]; return False
    dst = ROOT / f"data/large_cohort/companies/kestrelfall/{fy}/brief.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    json.load(open(dst))
    print(f"FY{fy} OK -> {dst}  ({wc(text_of(out))} words)")
    return True

if __name__ == "__main__":
    ok = all([build(int(a)) for a in sys.argv[1:]])
    sys.exit(0 if ok else 1)
