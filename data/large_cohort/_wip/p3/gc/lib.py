import json, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def W(fy, pid, overview, aif=None):
    d = f"{S}/frags/{fy}"; os.makedirs(d, exist_ok=True)
    if aif is not None:
        aif.setdefault("writer_only_plant", None); aif.setdefault("writer_only_hard_negative", None)
        aif["uncertainties"] = [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in aif["uncertainties"]]
        aif["work_chronology"] = [{"date": a, "activity": b, "result": c} for a, b, c in aif["work_chronology"]]
        order = ["project_name","programme","field_science_technology","dates","people","baseline_facts","advance_facts","uncertainties","work_chronology","outcome_and_boundary","era_notes","writer_only_plant","writer_only_hard_negative"]
        aif = {k: aif[k] for k in order}
    json.dump({"overview": overview, "aif_brief": aif}, open(f"{d}/{pid}.json", "w"), indent=1, ensure_ascii=False)
CW = "CLEANWAVE (FCB-P08) - Ferngrove Home's formulation R&D programme for Tidemark and Larkspur"
LF = "LIGHTFRAME (FCB-P01) - group packaging lightweighting programme under the 2015 'Lighter Footprint' commitments"
