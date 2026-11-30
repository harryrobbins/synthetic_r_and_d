import json, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def U(u, w): return {"uncertainty": u, "why_not_readily_deducible": w}
def C(d, a, r): return {"date": d, "activity": a, "result": r}
def write(fy, pid, overview, aif=None):
    os.makedirs(f"{S}/frags/{fy}", exist_ok=True)
    if aif is not None:
        aif.setdefault("writer_only_plant", None); aif.setdefault("writer_only_hard_negative", None)
    json.dump({"overview": overview, "aif_brief": aif}, open(f"{S}/frags/{fy}/{pid}.json", "w"), indent=1, ensure_ascii=False)
THERMA = "FCB-P06 THERMA: process engineering and decarbonisation - "
FORE = "FCB-P09 FORESIGHT: AI for demand and process - "
