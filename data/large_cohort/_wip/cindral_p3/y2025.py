import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2025 was a steady year for Cindral Bank Group plc (turnover about 6.2bn, about 25,800 staff). It is the bank's first "
    "claim under the merged R&D scheme, which applies to accounting periods beginning on or after 1 April 2024; this period "
    "began on 1 January 2025. Cindral performs its own R&D as the decision-maker and does no contract R&D for customers. "
    "Kingsmere Partners LLP (Fiona Kerr) ran a contracted-out review and found nothing to claim as a contractor. Under the "
    "merged scheme's overseas restriction, costs of the offshore testing provider's workers were excluded in full, and no "
    "qualifying exception was claimed. The colleague knowledge assistant was not claimed this year: Dr Ines Albuquerque "
    "classified its 2025 work as product enhancement. TRIPWIRE's coaching detection and PORTCULLIS's hybrid post-quantum TLS "
    "closed with boundary sign-offs, and estate rollout and live operations are excluded. LAMPLIGHTER took the customer "
    "assistant into the voice channel, preference-tuned the bank's domain language model, quantised it for on-premise GPUs, "
    "and extended agent work to multi-step plans with formal checks on every tool call. ASSAY worked on explanations for its "
    "transaction-sequence model. On the claim process, the CCM-agreed time-diary method is unchanged. Data and cloud costs "
    "cover R&D-tenancy training and experimentation only. Group Head of Tax Philippa Rowntree's methodology note to the CCM "
    "covers the scheme change and the overseas exclusion; Daniel Osei keeps the evidence pack."
)

ov = {}
ov["CIN-2023-001"] = (
    "LAMPLIGHTER's grounded customer assistant in its third year, and the largest project in the claim. By the end of 2024 "
    "conversation-state tracking and verification against both documents and dialogue state had cut unsupported financial "
    "statements in multi-turn text conversations to 0.6% on the bank's 1,500-conversation test set. In 2025 the assistant was "
    "extended to the telephone channel, where speech recognition errors on product names, amounts and account terms "
    "propagate into retrieval and verification. With speech recognition in the pipeline, unsupported statements rose to 2.7%. "
    "Dr Ines Albuquerque's team developed uncertainty-aware retrieval that uses alternative recognition hypotheses, and "
    "confirmation turns triggered only when a critical value is uncertain. Unsupported statements on voice fell to 0.9%, and "
    "text reached the 0.5% target. Live telephony deployment is excluded. Continues beyond FY2025."
)
ov["CIN-2023-003"] = (
    "ASSAY's transaction-sequence credit model in its third year. By the end of 2024 a transformer pre-trained on 6bn "
    "transactions reached Gini 0.63 with calibration error of 0.4 points on Cindral and 0.6 on Pelbrook applicants. Lenders "
    "must give specific reasons when they decline an application, but attribution methods applied to transformer models gave "
    "reasons that were unstable and sometimes did not reflect what actually changed the decision. In 2025 Dr Beatrix Hale and "
    "Callum Rennie's team developed concept-level attributions over groups of transactions (for example 'irregular income', "
    "'rising use of credit'), validated by counterfactual tests. Reasons matched counterfactual effects in 94% of cases, and "
    "reasons changed for only 2.4% of near-identical applicants. Continues beyond FY2025."
)
ov["CIN-2024-004"] = (
    "LAMPLIGHTER's domain-adapted banking language model in its second year. In 2024 continued pre-training of an "
    "8bn-parameter open-weight model on a 40bn-token banking corpus gave 1.1% unsupported statements in the LAMPLIGHTER "
    "pipeline, against 1.6% for a much larger general model. Reducing unsupported statements further by simply refusing more "
    "questions would make the assistant unhelpful. In 2025 the team developed preference tuning in which preference pairs "
    "are generated from the attribution verifier's judgements, so the model learns to prefer supported, complete answers. "
    "Unsupported statements fell to 0.7%, refusal rates stayed at 3%, and specialist helpfulness ratings were unchanged. "
    "Continues beyond FY2025."
    " Dr Ines Albuquerque leads the work."
)
ov["CIN-2022-002"] = (
    "Final year of TRIPWIRE's coaching detection. By the end of 2024 adversarial retraining on simulated scam scripts and "
    "cross-channel signals had restored detection of coached sessions to 63% of scam payments at a 1-in-60 intervention "
    "rate, after scammers adapted to the October 2024 reimbursement regime. The remaining question was whether detection "
    "would stay stable as adaptation continued. In 2025 Dr Anjali Deshpande's team ran quarterly adaptation cycles with "
    "script-drift monitoring and a stability constraint against forgetting older scripts. Detection held between 64% and 66% "
    "through three rounds of observed script changes. R&D ended in Q3 2025 with a boundary sign-off; live operations and "
    "retraining after that are excluded."
)
ov["CIN-2024-003"] = (
    "LAMPLIGHTER's agentic payment-dispute workflow in its second year. In 2024 a single LLM agent with a policy verifier on "
    "every tool call gathered complete evidence in 71% of 2,000 test disputes with zero unauthorised actions. Incomplete "
    "cases usually needed several dependent steps, such as checking a merchant's response before requesting chargeback "
    "documents. In 2025 the team developed multi-step plans in which each step declares formal pre-conditions (what must be "
    "known and permitted before the step runs) checked by the verifier before execution. Completeness rose to 84% with zero "
    "unauthorised actions, and handler time per case fell from 35 to 12 minutes in trials. Continues beyond FY2025."
)
ov["CIN-2022-001"] = (
    "Final year of PORTCULLIS's hybrid post-quantum TLS for the payment estate. By the end of 2024 FIPS 203 ML-KEM hybrid key "
    "exchange ran in production-grade HSM firmware with keys rotated every 15 minutes, at 3.2 ms overhead at 9,000 "
    "handshakes per second. Seasonal peaks reach 14,000 handshakes per second, beyond what had been tested. In 2025 the team "
    "load-tested at peak, found HSM queueing that raised overhead to 7 ms, and developed adaptive batching tied to queue "
    "depth. Overhead at peak fell to 3.6 ms. The design was proven and codified, and R&D ended in Q3 2025 with a boundary "
    "sign-off. Estate-wide rollout is excluded. Led by Dr Lucia Ferrante."
)
ov["CIN-2024-002"] = (
    "TRIPWIRE's scam-content detection in its second year. In 2024 a detector based on persuasion structure, rather than "
    "writing style, caught 86% of LLM-written scam text messages that customers forwarded, at a 1% false-positive rate. In "
    "2025 scammers increasingly used images (fake screenshots, invoices, QR codes) and voice notes, which the text detector "
    "could not read. The team extended detection to images through text and layout extraction, and to voice notes through "
    "transcription combined with synthetic-voice cues from earlier spoofing work. Image scams were detected at 81% and voice "
    "notes at 74%, both at 1% false positives. Continues beyond FY2025. Led by Dr Anjali Deshpande."
)
ov["CIN-2025-003"] = (
    "New LAMPLIGHTER work stream quantising the bank's domain language model to 4-bit precision so that it can run on the "
    "bank's own GPUs at lower cost, without losing regulated accuracy. Published quantisation methods reported small losses "
    "on general benchmarks, but numbers, fees and conditions in banking answers are especially sensitive to precision. Naive "
    "4-bit quantisation raised unsupported statements from 0.7% to 1.3%. In 2025 the team developed quantisation with "
    "precision preserved for layers and tokens most involved in numbers, calibrated on banking text. Unsupported statements "
    "were 0.75% at 4-bit, with memory cut by 70%. Production serving is excluded."
    " Dr Ines Albuquerque leads the work in the R&D tenancy."
)
ov["CIN-2023-002"] = (
    "Final phase of LAMPLIGHTER's complaint summarisation. By the end of 2024 hierarchical summarisation with explicit "
    "carry-forward of regulatory facts and cross-section consistency checks cut omissions on files over 200 pages from 9% to "
    "2.4%. In the first half of 2025 the team validated the method on complaint types not represented in earlier test sets "
    "(fraud reimbursement disputes under the new regime, and bereavement cases), and on files with scanned letters. Omissions "
    "were 2.2% across all lengths and types, and specialist agreement with the omission detector was 92%. R&D ended in Q2 "
    "2025 with a boundary sign-off; case-handling workflow changes are excluded."
)
ov["CIN-2025-001"] = (
    "New LAMPLIGHTER work stream building a general verifier that checks any agent's proposed action against the customer's "
    "mandate and the bank's policy before execution, generalising the dispute-specific checks from 2024. Agents planned for "
    "2025-26 (payments servicing, account maintenance) need a common, auditable method rather than a hand-built checker per "
    "workflow. The team designed a formal policy language for mandates, permissions and data access, and a verifier that "
    "evaluates each tool call against it. On 12,000 seeded unsafe actions the verifier blocked 99.6%, with 1.2% of legitimate "
    "actions blocked. Continues beyond FY2025."
    " Dr Ines Albuquerque leads the work with Dr Lucia Ferrante, who brings security expertise."
)
ov["CIN-2025-004"] = (
    "New ASSAY work stream generating actionable counterfactual explanations for declined applicants when the decision comes "
    "from a transaction-sequence model: what realistic change in their financial behaviour would lead to approval. Published "
    "counterfactual methods were designed for tabular models and produced unrealistic sequences when applied to transaction "
    "histories. The team developed constrained generation of plausible transaction histories that change only what a customer "
    "could actually change, and tested them with credit specialists. 87% of counterfactuals were rated realistic and "
    "actionable. Continues beyond FY2025."
    " Dr Beatrix Hale leads the work with Callum Rennie's team, using the concept library from the main sequence-model work stream. The main open question is how to keep counterfactuals consistent with the concept-level reasons in the same notice."
)
ov["CIN-2025-002"] = (
    "New TRIPWIRE work stream detecting scam scripts in real time on customers' calls to the bank, where a scammer may be "
    "coaching the customer on another line or the customer repeats a scammer's story. The question was whether streaming "
    "transcription and a classifier of scam narratives could flag calls within the first minutes, with consent and privacy "
    "controls, without disrupting genuine calls. On 3,000 consented historic calls, the model flagged 71% of scam-related "
    "calls within 90 seconds at a 2% false-flag rate. Continues beyond FY2025. Led by Dr Anjali Deshpande."
    " Privacy and consent controls were designed with the data protection officer."
)
ov["CIN-2024-011"] = (
    "Final phase of equivalence testing for COBOL modules translated to Java with LLMs. In 2024 property-based tests "
    "targeted at packed-decimal edge cases and record boundaries raised behavioural equivalence to 93% across 300 modules and "
    "found 41 subtle defects. In the first half of 2025 the team extended test generation to file-handling and error paths, "
    "and added formal checks of decimal arithmetic for the highest-risk modules. Equivalence reached 97% on a further 400 "
    "modules. R&D ended in Q2 2025 with a codification note; the modernisation programme's translation work is excluded."
    " Rory McAllister's architecture team led the final phase with Labs support."
)
ov["CIN-2024-005"] = (
    "Final phase of PORTCULLIS's post-quantum key exchange in the Cindral Go app. In 2024 an adaptive hybrid scheme that "
    "negotiates parameters by device capability cut handshake overhead on the slowest 10% of handsets from 210 ms to 95 ms. "
    "In the first half of 2025 the team validated the scheme across 420 handset models in a staff trial, fixed a fallback "
    "failure on 6 models with modified operating systems, and measured battery cost. Overhead on the slowest 10% was 90 ms and "
    "battery cost was negligible. R&D ended in Q2 2025; app release is excluded."
    " Dr Lucia Ferrante signed the boundary note."
)
ov["CIN-2025-006"] = (
    "One-off project testing confidential-computing enclaves to let several banks pool fraud data for joint analysis, with "
    "each bank's data visible only inside hardware-protected enclaves. VEILMIST's federated learning (closed 2022) shared "
    "model updates, not data; some analyses need record-level joins across banks. The question was whether enclave-based "
    "joins could run at useful scale and resist known side-channel attacks. A two-bank pilot joined 40m records in 3 hours, "
    "and side-channel tests found one leak, fixed by oblivious access patterns. Completed in-year and codified."
    " Dr Fen Zhou had left by 2025, so Dr Lucia Ferrante led the pilot with Dr Henrik Saltmarsh. The oblivious-access method and side-channel test results were codified, and no data-sharing arrangement followed."
)
ov["CIN-2025-005"] = (
    "One-off project making legacy mortgage deeds searchable: about 1.1m scanned documents, many handwritten or typed in the "
    "1970s-90s, needed for redemption and title queries. Standard optical character recognition failed on old handwriting "
    "and stamps, and retrieval over noisy text missed key clauses. The team fine-tuned a handwriting recognition model on "
    "8,000 transcribed deed pages and built retrieval tolerant of recognition errors. Clause retrieval reached 89% recall on "
    "a 500-query test set. Completed in-year; operational use is excluded."
    " Dr Ines Albuquerque's team led the work with the mortgage operations team over six months. Stamps and marginal notes remained the main error source and were recorded as an open question. The recognition model and retrieval method were codified."
)
ov["CIN-2025-008"] = (
    "One-off project detecting deepfake video injected into video onboarding, where attackers feed synthetic video directly "
    "into the camera stream instead of holding up a photo. Earlier liveness checks (2016-2020) assumed a physical camera. The "
    "team combined camera-stream integrity signals with detection of generation artefacts, and tested on 2,600 injection "
    "attacks built with 2025 face-swap tools. Detection reached 93% at a 2% genuine rejection rate. Completed in-year and "
    "codified; onboarding journey changes are excluded."
    " Dr Anjali Deshpande led the work over five months. Camera-stream integrity signals caught most injection attacks, while artefact detection handled attacks that spoofed a genuine camera. The two methods and their failure cases were written into a codification note."
)
ov["CIN-2025-012"] = (
    "One-off pilot testing interoperability between tokenised-deposit ledgers of two banks for wholesale settlement, "
    "revisiting the 2021 pilot whose time-locks caused liquidity lock-ups of up to 40 minutes. The question was whether a "
    "shared settlement protocol with finality-linked expiry could achieve atomic settlement without long lock-ups. The pilot "
    "settled 12,000 test transactions atomically with lock-ups under 20 seconds. Completed in-year; the bank has not decided "
    "to proceed, and commercial work is excluded."
    " Dr Lucia Ferrante led the pilot with one partner bank. Finality-linked expiry reused the deterministic ordering ideas from the 2016-18 LODESTONE ledger work, which the codification note records. Legal and commercial assessments are excluded."
)
ov["CIN-2025-009"] = (
    "One-off project developing statistical tests for drift in the outputs of the bank's LLM assistants over time: changes "
    "in tone, length, refusal rates or factual behaviour after model or prompt updates, or as customer questions change. "
    "Classic drift tests work on numeric features, not free text. The team developed embedding-based and claim-level drift "
    "statistics, and validated them on 14 historic update events. The tests detected 13 of the 14 with two false alarms over "
    "six months. Completed in-year and codified; monitoring operations are excluded."
    " Dr Kofi Mensah-Barlow's Labs team led the work with the AI engineering team."
    " The false alarms were linked to seasonal changes in questions."
)
ov["CIN-2025-007"] = (
    "One-off project extending the 2021 digital twin of payment operations to include the rich structured data carried by "
    "the new payment message standard, so that resilience scenarios can model how data quality problems propagate. The "
    "question was whether data-quality failures could be simulated realistically. Calibrated on six months of message "
    "telemetry, the twin reproduced three past data-related incidents with recovery times within 15% of actual. Completed "
    "in-year and codified; resilience testing operations are excluded."
    " Rory McAllister's team led the work over five months. The fourth past incident could not be reproduced because it involved a third-party outage outside the model's scope. This was recorded as an open question in the codification note."
)

aif = {}
aif["CIN-2023-001"] = dict(
    field="Computer science: natural language processing and speech - uncertainty-aware grounded generation for voice-channel LLM assistants",
    dates="Continuing project (started March 2023). FY2025 phase January-December; continues beyond FY2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering and LAMPLIGHTER lead (competent professional; PhD NLP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)",
            "Nadia Verhoeven, Group Chief Technology and Data Officer (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: conversation-state tracking and verification against documents and dialogue state cut unsupported statements in multi-turn text conversations from 3.2% to 0.6% on the 1,500-conversation test set; single-turn 1.2%.",
        "About 60% of customer contacts are by telephone.",
        "Putting speech recognition in front of the 2024 pipeline raised unsupported statements to 2.7% on a 1,000-call test set.",
        "Speech recognition word error rate on banking terms (product names, amounts, sort codes) was 9%, against 5% overall.",
        "Published spoken-dialogue systems passed only the single best recognition hypothesis to downstream components.",
        "Asking customers to confirm every value makes calls long and frustrating.",
    ],
    advance_facts=[
        "Unsupported statements below 1% on voice conversations.",
        "Reach the 0.5% target on text conversations.",
        "Use of alternative recognition hypotheses in retrieval and verification.",
        "Confirmation turns only when critical values are uncertain (under 15% of calls).",
    ],
    uncertainties=[
        ("Whether retrieval and verification can use multiple recognition hypotheses without increasing errors.",
         "Multiple hypotheses can retrieve wrong documents; the net effect was unknown."),
        ("How to decide which values are critical and uncertain enough to confirm.",
         "Criticality depends on context and the cost of error."),
        ("Whether text-channel gains carry to voice.",
         "Spoken conversations are less structured."),
    ],
    work_chronology=[
        ("January 2025", "1,000-call voice test set with specialists.", "2024 pipeline: 2.7% unsupported."),
        ("March 2025", "Banking-term recognition adaptation.", "Term WER 9% to 6%; unsupported 2.0%."),
        ("May 2025", "N-best hypotheses in retrieval with consistency scoring.", "1.4%."),
        ("July 2025", "Selective confirmation of critical uncertain values.", "1.0%; confirmations in 11% of calls."),
        ("September 2025", "Verifier update for spoken phrasing.", "0.9% voice."),
        ("November 2025", "Re-check of text conversations with updated verifier.", "Text 0.5%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: voice unsupported statements 0.9%; text 0.5% target met.",
        "Open beyond FY2025: multilingual support and further reduction on voice.",
        "Live telephony integration, contact-centre deployment and production inference are excluded.",
    ],
    era_notes="2025: use 'LLM', 'speech recognition', 'N-best hypotheses', 'grounding', 'verification'.",
)
aif["CIN-2023-003"] = dict(
    field="Computer science: machine learning - faithful concept-level explanations for transformer credit-risk models on transaction sequences",
    dates="Continuing project (started May 2023). FY2025 phase January-December; continues beyond FY2025.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Callum Rennie, Director of Lending Engineering (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: a pre-trained transaction-sequence transformer at Gini 0.63, with calibration error of 0.4 (Cindral) and 0.6 (Pelbrook) points.",
        "Adverse-action reasons must be specific, accurate and stable.",
        "Token-level attribution methods applied to the model gave reasons that changed for 7.8% of near-identical applicants.",
        "Counterfactual testing showed token-level reasons matched the real cause of the decision in only 71% of cases.",
        "Published concept-based explanation methods were developed for images and text classification, not transaction sequences.",
        "ASSAY's monotonic gradient-boosted model (2021) had 2.6% reason flips; the new model had to be at least as stable.",
    ],
    advance_facts=[
        "Reason flips below 3% between near-identical applicants.",
        "Reasons matching counterfactual effects in at least 90% of cases.",
        "A library of credit-relevant concepts defined over transaction groups.",
    ],
    uncertainties=[
        ("Whether concepts can be defined over transaction groups so that the model's representations align with them.",
         "Alignment between learned representations and human concepts was uncertain."),
        ("How to validate faithfulness of explanations.",
         "No standard faithfulness test existed for sequence credit models."),
        ("Whether stability could match the gradient-boosted model.",
         "Transformers are sensitive to small input changes."),
    ],
    work_chronology=[
        ("January 2025", "Counterfactual faithfulness tests.", "Token-level reasons faithful in 71%."),
        ("March 2025", "Defined 28 credit concepts with specialists.", "Concept probes accuracy 0.9 average."),
        ("June 2025", "Concept-level attribution.", "Faithfulness 89%; flips 3.6%."),
        ("August 2025", "Stability regularisation on concept attributions.", "Flips 2.4%."),
        ("October 2025", "Final 2025 evaluation.", "Faithfulness 94%; Gini 0.63."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: faithful (94%) and stable (2.4%) concept-level reasons.",
        "Open beyond FY2025: actionable counterfactuals (CIN-2025-004) and model-risk acceptance.",
        "Lending policy and production use are excluded.",
    ],
    era_notes="2025: use 'transformer', 'concept-based explanations', 'counterfactual faithfulness'.",
)
aif["CIN-2024-004"] = dict(
    field="Computer science: natural language processing - verifier-guided preference tuning of a domain language model for faithful and helpful answers",
    dates="Continuing project (started March 2024). FY2025 phase January-December; continues beyond FY2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering and LAMPLIGHTER lead (competent professional; PhD NLP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: continued pre-training of an 8bn-parameter open-weight model on a 40bn-token banking corpus plus instruction tuning gave 1.1% unsupported statements, against 1.6% for a 70bn general model.",
        "The model's refusal rate was 3%; specialist helpfulness rating 4.1 out of 5.",
        "Published preference-tuning methods used human preference labels, which are expensive for specialist banking content.",
        "Tuning for faithfulness alone tends to raise refusals and vague answers.",
        "LAMPLIGHTER's attribution verifier (2023-24) gives claim-level support judgements that could serve as automatic preference signals.",
    ],
    advance_facts=[
        "Unsupported statements at or below 0.8% without raising refusals above 3.5%.",
        "Helpfulness rating held at 4.0 or higher.",
        "Preference data generated mainly from verifier judgements.",
    ],
    uncertainties=[
        ("Whether verifier judgements are reliable enough to act as preference labels.",
         "Verifier errors could be amplified by tuning."),
        ("How to balance faithfulness and completeness in preference pairs.",
         "Pairs favouring short answers would reward evasiveness."),
        ("Whether the model would learn to exploit verifier weaknesses.",
         "Reward hacking is a known risk."),
    ],
    work_chronology=[
        ("February 2025", "Generated 120,000 preference pairs from verifier judgements.", "Specialist audit: 93% agreement."),
        ("April 2025", "First tuning run.", "Unsupported 0.8%; refusals 6%."),
        ("June 2025", "Completeness-aware pair construction.", "Refusals 3.2%."),
        ("August 2025", "Held-out verifier and specialist checks against reward hacking.", "One exploit found and removed."),
        ("October 2025", "Final 2025 evaluation.", "Unsupported 0.7%; refusals 3%; helpfulness 4.1."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: verifier-guided preference tuning to 0.7% unsupported with no loss of helpfulness.",
        "Open beyond FY2025: efficiency for on-premise serving (see CIN-2025-003).",
        "Production serving and inference are excluded.",
    ],
    era_notes="2025: use 'preference tuning', 'open-weight model', 'reward hacking', 'evaluation'.",
)
aif["CIN-2022-002"] = dict(
    field="Computer science: machine learning - stable continual adaptation of real-time scam-coaching detection under ongoing attacker adaptation",
    dates="Continuing project (started March 2022). Final phase January-September 2025; R&D ended September 2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: adversarial retraining on simulated scripts and cross-channel signals restored detection to 63% of scam payments at a 1-in-60 intervention rate after the October 2024 regime start.",
        "Two retraining loops in late 2024 showed some forgetting of older scripts (detection on 2023 scripts fell 5 points).",
        "Scam scripts were expected to keep changing every few months.",
        "Published continual-learning methods target fixed task sequences, not adversarial drift.",
        "Labels for new scripts still arrive days to weeks late.",
    ],
    advance_facts=[
        "Detection held at or above 63% across successive adaptation rounds.",
        "No more than 2 points loss on older scripts.",
        "Early warning of script drift before detection falls.",
    ],
    uncertainties=[
        ("Whether a stability constraint can prevent forgetting without slowing adaptation.",
         "Stability and plasticity conflict."),
        ("Whether script drift can be detected before labels arrive.",
         "Drift in coached behaviour is subtle."),
        ("Whether performance would stay stable across several rounds.",
         "Cumulative effects were unknown."),
    ],
    work_chronology=[
        ("January 2025", "Script-drift monitor on session features.", "Flagged drift 9 days before detection loss on replay."),
        ("March 2025", "Round 1 adaptation with stability constraint.", "Detection 65%; older-script loss 1 point."),
        ("May 2025", "Round 2.", "66%."),
        ("July 2025", "Round 3 after a major script change.", "64%."),
        ("September 2025", "Boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: detection held at 64-66% through three adaptation rounds with minimal forgetting.",
        "R&D ended in September 2025 at the competent professional's boundary sign-off.",
        "Live operations, periodic retraining after September 2025, interventions and reimbursement are excluded.",
    ],
    era_notes="2025: use 'continual learning', 'adversarial adaptation', 'APP scams'.",
    hard_negative=None,
)
aif["CIN-2024-003"] = dict(
    field="Computer science: artificial intelligence - multi-step LLM agent planning with formally verified pre-conditions on tool calls",
    dates="Continuing project (started May 2024). FY2025 phase January-December; continues beyond FY2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: a single-agent dispute workflow with a policy verifier on every tool call gathered complete evidence in 71% of 2,000 test disputes with zero unauthorised actions.",
        "Most incomplete cases needed dependent steps (e.g. merchant response before chargeback evidence request).",
        "The 2024 agent chose one tool call at a time without an explicit plan.",
        "Published agent planning methods did not attach checkable pre-conditions to steps.",
        "Handlers spent about 35 minutes per case gathering evidence manually.",
    ],
    advance_facts=[
        "Evidence completeness at least 80% with zero unauthorised actions.",
        "Plans whose steps carry formal pre-conditions checked before execution.",
        "Recovery from failed pre-conditions by re-planning.",
    ],
    uncertainties=[
        ("Whether an LLM can produce plans with correct formal pre-conditions.",
         "Generated pre-conditions may be wrong or incomplete."),
        ("Whether pre-condition checking adds too much latency.",
         "Each check queries several systems."),
        ("Whether re-planning converges.",
         "Agents can loop when steps are blocked."),
    ],
    work_chronology=[
        ("January 2025", "Plan representation with pre-conditions.", "Plans valid for 82% of cases."),
        ("March 2025", "Pre-condition templates per tool.", "Valid plans 94%."),
        ("May 2025", "Verifier checks pre-conditions before each step.", "Completeness 79%; zero unauthorised."),
        ("July 2025", "Bounded re-planning on failed pre-conditions.", "Completeness 83%; no loops in 2,000 runs."),
        ("October 2025", "Handler trial.", "Completeness 84%; handler time 35 to 12 minutes."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: verified multi-step planning (84% completeness, zero unauthorised).",
        "Open beyond FY2025: generalised verifier for other workflows (CIN-2025-001).",
        "Handler workflow changes and production deployment are excluded.",
    ],
    era_notes="2025: use 'LLM agents', 'planning', 'tool calls', 'formal pre-conditions'.",
)
aif["CIN-2022-001"] = dict(
    field="Computer science: applied cryptography - peak-load validation of HSM-resident hybrid ML-KEM key exchange for payment TLS",
    dates="Continuing project (started August 2022). Final phase January-September 2025; R&D ended September 2025.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and PORTCULLIS lead (competent professional)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: FIPS 203 ML-KEM-768 hybrid exchange on production-grade HSM firmware with 15-minute key rotation, staggered rotation and session pooling, at 3.2 ms p99 overhead at 9,000 handshakes/s.",
        "Seasonal peaks (Black Friday, December) reach 14,000 handshakes/s.",
        "Peak behaviour had not been tested.",
        "HSM queueing behaviour under overload was undocumented by the vendor.",
        "Programme target: overhead under 5 ms at all loads.",
    ],
    advance_facts=[
        "Overhead under 5 ms p99 at 14,000 handshakes/s.",
        "Stable rotation at peak.",
        "Codified design for estate engineering.",
    ],
    uncertainties=[
        ("Whether HSM throughput would hold at peak with rotation.",
         "Combined load was untested."),
        ("Whether adaptive batching could control queueing without hurting latency at low load.",
         "Batching adds delay when traffic is light."),
        ("Whether rotation staggering still works at peak.",
         "Peak shortens slack between rotations."),
    ],
    work_chronology=[
        ("February 2025", "Peak load test.", "Overhead 7.0 ms p99: HSM queueing."),
        ("April 2025", "Queue-depth-adaptive batching.", "4.1 ms at peak; 3.3 ms at normal load."),
        ("June 2025", "Rotation stagger adjusted for peak.", "3.6 ms at peak."),
        ("August 2025", "72-hour peak soak.", "Stable."),
        ("September 2025", "Boundary sign-off and codification.", "R&D closed; PORTCULLIS hybrid TLS stream closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 3.6 ms overhead at 14,000 handshakes/s with stable rotation.",
        "R&D ended in September 2025 at the competent professional's boundary sign-off.",
        "Estate-wide rollout and operations are excluded.",
    ],
    era_notes="2025: use 'ML-KEM (FIPS 203)', 'hybrid key exchange', 'HSM'.",
)
aif["CIN-2024-002"] = dict(
    field="Computer science: machine learning - multimodal detection of scam content in images and voice notes",
    dates="Continuing project (started April 2024). FY2025 phase January-December; continues beyond FY2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional)",
            "Dr Ines Albuquerque, Head of AI Engineering (competent professional)"],
    baseline_facts=[
        "Cindral's 2024 result: persuasion-structure detection caught 86% of LLM-written scam text messages at 1% false positives.",
        "In 2025, 34% of forwarded scam content was images (fake screenshots, invoices, QR codes) and 9% voice notes, which the text detector could not read.",
        "Published multimodal scam detection was limited to phishing web pages.",
        "Voice notes increasingly used cloned voices of family members.",
        "Cindral's earlier spoof-detection work (ECHO, 2020-22; refresh 2023) addressed telephony, not compressed messaging audio.",
    ],
    advance_facts=[
        "Image scam detection at least 80% at 1% false positives.",
        "Voice-note scam detection at least 70% at 1% false positives.",
        "A shared persuasion-structure representation across modalities.",
    ],
    uncertainties=[
        ("Whether persuasion structure can be recovered from images through text and layout extraction.",
         "Images mix text, logos and QR codes."),
        ("Whether synthetic-voice cues survive messaging-app compression.",
         "Compression differs from telephony."),
        ("Whether a shared representation helps or hurts each modality.",
         "Modalities differ greatly."),
    ],
    work_chronology=[
        ("January 2025", "Multimodal corpus: 22,000 images, 5,000 voice notes.", "Labelled."),
        ("March 2025", "Image text/layout extraction plus persuasion classifier.", "Image detection 72%."),
        ("May 2025", "QR destination and logo-consistency features.", "Image 81%."),
        ("July 2025", "Voice-note transcription plus persuasion classifier.", "Voice 63%."),
        ("September 2025", "Added synthetic-voice cues adapted to messaging codecs.", "Voice 74%."),
        ("November 2025", "Joint evaluation at 1% false positives.", "Images 81%; voice 74%; text 87%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: multimodal detection meeting targets.",
        "Open beyond FY2025: video and live calls (see CIN-2025-002).",
        "Customer communication and takedown processes are excluded.",
    ],
    era_notes="2025: use 'multimodal', 'voice cloning', 'persuasion structure'.",
)
aif["CIN-2025-003"] = dict(
    field="Computer science: machine learning - precision-preserving 4-bit quantisation of a domain language model for numerically sensitive regulated answers",
    dates="Started February 2025; continues beyond FY2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)",
            "Nadia Verhoeven, Group Chief Technology and Data Officer (competent professional)"],
    baseline_facts=[
        "The bank's domain model (CIN-2024-004) reached 0.7% unsupported statements at 16-bit precision.",
        "Serving at 16-bit needed about 16 GB of GPU memory per replica, limiting on-premise capacity.",
        "Published 4-bit quantisation methods reported under 1 point loss on general benchmarks.",
        "Naive 4-bit quantisation raised unsupported statements to 1.3%, mostly errors in numbers, fees and dates.",
        "Published work had not examined numerically sensitive regulated answers.",
    ],
    advance_facts=[
        "4-bit model with unsupported statements at or below 0.8%.",
        "Memory reduced by at least 65%.",
        "Identification of layers and tokens most sensitive to precision.",
    ],
    uncertainties=[
        ("Which layers and token types drive numerical errors under quantisation.",
         "Sensitivity is model-specific and unmeasured."),
        ("Whether mixed precision keeps memory savings.",
         "Preserving too much precision erodes savings."),
        ("Whether calibration on banking text generalises to new terms.",
         "Calibration data may not cover future products."),
    ],
    work_chronology=[
        ("February 2025", "Naive 4-bit quantisation.", "Unsupported 1.3%."),
        ("April 2025", "Sensitivity analysis per layer and token type.", "Numeric-token pathways in 6 layers identified."),
        ("June 2025", "Mixed precision for sensitive layers.", "0.9%; memory -66%."),
        ("August 2025", "Calibration on banking corpus with numeric emphasis.", "0.75%; memory -70%."),
        ("October 2025", "Test on product terms changed in Q3.", "0.78%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: 4-bit model at 0.75% unsupported with 70% less memory.",
        "Open beyond FY2025: speed and throughput on new GPU generations.",
        "Production serving and inference costs are excluded.",
    ],
    era_notes="2025: use 'quantisation', 'mixed precision', 'inference cost'.",
)
aif["CIN-2023-002"] = dict(
    field="Computer science: natural language processing - validation of omission-aware hierarchical summarisation on new complaint types",
    dates="Continuing project (started April 2023). Final phase January-June 2025; R&D ended June 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)"],
    baseline_facts=[
        "Cindral's 2024 result: hierarchical summarisation with fact carry-forward and cross-section checks gave 2.4% omissions on files over 200 pages; detector agreement with specialists 90%.",
        "New complaint types emerged after the October 2024 reimbursement regime (scam reimbursement disputes).",
        "Bereavement and scanned-letter-heavy files were under-represented in earlier test sets.",
        "Published summarisation evaluations did not test out-of-distribution complaint types.",
        "Validation was required before handing the method to case-handling teams.",
    ],
    advance_facts=[
        "Omissions at or below 2.5% across all lengths and new types.",
        "Detector agreement at least 90% on new types.",
        "Codified method and boundary sign-off.",
    ],
    uncertainties=[
        ("Whether the fact schema covers regulatory facts specific to reimbursement disputes.",
         "New regime introduced new obligations."),
        ("Whether scanned letters degrade extraction.",
         "Scan quality varies."),
        ("Whether the detector generalises.",
         "Trained on earlier types."),
    ],
    work_chronology=[
        ("January 2025", "New test set of 400 files.", "Omissions 3.6% on reimbursement disputes."),
        ("March 2025", "Fact schema extended for reimbursement obligations.", "2.5%."),
        ("April 2025", "Scan-aware extraction.", "2.2% overall."),
        ("May 2025", "Detector check on new types.", "Agreement 92%."),
        ("June 2025", "Boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 2.2% omissions across lengths and new types.",
        "R&D ended in June 2025.",
        "Case-handling workflow changes and deployment are excluded.",
    ],
    era_notes="2025: use 'LLM', 'summarisation', 'omission detection'.",
)
aif["CIN-2025-001"] = dict(
    field="Computer science: artificial intelligence - formal policy language and verifier for pre-execution safety checks on LLM agent actions",
    dates="Started March 2025; continues beyond FY2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)",
            "Dr Lucia Ferrante, Principal Cryptographer (competent professional; security)"],
    baseline_facts=[
        "Cindral's dispute agent (CIN-2024-003) used a hand-built, dispute-specific verifier and reached zero unauthorised actions in testing.",
        "Further agents (payments servicing, account maintenance) were planned; hand-building a verifier per workflow would be slow and hard to audit.",
        "Published agent guardrails relied on prompt rules or a second LLM acting as a judge, neither of which gives auditable guarantees.",
        "Policy languages for access control exist, but do not express customer mandates, data minimisation and action sequencing together.",
        "Regulators expect clear accountability for automated actions.",
    ],
    advance_facts=[
        "A policy language covering mandates, permissions, data access and sequencing.",
        "Verifier blocking at least 99.5% of seeded unsafe actions with under 2% false blocks.",
        "Verification under 50 ms per action.",
    ],
    uncertainties=[
        ("Whether one language can express the policies of very different workflows.",
         "Workflows differ in mandate structure."),
        ("Whether verification can stay fast with complex policies.",
         "Policy evaluation can be expensive."),
        ("Whether false blocks can be kept low.",
         "Strict policies block legitimate actions."),
    ],
    work_chronology=[
        ("March 2025", "Policy language design; 3 workflows encoded.", "All 3 expressible."),
        ("May 2025", "Verifier implementation.", "Median 18 ms per action."),
        ("July 2025", "12,000 seeded unsafe actions.", "Blocked 98.9%; false blocks 2.6%."),
        ("September 2025", "Sequencing rules and data-minimisation checks refined.", "Blocked 99.6%."),
        ("November 2025", "False-block analysis and policy refinements.", "False blocks 1.2%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2025: general verifier at 99.6% blocking and 1.2% false blocks.",
        "Open beyond FY2025: encoding further workflows and formal audit.",
        "Deployment and operational governance are excluded.",
    ],
    era_notes="2025: use 'LLM agents', 'policy verification', 'guardrails'.",
)

build(2025, context, ov, aif)
