# -*- coding: utf-8 -*-
"""Build data/large_cohort/companies/veltrane/<fy>/brief.json from spec.json plus
the content modules. Emits only the years whose content is complete."""

import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import vel_mod1            # noqa: F401  (defines the dicts)
import vel_mod1b           # noqa: F401
import vel_mod2            # noqa: F401
import vel_mod3            # noqa: F401
import vel_mod5            # noqa: F401
try:
    import vel_mod4        # noqa: F401
except ImportError:
    pass
import vel_mod7            # noqa: F401  (FY2020-25 re-scope; must load last)

from vel_mod1 import BLURB, STAGE, DETAIL, PEOPLE, FIELD

# ---------------------------------------------------------------------------
# FY2020+ re-scope: phrases left in other programmes' content that referred to
# the old vaccine/antiviral framing. Applied to generated text for fy >= 2020
# only, so the FY2016-FY2019 briefs are untouched.
RESCOPE = [
    ("staff were redeployed to the vaccine programme", "staff were redeployed to the BULWARK-IM launch programme"),
    ("staff moved to the vaccine effort", "staff moved to the BULWARK-IM programme"),
    ("Pandemic reprioritisation", "Reprioritisation to the accelerated BULWARK-IM launch"),
    ("vaccine-programme work carried out by redeployed staff, which is claimed under the vaccine projects",
     "BULWARK-IM work carried out by redeployed staff, which is claimed under the BULWARK-IM projects"),
    ("which is claimed under the vaccine process project", "which is claimed under the BULWARK-IM process project"),
    ("Supported the vaccine programme with an adjuvant-compatible assay suite: adjuvant "
     "interference defeated the standard protein assays",
     "Supported the BULWARK-IM programme with an assay suite for the constrained fusion: the excipient system "
     "of the high-concentration presentation defeated the standard protein assays"),
    ("The question was quantifying the immunogen's conformational attribute as a release test",
     "The question was quantifying the fusion protein's interdomain conformational attribute as a release test"),
    ("Scaled sharply to support the vaccine programme: cycle design for the adjuvanted "
     "presentation, where the adjuvant's thermal behaviour differs from the protein's. A two-stage cycle protected "
     "adjuvant particle size, which a conventional cycle shifted by 29%.",
     "Scaled sharply to support the BULWARK-IM programme: cycle design for the constrained fusion protein, whose "
     "two domains collapse at different ice-interface conditions. A two-stage cycle protected the active "
     "interdomain geometry, which a conventional cycle degraded by 29%."),
    ("The year applied the modelling to the vaccine immunogen's stabilisation designs, "
     "predicting conformational preference for 11 variants.",
     "The year applied the modelling to the BULWARK-IM fusion's interdomain constraint designs, "
     "predicting the preferred interdomain orientation for 11 variants."),
    ("The project's final year applied the models to the vaccine programme's reference "
     "materials, where stability underpinned the serological harmonisation work",
     "The project's final year applied the models to the BULWARK-IM programme's reference "
     "materials, where stability underpinned the occupancy-assay harmonisation work"),
    ("The year also qualified the system for the antiviral programme's chemotype",
     "The year also qualified the system for the anti-fibrotic programme's chemotype"),
    ("Vaccine immunogen expression in the engineered host", "BULWARK-IM fusion protein expression in the engineered host"),
    ("a multimeric immunogen whose assembly chemistry is entirely different",
     "a multi-domain fusion protein whose folding chemistry is entirely different"),
    ("group partly redirected to the vaccine immunogen", "group partly redirected to the BULWARK-IM fusion protein"),
    ("Mechanism check on the immunogen", "Mechanism check on the fusion protein"),
    ("a structurally unrelated immunogen (175% gain)", "a structurally unrelated fusion protein (175% gain)"),
    ("transfer to a structurally unrelated multimeric immunogen (175% titre gain)",
     "transfer to a structurally unrelated multi-domain fusion protein (175% titre gain)"),
    ("175% for the multimeric immunogen", "175% for the multi-domain fusion protein"),
    ("disrupted in the second quarter by pandemic-related trial conduct constraints",
     "disrupted in the second quarter by public health restrictions on site visits"),
    ("Trial conduct from March 2020 was constrained by pandemic restrictions, forcing remote assessment for some endpoints.",
     "Trial conduct from March 2020 was constrained by public health restrictions on site visits, forcing remote "
     "assessment for some endpoints."),
    # anti-drug antibody language, so that no form of the word "immunogen" is
    # used for antibody developability work (the concept is unchanged)
    ("predicted immunogenicity risk", "predicted anti-drug antibody risk"),
    ("low immunogenicity risk", "low anti-drug antibody risk"),
    ("In vitro immunogenicity assessment", "In vitro anti-drug antibody risk assessment"),
    ("Published assay agreement with clinical immunogenicity was weak",
     "Published assay agreement with clinical anti-drug antibody rates was weak"),
    ("immunogenicity classification", "anti-drug antibody risk classification"),
    ("Predicting aggregation and immunogenicity liabilities", "Predicting aggregation and anti-drug antibody liabilities"),
    ("the question moved to immunogenicity, where published methods",
     "the question moved to anti-drug antibody risk, where published methods"),
    ("9 of 34 were immunogenic in vitro", "9 of 34 were reactive in the T-cell assays"),
    ("(9 of 34 immunogenic against 4 predicted)", "(9 of 34 reactive against 4 predicted)"),
    ("Junction immunogenicity assessment", "Junction T-cell reactivity assessment"),
    ("One construct's junction was immunogenic in vitro", "One construct's junction was reactive in vitro"),
    ("combining aggregation, immunogenicity and viscosity", "combining aggregation, anti-drug antibody risk and viscosity"),
    ("conjugate immunogenicity must be assessed experimentally", "conjugate anti-drug antibody risk must be assessed experimentally"),
    ("conjugate immunogenicity cannot be predicted from protein sequence",
     "conjugate anti-drug antibody risk cannot be predicted from protein sequence"),
    ("immunogenicity liabilities", "anti-drug antibody liabilities"),
    ("immunogenicity risk", "anti-drug antibody risk"),
    ("Head of Vaccine Sciences", "Head of Immunology Sciences"),
    ("Head of Antiviral Research", "Head of Fibrosis Research"),
    ("President, Vaccines", "President, Biologics"),
]

# Generic fallbacks, applied after the phrase list, so that no form of the old
# framing can survive in a FY2020+ file. The assertions at the end of this
# script fail the build if anything still gets through.
import re

RESCOPE_RE = [
    (re.compile(r"[Vv]accine immunogen"), "BULWARK-IM fusion protein"),
    (re.compile(r"[Vv]accine programme"), "BULWARK-IM programme"),
    (re.compile(r"the vaccine\b"), "the BULWARK-IM biologic"),
    (re.compile(r"[Vv]accines\b"), "biologics"),
    (re.compile(r"[Vv]accine\b"), "BULWARK-IM"),
    (re.compile(r"Immunogenicity"), "Anti-drug antibody risk"),
    (re.compile(r"immunogenicity"), "anti-drug antibody risk"),
    (re.compile(r"immunogenic\b"), "T-cell reactive"),
    (re.compile(r"immunogens\b"), "fusion proteins"),
    (re.compile(r"immunogen\b"), "fusion protein"),
    (re.compile(r"pathogenic"), "pro-inflammatory"),
]


def rescope(obj):
    if isinstance(obj, str):
        for old, new in RESCOPE:
            if old in obj:
                obj = obj.replace(old, new)
        for pat, new in RESCOPE_RE:
            obj = pat.sub(new, obj)
        return obj
    if isinstance(obj, list):
        return [rescope(x) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in ("name", "project_name", "value", "rank") else rescope(v))
                for k, v in obj.items()}
    return obj

ROOT = "/var/web/r_and_d"
OUT = os.path.join(ROOT, "data/large_cohort/companies/veltrane")

ADVISER_STYLE = (
 "Thornleigh Tax LLP is an R&D specialist practice with a methodology-led house style: technical, measured and "
 "specific. Write as a competent professional would, not as a marketing department. Every baseline names a dated "
 "published method or the company's own previous result with a number attached; every advance is stated as a "
 "measurable capability gap; every uncertainty is scientific or technological and is explained in terms of why a "
 "competent professional in the field could not resolve it from what was publicly available. Failures, negative "
 "results and abandoned hypotheses are reported plainly, because they are evidence of genuine R&D. Avoid "
 "promotional vocabulary entirely: no 'cutting-edge', 'innovative', 'state-of-the-art', 'world-first', 'bespoke', "
 "'seamless' or 'robust solution'. Do not describe commercial benefit, market position, patient benefit or "
 "regulatory milestones as if they were technological advances. Do not mention money, costs or claim values "
 "anywhere. Use UK English and the past tense for completed work. Where a project's R&D boundary closed, say so "
 "with the date and name what fell outside it. Veltrane's own voice adds one habit: each project has a single named "
 "technical owner who signs the rationale, so the text should read as written by that person's team."
)

ERA = {
2016: ("2016 vocabulary. Appropriate: high-throughput screening, structure-based design, free-energy calculations, "
 "physics-based modelling, machine learning only in the narrow sense of regression or classification on assay data, "
 "'big data' infrastructure, next-generation sequencing, immunohistochemistry, qPCR, spray drying, single-use "
 "bioreactors, quality by design, design space, dry-powder inhalers. Avoid as anachronistic: deep learning as a "
 "routine tool, convolutional networks in production, transformers, language models, generative models, AlphaFold or "
 "any structure-prediction breakthrough, mRNA vaccine platforms, CRISPR as a routine manufacturing tool, digital "
 "twins, cloud-native, MLOps, foundation models, agents, COVID or any pandemic reference."),
2017: ("2017 vocabulary. As 2016, plus: early deep learning in image analysis as a research topic, cloud compute "
 "for simulation, continuous manufacturing, process analytical technology. Avoid: transformers, BERT, language "
 "models, generative models, protein structure prediction breakthroughs, mRNA platforms, digital twins, COVID or "
 "any pandemic reference, GDPR as settled practice (it applies from May 2018)."),
2018: ("2018 vocabulary. As 2017, plus: convolutional neural networks in production image analysis, GDPR-driven "
 "privacy engineering from May 2018, bispecific antibody formats, single-cell methods as an emerging tool. Avoid: "
 "transformers or BERT as established (BERT appears late 2018 and is not a pharma tool yet), language models, "
 "generative design, AlphaFold, mRNA vaccine platforms, COVID, digital twins, cloud-native as a norm."),
2019: ("2019 vocabulary. As 2018, plus: transfer learning in image analysis, federated and privacy-preserving "
 "analysis as research topics, adaptive trial designs, real-world data. Avoid: COVID or any pandemic reference, "
 "mRNA vaccines, language models, generative models, foundation models, agents, AlphaFold-class structure "
 "prediction, 'post-pandemic' anything."),
2020: ("2020 vocabulary. Appropriate: decentralised and remote trial conduct and the operational effects of "
 "public health restrictions and supply disruption, receptor-occupancy pharmacodynamics, engineered fusion "
 "proteins and receptor decoys, quality by design and design space, single-use bioprocessing, cloud-native and "
 "Kubernetes-scale compute, digital twins as an emerging manufacturing concept, convolutional models in "
 "production. Avoid: language models, generative AI, foundation models, agents, ChatGPT-style systems, "
 "'generative design' of proteins."),
2021: ("2021 vocabulary. As 2020, plus: half-life extension and recycling-receptor engineering, model-informed "
 "dose and interval selection, hydrogen and net-zero manufacturing talk, quantum computing pilots as a curiosity. "
 "Avoid: ChatGPT-style systems, large language models, generative AI, agents, and foundation models as an "
 "established term."),
2022: ("2022 vocabulary. Appropriate: transformers and foundation models as a research topic, MLOps, net zero, "
 "battery and energy transition language in passing, continued-process-verification and design-space language in "
 "manufacturing. Avoid: ChatGPT (public from late November 2022, so not part of this year's R&D), agentic AI, AI "
 "copilots, and any suggestion that generative models were in routine use."),
2023: ("2023 vocabulary. Appropriate: generative AI as a first pilot topic, foundation models, large language "
 "models named as such, retrieval over documents, MLOps, the Advanced Information Form and the 2023 Guidelines in "
 "process terms. Avoid: agentic AI and autonomous agents (2024 onward), and do not present any language-model work "
 "as mature or validated."),
2024: ("2024 vocabulary. Appropriate: training and fine-tuning own models, generative sequence design, diffusion "
 "and autoregressive models for molecules and proteins, uncertainty calibration, retrieval systems, agents as an "
 "emerging pattern, inference cost, AI evaluation and safety. Keep machine-learning claims tied to measured "
 "performance against published baselines. Avoid: claims that a model replaced experiment, and any vendor product "
 "names."),
2025: ("2025 vocabulary. As 2024, plus: agentic and closed-loop experimentation, self-driving laboratories, "
 "model-based manufacturability prediction, pathology foundation models as a live research question. Keep every "
 "machine-learning claim tied to a measured number and name what failed. Avoid vendor product names and any "
 "suggestion of general-purpose autonomy."),
}

CONTEXT = {
2016: (
 "FY2016 is Veltrane as a two-franchise company: inhaled respiratory medicines paying the bills and small-molecule "
 "oncology expected to replace them. Turnover was £3.24bn with profit before tax of £612m, 11,400 employees and "
 "about 3,100 in R&D across the Carrow Vale research campus, the Dunmarrow chemical development site, the "
 "Ilsthorpe device plant and the Brackenholt biologics pilot plant. CAL-204, the fixed-dose inhaled dual "
 "bronchodilator, was in late development and was the company's largest single R&D commitment. Oncology ran two "
 "chemistry series: ARDENT-1, an isoform-selective kinase inhibitor, and ARDENT-2, an allosteric series. In March "
 "2016 the Chief Scientific Officer, Dr Marguerite Okwuosa, put to the board that small-molecule oncology alone "
 "would not carry the company and asked for biologics capability; she was given a feasibility budget rather than a "
 "programme. The claim is prepared in house: Group Tax under Devesh Ramanathan owns it, R&D Finance under Dr "
 "Jonathan Mbeki-Shaw owns the cost data, and Thornleigh Tax LLP reviews the technical narrative. Staff booked to "
 "project cost collectors are claimed on recorded hours; shared functions are apportioned on a quarterly activity "
 "sample agreed with the Customer Compliance Manager in 2015. Each claimed project has a single named technical "
 "owner who signs a one-page technical rationale."),
2017: (
 "FY2017 was a steady year: turnover £3.31bn, profit before tax £648m, 11,600 employees and about 3,180 in R&D. "
 "ARDENT-1 entered first-in-human dosing in the third quarter, which made clinical pharmacology rather than "
 "chemistry the critical path for the oncology franchise. CAL-204 was filed in two markets in the autumn, though "
 "the dose-ratio science that the project exists to resolve was not yet complete. The notable R&D-process event is "
 "administrative: a joint review by R&D Finance, Thornleigh Tax LLP and the Customer Compliance Manager "
 "consolidated related workstreams into single projects, which is why the project count falls sharply from the "
 "previous year while expenditure is flat. Orla Finnerty joined as R&D Tax and Incentives Manager, the company's "
 "first dedicated R&D-tax role, and began the project-by-project technical interview programme that Thornleigh had "
 "recommended. The apportionment basis is unchanged from FY2016: recorded hours for project-booked staff, a "
 "quarterly two-week activity sample for shared functions such as analytical sciences, in vivo and device "
 "metrology. Dr Okwuosa's biologics feasibility work continued without a programme budget, which is why no "
 "biologics project appears in this year's claim."),
2018: (
 "FY2018 was the year Veltrane changed direction. Turnover £3.48bn, profit before tax £701m, 11,900 employees and "
 "about 3,290 in R&D. In February the board approved TAMARISK, a biologics platform programme, with capital for "
 "the Brackenholt expansion and a mandate to produce a bispecific antibody format the company would own; Dr Esme "
 "Ravensworth was recruited from a European biologics company to lead it, and the CANDLEWICK translational "
 "biomarker group was formed under Dr Lucia Marchetti in the same restructuring. In September the ARDENT-2 "
 "allosteric series was abandoned after three years and more than 1,400 analogues, having never reconciled potency "
 "with metabolic stability; its FY2018 cost to the decision date is claimed in full as an abandoned project. "
 "ARDENT-1 was selected as a development candidate in July and its clinical programme became the company's largest "
 "oncology commitment. The claim process is unchanged: recorded hours for project-booked staff, a quarterly "
 "activity sample for shared functions on the basis agreed with the Customer Compliance Manager, and a signed "
 "technical rationale from a single named owner for every claimed project. Thornleigh Tax LLP interviewed nine "
 "technical owners for this year's claim."),
2019: (
 "FY2019 was a year of building out around the new direction. Turnover £3.62bn, profit before tax £744m, 12,100 "
 "employees and about 3,380 in R&D. ARDENT-1 read out positively in dose expansion and entered a registrational "
 "study in October, and the clinical science programme became the single largest project in the claim. Respiratory "
 "discovery was wound down to a lifecycle group: CALDER-X reached candidate selection in September but was not "
 "funded onward at the December portfolio review. ATRIUM, the clinical data science and trial methodology group, "
 "was formed under Dr Ines Calderon-Brett. The claim process changed once, deliberately and with agreement: "
 "Thornleigh Tax LLP proposed, and the Customer Compliance Manager accepted in June 2019, a move from quarterly "
 "two-week activity diaries to a continuous 10% random-day sampling frame for shared-function staff. The change was "
 "documented and agreed in advance of the period end, and its effect on claimed staff cost was broadly neutral. "
 "Project-booked staff continue to be claimed on recorded hours. Every claimed project retains a single named "
 "technical owner who signs its technical rationale."),
2020: (
 "FY2020 redirected the company. Turnover rose to £4.91bn with profit before tax of £1,186m, headcount to 13,200 "
 "and R&D headcount to about 4,050. In March the board turned BULWARK, until then a small adjuvant and "
 "co-formulation chemistry research effort under Dr Yewande Akinbode, into BULWARK-IM: an immunology programme in "
 "autoimmune and inflammatory disease built around an engineered immunomodulatory fusion protein, with molecule "
 "design, clinical development and drug-substance process development run in parallel rather than in sequence "
 "under an accelerated development and launch plan. The Harbury Lea biologics drug-substance site was commissioned "
 "in nine months to serve it. A United Kingdom government advanced-therapies and medicines-manufacturing grant "
 "part-funded the molecule design and the manufacturing process work under a cost-share agreement signed in May "
 "2020; Veltrane is a large company claiming under RDEC, so the subsidy does not change the scheme, and the "
 "grant-funded and company-funded elements are separately identified in the cost build-up. ORIFLAMME, an oral "
 "small-molecule anti-fibrotic discovery programme, started in June under Dr Hamish Treloar. Other programmes lost "
 "staff to the BULWARK-IM effort from April to roughly October, which shows in their project narratives, and most "
 "sites ran at reduced occupancy with remote working and intermittent supply disruption through the year. The "
 "project count is high because the BULWARK-IM work was booked finely, each construct, unit operation and clinical "
 "sub-study separately, so that the cost-share reporting could be reconciled. Claim process and apportionment "
 "basis are as agreed in June 2019."),
2021: (
 "FY2021 was the high-water mark: turnover £6.18bn, profit before tax £1,742m, 14,600 employees and about 4,520 in "
 "R&D. BULWARK-IM was approved and launched at scale from the new Harbury Lea site, and ARDENT-1 was approved for "
 "its first indication. The "
 "drug-substance process reached its locked, validated configuration in November 2021, when the final "
 "configuration met target yield and the full quality profile at commercial scale and the design space was signed "
 "off; the process characterisation report was issued on 3 December 2021. COPPICE, the antibody-drug conjugate "
 "programme, started in April under Dr Olumide Sankofa, built on the TAMARISK antibody platform and the OSPREYLINE "
 "process group. Work on a half-life-extended second-generation BULWARK-IM molecule began in March, aimed at an "
 "eight-weekly rather than two-weekly dosing interval. The "
 "TAMARISK platform met its founding pairing-fidelity target at 200 litre scale in June but failed to hold it at "
 "2,000 litres, which became the following year's problem. The claim process and apportionment basis are unchanged "
 "from the arrangement agreed with the Customer Compliance Manager in June 2019, and every claimed project has a "
 "single named technical owner who signs its technical rationale."),
2022: (
 "FY2022 sat at the top of the curve and just past it. Turnover £5.74bn, profit before tax £1,395m, 14,300 "
 "employees and about 4,410 in R&D. BULWARK-IM revenue was still large but falling after a competitor's oral "
 "agent entered the indication in the spring, and the programme's research phase was under review from the second "
 "quarter. Dr Marguerite Okwuosa stepped down as Chief Scientific Officer in December "
 "after eight years, remaining as a non-executive scientific adviser; Dr Anselm Varga succeeded her from January "
 "2023. The TAMARISK bispecific platform and the VLT-301 antibody became the largest oncology R&D lines, and "
 "the respiratory franchise opened a propellant-transition workstream that would run for three years. COPPICE "
 "moved from linker chemistry into bioanalysis and scale questions. The claim was prepared in the first months of "
 "2023, during the period when the restructuring was being planned and the BULWARK-IM group was beginning to "
 "disperse; Thornleigh Tax LLP interviewed nine technical owners for it. The apportionment basis is unchanged from "
 "the arrangement agreed with the Customer Compliance Manager in June 2019: recorded hours for project-booked "
 "staff and a continuous 10% random-day sample for shared functions."),
2023: (
 "FY2023 was the contraction. Turnover fell to £4.26bn and profit before tax to £318m after a £290m restructuring "
 "and impairment charge; headcount fell to 12,700 and R&D headcount to about 3,740. Dr Marianne Dufresne became "
 "Group Chief Executive in January and Dr Anselm Varga became Chief Scientific Officer. In May the board announced "
 "the closure of the Harbury Lea biologics drug-substance site, built for launch forecasts that the competitor "
 "entry had overtaken, together with the end of the BULWARK research programme and a reduction of "
 "about 1,600 roles; Dr Akinbode moved to an advisory role. ORIFLAMME's lead candidate resolved its last "
 "technological uncertainty on 14 June 2023 and the programme's R&D boundary was closed on that date by written "
 "decision. TAMARISK's next-generation engager format started, and a large comparability programme supported the "
 "transfer of processes out of Harbury Lea. This is the first Veltrane claim prepared under the Advanced "
 "Information Form regime: Thornleigh Tax LLP interviewed eleven technical owners and the project boundaries in "
 "this claim are tighter than in earlier years. The apportionment basis is unchanged from June 2019."),
2024: (
 "FY2024 was the first full year of the smaller, refocused company. Turnover £4.68bn, profit before tax £835m, "
 "12,900 employees and about 3,820 in R&D. Dr Varga's first full year as Chief Scientific Officer. KINGFISHER was "
 "formed in January from the computational chemistry group under Dr Rohan Deshmukh, with a deliberately "
 "disciplined brief: to train and evaluate models on Veltrane's own twenty-year assay corpus and to record "
 "internally where the models fail, rather than to buy a platform and call the integration research. COPPICE "
 "became the largest oncology line and the TAMARISK platform turned to multi-specific constructs. The project "
 "count rises because a new project taxonomy, introduced for the Advanced Information Form, splits platform "
 "programmes into narrower, individually owned projects. Group Tax reviewed the new restriction on overseas "
 "expenditure for periods beginning on or after 1 April 2024: two overseas clinical laboratory engagements were "
 "excluded from the claim rather than argued through an exception, and the Boston and Basel offices undertake no "
 "R&D decision-making. The apportionment basis is unchanged from the arrangement agreed in June 2019."),
2025: (
 "FY2025 is the first merged-scheme period: turnover £4.96bn, profit before tax £918m, 13,100 employees and about "
 "3,910 in R&D. The portfolio is now biologics-led: the TAMARISK platform, the COPPICE conjugates, the "
 "next-generation engager format and KINGFISHER's computational work account for most of the claim's largest "
 "projects, with OSPREYLINE process science and CANDLEWICK pathology supporting them. Group Tax and Thornleigh Tax "
 "LLP reviewed the merged scheme's two new exposures specifically. On contracted-out work, the two collaborations "
 "in which a partner funds Veltrane work were analysed under the decision-maker rule and excluded from the claim. "
 "On overseas expenditure, subcontracted work outside the United Kingdom was limited to two clinical laboratory "
 "engagements, which were excluded rather than argued through a qualifying exception. Data and cloud costs appear "
 "only for KINGFISHER model training and the closed-loop automation, not for production inference or the "
 "laboratory data platform's running costs. Several long-running platform projects close during the year with "
 "their knowledge codified, which is why many projects carry a final status. The apportionment basis is unchanged "
 "from June 2019."),
}


def build(fy, spec_year):
    rows20 = sorted(spec_year["top20_projects"], key=lambda r: r["rank"])
    overviews, briefs, missing = [], [], []
    for p in rows20:
        pid = p["project_id"]
        blurb = BLURB.get(pid)
        stage = STAGE.get((pid, fy))
        if not blurb or not stage:
            missing.append(("stage", pid))
            continue
        prog = PROG_NAME.get(p["programme_id"])
        bits = [blurb, stage]
        status_word = {"new": "new this year", "continuing": "continuing",
                       "final": "in its final year"}[p["status"]]
        bits.append("The project is %s and sits at rank %d of the claim's top 20 by value%s."
                    % (status_word, p["rank"],
                       (", within the %s programme" % prog) if prog else ", outside any long-running programme"))
        d = DETAIL.get((pid, fy))
        if d:
            tgt = d["advance_facts"][0].split(": ", 1)[-1].rstrip(".")
            bits.append("The advance sought this year: %s." % tgt[0].lower() + tgt[1:] if False else
                        "The advance sought this year: %s." % tgt)
            last = d["work_chronology"][-1]
            bits.append("Position at the end of the period (%s): %s" % (last["date"], last["result"]))
        else:
            bits.append("Main field of science or technology: %s." % PROG_FIELD.get(p["programme_id"],
                        "pharmaceutical sciences"))
            bits.append("This project is outside the claim's top 10 by value, so no detailed Advanced Information "
                        "Form entry is required for it and this overview is the complete record: it should state "
                        "the technical question the year addressed, what was tried, and the position reached by "
                        "the period end, without money figures.")
        ov = " ".join(bits)
        while len(ov.split()) > 200 and len(bits) > 2:
            bits.pop()
            ov = " ".join(bits)
        overviews.append({
            "rank": p["rank"], "project_id": pid, "name": p["name"], "value": p["value"],
            "programme_id": p["programme_id"], "status": p["status"],
            "overview": ov,
        })
        if p["rank"] <= 10:
            d = DETAIL.get((pid, fy))
            if not d:
                missing.append(("detail", pid))
                continue
            briefs.append({
                "rank": p["rank"], "project_id": pid, "project_name": p["name"], "value": p["value"],
                "programme": PROG_CTX[p["programme_id"]],
                "field_science_technology": d.get("field") or FIELD[pid],
                "dates": d["dates"],
                "people": PEOPLE[pid],
                "baseline_facts": d["baseline_facts"],
                "advance_facts": d["advance_facts"],
                "uncertainties": d["uncertainties"],
                "work_chronology": d["work_chronology"],
                "outcome_and_boundary": d["outcome_and_boundary"],
                "era_notes": d.get("era_notes") or ERA[fy],
                "writer_only_plant": d.get("writer_only_plant"),
                "writer_only_hard_negative": d.get("writer_only_hard_negative"),
            })
    if missing:
        return None, missing
    brief = {
        "claim_id": spec_year["claim_id"], "fy": fy,
        "period": "%s to %s" % (spec_year["period_start"], spec_year["period_end"]),
        "company_context": CONTEXT[fy],
        "adviser": SPEC_CO["adviser_name"],
        "adviser_style": ADVISER_STYLE,
        "overviews": overviews,
        "aif_briefs": briefs,
    }
    if fy >= 2020:
        brief = rescope(brief)
    return brief, []


spec = json.load(open(os.path.join(ROOT, "data/large_cohort/spec.json")))
SPEC_CO = [c for c in spec["companies"] if c["slug"] == "veltrane"][0]
bible = json.load(open(os.path.join(OUT, "bible.json")))
PROG_CTX = {p["id"]: "%s (%s) - %s" % (p["name"], p["technology"], p["summary"].split(". ")[0] + ".")
            for p in bible["programmes"]}
PROG_CTX[None] = "Not part of a long-running programme; a project in its own right."
PROG_NAME = {p["id"]: p["name"] for p in bible["programmes"]}
PROG_FIELD = {p["id"]: p["field"] for p in bible["programmes"]}

written, pending = [], {}
for y in SPEC_CO["years"]:
    fy = y["fy"]
    brief, missing = build(fy, y)
    if brief is None:
        pending[fy] = missing
        continue
    d = os.path.join(OUT, str(fy))
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "brief.json")
    with open(path, "w") as fh:
        json.dump(brief, fh, indent=1, ensure_ascii=False)
    # validation
    assert len(brief["overviews"]) == 20, (fy, len(brief["overviews"]))
    assert len(brief["aif_briefs"]) == 10, (fy, len(brief["aif_briefs"]))
    for o in brief["overviews"]:
        n = len(o["overview"].split())
        assert 100 <= n <= 200, (fy, o["project_id"], "overview words", n)
    for b in brief["aif_briefs"]:
        assert 5 <= len(b["baseline_facts"]) <= 8, (fy, b["project_id"], "baseline", len(b["baseline_facts"]))
        assert 3 <= len(b["advance_facts"]) <= 6, (fy, b["project_id"], "advance", len(b["advance_facts"]))
        assert 3 <= len(b["uncertainties"]) <= 5, (fy, b["project_id"], "unc", len(b["uncertainties"]))
        assert 5 <= len(b["work_chronology"]) <= 9, (fy, b["project_id"], "chrono", len(b["work_chronology"]))
        assert 3 <= len(b["outcome_and_boundary"]) <= 5, (fy, b["project_id"], "outcome", len(b["outcome_and_boundary"]))
        assert len(b["field_science_technology"].split()) <= 35, (fy, b["project_id"], "field")
        assert "£" not in json.dumps({k: v for k, v in b.items() if k != "value"}), (fy, b["project_id"], "money")
    # plants/hard negatives match spec
    for p in y["top20_projects"]:
        if p["rank"] > 10:
            continue
        b = [x for x in brief["aif_briefs"] if x["project_id"] == p["project_id"]][0]
        if p.get("plant"):
            assert b["writer_only_plant"], (fy, p["project_id"], "plant missing")
        else:
            assert not b["writer_only_plant"], (fy, p["project_id"], "stray plant")
        if p.get("hard_negative"):
            assert b["writer_only_hard_negative"], (fy, p["project_id"], "hn missing")
    # FY2020+ : no infectious-disease content anywhere in the file. The only
    # permitted match is "immunogenicity" inside the spec-fixed project name
    # "TAMARISK: developability and immunogenicity risk prediction", which is
    # antibody developability, so it is checked by excluding the name fields.
    if fy >= 2020:
        import re as _re
        text = json.dumps(brief)
        for o in brief["overviews"]:
            text = text.replace(json.dumps(o["name"])[1:-1], "")
        for b in brief["aif_briefs"]:
            text = text.replace(json.dumps(b["project_name"])[1:-1], "")
        bad = sorted(set(m.group(0).lower() for m in _re.finditer(
            r"vaccin|antiviral|immunogen|pathogen|virus|viral|SARS|COVID-19|infect", text, _re.I)))
        assert not bad, (fy, "forbidden terms", bad)
    written.append(fy)

print("written+validated:", written)
for fy in sorted(pending):
    print("pending", fy, sorted(set(pending[fy])))
