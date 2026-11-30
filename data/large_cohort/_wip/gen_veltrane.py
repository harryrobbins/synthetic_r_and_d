import json, collections

YEARS = list(range(2016, 2026))

PEOPLE = [
 ("P01","Dr Marguerite Okwuosa","Chief Scientific Officer (2016-2022); non-executive adviser (2023)","PhD Medicinal Chemistry; FRSC",2016,2023,True),
 ("P02","Dr Anselm Varga","Head of Small-Molecule Discovery (2016-2021); Chief Scientific Officer (2023-2025)","PhD Organic Chemistry",2016,2025,True),
 ("P03","Dr Priya Nandakumar","Head of Respiratory Research (2016-2020); SVP Translational Medicine (2021-2025)","MBBS, PhD Respiratory Physiology; MRCP",2016,2025,True),
 ("P04","Dr Callum Ferrier","Head of Formulation & Drug Delivery (THISTLEDOWN)","PhD Pharmaceutics",2016,2025,True),
 ("P05","Dr Esme Ravensworth","Head of Biologics Discovery (MERIDIAN) from 2018; SVP Biologics from 2022","PhD Protein Engineering",2018,2025,True),
 ("P06","Dr Tobias Lindqvist","Head of Bioprocess Sciences (KESTREL)","PhD Chemical Engineering; CEng",2016,2025,True),
 ("P07","Dr Yewande Akinbode","Head of Vaccine Sciences (SENTINEL)","PhD Immunology",2016,2024,True),
 ("P08","Dr Hamish Treloar","Head of Antiviral Research (ORIFLAMME)","PhD Virology",2019,2024,True),
 ("P09","Dr Lucia Marchetti","Head of Translational Biomarkers (LANTERN)","PhD Molecular Pathology",2018,2025,True),
 ("P10","Dr Gwilym Astbury","Head of Clinical Pharmacology & PK/PD modelling","PhD Pharmacokinetics",2016,2025,True),
 ("P11","Dr Saoirse Kinvara","Head of Analytical Sciences","PhD Analytical Chemistry",2016,2025,True),
 ("P12","Dr Rohan Deshmukh","Head of Computational Chemistry (2016-2023); Head of HALCYON (2024-2025)","PhD Computational Chemistry",2016,2025,True),
 ("P13","Dr Ines Calderon-Brett","Head of Clinical Data Science (ATRIUM)","PhD Biostatistics",2019,2025,True),
 ("P14","Dr Olumide Sankofa","Principal Scientist, ADC chemistry (COPPICE)","PhD Bioconjugate Chemistry",2021,2025,True),
 ("P15","Dr Freya Lindstrand","Principal Scientist, cell-line and expression engineering","PhD Cell Biology",2018,2025,True),
 ("P16","Dr Nikhil Barrantes","Principal Engineer, inhalation device and aerosol science","PhD Mechanical Engineering; CEng",2016,2025,True),
 ("P17","Dr Beatrix Oyelaran","Principal Scientist, predictive toxicology","PhD Toxicology; ERT",2016,2024,True),
 ("P18","Dr Stefan Ruddock","Head of Sterile Manufacturing Science","PhD Pharmaceutical Engineering",2016,2023,True),
 ("P19","Dr Wren Halloway","Principal Scientist, machine learning for molecular design","PhD Machine Learning",2022,2025,True),
 ("P20","Aled Pengelly","Group Chief Executive (2016-2022)","MA Economics",2016,2022,False),
 ("P21","Dr Marianne Dufresne","Group Chief Executive (2023-2025); previously President, Vaccines","PhD Biochemistry; MBA",2019,2025,False),
 ("P22","Rhiannon Teague","Group Finance Director","FCA",2016,2025,False),
 ("P23","Devesh Ramanathan","Head of Group Tax","CTA, ACA",2016,2025,False),
 ("P24","Orla Finnerty","R&D Tax and Incentives Manager","CTA",2017,2025,False),
 ("P25","Dr Jonathan Mbeki-Shaw","Head of R&D Finance and Project Costing","PhD Economics; CIMA",2016,2025,False),
 ("P26","Dr Carys Vellacott","Head of Regulatory Science","PhD Pharmacology; RAPS",2016,2025,False),
]

PROGRAMMES = [
 ("VEL-P01","ARDENT","Small-molecule oncology: kinase and signalling-pathway inhibitors","Medicinal chemistry; cancer pharmacology",2016,2021,"P02",
  "Veltrane's historic oncology franchise. Two lead series (FGFR-selective ARDENT-1 and allosteric MEK-pathway ARDENT-2) plus the discovery engine that fed them. ARDENT-1 reached market in 2021, after which the remaining R&D moved into MERIDIAN and COPPICE."),
 ("VEL-P02","CALDER","Inhaled respiratory therapeutics","Respiratory pharmacology; aerosol science",2016,2020,"P03",
  "Inhaled dual bronchodilator (CAL-204) and a follow-on inhaled anti-inflammatory. The franchise was the company's cash engine in 2016-18; discovery wound down in 2019 and the programme closed in 2020 when the follow-on was deprioritised."),
 ("VEL-P03","MERIDIAN","Antibody and bispecific protein therapeutics","Protein engineering; immunology",2018,2025,"P05",
  "The pivot from small molecules to biologics: a bispecific-format platform, the VLT-301 antibody and from 2023 a next-generation T-cell engager format. The platform work is the company's largest sustained R&D commitment after 2022."),
 ("VEL-P04","THISTLEDOWN","Formulation, delivery and device science","Pharmaceutics; mechanical engineering",2016,2025,"P04",
  "Cross-cutting delivery science: dry-powder inhalation, amorphous solid dispersions for poorly soluble candidates, high-concentration subcutaneous antibody formulations, and thermostable presentations."),
 ("VEL-P05","SENTINEL","Vaccines: adjuvanted protein subunit immunogens","Immunology; protein biochemistry",2016,2023,"P07",
  "A small adjuvant-chemistry research effort until 2019, then the company's 2020-22 pandemic programme (SENTINEL-19 candidate, clinical development and variant-adapted boosters). Closed in 2023 when demand collapsed."),
 ("VEL-P06","ORIFLAMME","Direct-acting oral antivirals","Virology; medicinal chemistry",2020,2023,"P08",
  "Oral antiviral discovery and development begun in 2020. The lead candidate's technological uncertainty was resolved in 2023; the programme's R&D boundary closed there and the remaining work was regulatory and commercial."),
 ("VEL-P07","KESTREL","Bioprocess and manufacturing science","Chemical and biochemical engineering",2016,2025,"P06",
  "Upstream expression and titre, perfusion-based process intensification, sterile fill-finish, continuous API steps and analytical control strategy. Scaled sharply in 2020-22 to support the vaccine, then refocused on antibody and ADC processes."),
 ("VEL-P08","LANTERN","Translational biomarkers and quantitative pathology","Molecular pathology; image analysis",2018,2025,"P09",
  "Assays, imaging analysis and biomarker panels that define patient populations and read out mechanism in oncology and respiratory trials. The image-analysis strand moved from classical feature engineering to convolutional models in 2019-21."),
 ("VEL-P09","HALCYON","Computational and machine-learning molecular design","Computational chemistry; machine learning",2024,2025,"P12",
  "Formed in 2024 from the computational chemistry group. Generative design of antibody and peptide sequences, property-prediction models trained on Veltrane's own assay corpus, and a closed-loop synthesise-test cycle."),
 ("VEL-P10","COPPICE","Antibody-drug conjugates","Bioconjugate chemistry; cancer pharmacology",2021,2025,"P14",
  "Linker-payload chemistry and conjugation process science, built on the MERIDIAN antibody platform and the KESTREL process group. Veltrane's main oncology growth programme after ARDENT-1's launch."),
 ("VEL-P11","ATRIUM","Clinical trial methodology and data science","Biostatistics; data engineering",2019,2025,"P13",
  "Adaptive trial design, trial data platforms, and from 2020 decentralised trial conduct methodology. Supports every therapeutic programme and is claimed as a qualifying indirect and methodological strand."),
]

# workstream: id -> (name, programme, summary, {fy: (weight, status)})
W = {}
def ws(wid, name, prog, summary, years):
    # years: list of (fy, weight)
    d = {}
    n = len(years)
    for i,(fy,wt) in enumerate(years):
        st = "new" if i==0 else ("final" if i==n-1 else "continuing")
        d[fy] = (wt, st)
    W[wid] = (name, prog, summary, d)

ws("VEL-2016-001","ARDENT-1: FGFR-selective inhibitor discovery and lead optimisation","VEL-P01",
   "Chemistry and in vitro pharmacology to find an orally dosed inhibitor selective for one FGFR isoform over the others, where published chemotypes could not separate the isoforms. Delivered a development candidate in 2018.",
   [(2016,8.0),(2017,8.5),(2018,7.0)])
ws("VEL-2016-002","ARDENT-2: allosteric pathway-inhibitor series","VEL-P01",
   "An allosteric series intended to inhibit a signalling node that direct-site inhibitors could not address without intolerable off-target activity. Abandoned in 2018 when no analogue reconciled potency with the required metabolic stability.",
   [(2016,6.5),(2017,7.0),(2018,6.5)])
ws("VEL-2016-003","CAL-204: inhaled dual bronchodilator development","VEL-P02",
   "Development of a fixed-dose inhaled dual bronchodilator, including dose-ratio science, device-formulation interaction and clinical pharmacology.",
   [(2016,8.5),(2017,8.0),(2018,7.5),(2019,6.5),(2020,5.0)])
ws("VEL-2016-004","CALDER-X: inhaled anti-inflammatory discovery","VEL-P02",
   "Discovery of a locally acting inhaled anti-inflammatory with low systemic exposure. Reached candidate selection in 2019; deprioritised in 2020.",
   [(2016,6.0),(2017,6.5),(2018,6.0),(2019,5.0)])
ws("VEL-2016-005","THISTLEDOWN: dry-powder aerosolisation and device science","VEL-P04",
   "Powder-device science: how carrier particle morphology, blend processing and device airflow geometry together determine the fine-particle fraction delivered at low inspiratory effort.",
   [(2016,5.0),(2017,5.5),(2018,5.0),(2019,4.5),(2020,4.0),(2021,4.0),(2022,4.5),(2023,4.0),(2024,4.5),(2025,4.5)])
ws("VEL-2016-006","Amorphous solid dispersion platform for poorly soluble candidates","VEL-P04",
   "Polymer and process science to hold high-energy amorphous forms of poorly soluble candidates physically stable at shelf conditions while keeping the dissolution advantage.",
   [(2016,4.5),(2017,5.0),(2018,4.5),(2019,4.0)])
ws("VEL-2016-007","Screening cascade miniaturisation and assay automation","VEL-P01",
   "Reducing assay volumes and automating the discovery cascade so that marginal, low-expression targets could be screened reproducibly at scale.",
   [(2016,4.0),(2017,4.0),(2018,3.5),(2019,3.5)])
ws("VEL-2016-008","Predictive in vitro toxicology models","VEL-P08",
   "Building and qualifying in vitro systems that predict organ-level toxicity findings earlier than the standard preclinical package, so candidate attrition moves earlier.",
   [(2016,3.5),(2017,3.5),(2018,3.0),(2019,3.0),(2020,3.0),(2021,3.5)])
ws("VEL-2016-009","Analytical control strategy and impurity characterisation science","VEL-P07",
   "Separation and detection science for trace impurities and degradants at the limits of available instrumentation, and the control strategies built on it.",
   [(2016,3.0),(2017,3.2),(2018,3.0),(2019,3.0),(2020,3.5),(2021,3.5),(2022,3.2),(2023,3.0),(2024,3.0),(2025,3.0)])
ws("VEL-2016-010","Oncology translational pharmacology and PK/PD modelling","VEL-P01",
   "Quantitative models linking exposure, target engagement and tumour response, used to set first-in-human doses and schedules where allometric scaling was known to fail.",
   [(2016,4.0),(2017,4.0),(2018,4.0),(2019,4.5),(2020,4.0)])
ws("VEL-2016-011","Respiratory disease models and endpoint science","VEL-P02",
   "Preclinical respiratory models and physiological endpoints able to discriminate local from systemic drug effect.",
   [(2016,3.5),(2017,3.5),(2018,3.5),(2019,3.0)])
ws("VEL-2016-012","Adjuvant chemistry and formulation research","VEL-P05",
   "Synthesis and physical characterisation of adjuvant systems, and the colloidal science of holding an immunogen and adjuvant stable in one presentation.",
   [(2016,3.0),(2017,3.0),(2018,3.5),(2019,3.0)])
ws("VEL-2016-013","Sterile fill-finish and lyophilisation process science","VEL-P07",
   "Freeze-drying and aseptic filling process science: cycle design for heat-labile products and the engineering controls that keep a cycle reproducible across scales.",
   [(2016,3.0),(2017,3.0),(2018,3.0),(2019,3.0),(2020,4.5),(2021,4.5),(2022,4.0),(2023,3.0),(2024,3.5),(2025,3.5)])
ws("VEL-2016-014","Computational chemistry: conformational and property modelling","VEL-P01",
   "Physics-based modelling of binding conformations and calculated property models used to triage synthesis, including validation of where the calculations failed.",
   [(2016,3.0),(2017,3.0),(2018,3.0),(2019,3.5),(2020,3.5),(2021,3.5),(2022,4.0),(2023,4.0)])
ws("VEL-2016-015","Continuous crystallisation for a committed API step","VEL-P07",
   "Replacing a batch crystallisation with a continuous step while holding particle size distribution and polymorphic form within specification.",
   [(2016,3.5),(2017,3.5),(2018,3.0)])

ws("VEL-2017-001","Cold-chain and reference-standard stability science","VEL-P07",
   "Degradation kinetics of biological reference materials and the accelerated-stability models used to predict real-time behaviour.",
   [(2017,2.5),(2018,2.5),(2019,2.5),(2020,3.0)])
ws("VEL-2017-002","Inhaler dose-counting and feedback mechanism engineering","VEL-P04",
   "Mechanical and sensing engineering to count delivered doses reliably at the tolerances of a high-volume moulded device.",
   [(2017,3.0),(2018,3.0),(2019,2.5)])
ws("VEL-2017-003","ARDENT-1: first-in-human and dose-expansion clinical programme","VEL-P01",
   "Clinical pharmacology and early clinical development of ARDENT-1, including the dose and schedule science needed to separate on-target pharmacology from a class toxicity.",
   [(2017,4.0),(2018,7.0),(2019,8.5),(2020,8.0),(2021,7.5)])

ws("VEL-2018-001","MERIDIAN: bispecific format and protein-engineering platform","VEL-P03",
   "Engineering a bispecific antibody format that pairs correctly at manufacturing scale and retains the pharmacokinetics of a conventional antibody.",
   [(2018,6.0),(2019,7.0),(2020,6.0),(2021,6.5),(2022,7.0),(2023,6.0),(2024,7.0),(2025,7.5)])
ws("VEL-2018-002","VLT-301: antibody candidate discovery and development","VEL-P03",
   "Discovery, humanisation, developability and clinical development of the VLT-301 antibody, Veltrane's first in-house biologic.",
   [(2018,5.0),(2019,6.0),(2020,6.5),(2021,7.0),(2022,7.5),(2023,6.0)])
ws("VEL-2018-003","LANTERN: quantitative tissue image analysis","VEL-P08",
   "Algorithms that score tissue images reproducibly across scanners and stains, where inter-pathologist agreement set the limit on trial endpoints.",
   [(2018,4.0),(2019,4.5),(2020,4.0),(2021,4.5),(2022,5.0),(2023,4.5),(2024,5.0),(2025,5.0)])
ws("VEL-2018-004","Expression host and cell-line engineering for high titre","VEL-P07",
   "Host-cell and vector engineering to raise titre and product quality for difficult-to-express formats, including the bispecifics.",
   [(2018,4.5),(2019,5.0),(2020,6.0),(2021,6.0),(2022,5.0),(2023,4.5),(2024,5.0),(2025,5.0)])

ws("VEL-2019-001","ATRIUM: adaptive trial design and trial data platform","VEL-P11",
   "Statistical methodology for adaptive, multi-arm trials and the data infrastructure that makes interim decisions auditable.",
   [(2019,3.5),(2020,4.0),(2021,4.5),(2022,4.0),(2023,3.5),(2024,4.0),(2025,4.0)])
ws("VEL-2019-002","High-concentration subcutaneous antibody formulation","VEL-P04",
   "Holding viscosity and aggregation within injectable limits at antibody concentrations above the range where standard excipient systems work.",
   [(2019,4.0),(2020,4.5),(2021,5.0),(2022,5.0),(2023,4.5),(2024,4.5),(2025,4.5)])
ws("VEL-2019-003","Perfusion-based upstream process intensification","VEL-P07",
   "Moving from fed-batch to perfusion culture at commercial scale, where cell-retention fouling and steady-state control were unresolved.",
   [(2019,4.0),(2020,5.5),(2021,5.5),(2022,5.0),(2023,4.0)])

ws("VEL-2020-001","SENTINEL-19: adjuvanted subunit immunogen design and characterisation","VEL-P05",
   "Design and physical characterisation of a stabilised subunit immunogen and its adjuvant presentation, and the immunological assays needed to read it out. Part-funded by a government programme; claimed under RDEC.",
   [(2020,10.0),(2021,10.0),(2022,8.0)])
ws("VEL-2020-002","SENTINEL-19: clinical development programme","VEL-P05",
   "The clinical programme for the SENTINEL-19 candidate, including immunobridging methodology and correlate-of-protection analysis.",
   [(2020,8.5),(2021,9.5),(2022,7.0)])
ws("VEL-2020-003","SENTINEL-19: drug substance process development and scale-up","VEL-P07",
   "Developing a manufacturing process for the SENTINEL-19 immunogen and adjuvant, from bench through pilot scale, then transferring it between sites.",
   [(2020,7.0),(2021,8.0),(2022,7.0)])
ws("VEL-2020-004","ORIFLAMME: oral antiviral discovery and development","VEL-P06",
   "Chemistry and development of a direct-acting oral antiviral, where the published chemotypes had no oral exposure worth developing.",
   [(2020,6.5),(2021,7.0),(2022,6.5),(2023,6.5)])
ws("VEL-2020-005","Rapid antigen assay development","VEL-P08",
   "Assay chemistry and reader science for a rapid antigen test at the sensitivity limit of lateral-flow formats.",
   [(2020,5.0)])
ws("VEL-2020-006","Decentralised trial conduct methodology","VEL-P11",
   "Methods and instrumentation for collecting trial endpoints outside clinic visits with demonstrated equivalence to site-collected data.",
   [(2020,4.0),(2021,4.0)])
ws("VEL-2020-007","Single-use process transfer and supply resilience science","VEL-P07",
   "Characterising how single-use consumable variation affects process performance, so a process could be transferred between differing material sets.",
   [(2020,4.5),(2021,4.0)])

ws("VEL-2021-001","COPPICE: linker-payload chemistry and conjugation science","VEL-P10",
   "Linker and payload chemistry with a conjugation process that gives a narrow drug-to-antibody distribution and acceptable plasma stability.",
   [(2021,5.5),(2022,6.5),(2023,6.0),(2024,7.0),(2025,7.0)])
ws("VEL-2021-002","SENTINEL-19: variant-adapted immunogen design","VEL-P05",
   "Re-engineering the immunogen for antigenic drift, and the methodology for predicting cross-reactive response from a limited immunological dataset.",
   [(2021,7.0),(2022,6.5),(2023,4.0)])
ws("VEL-2021-003","Thermostable vaccine presentation for warm-chain distribution","VEL-P04",
   "A presentation stable outside cold chain, where excipient systems that protect in the freeze-dried state failed on reconstitution.",
   [(2021,5.0),(2022,4.5)])

ws("VEL-2022-001","MERIDIAN: developability and immunogenicity risk prediction","VEL-P03",
   "Predicting aggregation and immunogenicity liabilities from sequence and early biophysical data, to stop late-stage developability failures.",
   [(2022,4.5),(2023,4.0),(2024,4.5),(2025,4.5)])
ws("VEL-2022-002","Downstream purification for difficult formats","VEL-P07",
   "Chromatographic and filtration science for formats that co-purify with their own mispaired species.",
   [(2022,4.0),(2023,3.5),(2024,4.0),(2025,4.0)])

ws("VEL-2023-001","MERIDIAN: next-generation T-cell engager format","VEL-P03",
   "A redesigned engager format intended to widen the therapeutic window that first-generation formats could not separate from on-target toxicity.",
   [(2023,6.0),(2024,6.5),(2025,6.5)])
ws("VEL-2023-002","Oncology biomarker panel and patient-selection assay","VEL-P08",
   "A multi-analyte panel and its analytical validation, where single-marker selection had failed to predict response.",
   [(2023,4.0),(2024,4.5),(2025,4.5)])

ws("VEL-2024-001","HALCYON: generative sequence design for antibody candidates","VEL-P09",
   "Training and evaluating generative models on Veltrane's own antibody assay corpus to propose sequences with specified binding and developability properties, and measuring where the models fail.",
   [(2024,7.0),(2025,7.5)])
ws("VEL-2024-002","HALCYON: property-prediction models and uncertainty calibration","VEL-P09",
   "Property-prediction models whose stated uncertainty is calibrated well enough to make go/no-go synthesis decisions.",
   [(2024,6.0),(2025,6.0)])
ws("VEL-2024-003","HALCYON: closed-loop design-make-test automation","VEL-P09",
   "Coupling automated synthesis and assay equipment to a model-driven selection step so experimental batches are chosen without a human in the loop.",
   [(2024,5.0),(2025,5.5)])

# one-off projects per year, to fill each year to 22-25
ONEOFFS = {
2016: [("VEL-2016-016","Paediatric oral suspension formulation for an inhaled-franchise follow-on","VEL-P04",2.8,
        "Taste-masked suspension science for a paediatric presentation, where the masking approach altered dissolution."),
       ("VEL-2016-017","Companion biomarker assay feasibility, oncology","VEL-P08",2.5,
        "Feasibility work on an immunohistochemistry-based selection assay for the ARDENT series."),
       ("VEL-2016-018","Clinical supply blinding and packaging technology","VEL-P11",2.0,
        "Engineering a blinded device presentation that could not be distinguished by weight or airflow."),
       ("VEL-2016-019","Legacy scaffold rescue chemistry","VEL-P01",3.0,
        "Re-examining shelved chemotypes against a revised metabolic-stability hypothesis."),
       ("VEL-2016-020","Solid-state form screening and polymorph control","VEL-P07",2.8,
        "Polymorph screening and the kinetics of form conversion under processing stress."),
       ("VEL-2016-021","Bioanalytical assay sensitivity for low-exposure inhaled candidates","VEL-P02",2.4,
        "Pushing plasma assay sensitivity below the range commercial kits reach, to measure systemic exposure of a locally acting inhaled drug."),
       ("VEL-2016-022","Device-formulation interaction: moisture ingress engineering","VEL-P04",2.6,
        "How moisture transport through a device body changes powder cohesion over shelf life, and the barrier engineering needed to stop it.")],
2017: [("VEL-2017-004","Wet-granulation process understanding for a high-dose tablet","VEL-P07",2.6,
        "Linking granule microstructure to tablet performance for a dose too high for direct compression."),
       ("VEL-2017-005","Metabolite identification and reactive-metabolite screening","VEL-P08",2.6,
        "Identifying metabolites implicated in an unexplained preclinical finding."),
       ("VEL-2017-006","Nebulised delivery feasibility for a hospital presentation","VEL-P04",2.4,
        "Whether a candidate could survive nebulisation chemically and physically."),
       ("VEL-2017-007","Automated compound logistics and sample-integrity engineering","VEL-P01",2.2,
        "Store-and-retrieve engineering where freeze-thaw cycling degraded compound integrity."),
       ("VEL-2017-008","Respiratory patient-stratification exploratory analysis","VEL-P08",2.4,
        "Exploratory biomarker analysis seeking a responder subgroup in the respiratory franchise.")],
2018: [("VEL-2018-005","Biologics drug-product container-closure compatibility science","VEL-P04",2.6,
        "Protein-surface interaction at container and closure interfaces, including silicone-oil induced aggregation."),
       ("VEL-2018-006","Host-cell protein detection at trace levels","VEL-P07",2.5,
        "Detecting and identifying trace host-cell proteins below the range of standard immunoassays."),
       ("VEL-2018-007","Microbiome-linked exploratory pharmacology","VEL-P08",2.3,
        "Exploratory work on whether gut microbial metabolism explained exposure variability."),
       ("VEL-2018-008","High-throughput developability triage for antibody panels","VEL-P03",2.8,
        "A miniaturised biophysical triage able to rank developability from microgram quantities."),
       ("VEL-2018-009","Inhaled combination blend uniformity at commercial scale","VEL-P02",2.6,
        "Blend segregation behaviour at scales where laboratory blending rules did not hold.")],
2019: [("VEL-2019-004","Biologics process analytical technology and real-time release","VEL-P07",2.8,
        "In-line spectroscopy and models able to predict product quality attributes in real time."),
       ("VEL-2019-005","Immunogenicity assay methodology for biologics","VEL-P03",2.6,
        "Anti-drug antibody assays with drug tolerance high enough for the dose range planned."),
       ("VEL-2019-006","Privacy-preserving clinical data linkage methodology","VEL-P11",2.4,
        "Record-linkage methods that keep re-identification risk within stated bounds while preserving analytic power."),
       ("VEL-2019-007","Respiratory franchise lifecycle: propellant transition feasibility","VEL-P02",3.0,
        "Whether an existing inhaled formulation could be reformulated for a lower-global-warming propellant without changing delivered dose."),
       ("VEL-2019-008","Continuous tablet manufacture feasibility","VEL-P07",2.6,
        "Control strategy for a continuous direct-compression line with variable feed properties."),
       ("VEL-2019-009","Oncology resistance-mechanism exploratory biology","VEL-P01",2.8,
        "Characterising acquired resistance to the ARDENT-1 mechanism to inform follow-on design."),
       ("VEL-2019-010","Automated colony and clone selection imaging","VEL-P07",2.2,
        "Imaging and classification to pick clones on morphology-linked productivity.")],
2020: [("VEL-2020-008","Respiratory remote spirometry data-quality methodology","VEL-P11",2.6,
        "Whether home spirometry data could support regulatory endpoints, and the signal-quality algorithms needed."),
       ("VEL-2020-009","Containment and aseptic engineering for a repurposed suite","VEL-P07",2.8,
        "Engineering science for converting an existing suite to a higher containment class without compromising airflow control."),
       ("VEL-2020-010","Serological assay standardisation and correlate methodology","VEL-P05",3.2,
        "Harmonising serological readouts across laboratories to a common reference, a precondition for comparing candidates."),
       ("VEL-2020-011","Reformulation for aqueous-stable presentation of an oral candidate","VEL-P04",2.4,
        "Stabilising a hydrolysis-sensitive candidate in an aqueous presentation."),
       ("VEL-2020-012","Supply-chain digital twin for process scheduling science","VEL-P07",2.2,
        "Stochastic modelling of coupled biological process steps where deterministic scheduling failed.")],
2021: [("VEL-2021-004","Lyophilisation cycle transfer across dryer geometries","VEL-P07",3.0,
        "Predicting cycle performance across dryers whose heat-transfer behaviour differed materially."),
       ("VEL-2021-005","Nucleic-acid analytical characterisation capability","VEL-P07",2.8,
        "Sequencing and separation methods to characterise nucleic-acid materials used as research reagents."),
       ("VEL-2021-006","Digital endpoint derivation from wearable signals","VEL-P11",2.6,
        "Deriving a validated clinical endpoint from continuously sampled wearable signals."),
       ("VEL-2021-007","Oncology dose-optimisation methodology","VEL-P11",2.6,
        "Statistical methodology for selecting a dose on exposure-response rather than maximum tolerance."),
       ("VEL-2021-008","Single-cell analytics for mechanism of action","VEL-P08",2.8,
        "Single-cell methods to resolve mechanism in heterogeneous samples where bulk assays averaged the effect away."),
       ("VEL-2021-009","Adjuvant supply: alternative raw-material qualification science","VEL-P05",3.0,
        "Whether an alternative plant-derived raw material could be purified to equivalent immunological performance.")],
2022: [("VEL-2022-003","ADC bioanalysis: free-payload and conjugate quantitation","VEL-P10",3.2,
        "Assays that quantify conjugate, total antibody and free payload independently in the same sample."),
       ("VEL-2022-004","Respiratory franchise propellant transition: device re-engineering","VEL-P04",3.4,
        "Device re-engineering to hold delivered dose constant with the replacement propellant's different physics."),
       ("VEL-2022-005","Model-informed paediatric extrapolation methodology","VEL-P11",2.6,
        "Extrapolation models for paediatric dosing where no paediatric exposure data existed."),
       ("VEL-2022-006","Biologics cold-chain excursion prediction","VEL-P07",2.4,
        "Kinetic models predicting the effect of multiple temperature excursions on product quality."),
       ("VEL-2022-007","Laboratory data architecture for cross-assay model training","VEL-P09",3.0,
        "A data architecture that makes historical assay results comparable enough to train models on."),
       ("VEL-2022-008","Tumour organoid platform for translational screening","VEL-P08",3.0,
        "Whether patient-derived organoids could predict clinical response better than established cell panels.")],
2023: [("VEL-2023-003","ADC conjugation process scale-up science","VEL-P10",3.6,
        "Conjugation at scale where mixing and mass-transfer behaviour changed the drug-to-antibody distribution."),
       ("VEL-2023-004","Inhaled franchise: lower-carbon propellant clinical bridging science","VEL-P04",3.0,
        "Bridging methodology to show equivalence of the reformulated inhaled product."),
       ("VEL-2023-005","Protein-stability prediction from sequence and structure","VEL-P09",3.2,
        "Whether calculated stability predictions were accurate enough to replace a screening tier."),
       ("VEL-2023-006","Site consolidation: process transfer and comparability science","VEL-P07",3.4,
        "Demonstrating comparability of transferred processes where the receiving site's equipment differed in a way known to shift product quality."),
       ("VEL-2023-007","Respiratory exacerbation prediction modelling","VEL-P11",2.6,
        "Modelling work to test whether exacerbations could be predicted from routinely collected signals."),
       ("VEL-2023-008","Flow-chemistry route for a committed API step","VEL-P07",2.8,
        "A continuous-flow route for a step whose exotherm made batch operation unviable at the new scale.")],
2024: [("VEL-2024-004","ADC payload class diversification chemistry","VEL-P10",3.6,
        "Chemistry for a second payload class, where the conjugation chemistry that worked for the first was unstable."),
       ("VEL-2024-005","Antibody charge-variant control in downstream processing","VEL-P07",3.0,
        "Controlling charge heterogeneity to a tighter range than the installed process could hold."),
       ("VEL-2024-006","Clinical trial data pipeline: automated anomaly detection methodology","VEL-P11",2.6,
        "Statistical methodology for detecting data anomalies across heterogeneous trial sources."),
       ("VEL-2024-007","Immunopeptidomics for target discovery","VEL-P08",3.2,
        "Mass-spectrometry methods to identify presented peptides at abundances below previous detection limits."),
       ("VEL-2024-008","High-throughput biophysical characterisation automation","VEL-P03",2.8,
        "Automating biophysical characterisation to the throughput the design-make-test cycle required."),
       ("VEL-2024-009","Sustainable solvent substitution in API synthesis","VEL-P07",2.8,
        "Whether greener solvent systems could hold selectivity in steps whose selectivity depends on solvent polarity.")],
2025: [("VEL-2025-001","Engager format: cytokine-release mitigation science","VEL-P03",3.6,
        "Testing design changes intended to decouple efficacy from the cytokine release that limited earlier formats."),
       ("VEL-2025-002","ADC: payload-release mechanism in low-permeability tumours","VEL-P10",3.4,
        "Whether an alternative release mechanism improves payload delivery where tissue penetration limits effect."),
       ("VEL-2025-003","Continuous downstream processing integration","VEL-P07",3.2,
        "Integrating continuous capture and polishing steps whose coupled dynamics were not characterised."),
       ("VEL-2025-004","Model-based prediction of manufacturability from sequence","VEL-P09",3.0,
        "Predicting process behaviour from sequence, tested against the company's own manufacturing record."),
       ("VEL-2025-005","Trial simulation methodology for adaptive oncology designs","VEL-P11",2.8,
        "Simulation methodology to size adaptive designs where closed-form operating characteristics do not exist."),
       ("VEL-2025-006","Analytical characterisation of subvisible particles","VEL-P07",2.6,
        "Measuring and attributing subvisible particles in the size range where orthogonal methods disagree."),
       ("VEL-2025-007","Automated cell-culture media optimisation","VEL-P07",2.8,
        "Design-of-experiment and automation to optimise media composition for difficult-to-express formats.")],
}

PLANTS = {("VEL-2020-003",2022): "post_resolution_production"}
HARDNEG = {("VEL-2016-002",2018): "failed_project",
           ("VEL-2020-001",2020): "grant_funded_rdec",
           ("VEL-2020-004",2023): "properly_stopped"}

projects_by_year = {}
for fy in YEARS:
    rows = []
    for wid,(name,prog,summary,yrs) in W.items():
        if fy in yrs:
            wt, st = yrs[fy]
            rows.append({"project_id":wid,"name":name,"programme_id":prog,"weight":wt,"status":st,
                         "summary":summary,
                         "plant":PLANTS.get((wid,fy)),"hard_negative":HARDNEG.get((wid,fy))})
    cap = max(0, 24 - len(rows))
    for (pid,name,prog,wt,summary) in ONEOFFS[fy][:cap]:
        rows.append({"project_id":pid,"name":name,"programme_id":prog,"weight":wt,"status":"new",
                     "summary":summary,"plant":PLANTS.get((pid,fy)),"hard_negative":HARDNEG.get((pid,fy))})
    rows.sort(key=lambda r:(-r["weight"], r["project_id"]))
    projects_by_year[str(fy)] = rows

FIN = {
2016:(3240,11400,3100,612),2017:(3310,11600,3180,648),2018:(3480,11900,3290,701),
2019:(3620,12100,3380,744),2020:(4910,13200,4050,1186),2021:(6180,14600,4520,1742),
2022:(5740,14300,4410,1395),2023:(4260,12700,3740,318),2024:(4680,12900,3820,835),
2025:(4960,13100,3910,918)}

out = {
 "slug":"veltrane",
 "hq":"Carrow Vale, ZZ52 1QB",
 "financials":{str(y):{"turnover_gbp":f[0]*1_000_000,"headcount":f[1],"rd_headcount":f[2],
                       "profit_before_tax_gbp":f[3]*1_000_000} for y,f in FIN.items()},
 "people":[{"id":i,"name":n,"role":r,"qualifications":q,"from_fy":a,"to_fy":b,"competent_professional":c}
           for (i,n,r,q,a,b,c) in PEOPLE],
 "programmes":[{"id":i,"name":n,"technology":t,"field":f,"start_fy":s,"end_fy":e,"lead_person":l,"summary":su}
               for (i,n,t,f,s,e,l,su) in PROGRAMMES],
 "projects_by_year":projects_by_year,
}

path="/var/web/r_and_d/data/large_cohort/companies/veltrane/bible.json"
with open(path,"w") as fh: json.dump(out,fh,indent=1,ensure_ascii=False)

# validation
sk=json.load(open("/var/web/r_and_d/data/large_cohort/skeleton.json"))
co=[c for c in sk["companies"] if c["slug"]=="veltrane"][0]
ok=True
for fy in YEARS:
    rows=projects_by_year[str(fy)]
    if not 22<=len(rows)<=25: ok=False; print("COUNT",fy,len(rows))
for y in co["years"]:
    fy=y["fy"]; rows=projects_by_year[str(fy)]
    for iss in y["issues"]:
        m=[r for r in rows if r["plant"]==iss and r["weight"]>=6]
        if not m: ok=False; print("MISSING PLANT",fy,iss)
    for hn in y["hard_negatives"]:
        m=[r for r in rows if r["hard_negative"]==hn and r["weight"]>=6]
        if not m: ok=False; print("MISSING HN",fy,hn)
    # stray plants
for fy in YEARS:
    yy=[y for y in co["years"] if y["fy"]==fy][0]
    for r in projects_by_year[str(fy)]:
        if r["plant"] and r["plant"] not in yy["issues"]: ok=False; print("STRAY PLANT",fy,r["project_id"])
        if r["hard_negative"] and r["hard_negative"] not in yy["hard_negatives"]: ok=False; print("STRAY HN",fy,r["project_id"])
print("counts:",{fy:len(projects_by_year[str(fy)]) for fy in YEARS})
print("top5 2022:",[(r["project_id"],r["weight"],r["plant"]) for r in projects_by_year["2022"][:6]])
print("OK" if ok else "FAIL")
