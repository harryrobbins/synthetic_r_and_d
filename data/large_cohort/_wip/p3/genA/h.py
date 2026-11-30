import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/frags"
def U(u, w): return {"uncertainty": u, "why_not_readily_deducible": w}
def C(d, a, r): return {"date": d, "activity": a, "result": r}
def A(name, programme, field, dates, people, base, adv, unc, chron, out, era, hn=None):
    return {"project_name": name, "programme": programme, "field_science_technology": field, "dates": dates,
            "people": people, "baseline_facts": base, "advance_facts": adv, "uncertainties": unc,
            "work_chronology": chron, "outcome_and_boundary": out, "era_notes": era,
            "writer_only_plant": None, "writer_only_hard_negative": hn}
def W(fy, pid, overview, aif=None):
    os.makedirs(f"{D}/{fy}", exist_ok=True)
    n = len(overview.split())
    assert 100 <= n <= 200, (fy, pid, n)
    json.dump({"overview": overview, "aif_brief": aif}, open(f"{D}/{fy}/{pid}.json", "w"), indent=1, ensure_ascii=False)
RS = "ROOTSTOCK (FCB-P04) - Ferngrove's plant-based protein programme (FY2019-FY2023) supplying the Greenhythe range"
LAZ = "Dr Matteo Lazzari, Head of Protein Science, programme lead (competent professional)"
RAS = "Dr Ewan Rasmussen, Senior Extrusion Scientist (competent professional)"
STR = "Dr Hamish Struan, Principal Microbiologist (competent professional)"
PEN = "Dr Lucy Penhallow, Sensory Science Manager (competent professional)"
CAS = "Dr Rowena Castell, Chief R&D Officer (competent professional)"
THR = "Dr Joanna Threlfall, Chief R&D Officer (competent professional)"
RAM = "Dr Anjali Raman, Head of Sweetness & Flavour Science, project lead (competent professional)"
DOY = "Dr Kieran Doyle, Head of Process Engineering (competent professional)"
