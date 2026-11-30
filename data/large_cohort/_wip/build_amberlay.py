import json, sys

OUT = "/var/web/r_and_d/data/large_cohort/companies/amberlay/bible.json"

financials = {
    "2016": (2_710_000_000, 6400, 920, 241_000_000),
    "2017": (2_840_000_000, 6550, 940, 118_000_000),
    "2018": (2_970_000_000, 6700, 960, 262_000_000),
    "2019": (3_120_000_000, 6900, 1010, 289_000_000),
    "2020": (3_050_000_000, 6750, 1060, 371_000_000),
    "2021": (3_260_000_000, 7100, 1190, 318_000_000),
    "2022": (3_410_000_000, 7250, 1160, 96_000_000),
    "2023": (3_880_000_000, 7400, 1190, 207_000_000),
    "2024": (4_310_000_000, 7600, 1240, 402_000_000),
    "2025": (4_620_000_000, 7800, 1330, 436_000_000),
}

people = [
    ("P01", "Fiona Castellane", "Group Chief Executive", "BA Economics, FCII", 2016, 2020, False),
    ("P02", "Marcus Ilesworth", "CEO Personal Lines (2016-20); Group Chief Executive (2021-25)", "MA Mathematics, FIA", 2016, 2025, False),
    ("P03", "Dr Helena Strand", "Chief Data & Analytics Officer", "PhD Statistics, MSc Operational Research", 2016, 2022, True),
    ("P04", "Dr Tobias Rennick", "Chief Technology Officer", "PhD Distributed Systems, CEng", 2016, 2023, True),
    ("P05", "Dr Anjali Mercer-Doyle", "Chief AI Officer", "PhD Machine Learning; ex-research scientist at a hyperscale cloud provider", 2023, 2025, True),
    ("P06", "Dr Owen Prendergast", "Head of Telematics Science (TRAX lead)", "PhD Signal Processing, MEng Electronic Engineering", 2016, 2019, True),
    ("P07", "Dr Lucia Fenwright", "Principal Data Scientist, telematics (CrashSense lead); later LANTERN modelling lead", "PhD Biomechanics / inertial sensing, MSc Machine Learning", 2016, 2024, True),
    ("P08", "Kwame Adebayo-Ross", "Distributed Systems Lead (LEDGER); HALCYON platform lead", "MSc Distributed Computing, BSc Computer Science", 2016, 2021, True),
    ("P09", "Dr Rhiannon Talbot", "Head of Pricing Science (HALCYON lead)", "PhD Statistical Learning, FIA", 2017, 2022, True),
    ("P10", "Dr Sebastian Moorcroft", "Head of Catastrophe & Geospatial Modelling (TERRA lead)", "PhD Hydrology / hydraulic modelling", 2016, 2022, True),
    ("P11", "Dr Mei-Lin Achterberg", "Head of Counter-Fraud Analytics (SENTINEL lead)", "PhD Graph Algorithms, MSc Computer Science", 2017, 2022, True),
    ("P12", "Dr Ravi Kalsi", "Head of Computer Vision (LANTERN lead); technical lead Amberlay Edge", "PhD Computer Vision, MEng", 2019, 2025, True),
    ("P13", "Dr Elspeth Quayle", "NLP Lead (VERITAS); Technical Lead, COPILOT", "PhD Computational Linguistics", 2018, 2025, True),
    ("P14", "Joaquim Ferreira-Lund", "Privacy Engineering Lead (ATLAS)", "MSc Applied Cryptography, CISSP", 2018, 2021, True),
    ("P15", "Dr Hannah Okafor-Wilde", "Head of Applied AI Research (fine-tuning, evaluation)", "PhD Natural Language Processing", 2023, 2025, True),
    ("P16", "Gareth Llewellyn-Price", "Managing Director, Amberlay Edge (partner solutions)", "MBA, ACII", 2024, 2025, False),
    ("P17", "Simon Haverleigh", "Group Head of Tax", "CTA, ACA", 2016, 2020, False),
    ("P18", "Charlotte Vane", "Group Head of Tax", "CTA, ACA", 2021, 2025, False),
    ("P19", "Dominic Rees-Hartley", "R&D Tax Manager", "ACA, CTA (2019)", 2016, 2025, False),
    ("P20", "Philippa Grange", "Group Chief Financial Officer", "ACA, MA Natural Sciences", 2016, 2021, False),
    ("P21", "Nikhil Bhattacharya", "Group Chief Financial Officer", "ACA, BSc Economics", 2022, 2025, False),
    ("P22", "Dr Adaeze Nwosu", "Head of MLOps & ML Platform", "PhD High-Performance Computing", 2021, 2025, True),
    ("P23", "Callum Strachan", "Senior Data Engineer, streaming platforms (TRAX ingestion; HALCYON feature store)", "MSc Computer Science", 2016, 2023, True),
    ("P24", "Dr Ingrid Solvang", "Principal Research Scientist, graph and fraud ML", "PhD Machine Learning", 2019, 2025, True),
    ("P25", "Jonathan Askew", "Varden R&D Solutions LLP engagement partner (external)", "ACA", 2016, 2020, False),
    ("P26", "Tamsin Holloway", "Varden R&D Solutions LLP engagement partner (external)", "CTA", 2021, 2025, False),
]

programmes = [
    ("AMB-P01", "TRAX", "Telematics sensing and driver-risk inference from smartphone and black-box data",
     "Computer science: signal processing and machine learning on inertial/GNSS sensor data", 2016, 2019, "P06",
     "Inferring driving behaviour, driver identity and crash events from noisy low-rate GNSS and inertial data, and linking trip features to claim frequency. Ends 2019 after the CrashSense smartphone crash-severity work is abandoned."),
    ("AMB-P02", "LEDGER", "Permissioned distributed ledgers for inter-insurer settlement and parametric cover",
     "Computer science: distributed systems and applied cryptography", 2016, 2018, "P08",
     "Consortium ledger for motor subrogation netting and smart-contract parametric covers; throughput and confidentiality targets met in a 2018 pilot, R&D closed Q3 2018 when the consortium did not proceed."),
    ("AMB-P03", "HALCYON", "Real-time big-data pricing engine",
     "Computer science: low-latency large-scale ML systems; statistical learning", 2017, 2021, "P09",
     "Scoring large ensemble pricing models over thousands of rating factors within aggregator latency budgets, streaming feature computation, monotone-constrained interpretable boosting and proxy-discrimination detection. Ends 2021."),
    ("AMB-P04", "TERRA", "Property-level geospatial peril modelling",
     "Earth sciences / computational hydrology; remote sensing", 2016, 2022, "P10",
     "Property-level flood depth from LiDAR with hydraulic surrogates, subsidence from InSAR ground motion, and climate-conditioned scenarios. Ends 2022."),
    ("AMB-P05", "SENTINEL", "Network analytics for organised claims and application fraud",
     "Computer science: graph algorithms, entity resolution, graph machine learning", 2017, 2022, "P11",
     "Entity resolution over tens of millions of noisy records, ring detection in dynamic claim graphs, ghost-broking detection and graph neural network scoring. Ends 2022."),
    ("AMB-P06", "VERITAS", "Document intelligence for claims and underwriting",
     "Computer science: natural language processing and document layout analysis", 2018, 2022, "P13",
     "Information extraction from medical and engineer reports, scanned/handwritten forms, and domain-adapted transformer pretraining; its models become the baseline for COPILOT. Ends 2022."),
    ("AMB-P07", "ATLAS", "Privacy-preserving data engineering",
     "Computer science: privacy engineering, differential privacy, generative models", 2018, 2021, "P14",
     "GDPR-driven pseudonymisation and differential privacy that preserve pricing-model utility, erasure propagation through analytical stores, and GAN-based synthetic data. Ends 2021."),
    ("AMB-P08", "LANTERN", "Computer-vision claims automation",
     "Computer science: computer vision and deep learning", 2019, 2024, "P12",
     "Vehicle and home damage segmentation, repair-cost and total-loss estimation from customer photos, on-device capture guidance, straight-through settlement decisioning, multi-view 3D and video assessment. Core of the 2021 claims automation programme. Ends 2024."),
    ("AMB-P09", "COPILOT", "LLM underwriting and claims copilots",
     "Computer science: natural language processing, large language models, ML evaluation", 2023, 2025, "P13",
     "Retrieval, extraction and decision support for claims handlers and commercial underwriters; evaluation harness for regulated outputs; domain fine-tuning; calibrated abstention; agentic claims orchestration. Includes some business-as-usual vendor-LLM integrations presented as R&D."),
    ("AMB-P10", "EDGE", "Amberlay Edge partner solutions",
     "Computer science: machine learning, transfer learning", 2024, 2025, "P12",
     "B2B arm licensing Amberlay's claims models to other insurers: multi-tenant model adaptation research (Amberlay-directed) and, in 2025, a development contract for Ellsworth Mutual."),
]

# project registry: id -> (name, programme)
R = {}
def reg(pid, name, prog):
    R[pid] = (name, prog)

# 2016-origin
reg("AMB-2016-001", "TRAX trip segmentation and driver identification", "AMB-P01")
reg("AMB-2016-002", "TRAX black-box event reconstruction", "AMB-P01")
reg("AMB-2016-003", "TRAX claims-linked driver risk score", "AMB-P01")
reg("AMB-2016-004", "LEDGER inter-insurer subrogation settlement ledger", "AMB-P02")
reg("AMB-2016-005", "LEDGER parametric weather micro-cover smart contracts", "AMB-P02")
reg("AMB-2016-006", "TERRA property-level flood depth model", "AMB-P04")
reg("AMB-2016-007", "TRAX high-frequency sensor ingestion pipeline", "AMB-P01")
reg("AMB-2016-008", "TRAX low-power trip detection on smartphones", "AMB-P01")
reg("AMB-2016-009", "In-memory quote rating prototype", None)
reg("AMB-2016-010", "IoT escape-of-water leak sensing pilot", None)
reg("AMB-2016-011", "Registration plate capture in the mobile app", None)
reg("AMB-2016-012", "FNOL chatbot intent classification", None)
reg("AMB-2016-013", "TERRA rural address geocoding accuracy", "AMB-P04")
reg("AMB-2016-014", "Claim-note text mining for fraud indicators", None)
reg("AMB-2016-015", "TRAX GNSS urban-canyon correction", "AMB-P01")
reg("AMB-2016-016", "Distributed bootstrap stochastic reserving", None)
reg("AMB-2016-017", "Voice biometrics feasibility for contact-centre authentication", None)
reg("AMB-2016-018", "LEDGER shared identity attestations", "AMB-P02")
reg("AMB-2016-019", "Drone imagery for commercial property surveys", None)
reg("AMB-2016-020", "Weather-driven claims surge forecasting", None)
reg("AMB-2016-021", "VR hazard-perception module for young drivers", None)
reg("AMB-2016-022", "Smart-home sensor fusion for theft risk", None)
reg("AMB-2016-023", "Commercial property risk from open geodata", None)
reg("AMB-2016-024", "Image quality assessment for uploaded documents", None)
# 2017
reg("AMB-2017-001", "HALCYON real-time pricing engine core", "AMB-P03")
reg("AMB-2017-002", "TERRA subsidence prediction from InSAR", "AMB-P04")
reg("AMB-2017-003", "SENTINEL entity resolution at scale", "AMB-P05")
reg("AMB-2017-004", "SENTINEL fraud-ring detection in dynamic claim graphs", "AMB-P05")
reg("AMB-2017-005", "HALCYON distributed gradient-boosting training", "AMB-P03")
reg("AMB-2017-006", "Burst-pipe freeze peril model", None)
reg("AMB-2017-007", "Early large-loss bodily injury severity prediction", None)
reg("AMB-2017-008", "Stolen-vehicle trajectory prediction", None)
reg("AMB-2017-009", "AR home contents inventory capture", None)
reg("AMB-2017-010", "Contact-centre call-reason classification from speech", None)
reg("AMB-2017-011", "TRAX adaptation to HGV fleet telematics", "AMB-P01")
reg("AMB-2017-012", "Cyber risk scoring from external scan data", None)
# 2018
reg("AMB-2018-001", "TRAX CrashSense smartphone crash-severity estimation", "AMB-P01")
reg("AMB-2018-002", "HALCYON streaming feature store", "AMB-P03")
reg("AMB-2018-003", "HALCYON monotone-constrained interpretable boosting", "AMB-P03")
reg("AMB-2018-004", "VERITAS medical-report information extraction", "AMB-P06")
reg("AMB-2018-005", "ATLAS utility-preserving pseudonymisation for pricing data", "AMB-P07")
reg("AMB-2018-006", "Vehicle valuation from open listings data", None)
reg("AMB-2018-007", "Hail damage peril model", None)
reg("AMB-2018-008", "Chatbot slot-filling for mid-term adjustments", None)
reg("AMB-2018-009", "TERRA roof type and building footprint from aerial imagery", "AMB-P04")
reg("AMB-2018-010", "Edge dashcam incident detection feasibility", None)
reg("AMB-2018-011", "ATLAS right-to-erasure propagation across analytical stores", "AMB-P07")
reg("AMB-2018-012", "Claim-level reserving with gradient boosting", None)
reg("AMB-2018-013", "Vehicle make and model recognition from photos", None)
reg("AMB-2018-014", "Fire-risk signals from commercial survey reports", None)
reg("AMB-2018-015", "Odometer reading verification from photographs", None)
# 2019
reg("AMB-2019-001", "SENTINEL ghost-broking application fraud detection", "AMB-P05")
reg("AMB-2019-002", "VERITAS scanned and handwritten claim form understanding", "AMB-P06")
reg("AMB-2019-003", "ATLAS GAN-based synthetic policy and claims data", "AMB-P07")
reg("AMB-2019-004", "LANTERN vehicle damage segmentation", "AMB-P08")
reg("AMB-2019-005", "Complaint root-cause classification with transfer learning", None)
reg("AMB-2019-006", "EV repair-cost risk factors", None)
reg("AMB-2019-007", "Smart-meter water-flow anomaly detection", None)
reg("AMB-2019-008", "Hail swath reconstruction from weather radar", None)
reg("AMB-2019-009", "Pricing model drift detection", None)
reg("AMB-2019-010", "Speech-to-text for FNOL calls across regional accents", None)
reg("AMB-2019-011", "Explainable decline reasons for underwriting", None)
# 2020
reg("AMB-2020-001", "HALCYON proxy-discrimination detection", "AMB-P03")
reg("AMB-2020-002", "TERRA climate-conditioned flood and subsidence scenarios", "AMB-P04")
reg("AMB-2020-003", "SENTINEL graph neural network fraud scoring", "AMB-P05")
reg("AMB-2020-004", "VERITAS domain-adapted transformer pretraining", "AMB-P06")
reg("AMB-2020-005", "LANTERN repair-cost estimation from images", "AMB-P08")
reg("AMB-2020-006", "Bandwidth-adaptive remote video inspection", None)
reg("AMB-2020-007", "COVID mileage-shift risk recalibration", None)
reg("AMB-2020-008", "Speech analytics on low-bitrate home-working audio", None)
reg("AMB-2020-009", "Deterministic model replay for pricing audit", None)
reg("AMB-2020-010", "EV battery damage assessment", None)
reg("AMB-2020-011", "Altered PDF invoice detection", None)
reg("AMB-2020-012", "Geocoding free-text loss locations", None)
# 2021
reg("AMB-2021-002", "VERITAS liability narrative extraction for automated decisions", "AMB-P06")
reg("AMB-2021-003", "LANTERN total-loss determination", "AMB-P08")
reg("AMB-2021-004", "LANTERN on-device guided photo capture", "AMB-P08")
reg("AMB-2021-005", "LANTERN straight-through settlement decisioning", "AMB-P08")
reg("AMB-2021-006", "LANTERN windscreen and glass claims", "AMB-P08")
reg("AMB-2021-007", "LANTERN manipulated and reused image detection", "AMB-P08")
reg("AMB-2021-008", "GPU cluster scheduling for vision training", None)
reg("AMB-2021-009", "Flood event footprint from crowd-sourced images", None)
reg("AMB-2021-010", "Streaming voice FNOL intent recognition", None)
reg("AMB-2021-011", "Liability prediction from accident circumstance text", None)
reg("AMB-2021-012", "Keyless relay-theft detection from vehicle data", None)
reg("AMB-2021-013", "Home escape-of-water photo triage feasibility", None)
reg("AMB-2021-014", "Thermal imagery for electrical fire risk", None)
# 2022
reg("AMB-2022-001", "LANTERN home damage assessment", "AMB-P08")
reg("AMB-2022-002", "LANTERN national-scale inference and drift monitoring", "AMB-P08")
reg("AMB-2022-003", "LANTERN multi-view 3D damage reconstruction", "AMB-P08")
reg("AMB-2022-004", "Transformer call summarisation feasibility", None)
reg("AMB-2022-005", "Reproducible training lineage for regulated models", None)
reg("AMB-2022-006", "EV battery damage from images", None)
reg("AMB-2022-007", "Synthetic augmentation for rare damage types", None)
reg("AMB-2022-008", "TERRA rapid subsidence triage from satellite soil moisture", "AMB-P04")
reg("AMB-2022-009", "Commercial submission extraction (pre-LLM)", None)
reg("AMB-2022-010", "Customer vulnerability cue detection in calls", None)
reg("AMB-2022-011", "Federated learning with the repairer network", None)
reg("AMB-2022-012", "Synthetic voice detection in the contact centre", None)
reg("AMB-2022-013", "Weather-conditioned motor claims frequency nowcast", None)
reg("AMB-2022-014", "Graph-based repairer leakage detection", None)
# 2023
reg("AMB-2023-001", "LANTERN video walk-around damage assessment", "AMB-P08")
reg("AMB-2023-002", "COPILOT claims handler copilot", "AMB-P09")
reg("AMB-2023-003", "COPILOT commercial underwriting submission copilot", "AMB-P09")
reg("AMB-2023-004", "COPILOT Broker Assist", "AMB-P09")
reg("AMB-2023-005", "COPILOT evaluation harness for regulated outputs", "AMB-P09")
reg("AMB-2023-006", "COPILOT policy-wording retrieval", "AMB-P09")
reg("AMB-2023-007", "Transformer ASR for vulnerability cues", None)
reg("AMB-2023-008", "Synthetic claim narratives for fraud model training", None)
reg("AMB-2023-009", "Detection of AI-generated damage photographs", None)
reg("AMB-2023-010", "EV repair-time prediction", None)
reg("AMB-2023-011", "Neural pricing model feasibility", None)
reg("AMB-2023-012", "Sub-hourly pluvial flood nowcasting", None)
reg("AMB-2023-013", "Forged medical document detection", None)
reg("AMB-2023-014", "Roof condition from aerial imagery for commercial property", None)
reg("AMB-2023-015", "Connected-car OEM data normalisation", None)
reg("AMB-2023-017", "Liability apportionment model for subrogation", None)
reg("AMB-2023-018", "Acoustic leak signatures for escape of water", None)
reg("AMB-2023-019", "Explainability for gradient-boosted reserving", None)
reg("AMB-2023-020", "Cost-aware GPU training scheduler", None)
# 2024
reg("AMB-2024-001", "COPILOT Amberlay domain LLM fine-tuning", "AMB-P09")
reg("AMB-2024-002", "COPILOT Contact Centre Copilot", "AMB-P09")
reg("AMB-2024-003", "EDGE multi-tenant model adaptation for partner insurers", "AMB-P10")
reg("AMB-2024-004", "Agentic subrogation recovery feasibility", None)
reg("AMB-2024-006", "Medical report extraction with small on-premises LLMs", None)
reg("AMB-2024-007", "Inference cost reduction for the claims copilot", "AMB-P09")
reg("AMB-2024-009", "Post-crash EV battery risk", None)
reg("AMB-2024-010", "Synthetic voice fraud detection v2", None)
reg("AMB-2024-012", "LLM red-teaming for Consumer Duty outputs", None)
reg("AMB-2024-015", "Knowledge graph of policy wordings", None)
reg("AMB-2024-016", "Welsh-language claims copilot", None)
reg("AMB-2024-017", "Subsidence ground-motion revisited with new InSAR products", None)
# 2025
reg("AMB-2025-001", "COPILOT agentic claims orchestration", "AMB-P09")
reg("AMB-2025-002", "COPILOT calibrated abstention for underwriting referrals", "AMB-P09")
reg("AMB-2025-003", "EDGE Ellsworth Mutual claims triage engine", "AMB-P10")
reg("AMB-2025-004", "COPILOT multimodal image-text damage assessment", "AMB-P09")
reg("AMB-2025-005", "On-device small language model for field surveyors", None)
reg("AMB-2025-006", "AI-generated document fraud detection", None)
reg("AMB-2025-007", "KV-cache sharing across claim sessions", "AMB-P09")
reg("AMB-2025-008", "Tool-use guardrail verification for agents", None)
reg("AMB-2025-009", "Neural surrogate for national pluvial flood modelling", None)
reg("AMB-2025-011", "Real-time vulnerable-customer detection", None)
reg("AMB-2025-012", "EV battery state-of-health from diagnostics", None)
reg("AMB-2025-013", "Privacy-preserving synthetic data for LLM fine-tuning", None)
reg("AMB-2025-014", "Version-aware retrieval over historical policy wordings", None)
reg("AMB-2025-015", "Subsidence 2050 projections with InSAR and ML", None)
reg("AMB-2025-016", "Smartphone crash detection revisited", None)
reg("AMB-2025-017", "Distilled models for the broker portal", None)
reg("AMB-2025-018", "Low-latency quote explanation generation", None)

Y = {}
def p(fy, pid, w, st, s, plant=None, hn=None):
    name, prog = R[pid]
    Y.setdefault(str(fy), []).append({"project_id": pid, "name": name, "programme_id": prog, "weight": w,
        "status": st, "summary": s, "plant": plant, "hard_negative": hn})

exec(open(sys.argv[1]).read())

data = {
    "slug": "amberlay",
    "hq": "Calderbridge, ZZ59 7RW",
    "financials": {k: {"turnover_gbp": v[0], "headcount": v[1], "rd_headcount": v[2], "profit_before_tax_gbp": v[3]} for k, v in financials.items()},
    "people": [{"id": a, "name": b, "role": c, "qualifications": d, "from_fy": e, "to_fy": f, "competent_professional": g} for a, b, c, d, e, f, g in people],
    "programmes": [{"id": a, "name": b, "technology": c, "field": d, "start_fy": e, "end_fy": f, "lead_person": g, "summary": h} for a, b, c, d, e, f, g, h in programmes],
    "projects_by_year": Y,
}
import os
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(data, open(OUT, "w"), indent=1, ensure_ascii=False)
print("written")
