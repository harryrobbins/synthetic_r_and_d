"""Build data/large_cohort/companies/lumarch/<fy>/brief.json from per-year modules yNNNN.py (Lumarch only)."""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = "/var/web/r_and_d/data/large_cohort"
spec = json.load(open(f"{ROOT}/spec.json"))
co = [c for c in spec["companies"] if c["slug"] == "lumarch"][0]

PROG = {
    "LUM-P01": "WREN (FY2016-FY2020): Lumarch's near-threshold, ultra-low-power microcontroller platform programme",
    "LUM-P02": "MERLINWAVE (FY2016-FY2019): Lumarch's low-power 2.4 GHz radio programme (BLE, 802.15.4, BLE 5)",
    "LUM-P03": "EMBERLIGHT (FY2016-FY2019): energy-harvesting power management and batteryless computing",
    "LUM-P04": "BASTION (FY2017 onwards): hardware security programme run from the Edinburgh design centre",
    "LUM-P05": "TARN (FY2018-FY2023): in-house RISC-V processor cores",
    "LUM-P06": "FATHOM (FY2018-FY2019): analogue in-memory compute in embedded flash",
    "LUM-P07": "ORRERY (FY2019-FY2024): Lumarch's digital edge neural processing unit (NPU) line, Cambridge AI Centre",
    "LUM-P08": "FOXGLOVE (FY2020 onwards): machine-learning compiler and quantisation toolchain, Manchester",
    "LUM-P09": "CANTILEVER (FY2022 onwards): chiplets, die-to-die links and 3D integration",
    "LUM-P10": "CAIRN (FY2023 onwards): datacentre inference silicon for large transformer models",
    None: "Stand-alone project (not part of a long-running programme)",
}

ADVISER_STYLE = (
    "Thornleigh Tax LLP, an R&D specialist practice: technical and thorough. Write as a careful specialist adviser "
    "drafting on behalf of the claimant, with the programme lead as competent professional. Measured, specific UK "
    "English; dated baselines that cite published work by type (conference test chips, journal papers, standards, "
    "vendor datasheets) with numbers; uncertainties framed as technological, never commercial; hypotheses, "
    "experiments and failures given with measured results; an explicit R&D end point and a plain statement of what "
    "was excluded (product tape-out, qualification, production test, SDK and customer enablement). No marketing "
    "language ('cutting-edge', 'innovative', 'seamless'), and no money figures in the text."
)


def words(s):
    return len(re.findall(r"\S+", s))


def build(fy):
    y = [x for x in co["years"] if x["fy"] == fy][0]
    m = importlib.import_module(f"y{fy}")
    top = y["top20_projects"]
    errs, overviews, aifs = [], [], []
    for p in top:
        ov = m.OV.get(p["project_id"])
        if ov is None:
            errs.append(f"missing overview {p['project_id']}")
            continue
        n = words(ov)
        if not 100 <= n <= 200:
            errs.append(f"overview words {p['project_id']}={n}")
        overviews.append({"rank": p["rank"], "project_id": p["project_id"], "name": p["name"], "value": p["value"],
                          "programme_id": p["programme_id"], "overview": ov})
    for p in top[:10]:
        a = m.AIF.get(p["project_id"])
        if a is None:
            errs.append(f"missing aif {p['project_id']}")
            continue
        for k, lo, hi in [("baseline_facts", 5, 8), ("advance_facts", 3, 6), ("uncertainties", 3, 5),
                          ("work_chronology", 5, 9), ("outcome_and_boundary", 3, 5)]:
            if not lo <= len(a[k]) <= hi:
                errs.append(f"{p['project_id']} {k} n={len(a[k])}")
        if words(a["field"]) > 35:
            errs.append(f"{p['project_id']} field too long")
        if "£" in json.dumps(a, ensure_ascii=False):
            errs.append(f"{p['project_id']} has £")
        if p["hard_negative"] and not a.get("hn"):
            errs.append(f"{p['project_id']} hard negative guidance missing")
        aifs.append({
            "rank": p["rank"], "project_id": p["project_id"], "project_name": p["name"], "value": p["value"],
            "programme": PROG[p["programme_id"]],
            "field_science_technology": a["field"],
            "dates": a["dates"],
            "people": a["people"],
            "baseline_facts": a["baseline_facts"],
            "advance_facts": a["advance_facts"],
            "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in a["uncertainties"]],
            "work_chronology": [{"date": d, "activity": ac, "result": r} for d, ac, r in a["work_chronology"]],
            "outcome_and_boundary": a["outcome_and_boundary"],
            "era_notes": a.get("era", m.ERA),
            "writer_only_plant": None,
            "writer_only_hard_negative": a.get("hn"),
        })
    n = words(m.CONTEXT)
    if not 150 <= n <= 250:
        errs.append(f"context words={n}")
    if "£" in m.CONTEXT:
        errs.append("context has £")
    out = {
        "claim_id": y["claim_id"], "fy": fy, "period": f"{y['period_start']} to {y['period_end']}",
        "company_context": m.CONTEXT, "adviser": co["adviser_name"], "adviser_style": ADVISER_STYLE,
        "overviews": overviews, "aif_briefs": aifs,
    }
    d = f"{ROOT}/companies/lumarch/{fy}"
    os.makedirs(d, exist_ok=True)
    with open(f"{d}/brief.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    chk = json.load(open(f"{d}/brief.json"))
    assert len(chk["overviews"]) == 20 or errs and len(chk["overviews"]) < 20
    print(fy, "overviews", len(overviews), "aif", len(aifs), "ok" if not errs else "ERRORS")
    for e in errs:
        print("   ", e)
    return not errs


if __name__ == "__main__":
    fys = [int(a) for a in sys.argv[1:]] or list(range(2016, 2026))
    ok = all([build(fy) for fy in fys])
    sys.exit(0 if ok else 1)
