"""Phase 3 builder for Pellucid per-year briefs."""
import json, os, re, importlib, sys

ROOT = "/var/web/r_and_d"
SPEC = json.load(open(f"{ROOT}/data/large_cohort/spec.json"))
CO = [c for c in SPEC["companies"] if c["slug"] == "pellucid"][0]
BIBLE = json.load(open(f"{ROOT}/data/large_cohort/companies/pellucid/bible.json"))
PROGS = {p["id"]: p for p in BIBLE["programmes"]}

ADVISER = "Thornleigh Tax LLP"
ADVISER_STYLE = (
    "Thornleigh Tax LLP is an R&D specialist practice whose narratives are technical and thorough. Write as "
    "Pellucid (\"we\", \"Pellucid\"), in measured UK English, in the voice of a senior network engineer explaining "
    "work to another competent professional. Name the 3GPP release, ETSI/O-RAN specification or class of published "
    "method that defined the baseline, and give its measured limit. Quantify every result, including failures. Use "
    "Pellucid's gate language: work packages pass Discover, Prove and Hand-over gates; only Discover and Prove are "
    "claimed, and the text should say where Hand-over happened and what was excluded. No marketing words "
    "(innovative, cutting-edge, seamless, world-class), no commercial or budget uncertainties, no money amounts."
)

PROG_LINE = {
    "PEL-P01": "DENSE: small-cell densification and heterogeneous-network interference management (FY2016-FY2018)",
    "PEL-P02": "SPECTRA: massive MIMO, 5G New Radio and spectrum sharing (FY2016-FY2021)",
    "PEL-P03": "VCORE: carrier-grade virtualised mobile core on NFV infrastructure (FY2016-FY2019)",
    "PEL-P04": "LIGHTPATH: backhaul and fronthaul transport research (FY2016-FY2020)",
    "PEL-P05": "SLICE: end-to-end 5G network slicing, cloud-native 5G standalone core and private networks (FY2018-FY2023)",
    "PEL-P06": "EDGE: multi-access edge computing (FY2018-FY2022)",
    "PEL-P07": "HOMEWAVE: 5G fixed wireless access (FY2019-FY2023)",
    "PEL-P08": "SONAR: network AI and closed-loop self-optimising network (FY2020 onward)",
    "PEL-P09": "OPENWAVE: Open RAN and virtualised RAN (FY2021 onward)",
    "PEL-P10": "GREENRAN: energy-efficient radio access network (FY2021 onward)",
    None: "No programme: stand-alone project",
}

def P(key, fy):
    cto = "Chief Technology Officer" if fy >= 2022 else "Director of Radio Research"
    d = {
        "PEN": "Dr Alasdair Penhaligon, Chief Technology Officer, PhD mobile radio, CEng FIET (competent professional)",
        "NSL": f"Dr Nadia Sorensen-Lowe, {cto}, PhD wireless communications (competent professional)",
        "ILS": "Gareth Ilsley, Head of Small Cells and DENSE programme lead, MEng, CEng MIET (competent professional)",
        "PRH": "Dr Priya Ramaswamy-Hart, Principal Radio Scientist" + (" and SPECTRA programme lead" if fy <= 2021 else " and Open RAN radio design authority") + ", PhD array signal processing (competent professional)",
        "TK": "Tomasz Kaczmarczyk, Chief Core Network Architect" + (" and VCORE programme lead" if fy <= 2018 else " and SLICE programme lead") + ", MSc telecommunications, CCIE (competent professional)",
        "EVP": "Dr Eleri Vaughan-Price, Head of Transport Research and LIGHTPATH programme lead, PhD photonics (competent professional)",
        "MAF": "Marcus Adebayo-Finch, Head of Edge Computing and EDGE programme lead, MSc distributed systems (competent professional)",
        "SC": "Dr Sinéad Corcoran, Head of Network Intelligence and SONAR programme lead, PhD machine learning (competent professional)",
        "RT": "Rhys Tregunna, HOMEWAVE fixed wireless access programme lead, BEng, CEng MIET (competent professional)",
        "HAS": "Dr Henrik Aalto-Sloane, Head of Open RAN and OPENWAVE programme lead, PhD signal processing (competent professional)",
        "FM": "Dr Fiona Marchetti, Head of Energy Engineering and GREENRAN programme lead, PhD power electronics, CEng MIET (competent professional)",
        "KAB": "Dr Kwame Asante-Byrne, Principal Data Scientist, PhD statistics (competent professional)",
        "LPO": "Lucy Pemberton-Okafor, Principal Security Architect, MSc information security, CISSP (competent professional)",
        "OS": "Dr Oliver Strand, Senior Propagation and RF Planning Engineer, PhD radio propagation (competent professional)",
        "YD": "Dr Yusuf Demir, Principal Baseband Software Engineer, PhD real-time systems (competent professional)",
        "MLG": "Mei-Ling Graveson, Senior Optical Network Engineer, MEng (competent professional)",
        "AV": "Anil Varsani, Senior Network Automation Engineer, MSc computer networks (competent professional)",
    }
    return d[key]

ORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}

def first_year(pid):
    for y in range(2016, 2026):
        if any(r["project_id"] == pid for r in BIBLE["projects_by_year"][str(y)]):
            return y

def stage_sentence(row, fy):
    n = fy - first_year(row["project_id"]) + 1
    prog = PROGS.get(row["programme_id"])
    if prog:
        s = f"It is part of Pellucid's {prog['name']} programme ({prog['technology'].lower()}), which covers {prog['summary'].split('. ')[0].rstrip('.')[0].lower() + prog['summary'].split('. ')[0].rstrip('.')[1:]}."
    else:
        s = ("It is a stand-alone project outside Pellucid's long-running programmes, scoped and gated on its own "
             "with separate Discover and Prove reviews and its own time-booking code.")
    st = {"new": "starts this year", "continuing": "continues from the previous year", "final": "closes this year"}[row["status"]]
    s += f" This is the {ORD.get(n, str(n)+'th')} year of the work stream, which {st}; it ranks {row['rank']} of the top 20 projects by qualifying expenditure."
    tail = {"new": " The Discover gate for this work stream opened in this period.",
            "continuing": " Its starting point this year is the previous year's measured result.",
            "final": " Work after the closing gate is not part of the claim."}[row["status"]]
    if not row.get("plant"):
        s += tail
    return s

def wc(s):
    return len(re.findall(r"\S+", s))

def build(fy):
    mod = importlib.import_module(f"pel_{fy}")
    yr = [y for y in CO["years"] if y["fy"] == fy][0]
    top = yr["top20_projects"]
    overviews = []
    for r in top:
        extra = mod.EXTRA[r["project_id"]]
        ov = f"{r['summary']} {extra} {stage_sentence(r, fy)}"
        overviews.append({"rank": r["rank"], "project_id": r["project_id"], "name": r["name"], "value": r["value"],
                          "programme_id": r["programme_id"], "overview": ov})
    aifs = []
    for r in top[:10]:
        a = mod.AIF[r["project_id"]]
        plant = a.get("plant")
        hn = a.get("hn")
        aifs.append({
            "rank": r["rank"], "project_id": r["project_id"], "project_name": r["name"], "value": r["value"],
            "programme": PROG_LINE[r["programme_id"]],
            "field_science_technology": a["field"],
            "dates": a["dates"],
            "people": a["people"],
            "baseline_facts": a["baseline"],
            "advance_facts": a["advance"],
            "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in a["unc"]],
            "work_chronology": [{"date": d, "activity": ac, "result": rs} for d, ac, rs in a["chron"]],
            "outcome_and_boundary": a["outcome"],
            "era_notes": mod.ERA + (" " + a["era"] if a.get("era") else ""),
            "writer_only_plant": plant,
            "writer_only_hard_negative": hn,
        })
    out = {
        "claim_id": yr["claim_id"], "fy": fy,
        "period": f"{yr['period_start']} to {yr['period_end']}",
        "company_context": mod.CONTEXT,
        "adviser": ADVISER, "adviser_style": ADVISER_STYLE,
        "overviews": overviews, "aif_briefs": aifs,
    }
    validate(out, yr)
    d = f"{ROOT}/data/large_cohort/companies/pellucid/{fy}"
    os.makedirs(d, exist_ok=True)
    json.dump(out, open(f"{d}/brief.json", "w"), indent=1, ensure_ascii=False)
    json.load(open(f"{d}/brief.json"))
    return out

def validate(o, yr):
    errs = []
    if len(o["overviews"]) != 20: errs.append("overviews != 20")
    if len(o["aif_briefs"]) != 10: errs.append("aif != 10")
    c = wc(o["company_context"])
    if not 150 <= c <= 250: errs.append(f"context words {c}")
    for ov in o["overviews"]:
        w = wc(ov["overview"])
        if not 100 <= w <= 200: errs.append(f"overview {ov['project_id']} words {w}")
    truth = yr["truth"]
    plants = {i["project_id"]: i["issue"] for i in truth["issues"]}
    hns = {h["project_id"]: h["kind"] for h in truth["hard_negatives"]}
    for a in o["aif_briefs"]:
        pid = a["project_id"]
        for k, lo, hi in [("baseline_facts", 5, 8), ("advance_facts", 3, 6), ("uncertainties", 3, 5),
                          ("work_chronology", 5, 9), ("outcome_and_boundary", 3, 5)]:
            if not lo <= len(a[k]) <= hi: errs.append(f"{pid} {k} {len(a[k])}")
        if wc(a["field_science_technology"]) > 35: errs.append(f"{pid} field too long")
        if (pid in plants) != bool(a["writer_only_plant"]): errs.append(f"{pid} plant mismatch")
        if (pid in hns) != bool(a["writer_only_hard_negative"]): errs.append(f"{pid} hn mismatch")
        blob = json.dumps({k: v for k, v in a.items() if k not in ("value",)}, ensure_ascii=False)
        if "£" in blob: errs.append(f"{pid} contains £")
    for bad in ["Harrowfield", "Wexcombe", "Northgate", "Wierzbicki"]:
        if bad in json.dumps(o, ensure_ascii=False): errs.append(f"old name {bad}")
    if errs:
        raise SystemExit(f"FY{o['fy']}: " + "; ".join(errs))

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    for fy in [int(a) for a in sys.argv[1:]]:
        o = build(fy)
        print(fy, "ok", sum(wc(json.dumps(a)) for a in o["aif_briefs"]), "aif words")
