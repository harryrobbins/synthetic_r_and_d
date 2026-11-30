"""Shared builder for Cindral Phase-3 year briefs. Each year script calls build(fy, context, overviews, aifs)."""
import json, re
from pathlib import Path

ROOT = Path("/var/web/r_and_d/data/large_cohort")
SPEC = json.loads((ROOT / "spec.json").read_text())
COMP = next(c for c in SPEC["companies"] if c["slug"] == "cindral")
BIBLE = json.loads((ROOT / "companies/cindral/bible.json").read_text())
PROG = {g["id"]: g for g in BIBLE["programmes"]}

PROG_LINE = {
    "CIN-P01": "OPALINE (CIN-P01, 2016-2019): mobile authentication, offline payment credentials and device security for the Cindral Go app",
    "CIN-P02": "LODESTONE (CIN-P02, 2016-2018): permissioned distributed-ledger settlement with a six-bank consortium",
    "CIN-P03": "LINCHPIN (CIN-P03, 2017-2020): the R&D cores inside the PSD2 and open banking compliance programme",
    "CIN-P04": "WATCHTOWER (CIN-P04, 2018-2022): real-time payment fraud machine learning and mule-network detection",
    "CIN-P05": "SLIPSTREAM (CIN-P05, 2018-2022): the posting-consistency core of the core-banking modernisation (migration work excluded)",
    "CIN-P06": "VEILMIST (CIN-P06, 2018-2022): privacy engineering (synthetic data, differential privacy, federated learning)",
    "CIN-P07": "ECHO (CIN-P07, 2017-2022): voice biometrics, speech and language processing for the contact centre",
    "CIN-P08": "ASSAY (CIN-P08, 2020-2025+): credit decision science (explainable and sequence models)",
    "CIN-P09": "PORTCULLIS (CIN-P09, 2021-2025): post-quantum cryptography migration research",
    "CIN-P10": "LAMPLIGHTER (CIN-P10, 2023-2025+): large-language-model assistants for customers and colleagues",
    "CIN-P11": "TRIPWIRE (CIN-P11, 2022-2025+): authorised push payment (APP) scam detection",
    None: "No long-running programme: a stand-alone project",
}

ADVISER = COMP["adviser_name"]
ADVISER_STYLE = (
    "Kingsmere Partners LLP is a large accountancy firm: conservative and methodology-led. Text is measured, "
    "specific and technical. Name published method families and their measured limits (no vendor or product names); give "
    "numbers for baselines, targets and results; state hypotheses and failed experiments plainly; say exactly when R&D "
    "started and stopped and which activities were excluded (roll-out, migration, UAT, monitoring). No marketing "
    "language ('cutting-edge', 'innovative', 'seamless', 'AI-powered'), no commercial benefits, no money figures. "
    "Cindral's house voice comes from its Labs culture: each project keeps a 'technical question register' and closes with "
    "a 'codification note', and the text may refer to both. UK English, third person ('the company', 'Cindral')."
)

OLD_NAMES = ["MERIDIAN", "Meridian", "SENTINEL", "Sentinel", "HALCYON", "Halcyon", "LANTERN", "Lantern", "BASTION",
             "Bastion", "TIDEWAY", "Tideway", "KEYSTONE", "Keystone", "Pellow", "Northgate", "Northmoor", "Harrowmere",
             "Tomasz", "Wieczorek", "Achterberg"]

ERA_BAN = {  # (term regex, first FY allowed)
    r"\bLLMs?\b|large language model": 2023, r"ChatGPT": 2023, r"\bagentic\b|\bagents?\b": 2024,
    r"\bBERT\b|pre-trained language": 2019, r"\btransformers?\b": 2019, r"post-quantum|ML-KEM|FIPS 203": 2021,
    r"Kubernetes": 2018, r"foundation model": 2022, r"GPT": 2023, r"COVID|pandemic": 2020,
}


def wc(s):
    return len(s.split())


def build(fy, context, overviews, aifs):
    year = next(y for y in COMP["years"] if y["fy"] == fy)
    top = year["top20_projects"]
    errs = []
    if not 150 <= wc(context) <= 260:
        errs.append(f"context {wc(context)} words")
    ov_out = []
    for p in top:
        txt = overviews.get(p["project_id"])
        if txt is None:
            errs.append(f"missing overview {p['project_id']}"); continue
        if not 100 <= wc(txt) <= 200:
            errs.append(f"overview {p['project_id']} {wc(txt)} words")
        ov_out.append({"rank": p["rank"], "project_id": p["project_id"], "name": p["name"], "value": p["value"],
                       "programme_id": p["programme_id"], "overview": txt})
    aif_out = []
    for p in top[:10]:
        a = aifs.get(p["project_id"])
        if a is None:
            errs.append(f"missing aif {p['project_id']}"); continue
        pid = p["project_id"]
        rng = {"baseline_facts": (5, 8), "advance_facts": (3, 6), "uncertainties": (3, 5), "work_chronology": (5, 9),
               "outcome_and_boundary": (3, 5)}
        for k, (lo, hi) in rng.items():
            n = len(a.get(k, []))
            if not lo <= n <= hi:
                errs.append(f"{pid} {k} has {n}")
        if wc(a["field"]) > 35:
            errs.append(f"{pid} field too long")
        if p["plant"] and not a.get("plant"):
            errs.append(f"{pid} needs writer_only_plant")
        if p["hard_negative"] and not a.get("hard_negative"):
            errs.append(f"{pid} needs writer_only_hard_negative")
        if not p["plant"] and a.get("plant"):
            errs.append(f"{pid} has plant text but no plant")
        aif_out.append({
            "rank": p["rank"], "project_id": pid, "project_name": p["name"], "value": p["value"],
            "programme": PROG_LINE[p["programme_id"]], "field_science_technology": a["field"], "dates": a["dates"],
            "people": a["people"], "baseline_facts": a["baseline_facts"], "advance_facts": a["advance_facts"],
            "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in a["uncertainties"]],
            "work_chronology": [{"date": d, "activity": act, "result": r} for d, act, r in a["work_chronology"]],
            "outcome_and_boundary": a["outcome_and_boundary"], "era_notes": a["era_notes"],
            "writer_only_plant": a.get("plant"), "writer_only_hard_negative": a.get("hard_negative"),
        })
    out = {"claim_id": year["claim_id"], "fy": fy, "period": f"{year['period_start']} to {year['period_end']}",
           "company_context": context, "adviser": ADVISER, "adviser_style": ADVISER_STYLE,
           "overviews": ov_out, "aif_briefs": aif_out}
    blob = json.dumps(out, ensure_ascii=False)
    if "£" in blob:
        errs.append("contains £")
    for n in OLD_NAMES:
        if re.search(r"\b" + n + r"\b", blob):
            errs.append(f"old name {n}")
    for rx, first in ERA_BAN.items():
        if fy < first:
            body = json.dumps([out["company_context"], ov_out, [{k: v for k, v in a.items() if k != "era_notes"} for a in aif_out]], ensure_ascii=False)
            m = re.search(rx, body, re.I if rx != r"\bLLMs?\b|large language model" else 0)
            if m:
                errs.append(f"era: '{m.group(0)}' before {first}")
    d = ROOT / "companies/cindral" / str(fy)
    d.mkdir(parents=True, exist_ok=True)
    (d / "brief.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    json.loads((d / "brief.json").read_text())
    print(fy, "written;", len(ov_out), "overviews,", len(aif_out), "aif briefs;", "ERRORS: " + "; ".join(errs) if errs else "OK")
    return errs
