import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2023 was a record year for Cindral Bank Group plc: turnover about 6.3bn and profit before tax about 2.4bn, with about "
    "26,800 staff. On 1 June 2023 Cindral acquired Pelbrook Finance Ltd, a small UK digital lender based at Pelbrook House, "
    "Kirkhaven, with about 420 staff, 140 of them engineers. Pelbrook's engineering was folded into Group Technology from "
    "September; its CTO Callum Rennie became Director of Lending Engineering. Pelbrook engineers are claimed only from 1 "
    "September 2023, when they became employees of the claimant company, and integrating Pelbrook's platform is excluded as "
    "routine. LAMPLIGHTER launched in March to build large-language-model (LLM) assistants for customers and colleagues to "
    "regulatory accuracy standards, after ChatGPT-style assistants arrived in late 2022. Dr Ines Albuquerque joined as Head "
    "of AI Engineering. TRIPWIRE moved scam detection into live payment journeys, and PORTCULLIS moved hybrid post-quantum "
    "keys into HSMs. ASSAY's cash-flow underwriting closed in Q3 with a clean boundary, and a new transaction-sequence model "
    "began. On the claim process, the RDEC rate changed on 1 April 2023, and data and cloud computing costs became qualifying "
    "from that date. Kingsmere Partners LLP (Fiona Kerr) included only training and experimentation compute in segregated R&D "
    "tenancies, excluding production hosting and inference. The CCM-agreed time-diary method is unchanged. Group Head of "
    "Tax Philippa Rowntree's methodology note explains the acquisition, and Daniel Osei keeps the evidence pack."
)

ov = {}
ov["CIN-2023-001"] = (
    "LAMPLIGHTER's lead work stream and the largest project in the claim: a customer-facing assistant in the Cindral Go app "
    "whose every factual statement about products, fees and rights must be supported by the bank's current terms. "
    "Retrieval-augmented generation (RAG) with hosted foundation models, the standard method in 2023, produced unsupported "
    "financial statements in 6-9% of answers on the bank's 4,000-question regulated-accuracy test set, for example a wrong "
    "overdraft fee or an invented eligibility rule. In 2023 Dr Ines Albuquerque's team built an attribution-verification "
    "model that checks each generated claim against retrieved passages, plus constrained answer planning that decides which "
    "facts to state before generation. Unsupported statements fell to 1.4% by year end. Multi-turn conversations, where "
    "earlier turns change what may be asserted, follow in 2024. Live customer deployment is excluded."
)
ov["CIN-2022-002"] = (
    "TRIPWIRE's coaching detection in its second year. In 2022 an offline classifier using typing cadence, hesitation, "
    "navigation and call-in-progress signals reached AUC 0.81 at detecting customers being coached by scammers. To prevent "
    "loss, detection must happen inside the payment journey, before the customer confirms, using only the signals available "
    "up to that moment. In 2023 Dr Anjali Deshpande's team developed an incremental sequence model that updates its "
    "assessment with every screen and event, and a decision point placed before payee confirmation. In live shadow mode, AUC "
    "at the decision point was 0.84 with 120 ms latency, and 61% of scam payments were flagged at a 1-in-60 intervention "
    "rate. First-time large payments remained the main source of false flags."
)
ov["CIN-2020-001"] = (
    "Final phase of ASSAY's explainable cash-flow underwriting. By the end of 2022 inflation-robust real-terms features and "
    "essential-spend ratios had recovered Gini on second-half 2022 applications from 0.53 to 0.58, with reason codes changing "
    "for only 2.8% of near-identical applicants. In 2023 the team validated the model on a full sample spanning the low-rate, "
    "pandemic and inflation periods, and tested it on Pelbrook Finance's applicant population after the acquisition. "
    "Performance held (Gini 0.58 overall, 0.56 on Pelbrook), and reason-code stability held at 2.7%. The model was codified "
    "and R&D ended in Q3 2023 with a boundary sign-off. Productionisation, integration with Pelbrook's platform and monitoring "
    "are excluded."
)
ov["CIN-2022-001"] = (
    "PORTCULLIS's hybrid post-quantum TLS for the payment estate in its second year. In 2022 a software prototype combined "
    "classical elliptic-curve exchange with the lattice-based key-encapsulation mechanism selected by NIST, with an 11 ms "
    "handshake overhead at 9,000 handshakes per second. Keys were held outside the hardware security modules (HSMs) for test "
    "only. In 2023 a payment HSM vendor supplied beta firmware with lattice primitives, and the team moved key generation and "
    "decapsulation inside the HSM. That created a new bottleneck in HSM throughput. Session-key caching and batching cut the "
    "overhead to 3 ms. Moving to the final standardised parameters, expected in 2024, is the next step. Led by Dr Lucia Ferrante."
)
ov["CIN-2023-002"] = (
    "New LAMPLIGHTER work stream summarising long complaint files for case handlers and regulatory reporting, where omitting "
    "or altering a regulatory-relevant fact (a date, a promise made, a vulnerability disclosure) is a serious error. Standard "
    "summarisation metrics such as overlap scores did not detect such omissions: summaries scored well while missing key "
    "facts. In 2023 the team built an annotated set of 1,200 complaint files with marked regulatory facts, and developed an "
    "omission detector that extracts facts from source and summary and compares them. Using it to guide generation reduced "
    "omissions from 11% of summaries with a standard prompt-based approach to 2.1%. Long files over 200 pages follow in 2024."
)
ov["CIN-2023-003"] = (
    "New ASSAY work stream on credit-risk models that read raw transaction sequences directly, using a transformer pre-trained "
    "on customers' transaction histories, instead of hand-built cash-flow features. Sequence models had been published for "
    "transaction data in research, but not at the scale and with the calibration and explanation demands of UK consumer "
    "credit. In 2023 the team pre-trained a transformer on 6bn anonymised transactions, then fine-tuned it for 12-month "
    "default. From September, Pelbrook's cash-flow engine team joined. On Cindral applications the model reached Gini 0.63, "
    "against 0.59 for the gradient-boosted model. Calibration across Cindral and Pelbrook populations remains open for 2024."
)
ov["CIN-2023-006"] = (
    "New TRIPWIRE work stream tracing scam proceeds as they leave the bank through chains of mule accounts, often within "
    "minutes. WATCHTOWER's streaming temporal graph (closed in 2022) found mule accounts, but APP scam cash-outs follow "
    "different patterns: rapid splitting across new accounts and onward transfers to other banks. In 2023 Dr Henrik "
    "Saltmarsh's team developed temporal graph learning focused on paths from known scam payments, to predict where funds "
    "would go next so that the bank can hold onward payments. Median time to detect a cash-out path fell from 26 minutes "
    "(investigator tracing) to 11 minutes. Faster detection follows in 2024."
)
ov["CIN-2023-004"] = (
    "New ASSAY work stream extending the cash-flow engine acquired with Pelbrook Finance so that affordability is recalculated "
    "incrementally as new open-banking transactions arrive, instead of re-processing the whole history. This lets lending "
    "limits respond to changes in income or commitments within hours. Pelbrook's engine recomputed 12 months of transactions "
    "in about 4 seconds per customer, which was too slow for 2m customers daily. From September 2023 the team developed "
    "incremental state for income and commitment detection and verified it against full recomputation. Recalculation took "
    "60 ms per update, with 99.2% agreement, by year end. Integration of Pelbrook's platform is excluded."
)
ov["CIN-2022-005"] = (
    "Final phase of transformer document understanding for mortgage application packs. In 2022 a fine-tuned layout-aware "
    "model reached 93% field-extraction accuracy across packs of 20-40 mixed scanned and digital pages. The harder question "
    "was cross-document consistency: does income on payslips match salary credits on statements, and do names and addresses "
    "agree across documents? In the first half of 2023 the team developed entity linking across documents with tolerance "
    "rules learned from underwriter decisions. Inconsistency detection reached 91% recall at 95% precision. R&D ended in Q2 "
    "2023 with a codification note; mortgage process changes are excluded."
    " Dr Beatrix Hale's team led the work with Labs support."
)
ov["CIN-2022-003"] = (
    "Final phase of TRIPWIRE's remote-access tool detection. In 2022 a classifier using input-timing, screen-capture state "
    "and touch-geometry signals detected 79% of remote-access sessions on 12 tools at a 0.2% false-positive rate, while "
    "excluding assistive-technology patterns. New remote-access tools appear often, so the question for 2023 was whether "
    "detection generalised. The team evaluated on 7 tools not seen in training and added tool-agnostic features of input "
    "injection. Detection on unseen tools reached 81%, overall detection 87%, and false positives fell to 0.15%. R&D ended "
    "in Q3 2023. Customer intervention processes are excluded."
    " Dr Anjali Deshpande signed the boundary note, and the work used two OS updates as natural tests."
)
ov["CIN-2023-005"] = (
    "New LAMPLIGHTER work stream measuring when an LLM assistant crosses the line from giving information into giving "
    "regulated financial advice, which the bank's customer assistant must never do. Existing safety evaluations covered "
    "toxicity and general harms, not the regulatory advice boundary, which depends on subtle phrasing. In 2023 the team built "
    "a red-teaming set of 3,500 conversations annotated by compliance specialists and trained an advice-boundary classifier. "
    "It reached 0.88 F1 against specialist labels by year end. Hardening it against adversarial phrasings follows in 2024. "
    "Led by Dr Ines Albuquerque."
    " Compliance specialists in the conduct risk team annotated the data. Integration into live guardrails is excluded."
)
ov["CIN-2023-007"] = (
    "One-off LAMPLIGHTER project distilling a small language model that can run on the bank's own GPUs, for tasks where "
    "sending data to a hosted model was not acceptable. The question was whether a model of a few billion parameters, "
    "distilled from a larger model's outputs on banking tasks, could match the larger model on classification and extraction "
    "tasks. On 14 internal tasks the distilled model matched the larger model within 3 points on 11 tasks, but fell well short "
    "on multi-step reasoning tasks. Completed in-year and codified."
    " Dr Ines Albuquerque's team ran the work in the R&D tenancy, and only experimentation compute is claimed. The reasoning gap was recorded as an open question for the 2024 domain-adapted model."
)
ov["CIN-2023-014"] = (
    "One-off project retraining the voice spoof detector (from ECHO, closed in 2022) against new neural text-to-speech systems "
    "that could clone a voice from seconds of audio. The 2022 detector's miss rate on the 2022 corpus was 2.6%, but on 2023 "
    "voice-cloning tools it rose to 14%. The team extended the attack corpus with 9 new systems and fine-tuned the "
    "self-supervised front end, bringing the miss rate on 2023 tools to 3.9%. Completed in-year; contact-centre deployment is "
    "excluded."
    " The work was led by Dr Kofi Mensah-Barlow's Labs team, since Dr Oluwaseun Adeyemi had left in 2022. The corpus extension and fine-tuning recipe were codified. Cloning from very short audio samples remained an open question for later work."
)
ov["CIN-2023-009"] = (
    "New PORTCULLIS work stream on post-quantum signatures in card authorisation messages. Lattice-based signatures selected "
    "by NIST have much larger signatures and slower verification than the elliptic-curve signatures in use, and card "
    "authorisation has a strict time budget. In 2023 the team measured signature verification inside the authorisation path "
    "and tested batching and precomputation. Verification added 2.4 ms at p99 against a 1 ms allowance by year end. "
    "Continues into 2024. Led by Dr Lucia Ferrante and Elspeth Monro."
    " The main question for 2024 is whether precomputation of public-key data and moving verification off the critical path can close the gap. The final standard parameters are expected in 2024."
)
ov["CIN-2023-008"] = (
    "One-off pilot testing whether an LLM could translate COBOL modules to Java more reliably than the rule-based "
    "translation tools tested in 2020. Using the differential-testing harness built in 2020, the team translated 120 modules "
    "with a hosted model and checked behavioural equivalence. 71% of modules were equivalent after one pass and 84% after a "
    "repair loop that fed test failures back to the model, against 79% for the rule-based tool. Packed-decimal arithmetic "
    "remained the main failure. Completed in-year and codified."
    " Rory McAllister's architecture team ran the pilot over four months. Only experimentation compute was claimed, and the repair-loop prompts and failure taxonomy were codified for the 2024 follow-on work."
)
ov["CIN-2023-015"] = (
    "One-off project detecting payslips generated or altered with image-generation and editing tools, submitted in lending "
    "applications through Pelbrook's onboarding after the acquisition. The 2020 document-fraud classifier looked for "
    "editing traces that generated documents do not have. The team built a set of 2,000 generated and 6,000 genuine payslips "
    "and trained detectors combining layout consistency with arithmetic checks on tax and pay. Detection reached 88% at a 1% "
    "referral rate. Completed in-year."
    " Callum Rennie's lending engineering team and Dr Anjali Deshpande led the work from September 2023. Generated payslips often had internally consistent layouts but wrong tax arithmetic, which became the strongest signal. The method was codified; operational onboarding changes are excluded."
)
ov["CIN-2023-018"] = (
    "New LAMPLIGHTER work stream generating narrative summaries of fraud and scam cases for investigators, where every "
    "statement must be traceable to case evidence (payments, call notes, device data). Hosted LLMs produced fluent "
    "narratives that sometimes inferred facts not in the evidence. In 2023 the team applied the attribution-verification "
    "approach from the customer assistant to structured case data, reducing unsupported statements in narratives from 8% to "
    "2.5% on 600 cases. Continues into early 2024."
    " Dr Ines Albuquerque leads the work with fraud investigators, who rated narrative usefulness on a five-point scale; ratings rose from 3.1 to 3.9. The main open question is handling contradictory evidence within a case, which carries into 2024. Investigator workflow changes are excluded."
)
ov["CIN-2023-011"] = (
    "One-off project downscaling national flood-hazard models to individual properties in the mortgage book, for climate "
    "risk reporting. National models have cell sizes of tens of metres or more, and small differences in property elevation "
    "and flood defences change risk sharply. The team combined elevation data, property footprints and defence records in a "
    "statistical downscaling model, validated against historic insurance claims. Property-level risk ranking agreed with "
    "claims history at AUC 0.79. Completed in-year."
    " Dr Beatrix Hale's team ran the work with an external academic hydrologist. Properties near small watercourses were the main source of disagreement with claims history, which was recorded as an open question. The method was codified; climate risk reporting is excluded."
)
ov["CIN-2023-012"] = (
    "One-off Paycast project on fraud signals for account-to-account payments made through open-banking payment initiation at "
    "merchants, which lack card scheme fraud data. The team built features from merchant onboarding data, payer history and "
    "payment-initiation metadata, and tested them on a year of pilot traffic. Detection of confirmed fraud reached 69% at a "
    "0.5% referral rate, against 41% for the rules used. Completed in-year and codified; commercial roll-out is excluded."
    " Elspeth Monro led the work. Merchant onboarding features gave most of the gain, because fraudulent merchants were often newly registered. The main open question was first-time payers with no history, recorded in the codification note for later Paycast work."
)
ov["CIN-2023-016"] = (
    "One-off project on scheduling GPU training jobs in the segregated R&D tenancy, where regulatory controls prevented "
    "sharing GPUs between data domains. The question was whether jobs could be packed and pre-empted safely across isolated "
    "partitions without leaking data through shared memory. The team developed partition-aware scheduling with memory "
    "scrubbing between jobs, raising GPU utilisation from 38% to 71% with no residual data found in 500 scrub tests. "
    "Completed in-year; operation of the tenancy is excluded."
    " Nadia Verhoeven's platform team led the work with Labs. The scrub method and scheduling policy were codified, and the residual-data tests were repeated after a driver update with the same result."
)

aif = {}
aif["CIN-2023-001"] = dict(
    field="Computer science: natural language processing - attribution verification and constrained answer planning for grounded LLM generation in regulated financial domains",
    dates="Started March 2023; continues into 2024 and 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering and LAMPLIGHTER lead (competent professional; PhD natural language processing)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)",
            "Nadia Verhoeven, Group Chief Technology and Data Officer (competent professional)"],
    baseline_facts=[
        "From late 2022, hosted foundation models (ChatGPT-style assistants) could answer customer questions fluently but produced plausible, unsupported statements ('hallucinations').",
        "Retrieval-augmented generation (RAG), the standard 2023 method, retrieves relevant documents and asks the model to answer from them; published evaluations reported unsupported content in a significant share of answers.",
        "Cindral built a 4,000-question regulated-accuracy test set covering fees, eligibility, rights and complaints, labelled by product and compliance specialists.",
        "With a hosted model from a US foundation-model provider and standard RAG over current product terms, 6-9% of answers contained at least one unsupported financial statement, depending on prompt design.",
        "Published hallucination detectors (entailment-based) were evaluated on news and encyclopaedia text, and missed numerical and conditional errors common in banking terms.",
        "UK Consumer Duty (from July 2023) raised expectations on customer understanding and fair outcomes.",
    ],
    advance_facts=[
        "Unsupported financial statements below 1.5% (2023) and below 0.5% (programme target) on the 4,000-question set.",
        "A claim-level attribution verifier that handles numbers, conditions and exceptions in financial terms.",
        "Answer planning that selects the supporting facts before text is generated.",
        "An evaluation method that measures statement-level support, not answer-level similarity.",
    ],
    uncertainties=[
        ("Whether generated answers can be decomposed into checkable claims reliably enough for verification.",
         "Claim decomposition methods were new and untested on conditional financial language."),
        ("Whether an entailment-style verifier could be trained to detect numerical and conditional errors that general detectors miss.",
         "Training data for such errors did not exist; synthetic error generation had to be validated."),
        ("Whether constrained answer planning reduces unsupported content without making answers unhelpfully terse.",
         "The trade-off between faithfulness and helpfulness was unmeasured in this domain."),
        ("Whether results would hold as product terms change monthly.",
         "Verifier behaviour on new documents was unknown."),
    ],
    work_chronology=[
        ("March 2023", "Built 4,000-question test set; standard RAG baseline.", "6-9% unsupported statements across prompt designs."),
        ("May 2023", "Claim decomposition of answers.", "94% of claims correctly isolated on a 500-answer sample."),
        ("June 2023", "Off-the-shelf entailment verifier.", "Caught 52% of unsupported claims; missed most numerical errors."),
        ("August 2023", "Verifier fine-tuned on synthetic perturbations of terms (numbers, conditions, exceptions).", "Caught 83%; false flags 4%."),
        ("October 2023", "Constrained answer planning before generation.", "Unsupported statements 2.3%; helpfulness rating unchanged."),
        ("December 2023", "Verify-and-regenerate loop; test on terms changed in Q4.", "1.4% unsupported; stable on new terms."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: single-turn unsupported statements cut from 6-9% to 1.4%.",
        "Open for 2024: multi-turn conversations, where context from earlier turns changes what may be asserted; target below 0.5%.",
        "Hosted model usage for live customers, app integration and production inference are excluded; only experimentation compute in the R&D tenancy is claimed.",
    ],
    era_notes="2023: use 'LLM', 'foundation model', 'retrieval-augmented generation', 'hallucination', 'attribution'. Avoid 'agents', 'agentic', 'reasoning models'. Fictionalise vendors ('a US foundation-model provider').",
)
aif["CIN-2022-002"] = dict(
    field="Computer science: machine learning - incremental real-time detection of scam coaching within mobile payment journeys",
    dates="Continuing project (started March 2022). FY2023 phase January-December; planned close Q3 2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Cindral's 2022 result: an offline classifier over whole-session telemetry detected coached sessions with AUC 0.81.",
        "The offline model used the full session, including events after payment confirmation, which are unavailable when a decision is needed.",
        "Using only events before payee confirmation, the 2022 model's AUC fell to 0.71.",
        "First-time large payments (house deposits, car purchases) were the main source of confusion with coaching.",
        "No published method made in-journey scam-coaching decisions.",
    ],
    advance_facts=[
        "AUC of at least 0.83 at the decision point before payee confirmation.",
        "Decisions within 150 ms of the triggering event.",
        "Flag at least 55% of scam payments at a 1-in-60 intervention rate.",
    ],
    uncertainties=[
        ("Whether an incremental sequence model could recover the accuracy lost by truncating sessions.",
         "Early-session signals were weak; the recoverable information was unknown."),
        ("Where in the journey to place the decision to balance accuracy and timeliness.",
         "Later decisions are more accurate but leave less room to intervene."),
        ("How to separate first-time large payments from coaching.",
         "Both show hesitation and unfamiliar navigation."),
    ],
    work_chronology=[
        ("January 2023", "Truncated-session evaluation.", "AUC 0.71 before confirmation."),
        ("March 2023", "Incremental sequence model updated per event.", "AUC 0.79 at payee screen."),
        ("May 2023", "Decision-point study across four journey positions.", "Before payee confirmation chosen; AUC 0.82."),
        ("July 2023", "Payment-purpose and payee-history context.", "First-large-payment false flags down 31%."),
        ("September 2023", "Latency work.", "120 ms p99."),
        ("November 2023", "Live shadow evaluation.", "AUC 0.84; 61% of scam payments flagged at 1-in-60."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: in-journey detection at AUC 0.84 within 120 ms.",
        "Open for 2024: robustness as scammers adapt scripts once interventions are visible.",
        "Customer intervention design, contact strategies and reimbursement are excluded.",
    ],
    era_notes="2023: use 'APP scams', 'incremental sequence model', 'in-journey detection'. Avoid 'agents', 'agentic'.",
)
aif["CIN-2020-001"] = dict(
    field="Computer science: machine learning - cross-cycle and cross-population validation of explainable cash-flow credit models",
    dates="Continuing project (started April 2020). Final phase January-September 2023; R&D ended September 2023.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Callum Rennie, Director of Lending Engineering (competent professional; from September 2023)"],
    baseline_facts=[
        "Cindral's 2022 result: real-terms features and essential-spend ratios recovered Gini from 0.53 to 0.58 on H2 2022 applications, with 2.8% reason-code flips.",
        "Validation had used periods separately; no test across a full cycle (low rates, pandemic, inflation) existed.",
        "From June 2023 Pelbrook Finance's applicants (younger, more thin-file) were a new population.",
        "Published validation practice did not address explanation stability across populations.",
        "Codification required model-risk acceptance.",
    ],
    advance_facts=[
        "Gini of at least 0.57 across the full 2019-2023 sample.",
        "Gini of at least 0.55 on Pelbrook applicants without retraining.",
        "Reason-code flips below 3% in all segments.",
    ],
    uncertainties=[
        ("Whether real-terms features remain stable across all three regimes together.",
         "Interaction between regimes was untested."),
        ("Whether the model transfers to Pelbrook's population.",
         "Population differences were large."),
        ("Whether explanations stay stable for thin-file Pelbrook applicants.",
         "Fewer transactions make attributions noisier."),
    ],
    work_chronology=[
        ("January 2023", "Assembled 2019-2023 validation sample.", "1.6m applications."),
        ("March 2023", "Full-cycle evaluation.", "Gini 0.58; flips 2.7%."),
        ("June 2023", "Pelbrook applicant data received after acquisition.", "Data mapped."),
        ("July 2023", "Pelbrook evaluation.", "Gini 0.56; flips 2.9%."),
        ("September 2023", "Model-risk acceptance; boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: model validated across cycle and populations; codified.",
        "R&D ended in September 2023 at the competent professional's boundary sign-off.",
        "Productionisation, integration with Pelbrook's platform and monitoring are excluded.",
    ],
    era_notes="2023: use 'explainability', 'monotonic gradient boosting', 'validation'. Avoid 'agents'.",
    hard_negative=None,
)
aif["CIN-2022-001"] = dict(
    field="Computer science: applied cryptography - HSM-resident hybrid post-quantum key exchange for payment TLS",
    dates="Continuing project (started August 2022). FY2023 phase January-December; planned close Q3 2025.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and PORTCULLIS lead (competent professional; PhD cryptography)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2022 result: software hybrid key exchange (elliptic curve plus the NIST-selected lattice KEM) in internal payment TLS with 11 ms p99 overhead at 9,000 handshakes/s.",
        "Post-quantum private keys were held in software for test, which is not acceptable for production keys.",
        "Fragmentation issues on two legacy network paths had been fixed by message packing.",
        "In 2023 a payment HSM vendor released beta firmware with lattice primitives; throughput figures were not published.",
        "NIST published draft standards in August 2023; final parameters were expected in 2024.",
    ],
    advance_facts=[
        "Post-quantum key generation and decapsulation inside the HSM.",
        "Handshake overhead below 5 ms at 9,000 handshakes/s.",
        "Design ready to switch to final parameters.",
    ],
    uncertainties=[
        ("Whether HSM throughput for lattice operations would support peak handshake rates.",
         "Beta firmware performance was unknown."),
        ("Whether session-key caching could cut HSM load without weakening forward secrecy.",
         "Caching trades security properties for throughput."),
        ("Whether draft-parameter changes would require redesign.",
         "Drafts could still change."),
    ],
    work_chronology=[
        ("February 2023", "Beta firmware integration.", "HSM-resident decapsulation working."),
        ("March 2023", "Load test.", "Overhead 19 ms: HSM saturated at 6,000 handshakes/s."),
        ("May 2023", "Batching of decapsulation requests.", "Overhead 8 ms."),
        ("July 2023", "Session-key caching with short lifetimes; security review.", "Overhead 4 ms; forward-secrecy window 60 s accepted."),
        ("September 2023", "Draft-standard parameter update.", "No redesign needed."),
        ("December 2023", "Final 2023 load test.", "3 ms p99 overhead at 9,000 handshakes/s."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: HSM-resident hybrid exchange at 3 ms overhead.",
        "Open for 2024: final standard parameters and key rotation under HSM session limits.",
        "Estate-wide rollout is excluded.",
    ],
    era_notes="2023: use 'post-quantum', 'lattice KEM', 'draft FIPS standards (August 2023)', 'HSM'. Avoid citing final FIPS 203 (August 2024).",
)
aif["CIN-2023-002"] = dict(
    field="Computer science: natural language processing - omission-aware summarisation of long complaint files with regulatory fact fidelity",
    dates="Started April 2023; continues to Q2 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Complaint files at Cindral average 60 pages (emails, call notes, letters); case handlers spend about 40 minutes reading each.",
        "Prompt-based summarisation with a hosted LLM omitted at least one regulatory-relevant fact (dates, promises, vulnerability disclosures, redress offers) in 11% of summaries.",
        "Standard summarisation metrics (n-gram overlap, embedding similarity) gave high scores to summaries with such omissions.",
        "Published factual-consistency metrics checked that summary content is supported, not that required content is present.",
        "No annotated complaint dataset existed.",
    ],
    advance_facts=[
        "Omissions of regulatory facts in under 2.5% of summaries (2023).",
        "An omission detector agreeing with specialist review in at least 90% of cases.",
        "Summaries handled for files up to 100 pages in 2023, extended later.",
    ],
    uncertainties=[
        ("Whether regulatory facts can be extracted reliably from messy complaint files.",
         "Facts are spread across informal text and call notes."),
        ("Whether an omission detector can guide generation without making summaries too long.",
         "Coverage and brevity conflict."),
        ("Whether the detector agrees with specialists.",
         "Specialists' judgements of relevance vary."),
    ],
    work_chronology=[
        ("April 2023", "Annotated 1,200 files with regulatory facts.", "Inter-annotator agreement 88%."),
        ("June 2023", "Baseline prompt-based summaries.", "Omissions in 11%."),
        ("August 2023", "Fact extraction and omission detector.", "Agreement with specialists 91%."),
        ("October 2023", "Detector-guided regeneration.", "Omissions 3.4%; length +18%."),
        ("December 2023", "Fact-coverage planning with length budget.", "Omissions 2.1%; length +9%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: omission detector and guided summarisation (2.1%) for files up to 100 pages.",
        "Open for 2024: files over 200 pages, beyond model context limits.",
        "Case-handling workflow changes are excluded.",
    ],
    era_notes="2023: use 'LLM', 'summarisation', 'factual consistency'. Avoid 'agents', 'long-context models' as a solved capability.",
)
aif["CIN-2023-003"] = dict(
    field="Computer science: machine learning - pre-trained transformer models of raw transaction sequences for consumer credit risk",
    dates="Started May 2023; continues into 2024 and 2025.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Callum Rennie, Director of Lending Engineering (competent professional; from September 2023)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's credit models used hand-built cash-flow features with monotonic gradient boosting (Gini 0.59 on Cindral applications; CIN-2020-001).",
        "Hand-built features summarise transactions and lose order and fine-grained patterns.",
        "Transformer models of event sequences were published in research for transaction data, mainly for fraud and recommendation, at smaller scale.",
        "No published work showed a pre-trained transaction transformer meeting UK consumer-credit calibration and explanation needs.",
        "Pelbrook Finance's team, joining in September 2023, had built cash-flow models for thin-file applicants.",
    ],
    advance_facts=[
        "Gini at least 0.62 on Cindral applications (2023).",
        "Pre-training on billions of transactions within the R&D tenancy.",
        "Groundwork for calibration across Cindral and Pelbrook populations (2024) and explanations (2025).",
    ],
    uncertainties=[
        ("Whether self-supervised pre-training on transactions transfers to default prediction.",
         "Transfer had only been shown for other tasks."),
        ("How to tokenise transactions (amount, merchant, time) for the model.",
         "Tokenisation choices affect learning; no standard existed."),
        ("Whether gains hold for thin-file applicants.",
         "Short histories give the model little context."),
    ],
    work_chronology=[
        ("May 2023", "Tokenisation design: amount buckets, merchant categories, time gaps.", "Three schemes compared."),
        ("July 2023", "Pre-training on 6bn anonymised transactions.", "Pre-training converged in 11 days."),
        ("September 2023", "Fine-tuning for 12-month default; Pelbrook team joins.", "Gini 0.61."),
        ("November 2023", "Hybrid head combining sequence embedding and bureau features.", "Gini 0.63."),
        ("December 2023", "Thin-file evaluation.", "Gini 0.55 vs 0.52 for GBM on thin files."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: pre-trained sequence model at Gini 0.63.",
        "Open for 2024: calibration across Cindral and Pelbrook populations.",
        "Lending policy, platform integration and production inference are excluded; only R&D-tenancy training compute is claimed.",
    ],
    era_notes="2023: use 'transformer', 'self-supervised pre-training', 'sequence model'. Avoid 'agents', 'foundation model for banking' marketing.",
)
aif["CIN-2023-006"] = dict(
    field="Computer science: machine learning - temporal graph learning for predicting the onward path of scam proceeds through mule accounts",
    dates="Started March 2023; continues to Q3 2024.",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)",
            "Dr Anjali Deshpande, Head of Scam Prevention Science (competent professional)"],
    baseline_facts=[
        "WATCHTOWER (closed 2022) detected mule accounts with a streaming temporal GNN (74% recall, 90-second alerting), but did not trace specific scam payments.",
        "After a confirmed APP scam payment, investigators traced the onward path manually; median 26 minutes to identify cash-out accounts, by which time funds had usually left.",
        "Cash-out patterns split funds across several new accounts and onward payments to other banks within minutes.",
        "Published path-prediction methods on temporal graphs (link prediction) were evaluated on social and citation networks.",
        "Holding an onward payment requires naming the specific account quickly and with high precision.",
    ],
    advance_facts=[
        "Predict next-hop accounts of scam proceeds with precision at least 80%.",
        "Median time to identify a cash-out path under 12 minutes (2023), towards 5 minutes.",
        "Operate on the streaming payment graph.",
    ],
    uncertainties=[
        ("Whether next hops of scam funds can be predicted from graph history.",
         "Mule paths are adaptive and short-lived."),
        ("Whether path prediction can run fast enough on the streaming graph.",
         "Path queries are expensive."),
        ("Whether precision can be high enough to justify holding payments.",
         "False holds affect genuine customers."),
    ],
    work_chronology=[
        ("March 2023", "Assembled 4,200 traced scam paths.", "Median investigator time 26 minutes."),
        ("May 2023", "Temporal link-prediction baseline.", "Next-hop precision 61%."),
        ("July 2023", "Path-conditioned message passing from the scam payment.", "Precision 77%."),
        ("September 2023", "Account-age and first-inbound features.", "Precision 82%."),
        ("December 2023", "Streaming deployment in shadow.", "Median 11 minutes to path."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: next-hop precision 82%; median 11 minutes.",
        "Open for 2024: reaching under 5 minutes.",
        "Payment-holding procedures and inter-bank recovery are excluded.",
    ],
    era_notes="2023: use 'temporal graph learning', 'link prediction', 'APP scams'. Avoid 'agents'.",
)
aif["CIN-2023-004"] = dict(
    field="Computer science: data systems and machine learning - incremental affordability inference from streaming open-banking transactions",
    dates="Started September 2023 (with Pelbrook engineers); continues to Q1 2024.",
    people=["Callum Rennie, Director of Lending Engineering (competent professional; ex-CTO Pelbrook Finance)",
            "Dr Beatrix Hale, Head of Credit Decision Science (competent professional)"],
    baseline_facts=[
        "Pelbrook Finance's cash-flow engine, acquired in June 2023, recomputed income and commitments from 12 months of transactions in about 4 s per customer.",
        "Daily recomputation for 2m Cindral customers with open-banking consent was not feasible.",
        "Income detection relied on clustering of recurring credits; commitments on recurring debits; both were batch algorithms.",
        "Published incremental clustering methods do not handle recurring-payment periodicity with irregular dates.",
        "Pelbrook's own work before September 2023 is claimed by Pelbrook for its period and is not included here.",
    ],
    advance_facts=[
        "Update affordability within 100 ms per new transaction.",
        "Agreement with full recomputation in at least 99% of customers.",
        "Handle irregular income (shift work, self-employment).",
    ],
    uncertainties=[
        ("Whether recurring-payment detection can be maintained incrementally.",
         "Periodicity detection usually needs full history."),
        ("Whether incremental state drifts from full recomputation over time.",
         "Errors may accumulate."),
        ("How to handle irregular income incrementally.",
         "Irregular patterns change interpretation as data arrives."),
    ],
    work_chronology=[
        ("September 2023", "Profiled Pelbrook engine.", "4.1 s per customer recompute."),
        ("October 2023", "Incremental periodicity state per payee.", "70 ms per update; 97.8% agreement."),
        ("November 2023", "Drift correction with periodic partial recompute.", "98.9% agreement."),
        ("December 2023", "Irregular-income handling.", "99.2% agreement; 60 ms per update."),
        ("December 2023", "Self-employed analysis.", "Self-employed agreement 95.1%: open for 2024."),
    ],
    outcome_and_boundary=[
        "Resolved in 2023: incremental affordability at 60 ms with 99.2% agreement.",
        "Open for Q1 2024: self-employed income patterns.",
        "Integration of Pelbrook's platform onto group systems is excluded as routine.",
    ],
    era_notes="2023: use 'open banking', 'incremental computation'. Avoid 'agents', 'LLM' (not used here).",
)
aif["CIN-2022-005"] = dict(
    field="Computer science: machine learning - cross-document entity linking and consistency checking in multi-document mortgage packs",
    dates="Continuing project (started 2022). Final phase January-June 2023; R&D ended June 2023.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2022 result: a fine-tuned layout-aware transformer reached 93% field-extraction accuracy on packs of 20-40 mixed pages.",
        "Underwriters spend most of their review time checking consistency across documents, not reading single fields.",
        "Published document-understanding models worked on single documents.",
        "Legitimate differences (name variants, rounding, pay timing) make naive comparison raise many false inconsistencies.",
        "About 8% of documents were low-quality scans or handwritten annotations.",
    ],
    advance_facts=[
        "Inconsistency detection with at least 90% recall at 95% precision.",
        "Entity linking across documents tolerant of legitimate variation.",
        "Codified method for mortgage operations.",
    ],
    uncertainties=[
        ("Whether entities can be linked reliably across heterogeneous documents.",
         "Formats and naming vary widely."),
        ("Whether tolerance rules can be learned from underwriter decisions.",
         "Underwriter decisions are inconsistent."),
        ("Whether low-quality scans would dominate errors.",
         "Extraction errors propagate into consistency checks."),
    ],
    work_chronology=[
        ("January 2023", "Cross-document entity linking.", "Linking accuracy 95%."),
        ("March 2023", "Learned tolerance rules from 9,000 underwriter decisions.", "Precision 92%."),
        ("April 2023", "Scan-quality-aware confidence.", "Precision 95%; recall 88%."),
        ("May 2023", "Extended checks to valuation documents.", "Recall 91%."),
        ("June 2023", "Codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 91% recall at 95% precision.",
        "R&D ended in June 2023.",
        "Mortgage process changes and deployment are excluded.",
    ],
    era_notes="2023: use 'layout-aware transformer', 'document understanding'. Avoid 'agents'.",
)
aif["CIN-2022-003"] = dict(
    field="Computer science: mobile security and machine learning - tool-agnostic detection of remote-access control of banking sessions",
    dates="Continuing project (started April 2022). Final phase January-September 2023; R&D ended September 2023.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science (competent professional)"],
    baseline_facts=[
        "Cindral's 2022 result: in-app telemetry classifier detected 79% of remote-access sessions across 12 tools at 0.2% false positives.",
        "Assistive-technology users were excluded from false flags by pattern rules.",
        "New remote-access tools and versions appeared roughly monthly.",
        "The 2022 model had only been tested on tools seen in training.",
        "No published tool-agnostic detection method existed.",
    ],
    advance_facts=[
        "At least 80% detection on tools not seen in training.",
        "False positives at or below 0.15%.",
        "Overall detection above 85%.",
    ],
    uncertainties=[
        ("Whether input-injection signatures are shared across tools.",
         "Tools implement injection differently."),
        ("Whether new OS versions would remove signals.",
         "OS changes were frequent."),
        ("Whether false positives could fall while detection generalises.",
         "Broader features may flag more genuine sessions."),
    ],
    work_chronology=[
        ("January 2023", "Captured 7 unseen tools.", "2022 model detected 58% of unseen-tool sessions."),
        ("March 2023", "Tool-agnostic injection features (event provenance, timing quantisation).", "Unseen detection 76%."),
        ("May 2023", "OS-version-robust feature set.", "Stable across two OS updates."),
        ("July 2023", "Assistive-technology profile learning.", "False positives 0.15%."),
        ("September 2023", "Final evaluation; boundary sign-off.", "Unseen 81%; overall 87%; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: tool-agnostic detection (81% unseen, 87% overall) at 0.15% false positives.",
        "R&D ended in September 2023.",
        "Customer intervention processes are excluded.",
    ],
    era_notes="2023: use 'remote-access tools', 'telemetry'. Avoid 'agents'.",
)

build(2023, context, ov, aif)
