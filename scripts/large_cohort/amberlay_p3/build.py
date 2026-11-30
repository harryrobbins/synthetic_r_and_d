"""Phase 3 builder for Amberlay: python3 build.py 2016 [2017 ...]  (reads y<fy>.py here, writes companies/amberlay/<fy>/brief.json)."""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/var/web/r_and_d/data/large_cohort"
spec = json.load(open(f"{ROOT}/spec.json"))
C = [c for c in spec["companies"] if c["slug"] == "amberlay"][0]
SPEC = {y["fy"]: y for y in C["years"]}

PEOPLE = {
 "PRE": "Dr Owen Prendergast, Head of Telematics Science, PhD Signal Processing (competent professional)",
 "FEN": "Dr Lucia Fenwright, Principal Data Scientist, PhD inertial sensing, MSc Machine Learning (competent professional)",
 "STR": "Callum Strachan, Senior Data Engineer, MSc Computer Science (competent professional)",
 "KWA": "Kwame Adebayo-Ross, Distributed Systems Lead, MSc Distributed Computing (competent professional)",
 "MOO": "Dr Sebastian Moorcroft, Head of Catastrophe & Geospatial Modelling, PhD Hydrology (competent professional)",
 "TAL": "Dr Rhiannon Talbot, Head of Pricing Science, PhD Statistical Learning, FIA (competent professional)",
 "HAR": "Dr Mei-Lin Hartigan, Head of Counter-Fraud Analytics, PhD Graph Algorithms (competent professional)",
 "SOL": "Dr Ingrid Solvang, Principal Research Scientist, graph and fraud ML, PhD Machine Learning (competent professional)",
 "QUA": "Dr Elspeth Quayle, NLP Lead, PhD Computational Linguistics (competent professional)",
 "QUA2": "Dr Elspeth Quayle, Technical Lead COPILOT, PhD Computational Linguistics (competent professional)",
 "FER": "Joaquim Ferreira-Lund, Privacy Engineering Lead, MSc Applied Cryptography (competent professional)",
 "KAL": "Dr Ravi Kalsi, Head of Computer Vision, PhD Computer Vision (competent professional)",
 "NWO": "Dr Adaeze Nwosu, Head of MLOps & ML Platform, PhD High-Performance Computing (competent professional)",
 "OKA": "Dr Hannah Okafor-Wilde, Head of Applied AI Research, PhD Natural Language Processing (competent professional)",
 "MER": "Dr Anjali Mercer-Doyle, Chief AI Officer, PhD Machine Learning (competent professional)",
 "REN": "Dr Tobias Rennick, Chief Technology Officer, PhD Distributed Systems, CEng (competent professional)",
 "VAS": "Dr Helena Vasquez-Ridley, Chief Data & Analytics Officer, PhD Statistics (competent professional)",
 "PRY": "Gareth Pryderi-Price, Managing Director, Amberlay Edge (commercial owner)",
 "DPT": "Digital product team (product owner and squad engineers)",
}
PROG = {
 "AMB-P01": "TRAX: Amberlay's telematics sensing and driver-risk inference programme (2016-2019) for the Roadmark young-driver product",
 "AMB-P02": "LEDGER: permissioned distributed-ledger research for inter-insurer settlement and parametric cover (2016-2018)",
 "AMB-P03": "SOLSTICE: real-time big-data pricing engine programme (2017-2021)",
 "AMB-P04": "TERRA: property-level geospatial peril modelling (flood, subsidence, climate) (2016-2022)",
 "AMB-P05": "TRIPLOCK: network analytics for organised claims and application fraud (2017-2022)",
 "AMB-P06": "VERITAS: document intelligence for claims and underwriting documents (2018-2022)",
 "AMB-P07": "ATLAS: privacy-preserving data engineering (2018-2021)",
 "AMB-P08": "PRISMATIC: computer-vision claims automation from customer photographs (2019-2024)",
 "AMB-P09": "COPILOT: language-model copilots for claims handlers and commercial underwriters (2023-2025)",
 "AMB-P10": "EDGE: Amberlay Edge partner solutions, adapting Amberlay's claims models for other insurers (2024-2025)",
 None: "Stand-alone project outside the long-running programmes",
}
ERA = {
 2016: "Use: big data, Hadoop/Spark, machine learning, gradient boosting, random forests, early deep learning (CNNs, LSTMs), smartphone sensors, IoT, permissioned blockchain/distributed ledger, smart contracts. GDPR is adopted but not yet applying. Avoid: transformers, BERT, LLM, generative AI, MLOps, Kubernetes, COVID, cloud-native.",
 2017: "Use: big data, Spark, gradient boosting, deep learning (CNNs, LSTMs), IoT, distributed ledgers, InSAR. GDPR applies from May 2018 (forthcoming). Avoid: transformers, BERT, LLM, generative AI, MLOps, COVID, foundation models.",
 2018: "Use: GDPR (in force from 25 May 2018), CNNs, LSTMs, BiLSTM-CRF, edge computing, streaming (Kafka-style) platforms, gradient boosting. Avoid: BERT and transformers (not yet used in practice here), LLM, generative AI, COVID, foundation models.",
 2019: "Use: CNNs, instance segmentation (Mask R-CNN-style), contextual language models such as BERT (published late 2018), MLOps, GANs, edge computing, GDPR. Avoid: LLM, GPT-3, generative AI, foundation models, COVID (first case reports came only at the very end of 2019).",
 2020: "Use: COVID-19 and lockdown context, transformers, BERT-style pretraining, graph neural networks, Kubernetes, MLOps, remote operations. Avoid: LLM, generative AI, foundation models, ChatGPT, diffusion models, copilots, agentic AI.",
 2021: "Use: transformers, long-document encoders, temporal graph networks, quantisation-aware training, MLOps, Kubernetes, climate stress testing. Avoid: LLM, generative AI, foundation models, ChatGPT, diffusion models, copilots, agentic AI.",
 2022: "Use: transformers, MLOps, foundation models (as a research term), diffusion models (from mid-2022), copula calibration, cloud GPU. Avoid: ChatGPT (public only from 30 Nov 2022), GenAI, copilots, LLM-based assistants, agentic AI, RAG products.",
 2023: "Use: large language models (hosted, from 'a leading foundation-model provider' - never name vendors or products), retrieval-augmented generation, vector databases, prompt engineering, LLM-as-judge, generative AI, diffusion and image-generation models. Avoid: agentic AI, AI agents, naming real vendors, models or products.",
 2024: "Use: LLMs, open-weight models, fine-tuning, LoRA, quantisation, speculative decoding, retrieval-augmented generation, LLM-as-judge, agentic workflows (new in 2024), the data and cloud cost category. Avoid: naming real vendors, models or products.",
 2025: "Use: LLMs, open-weight models, agents and tool use, conformal prediction, multimodal models, KV-cache, merged R&D scheme. Avoid: naming real vendors, models or products.",
}
STAT = {"new": "This is the project's first year in the claim.", "continuing": "The project continues into the following year.", "final": "This is the project's final year in the claim, and later work is excluded."}
META = re.compile(r"\b(synthetic|fictional|fictitious|test data|planted|overclaim\w*|ineligible|questionable)\b", re.I)

def wc(s): return len(re.findall(r"\b\w[\w'-]*\b", s))

def build(fy):
    S = SPEC[fy]
    ns = {}
    exec(open(f"{HERE}/y{fy}.py").read(), ns)
    D = ns["D"]
    top = S["top20_projects"]
    pv = {t["project_id"]: t for t in top}
    aif, errs = [], []
    for a in D["aif"]:
        t = pv[a["pid"]]
        if not t["detailed_aif"]: errs.append(f"{a['pid']} not detailed")
        b = {
            "rank": t["rank"], "project_id": t["project_id"], "project_name": t["name"], "value": t["value"],
            "programme": PROG[t["programme_id"]],
            "field_science_technology": a["field"], "dates": a["dates"],
            "people": [PEOPLE.get(x, x) for x in a["people"]],
            "baseline_facts": a["base"], "advance_facts": a["adv"],
            "uncertainties": [{"uncertainty": u, "why_not_readily_deducible": w} for u, w in a["unc"]],
            "work_chronology": [{"date": d, "activity": x, "result": r} for d, x, r in a["chron"]],
            "outcome_and_boundary": a["out"],
            "era_notes": ERA[fy] + (" " + a["era"] if a.get("era") else ""),
            "writer_only_plant": a.get("plant"), "writer_only_hard_negative": a.get("hn"),
        }
        for k, lo, hi in [("baseline_facts", 5, 8), ("advance_facts", 3, 6), ("uncertainties", 3, 5), ("work_chronology", 5, 9), ("outcome_and_boundary", 3, 5)]:
            if not lo <= len(b[k]) <= hi: errs.append(f"{a['pid']} {k}={len(b[k])}")
        if wc(a["field"]) > 35: errs.append(f"{a['pid']} field too long")
        if bool(t["plant"]) != bool(b["writer_only_plant"]): errs.append(f"{a['pid']} plant mismatch")
        if bool(t["hard_negative"]) != bool(b["writer_only_hard_negative"]): errs.append(f"{a['pid']} hn mismatch")
        facts = json.dumps({k: b[k] for k in ("baseline_facts", "advance_facts", "uncertainties", "work_chronology", "outcome_and_boundary", "field_science_technology")})
        if META.search(facts): errs.append(f"{a['pid']} meta word: {META.search(facts).group(0)}")
        aif.append(b)
    aif.sort(key=lambda x: x["rank"])
    if [x["rank"] for x in aif] != list(range(1, 11)): errs.append("aif ranks " + str([x["rank"] for x in aif]))
    ovs = []
    amap = {a["project_id"]: a for a in aif}
    for t in top:
        pid = t["project_id"]
        if pid in D.get("ovx", {}):
            o = t["summary"] + " " + D["ovx"][pid] + " Programme: " + PROG[t["programme_id"]] + ". " + STAT[t["status"]] + f" By qualifying expenditure it ranks {t['rank']} of the top 20 in FY{fy}, so it is summarised here and not described in detail in the AIF."
        elif pid in amap:
            a = amap[pid]
            o = t["summary"] + " This year: " + " ".join(a["outcome_and_boundary"][:3])
            base_o, k = o, 0
            while wc(o) < 110 and k < len(a["work_chronology"]):
                k += 1
                o = base_o + "".join(f" {c['date']}: {c['result'].rstrip('.')}." for c in a["work_chronology"][-k:])
            if wc(o) < 100: o += " Programme: " + PROG[t["programme_id"]] + "."
            if wc(o) < 100: o += " " + STAT[t["status"]] + f" It ranks {t['rank']} of 20 by qualifying expenditure in FY{fy} and is described in detail in the AIF."
            while wc(o) > 200:
                o = o[:o.rstrip('.').rfind('. ') + 1]
        else:
            errs.append(f"no overview for {pid}"); o = ""
        if not 100 <= wc(o) <= 200: errs.append(f"overview {pid} {wc(o)} words")
        ovs.append({"rank": t["rank"], "project_id": pid, "name": t["name"], "value": t["value"],
                    "programme_id": t["programme_id"], "overview": o})
    if not 150 <= wc(D["context"]) <= 250: errs.append(f"context {wc(D['context'])} words")
    if re.search(r"£\s?\d", json.dumps(aif)): errs.append("money in aif briefs")
    out = {"claim_id": S["claim_id"], "fy": fy, "period": f"{S['period_start']} to {S['period_end']}",
           "company_context": D["context"], "adviser": C["adviser_name"], "adviser_style": D["style"],
           "overviews": ovs, "aif_briefs": aif}
    os.makedirs(f"{ROOT}/companies/amberlay/{fy}", exist_ok=True)
    p = f"{ROOT}/companies/amberlay/{fy}/brief.json"
    json.dump(out, open(p, "w"), indent=1, ensure_ascii=False)
    json.load(open(p))
    print(fy, "OK" if not errs else "ERRORS", *errs, sep="\n  ")
    return not errs

if __name__ == "__main__":
    ok = all([build(int(a)) for a in sys.argv[1:]])
    sys.exit(0 if ok else 1)
