import json, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def W(fy, pid, overview, aif=None):
    d = f"{S}/frags/{fy}"; os.makedirs(d, exist_ok=True)
    json.dump({"overview": overview, "aif_brief": aif}, open(f"{d}/{pid}.json", "w"), indent=1, ensure_ascii=False)
def U(u, w): return {"uncertainty": u, "why_not_readily_deducible": w}
def C(d, a, r): return {"date": d, "activity": a, "result": r}
def A(name, programme, field, dates, people, base, adv, unc, chron, out, era, hn=None):
    return {"project_name": name, "programme": programme, "field_science_technology": field, "dates": dates,
            "people": people, "baseline_facts": base, "advance_facts": adv, "uncertainties": unc,
            "work_chronology": chron, "outcome_and_boundary": out, "era_notes": era,
            "writer_only_plant": None, "writer_only_hard_negative": hn}
KEEP = "KEEPSAKE: preservation and shelf life - Ferngrove's food microbiology programme (2016-2022) removing chemical preservatives and building shelf-life models for reformulated products"
CIRC = "CIRCLE: recyclable mono-material packaging - programme (from 2021) replacing multi-polymer and metallised laminates with recyclable mono-material and fibre structures, driven by the Plastic Packaging Tax and extended producer responsibility"
OFORI = "Dr Grace Ofori, Head of Food Safety & Microbiology, PhD Food Microbiology, FIFST (competent professional, project lead)"
STRUAN = "Dr Hamish Struan, Principal Microbiologist, PhD Predictive Microbiology (competent professional)"
PENH = "Dr Lucy Penhallow, Sensory Science Manager, PhD Sensory Science (competent professional)"
RAMAN = "Dr Anjali Raman, Head of Sweetness & Flavour Science, PhD Flavour Chemistry (competent professional)"
PRYCE = "Dr Owen Pryce, Head of Packaging Technology, PhD Polymer Engineering, CEng FIMMM (competent professional)"
VARGA_P = "Dr Helena Varga, Principal Packaging Scientist, PhD Polymer Science (competent professional)"
VARGA_H = "Dr Helena Varga, Head of Packaging Technology, PhD Polymer Science (competent professional, programme lead)"
HAV = "Tom Haverley, Principal Polymer Engineer, MEng, CEng MIMMM (competent professional)"
MORROW = "Dr Sian Morrow, Senior Packaging Technologist (fibre-based packaging), PhD Paper Science (competent professional)"
NADIA = "Dr Nadia Ferreira-Holt, Head of Home Care R&D, PhD Enzyme Biochemistry, MRSC (competent professional)"
