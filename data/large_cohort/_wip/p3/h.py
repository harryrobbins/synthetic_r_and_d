import json, sys
from pathlib import Path

OUT = {}

def ov(pid, fy, text):
    OUT.setdefault(f"{pid}|{fy}", {"overview": None, "aif": None})["overview"] = text

def aif(pid, fy, programme, field, dates, people, base, adv, unc, chrono, out, era, hn=None):
    OUT.setdefault(f"{pid}|{fy}", {"overview": None, "aif": None})["aif"] = {
        "programme": programme,
        "field_science_technology": field,
        "dates": dates,
        "people": people,
        "baseline_facts": base,
        "advance_facts": adv,
        "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in unc],
        "work_chronology": [{"date": d, "activity": a, "result": r} for d, a, r in chrono],
        "outcome_and_boundary": out,
        "era_notes": era,
        "writer_only_plant": None,
        "writer_only_hard_negative": hn,
    }

def save(name):
    p = Path(__file__).with_name(f"{name}.json")
    bad = []
    for k, v in OUT.items():
        if not v["overview"]:
            bad.append((k, "no overview"))
        else:
            n = len(v["overview"].split())
            if not 95 <= n <= 210:
                bad.append((k, f"overview {n} words"))
        a = v["aif"]
        if a:
            for f, lo, hi in [("baseline_facts", 5, 8), ("advance_facts", 3, 6), ("uncertainties", 3, 5),
                              ("work_chronology", 5, 9), ("outcome_and_boundary", 3, 5)]:
                if not lo <= len(a[f]) <= hi:
                    bad.append((k, f, len(a[f])))
            if len(a["field_science_technology"].split()) > 35:
                bad.append((k, "field too long"))
        if "£" in json.dumps(v):
            bad.append((k, "pound sign"))
    p.write_text(json.dumps(OUT, indent=1, ensure_ascii=False))
    print(name, len(OUT), "entries,", sum(1 for v in OUT.values() if v["aif"]), "aif")
    for b in bad:
        print("  PROBLEM", b)
