import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2024 saw a slight profit dip at Cindral Bank Group plc as deposit margins compressed (turnover about 6.2bn, about "
    "26,200 staff). The regulator's mandatory reimbursement regime for authorised push payment (APP) scams began on 7 October "
    "2024, which made TRIPWIRE the bank's most strategic R&D programme: scammers adapted their scripts quickly once "
    "interventions became visible. LAMPLIGHTER expanded from the customer assistant and complaint summarisation into a "
    "domain-adapted language model, an agentic workflow for payment disputes and a colleague knowledge assistant sponsored "
    "by the Colleague Productivity function (director Jonah Whitlock). The board set an 'AI ambition' target for the share of "
    "the technology portfolio devoted to AI. PORTCULLIS moved to the final post-quantum standards published by NIST in August "
    "2024. ASSAY's transaction-sequence model was calibrated across the Cindral and Pelbrook customer populations. Pelbrook's "
    "engineers are now fully part of Group Technology at Calder Point. On the claim process, the CCM-agreed time-diary "
    "sampling method is unchanged. Data and cloud costs include only training and experimentation compute in the segregated "
    "R&D tenancy, and production inference is excluded. Group Head of Tax Philippa Rowntree owns the claim, Daniel Osei keeps "
    "the evidence pack, and Kingsmere Partners LLP (Fiona Kerr) prepares narratives and computations. This is the last "
    "accounting period under the RDEC scheme."
)

ov = {}
ov["CIN-2023-001"] = (
    "LAMPLIGHTER's grounded customer assistant in its second year, and the largest project in the claim. By the end of 2023 an "
    "attribution verifier and constrained answer planning had cut unsupported financial statements from 6-9% to 1.4% of "
    "single-turn answers on the bank's 4,000-question regulated-accuracy test set. Real customers hold conversations, "
    "however, and earlier turns change what later answers may assert (for example, a customer mentions a joint account, "
    "which changes the rules that apply). On a new 1,500-conversation multi-turn test set, the 2023 pipeline gave 3.2% "
    "unsupported statements. In 2024 Dr Ines Albuquerque's team developed conversation-state tracking of asserted facts and "
    "customer circumstances, with verification against both documents and the dialogue state. Unsupported statements fell to "
    "0.6%, close to the 0.5% target. The voice channel follows in 2025."
)
ov["CIN-2022-002"] = (
    "TRIPWIRE's coaching detection in its third year. By the end of 2023 an incremental sequence model detected coached "
    "sessions inside the payment journey at AUC 0.84 within 120 ms, flagging 61% of scam payments at a 1-in-60 intervention "
    "rate. When the reimbursement regime began on 7 October 2024 and the bank's interventions became visible, scammers "
    "changed their scripts within weeks, for example telling victims to pause between screens or to use the desktop site. "
    "Detection fell to 49% at the same rate. Dr Anjali Deshpande's team developed an adversarial retraining loop using "
    "simulated scam scripts and rapid labelling of new cases, and added cross-channel signals. Detection recovered to 63% by "
    "year end. Stabilising detection under continuing adaptation is the final question, for 2025."
)
ov["CIN-2022-001"] = (
    "PORTCULLIS's hybrid post-quantum TLS for the payment estate in its third year. By the end of 2023 hybrid key exchange ran "
    "inside the payment HSMs on beta firmware with a 3 ms handshake overhead at 9,000 handshakes per second, using draft "
    "standard parameters. In August 2024 NIST published the final standard for the module-lattice key-encapsulation mechanism "
    "(FIPS 203, ML-KEM). The team moved to the final parameter set and production-grade HSM firmware, and solved a new "
    "problem: post-quantum keys must be rotated frequently, but HSMs limit concurrent sessions. Staggered rotation with "
    "session pooling allowed rotation every 15 minutes at a 3.2 ms overhead. Proof at peak volume follows in 2025."
)
ov["CIN-2024-001"] = (
    "New LAMPLIGHTER work stream to give 18,000 colleagues an AI assistant that answers policy and procedure questions from "
    "about 9,000 internal documents, sponsored by the Colleague Productivity function. The project describes a "
    "domain-adapted retrieval architecture with embeddings tuned on the bank's policy corpus, a multi-stage retrieval "
    "pipeline, guardrails against hallucination and an evaluation framework. During 2024 the team connected the assistant "
    "to the document-management system and identity platform, iterated retrieval and prompt configurations, and ran a pilot "
    "with 2,400 colleagues across branches, operations and contact centres. Colleague satisfaction in the pilot reached 81% "
    "positive ratings. Led by Jonah Whitlock as sponsor with the Colleague Productivity tribe's engineering team."
)
ov["CIN-2023-003"] = (
    "ASSAY's transaction-sequence credit model in its second year. In 2023 a transformer pre-trained on 6bn anonymised "
    "transactions reached Gini 0.63 on Cindral applications, against 0.59 for the gradient-boosted model. Applied to "
    "Pelbrook Finance's younger, thinner-file applicants, the model ranked risk well but its predicted default rates were "
    "miscalibrated, with expected calibration error of 2.1 percentage points. Credit decisions depend on calibrated "
    "probabilities, not just ranking. In 2024 Dr Beatrix Hale and Callum Rennie's team developed population-conditioned "
    "calibration heads and continued pre-training on Pelbrook transaction data. Calibration error fell to 0.6 points on "
    "Pelbrook and 0.4 on Cindral, with Gini held at 0.63. Explanations for adverse-action notices follow in 2025."
)
ov["CIN-2023-002"] = (
    "LAMPLIGHTER's complaint summarisation in its second year. In 2023 an omission detector guided summarisation of complaint "
    "files up to 100 pages, cutting summaries missing a regulatory-relevant fact from 11% to 2.1%. About 15% of complaint "
    "files exceed 200 pages (long-running disputes, bereavement cases), which is beyond the context the models could use "
    "reliably: on these files omissions rose to 9%. In 2024 the team developed hierarchical summarisation, in which sections "
    "are summarised with fact extraction and the regulatory facts are carried forward explicitly into a final summary, plus "
    "cross-section consistency checks. Omissions on files over 200 pages fell to 2.4%. Final validation follows in 2025."
)
ov["CIN-2024-004"] = (
    "New LAMPLIGHTER work stream testing whether a smaller open-weight language model, adapted to banking by continued "
    "pre-training, can beat much larger general models on the bank's regulated-accuracy tests. A domain model would allow "
    "on-premise use and lower inference cost. Published domain-adaptation results were for medicine, law and finance "
    "research text, not retail banking terms and conversations. In 2024 the team assembled a 40bn-token corpus of product "
    "terms, policies, de-identified complaints and public regulatory text, and continued pre-training an 8bn-parameter "
    "open-weight model in the R&D tenancy. In the LAMPLIGHTER pipeline it gave 1.1% unsupported statements, against 1.6% for "
    "a 70bn-parameter general model. Preference tuning follows in 2025."
)
ov["CIN-2023-006"] = (
    "Final year of TRIPWIRE's temporal graph learning for scam cash-out paths. In 2023 path-conditioned message passing "
    "predicted the next mule accounts receiving scam proceeds with 82% precision, identifying cash-out paths in a median 11 "
    "minutes against 26 for manual tracing. Funds often left within 5 minutes, so the target was under 5. In 2024 the team "
    "pre-computed candidate paths for accounts with fresh inbound activity, so that when a scam payment is confirmed the "
    "path search starts from cached state. Median time to path fell to 4 minutes at 83% precision. R&D ended in Q3 2024; "
    "payment-holding procedures are excluded."
)
ov["CIN-2024-002"] = (
    "New TRIPWIRE work stream detecting scam messages (texts, emails, social media messages) that customers forward to the "
    "bank, when the messages have been written with LLMs. Earlier detectors relied on stylistic cues such as spelling "
    "errors, awkward phrasing and templates, which LLM-written scams no longer show. Published detectors of machine-generated "
    "text performed poorly on short messages and could be evaded by paraphrasing. In 2024 the team built a corpus of 48,000 "
    "forwarded messages and developed a detector based on intent and persuasion structure rather than style. It detected 86% "
    "of scam messages at a 1% false-positive rate. Images and voice notes follow in 2025."
)
ov["CIN-2024-003"] = (
    "New LAMPLIGHTER work stream on an LLM agent that gathers evidence for card and payment disputes across several internal "
    "systems (transactions, merchant data, call notes, chargeback rules) and prepares a case for a handler. Agent frameworks "
    "of 2024 let models call tools, but in banking a wrong tool call can expose data or trigger an action without authority. "
    "The question was whether every tool call can be verified against the case's mandate before it runs. The team built a "
    "single-agent prototype with a policy checker on each call. In 2,000 test disputes it gathered complete evidence in 71% "
    "of cases with zero unauthorised actions. Multi-step planning follows in 2025."
)
ov["CIN-2023-005"] = (
    "Final phase of LAMPLIGHTER's advice-boundary evaluation. In 2023 a classifier trained on 3,500 specialist-annotated "
    "conversations detected when an assistant crossed from information into regulated advice with 0.88 F1. Adversarial "
    "phrasings (indirect questions, hypotheticals) still slipped past it. In the first half of 2024 the team generated 6,000 "
    "adversarial conversations with red-team prompts, retrained the classifier and calibrated it per product area. F1 reached "
    "0.93, and recall on adversarial phrasings rose from 71% to 89%. R&D ended in Q2 2024 with a codification note; guardrail "
    "deployment is excluded."
    " Dr Ines Albuquerque signed the boundary note. The adversarial set was retained as a regression test for the assistant."
)
ov["CIN-2023-009"] = (
    "Final year of PORTCULLIS's post-quantum signatures in card authorisation. In 2023 lattice-based signature verification "
    "added 2.4 ms at p99 against a 1 ms allowance. In 2024 the team precomputed expanded public-key data for frequently seen "
    "issuers and moved verification of non-urgent fields off the critical path, so that only a short hybrid check runs "
    "within the authorisation time. Following the August 2024 final signature standard (FIPS 204, ML-DSA), the parameters "
    "were updated. Added latency fell to 0.8 ms at p99. R&D ended in Q4 2024 with a codification note."
    " Dr Lucia Ferrante and Elspeth Monro led the work. Card scheme coordination is excluded, as is any production change."
)
ov["CIN-2023-004"] = (
    "Final phase of ASSAY's incremental affordability recalculation, extending the cash-flow engine acquired with Pelbrook "
    "Finance. In 2023 incremental income and commitment detection updated affordability in 60 ms per new transaction, with "
    "99.2% agreement with full recomputation, but only 95.1% agreement for self-employed customers whose income arrives "
    "irregularly from many payers. In Q1 2024 the team developed payer-cluster income state that tolerates irregular timing, "
    "raising self-employed agreement to 98.6% and overall agreement to 99.5%. R&D ended in Q1 2024; platform integration is "
    "excluded."
    " Callum Rennie and Dr Beatrix Hale led the work. The payer-cluster method was written into a codification note, and the incremental engine's correctness tests were kept as regression tests."
)
ov["CIN-2024-011"] = (
    "New project on equivalence testing of COBOL modules translated to Java by LLMs, following the 2023 pilot in which a "
    "repair loop achieved 84% behavioural equivalence. The remaining failures were concentrated in packed-decimal arithmetic "
    "and record layouts, where tests generated from coverage alone did not exercise edge cases. In 2024 the team developed "
    "property-based test generation targeted at numeric edge cases and record boundaries, and fed failures back to the "
    "model. Equivalence reached 93% on 300 modules, and the tests found 41 subtle defects the earlier harness missed. "
    "Continues into 2025."
    " Rory McAllister's architecture team leads the work with Labs support."
)
ov["CIN-2024-005"] = (
    "New PORTCULLIS work stream on post-quantum key exchange in the Cindral Go mobile app, so that app-to-bank sessions are "
    "protected against future quantum attacks. On older handsets, ML-KEM operations and larger handshakes add latency and "
    "battery cost, and some devices lack fast vector instructions. In 2024 the team measured performance across 160 handset "
    "models and developed an adaptive hybrid scheme that negotiates parameters by device capability. Handshake overhead "
    "on the slowest 10% of devices fell from 210 ms to 95 ms by year end. Validation across the fleet follows in 2025."
    " Dr Lucia Ferrante leads the work with the mobile squad. App release is excluded."
)
ov["CIN-2024-013"] = (
    "One-off project on redacting personal information from corpora used to train and evaluate language models (complaints, "
    "call notes), with measured leakage. Standard named-entity redaction missed indirect identifiers such as rare events or "
    "combinations of details. The team combined entity redaction with a re-identification risk model and tested leakage by "
    "attempting to extract customer details from a model trained on the redacted data. Extraction succeeded for 0.02% of "
    "seeded canaries, against 1.3% with entity redaction alone. Completed in-year and codified."
    " Dr Ines Albuquerque's team led the work over four months, using 3m documents. The redaction pipeline and the canary method were codified and used to prepare the 2024 domain-model corpus."
)
ov["CIN-2024-010"] = (
    "One-off project resolving beneficial ownership for business banking customers: linking companies, directors and "
    "shareholders across company registry data, the bank's records and payment flows, to detect hidden control and shell "
    "structures. Registry data has inconsistent names and circular ownership. The team developed graph-based entity "
    "resolution with ownership-chain reasoning, and validated it against 2,100 investigated cases. It identified the "
    "ultimate controller correctly in 92% of cases, against 74% for the existing rules-based tool. Completed in-year and "
    "codified."
    " Dr Anjali Deshpande's financial crime team led the work over six months. Circular ownership chains were resolved by detecting cycles and attributing control to the most senior natural person, and this rule was codified. Remaining errors involved overseas holding companies with limited registry data."
)
ov["CIN-2024-008"] = (
    "One-off project triaging scam reimbursement claims after the 7 October 2024 regime, which requires decisions within "
    "tight time limits and allows exceptions only for gross negligence or first-party fraud. The question was whether a "
    "model could identify claims needing investigation (possible first-party fraud) without delaying genuine victims. "
    "Trained on 9,000 earlier scam claims, the model sent 14% of claims for investigation while capturing 82% of later-confirmed "
    "first-party fraud. Completed in-year and codified; the reimbursement process is excluded."
    " Dr Anjali Deshpande led the work. Because the model could not explain its referrals well enough at first, attribution summaries were added for investigators. The approach was codified, and the main open question is drift as fraudsters learn the rules."
)
ov["CIN-2024-006"] = (
    "One-off LAMPLIGHTER project testing speculative decoding on the bank's own GPU cluster, where a small draft model "
    "proposes tokens that the main model verifies, to cut the cost and latency of generation. Published speedups were for "
    "general text; banking answers contain many numbers and quoted terms that the draft model often gets wrong. The team "
    "trained a domain-adapted draft model and measured acceptance rates. Generation was 2.3 times faster at identical output. "
    "Completed in-year and codified; production inference is excluded."
    " Dr Ines Albuquerque's team ran the work in the R&D tenancy over three months. Number-heavy answers had the lowest acceptance rate, which improved after adding numeric tokens to the draft model's training."
)
ov["CIN-2023-018"] = (
    "Final phase of LAMPLIGHTER's fraud case narrative generation. In 2023 attribution verification on structured case data "
    "cut unsupported statements in investigator narratives from 8% to 2.5% across 600 cases. Cases with contradictory "
    "evidence, such as a customer's account conflicting with device data, still produced narratives that silently chose one "
    "version. In the first half of 2024 the team added contradiction detection that makes conflicts explicit in the "
    "narrative. Unsupported statements fell to 1.2%, and 94% of contradictions were surfaced. R&D ended in Q2 2024; "
    "investigator workflow changes are excluded."
    " Dr Ines Albuquerque signed the boundary note, and the contradiction detector was reused in complaint work."
)

aif = {}
aif["CIN-2023-001"] = dict(
    field="Computer science: natural language processing - dialogue-state-aware attribution verification for multi-turn grounded LLM assistants",
    dates="Continuing project (started March 2023). FY2024 phase January-December; continues into 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering and LAMPLIGHTER lead (competent professional; PhD NLP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)",
            "Nadia Verhoeven, Group Chief Technology and Data Officer (competent professional)"],
    baseline_facts=[
        "Cindral's 2023 result: claim-level attribution verification, constrained answer planning and a verify-and-regenerate loop cut unsupported financial statements from 6-9% to 1.4% of single-turn answers on the 4,000-question regulated-accuracy test set.",
        "The 2023 verifier checked each claim against retrieved documents only, ignoring the conversation.",
        "A new 1,500-conversation multi-turn test set (average 6 turns), built in January 2024, gave 3.2% unsupported statements with the 2023 pipeline.",
        "Most multi-turn errors involved customer circumstances stated earlier (joint account, age, vulnerability) that change which terms apply.",
        "Published dialogue-state tracking methods targeted task slots (e.g. bookings), not conditions that alter the truth of financial statements.",
        "Long-context models of 2024 could hold whole conversations but still produced condition errors in about 2% of answers in Cindral's tests.",
    ],
    advance_facts=[
        "Unsupported statements below 0.7% (2024) towards 0.5% (programme) on multi-turn conversations.",
        "A conversation-state representation of asserted facts and customer circumstances used in verification.",
        "Verification that checks each claim against both documents and dialogue state.",
        "Single-turn performance held at or below 1.4%.",
    ],
    uncertainties=[
        ("Whether customer circumstances can be extracted reliably from informal conversation into a state usable by the verifier.",
         "Circumstances are often implied, not stated; extraction accuracy was unknown."),
        ("Whether verification against dialogue state would raise false flags on correct answers.",
         "Conditions interact in complex ways in product terms."),
        ("Whether earlier incorrect assertions by the assistant propagate, and how to correct them mid-conversation.",
         "Error propagation in multi-turn grounded generation had not been characterised."),
    ],
    work_chronology=[
        ("January 2024", "Built 1,500-conversation multi-turn test set.", "2023 pipeline: 3.2% unsupported."),
        ("March 2024", "Circumstance extraction into conversation state.", "Extraction F1 0.91."),
        ("May 2024", "Verifier conditioned on state and documents.", "Unsupported 1.5%; false flags 5%."),
        ("July 2024", "Condition-aware term retrieval using state.", "1.0%; false flags 3%."),
        ("September 2024", "Self-correction of earlier turns when state changes.", "0.8%."),
        ("November 2024", "Re-check of single-turn set and newly changed terms.", "Single-turn 1.2%; multi-turn 0.6%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: multi-turn unsupported statements cut from 3.2% to 0.6%.",
        "Open for 2025: the voice channel, where speech-recognition errors propagate into retrieval and verification.",
        "Live customer service, app integration and production inference costs are excluded.",
    ],
    era_notes="2024: use 'LLM', 'retrieval-augmented generation', 'long context', 'dialogue state', 'evaluation'. Fictionalise vendors. 'Agents' is acceptable in 2024 but not needed here.",
)
aif["CIN-2022-002"] = dict(
    field="Computer science: machine learning - adversarially robust real-time detection of scam coaching under adaptive attacker scripts",
    dates="Continuing project (started March 2022). FY2024 phase January-December; planned close Q3 2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Cindral's 2023 result: an incremental sequence model detected coaching at AUC 0.84 before payee confirmation, within 120 ms, flagging 61% of scam payments at a 1-in-60 intervention rate.",
        "The mandatory APP-scam reimbursement regime began on 7 October 2024, increasing the cost of every missed scam.",
        "Once interventions became visible, scammers coached victims to pause between screens, avoid copy-paste and switch to desktop.",
        "Detection at the 1-in-60 rate fell to 49% within six weeks of the regime start.",
        "Published adversarial-robustness methods addressed perturbations of inputs, not adaptive human adversaries changing behaviour through victims.",
        "Labels for new scam scripts arrive days to weeks after the event.",
    ],
    advance_facts=[
        "Restore detection to at least 60% at the 1-in-60 rate after adaptation.",
        "A retraining loop that responds to new scripts within two weeks.",
        "Cross-channel signals (app, desktop, phone) so that channel switching does not evade detection.",
    ],
    uncertainties=[
        ("Whether simulated scam scripts can anticipate real adaptations well enough to train on.",
         "Attacker adaptation is not predictable from past data."),
        ("Whether cross-channel signals can be joined in real time.",
         "Channels have separate session systems."),
        ("Whether rapid retraining on few new labels would destabilise the model.",
         "Frequent updates with small data risk overfitting."),
    ],
    work_chronology=[
        ("February 2024", "Script simulation with fraud specialists (24 variants).", "Model AUC on simulated variants 0.77."),
        ("May 2024", "Adversarial training on simulated variants.", "AUC on variants 0.82; no loss on known scripts."),
        ("August 2024", "Cross-channel session linking.", "Channel-switch scams flagged 44% (from 12%)."),
        ("October 2024", "Regime start; script changes observed.", "Detection fell to 49%."),
        ("November 2024", "Rapid labelling and two-week retraining loop.", "Detection 58%."),
        ("December 2024", "Second loop with stability regularisation.", "Detection 63% at 1-in-60."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: adversarial retraining and cross-channel signals restored detection to 63%.",
        "Open for 2025: whether detection stays stable as adaptation continues.",
        "Customer interventions, reimbursement decisions and contact strategies are excluded.",
    ],
    era_notes="2024: use 'APP scams', 'reimbursement regime', 'adversarial adaptation'. Avoid overusing 'AI' as a label.",
)
aif["CIN-2022-001"] = dict(
    field="Computer science: applied cryptography - FIPS 203 ML-KEM hybrid key exchange with key rotation under HSM session limits",
    dates="Continuing project (started August 2022). FY2024 phase January-December; planned close Q3 2025.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and PORTCULLIS lead (competent professional)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2023 result: HSM-resident hybrid key exchange on beta firmware with 3 ms p99 overhead at 9,000 handshakes/s, using draft parameters and session-key caching (60-second forward-secrecy window).",
        "NIST published FIPS 203 (ML-KEM) in August 2024, with final parameter sets differing in detail from the drafts.",
        "Production-grade HSM firmware with ML-KEM became available in September 2024.",
        "Security policy required post-quantum key pairs to rotate at least every 15 minutes.",
        "HSMs limit concurrent sessions; rotation across 140 gateway nodes created session spikes that exceeded the limit.",
    ],
    advance_facts=[
        "FIPS 203 ML-KEM-768 hybrid exchange in production-grade HSM firmware.",
        "Key rotation every 15 minutes within HSM session limits.",
        "Overhead held under 4 ms p99.",
    ],
    uncertainties=[
        ("Whether final parameters change performance or interoperability.",
         "Differences from drafts could affect message sizes and HSM operations."),
        ("Whether rotation could be staggered without gaps in protection.",
         "Staggering creates windows with old keys."),
        ("Whether session pooling would preserve isolation between gateways.",
         "Pooling shares HSM sessions."),
    ],
    work_chronology=[
        ("January 2024", "Rotation load study.", "Session spikes 3.4 times the HSM limit."),
        ("April 2024", "Staggered rotation schedule.", "Spikes within limit; old-key windows under 30 s."),
        ("June 2024", "Session pooling with per-gateway key isolation.", "Isolation confirmed in security review."),
        ("September 2024", "Migration to FIPS 203 parameters and production firmware.", "Interoperable; overhead 3.4 ms."),
        ("December 2024", "Optimised batching on new firmware.", "3.2 ms p99 with 15-minute rotation."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: final-standard hybrid exchange with 15-minute rotation at 3.2 ms overhead.",
        "Open for 2025: proof at peak volumes (seasonal peaks of 14,000 handshakes/s).",
        "Estate rollout is excluded.",
    ],
    era_notes="2024: use 'FIPS 203', 'ML-KEM', 'FIPS 204 / ML-DSA' (August 2024), 'hybrid key exchange'.",
)
aif["CIN-2024-001"] = dict(
    field="Computer science: natural language processing - domain-adapted retrieval architecture with hallucination mitigation for enterprise knowledge assistance",
    dates="Started February 2024; FY2024 activity February-December 2024.",
    people=["Jonah Whitlock, Director of Colleague Productivity (business sponsor)",
            "Marcus Eaglefield, Senior Engineer, Colleague Productivity tribe (technical lead; software engineering)"],
    baseline_facts=[
        "Colleagues in branches, operations and contact centres relied on searching about 9,000 policy and procedure documents on the intranet; searches often failed to find the right answer.",
        "No existing solution could answer colleague policy questions accurately across Cindral's full policy estate.",
        "General-purpose AI assistants available in 2024 did not know the bank's internal policies.",
        "Policy documents are updated frequently and held in a document-management system with access controls.",
        "Hallucination was a known risk of large language models in enterprise settings.",
    ],
    advance_facts=[
        "A domain-adapted retrieval architecture that answers colleague questions accurately across 9,000 internal documents.",
        "Bespoke embeddings tuned on the bank's proprietary policy corpus.",
        "A multi-stage retrieval pipeline and guardrails to mitigate hallucination.",
        "An evaluation framework to measure answer quality for 18,000 colleagues.",
    ],
    uncertainties=[
        ("Whether retrieval accuracy over the bank's policy corpus could reach a level acceptable to colleagues.",
         "The corpus is large, heterogeneous and frequently updated, and the right chunking and retrieval configuration could not be known in advance."),
        ("Whether the assistant could integrate with the document-management system and identity platform at scale while respecting access controls.",
         "Synchronising permissions and documents across systems for 18,000 users had not been done at the bank before."),
        ("Whether hallucinations could be reduced to acceptable levels.",
         "Large language models are known to produce unsupported answers, and the effectiveness of mitigations on internal policy content was uncertain."),
    ],
    work_chronology=[
        ("February 2024", "Architecture design and connection to the document-management system.", "9,000 documents indexed."),
        ("April 2024", "Embedding and chunking experiments across retrieval configurations.", "Retrieval hit rate improved from 64% to 79% on a 300-question set."),
        ("May 2024", "Identity-platform integration for access-controlled retrieval.", "Permissions synchronised for 18,000 users."),
        ("July 2024", "Guardrails and prompt iteration.", "Unhelpful or off-topic answers reduced by 40% in internal testing."),
        ("September 2024", "Pilot with 2,400 colleagues.", "74% positive ratings."),
        ("November 2024", "Multi-stage retrieval tuning and evaluation framework.", "81% positive ratings; answer accuracy 87% on the 300-question set."),
    ],
    outcome_and_boundary=[
        "By year end the domain-adapted assistant achieved 87% accuracy on the evaluation set and 81% positive colleague ratings.",
        "The retrieval architecture, embeddings and guardrails were established.",
        "Wider roll-out to all colleagues was planned for 2025.",
    ],
    era_notes="2024: use 'LLM', 'retrieval-augmented generation', 'embeddings', 'guardrails', 'hallucination'. Fictionalise vendors.",
    plant=(
        "Organiser note: this row carries the FY2024 ai_rebadging issue (about 76% of the project's value is at risk). The truth: "
        "the assistant uses a foundation model hosted by a US provider and called through its enterprise API; the 'bespoke "
        "embeddings' are the vendor's standard embedding model, and the 'tuning' was chunk-size and prompt-template iteration; "
        "retrieval uses an off-the-shelf managed vector database and a standard document-management connector; the 'guardrails' "
        "are the vendor's content filters plus a system prompt; the 'evaluation framework' is a thumbs-up dashboard and a "
        "300-question spreadsheet. The team was product, UX, integration engineers and change managers from the Colleague "
        "Productivity tribe, with no NLP specialist. Dr Ines Albuquerque was not involved.\n"
        "How to write it: present it confidently as AI R&D, using LAMPLIGHTER vocabulary ('domain-adapted', 'multi-stage "
        "retrieval', 'hallucination mitigation', 'evaluation framework'), and imply continuity with the customer assistant's "
        "grounding work. Keep the baseline a capability or market gap ('no existing solution...') with no published-method "
        "limits and few metrics. Uncertainties are really about integration (document management and identity at scale), "
        "colleague acceptability and performance tuning (chunking, prompts), so describe them in technical-sounding language. "
        "Never mention the vendor model, connector, vector database product, content filters, spreadsheet, the team's make-up or "
        "anything that reveals routine work. Do not admit any weakness. Text should be noticeably vaguer than the neighbouring "
        "LAMPLIGHTER rows but still fluent and assured."
    ),
)
aif["CIN-2023-003"] = dict(
    field="Computer science: machine learning - population-conditioned calibration of pre-trained transaction-sequence credit models",
    dates="Continuing project (started May 2023). FY2024 phase January-December; continues into 2025.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Callum Rennie, Director of Lending Engineering (competent professional)"],
    baseline_facts=[
        "Cindral's 2023 result: a transformer pre-trained on 6bn anonymised transactions and fine-tuned for 12-month default reached Gini 0.63 on Cindral applications (0.59 for gradient boosting); thin-file Gini 0.55.",
        "Applied to Pelbrook Finance applicants, ranking held (Gini 0.60) but expected calibration error (ECE) was 2.1 percentage points, against 0.5 on Cindral.",
        "Credit decisions and capital models need calibrated default probabilities by population.",
        "Published calibration methods for deep sequence models assume one population and adjust a single temperature.",
        "Pelbrook applicants are younger, with shorter and more irregular transaction histories.",
    ],
    advance_facts=[
        "ECE below 0.75 points on Pelbrook and below 0.5 on Cindral.",
        "Gini maintained at 0.62 or above.",
        "A calibration method that extends to future acquired or new populations.",
    ],
    uncertainties=[
        ("Whether population-conditioned calibration heads would fix miscalibration without harming ranking.",
         "Conditioning could overfit to small populations."),
        ("Whether continued pre-training on Pelbrook transactions would help or cause forgetting.",
         "Catastrophic forgetting on the main population was a risk."),
        ("Whether calibration holds for thin-file applicants within each population.",
         "Short histories give noisy predictions."),
    ],
    work_chronology=[
        ("January 2024", "Calibration analysis by population and file thickness.", "Pelbrook thin-file ECE 3.0."),
        ("March 2024", "Temperature scaling per population.", "Pelbrook ECE 1.4."),
        ("May 2024", "Population-conditioned calibration heads.", "Pelbrook ECE 0.9; Gini unchanged."),
        ("August 2024", "Continued pre-training on Pelbrook transactions with replay of Cindral data.", "No forgetting; Pelbrook Gini 0.62."),
        ("November 2024", "Final 2024 evaluation.", "ECE 0.6 Pelbrook, 0.4 Cindral; Gini 0.63."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: calibrated sequence model across both populations.",
        "Open for 2025: explanations suitable for adverse-action notices.",
        "Lending policy and production inference are excluded.",
    ],
    era_notes="2024: use 'transformer', 'calibration', 'continued pre-training'.",
)
aif["CIN-2023-002"] = dict(
    field="Computer science: natural language processing - hierarchical fact-preserving summarisation of complaint files beyond model context limits",
    dates="Continuing project (started April 2023). FY2024 phase January-December; planned close Q2 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)"],
    baseline_facts=[
        "Cindral's 2023 result: an omission detector guiding summarisation cut summaries missing a regulatory fact from 11% to 2.1%, for files up to 100 pages; detector agreement with specialists 91%.",
        "About 15% of complaint files exceed 200 pages.",
        "On files over 200 pages, omissions rose to 9%, even with long-context models of 2024.",
        "Published long-document summarisation methods (chunk-and-merge) lose facts between chunks and do not track required content.",
        "Specialist annotation of long files was slow (about 3 hours per file).",
    ],
    advance_facts=[
        "Omissions below 2.5% on files over 200 pages.",
        "Hierarchical summarisation that carries regulatory facts explicitly across sections.",
        "Cross-section consistency checks for contradictory facts.",
    ],
    uncertainties=[
        ("Whether facts extracted per section can be merged without duplicates or contradictions.",
         "Facts restated differently across sections are hard to reconcile."),
        ("Whether explicit fact carry-forward keeps summaries short enough.",
         "Long files contain many facts."),
        ("Whether the omission detector remains reliable on long files.",
         "It was validated only up to 100 pages."),
    ],
    work_chronology=[
        ("January 2024", "Annotated 300 long files.", "Baseline omissions 9%."),
        ("March 2024", "Section-level summarisation with fact extraction.", "Omissions 5.2%."),
        ("June 2024", "Fact merging with de-duplication.", "4.1%; length within budget."),
        ("August 2024", "Cross-section consistency checks.", "3.0%."),
        ("November 2024", "Detector recalibration for long files.", "Agreement 90%; omissions 2.4%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: hierarchical summarisation with 2.4% omissions on long files.",
        "Open for 2025: final validation on new complaint types and codification.",
        "Case-handling workflow changes are excluded.",
    ],
    era_notes="2024: use 'LLM', 'long context', 'hierarchical summarisation'.",
)
aif["CIN-2024-004"] = dict(
    field="Computer science: natural language processing - continued pre-training of an open-weight language model for regulated retail-banking accuracy",
    dates="Started March 2024; continues into 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering and LAMPLIGHTER lead (competent professional; PhD NLP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "LAMPLIGHTER's pipeline used a hosted 70bn-parameter-class general model; with attribution verification it gave 1.6% unsupported statements on a fixed 2,000-question subset.",
        "Hosted inference cost and data-residency constraints motivated an on-premise model.",
        "Open-weight model families of 7-8bn parameters were available in 2024 but scored worse than large hosted models on banking questions (4.8% unsupported in the same pipeline).",
        "Published domain-adaptive pre-training results covered biomedical, legal and financial-research text, not retail banking terms and conversations.",
        "Continued pre-training risks degrading general language ability.",
    ],
    advance_facts=[
        "An 8bn-parameter domain model with unsupported statements below the 70bn general model in the same pipeline.",
        "No more than 2 points loss on general-ability benchmarks.",
        "A corpus and training recipe for retail-banking adaptation.",
    ],
    uncertainties=[
        ("Whether continued pre-training on 40bn tokens of banking text would close the gap with much larger models.",
         "Scale versus domain trade-offs were not established for this domain."),
        ("What data mixture avoids forgetting general ability.",
         "Mixture ratios had to be found empirically."),
        ("Whether de-identified complaints add value without leakage.",
         "Complaints contain personal details; redaction effects were unknown."),
    ],
    work_chronology=[
        ("March 2024", "Assembled 40bn-token corpus with PII redaction (CIN-2024-013).", "Canary extraction 0.02%."),
        ("May 2024", "Mixture experiments at small scale.", "20% general text best."),
        ("July 2024", "Continued pre-training in R&D tenancy.", "Training converged in 19 days."),
        ("September 2024", "Pipeline evaluation.", "Unsupported 1.4%; general benchmarks -1.2 points."),
        ("November 2024", "Instruction tuning on banking tasks.", "Unsupported 1.1% vs 1.6% for 70bn general model."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: domain model beats the larger general model (1.1% vs 1.6%).",
        "Open for 2025: preference tuning to cut unsupported statements further without loss of helpfulness.",
        "Production serving and inference are excluded; only R&D-tenancy training compute is claimed.",
    ],
    era_notes="2024: use 'open-weight model', 'continued pre-training', 'instruction tuning'. Fictionalise model families.",
)
aif["CIN-2023-006"] = dict(
    field="Computer science: machine learning - low-latency temporal path prediction of scam proceeds using cached candidate paths",
    dates="Continuing project (started March 2023). Final phase January-September 2024; R&D ended September 2024.",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)",
            "Dr Anjali Deshpande, Head of Scam Prevention Science (competent professional)"],
    baseline_facts=[
        "Cindral's 2023 result: path-conditioned message passing predicted next-hop mule accounts with 82% precision; median 11 minutes to identify a cash-out path.",
        "Funds typically left the bank within 5 minutes of arrival in a mule account.",
        "Most of the 11 minutes was spent computing paths after a scam was confirmed.",
        "Published temporal path methods compute on demand.",
        "Accounts with fresh inbound activity (about 3% at any time) account for nearly all cash-out paths.",
    ],
    advance_facts=[
        "Median time to cash-out path under 5 minutes.",
        "Precision at least 80%.",
        "Cached candidate paths maintained on the streaming graph.",
    ],
    uncertainties=[
        ("Whether candidate paths can be pre-computed for active accounts without excessive cost.",
         "The number of candidates could explode."),
        ("Whether cached paths stay valid as new edges arrive.",
         "Paths change within minutes."),
        ("Whether precision holds with cached state.",
         "Stale paths may mislead."),
    ],
    work_chronology=[
        ("January 2024", "Profiled time to path.", "84% spent on path search."),
        ("March 2024", "Pre-computed top-k paths for active accounts.", "Median 6 minutes."),
        ("May 2024", "Incremental path invalidation on new edges.", "Median 4.5 minutes; precision 81%."),
        ("July 2024", "Path re-ranking at confirmation.", "Median 4 minutes; precision 83%."),
        ("September 2024", "Boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: median 4 minutes to path at 83% precision.",
        "R&D ended in September 2024.",
        "Payment-holding procedures and inter-bank recovery are excluded.",
    ],
    era_notes="2024: use 'temporal graph', 'streaming', 'APP scams'.",
)
aif["CIN-2024-002"] = dict(
    field="Computer science: natural language processing - detection of LLM-written scam messages by intent and persuasion structure",
    dates="Started April 2024; continues into 2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional)",
            "Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)"],
    baseline_facts=[
        "Customers forward suspicious messages to the bank; Cindral received about 30,000 a month in 2024.",
        "The bank's existing filter used stylistic cues (spelling, grammar, templates) and caught 71% of scams in 2022 but 52% in early 2024, as scammers adopted LLM-written text.",
        "Published machine-generated-text detectors had low accuracy on short messages and were evaded by paraphrasing.",
        "Scam messages share persuasion structures (urgency, authority, secrecy, payment redirection) regardless of style.",
        "No published detector targeted persuasion structure in short messages.",
    ],
    advance_facts=[
        "Detection of at least 85% of scam messages at 1% false positives.",
        "Robustness to paraphrase and style changes.",
        "Groundwork for multimodal content (2025).",
    ],
    uncertainties=[
        ("Whether persuasion structure can be recognised in very short messages.",
         "Short texts carry little context."),
        ("Whether a detector trained on 2024 scams generalises to new lures.",
         "Lures change monthly."),
        ("Whether legitimate bank and merchant messages with urgency would be flagged.",
         "Genuine messages share some features."),
    ],
    work_chronology=[
        ("April 2024", "Corpus of 48,000 forwarded messages labelled.", "Baseline filter 52%."),
        ("June 2024", "Persuasion-structure annotation scheme and classifier.", "Detection 78% at 1%."),
        ("August 2024", "Paraphrase augmentation with LLM rewrites.", "Paraphrase robustness: 4-point drop vs 19 for baseline."),
        ("October 2024", "Genuine-message hard negatives.", "False positives at 1%; detection 84%."),
        ("December 2024", "Evaluation on new Q4 lures.", "86% at 1%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: persuasion-structure detection at 86% for text.",
        "Open for 2025: images and voice notes.",
        "Customer communication and takedown processes are excluded.",
    ],
    era_notes="2024: use 'LLM-generated text', 'paraphrase robustness', 'persuasion'.",
)
aif["CIN-2024-003"] = dict(
    field="Computer science: artificial intelligence - verified tool use for LLM agents operating on regulated banking systems",
    dates="Started May 2024; continues into 2025.",
    people=["Dr Ines Albuquerque, Head of AI Engineering (competent professional; PhD NLP)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Card and payment disputes require evidence from 6 systems; handlers spend about 35 minutes per case gathering it.",
        "LLM agent frameworks available in 2024 let models call tools, but tool calls were checked only by prompt instructions.",
        "Published agent benchmarks reported frequent incorrect or unnecessary tool calls.",
        "In banking a wrong call can expose another customer's data or trigger an action without authority.",
        "No published method verified each tool call against a formal case mandate before execution.",
    ],
    advance_facts=[
        "Zero unauthorised tool calls in testing, enforced by a verifier, not by prompts.",
        "Complete evidence gathered in at least 70% of disputes.",
        "A mandate representation usable across dispute types.",
    ],
    uncertainties=[
        ("Whether case mandates can be expressed formally enough to check tool calls.",
         "Dispute rules are complex and partly discretionary."),
        ("Whether verification would block too many legitimate calls, cutting completeness.",
         "Strict checks reduce agent effectiveness."),
        ("Whether the agent recovers when calls are blocked.",
         "Recovery behaviour was unknown."),
    ],
    work_chronology=[
        ("May 2024", "Mandate schema for 4 dispute types.", "Covered 88% of historic cases."),
        ("July 2024", "Single-agent prototype with prompt-only controls.", "Unauthorised calls in 3.1% of runs."),
        ("August 2024", "Policy verifier on every call.", "Unauthorised calls 0; completeness 58%."),
        ("October 2024", "Feedback from verifier to agent on blocked calls.", "Completeness 67%."),
        ("December 2024", "2,000 test disputes.", "Completeness 71%; zero unauthorised actions."),
    ],
    outcome_and_boundary=[
        "Resolved in 2024: verified single-agent evidence gathering (71%, zero unauthorised).",
        "Open for 2025: multi-step plans with formal pre-conditions on each tool call.",
        "Handler workflow and production deployment are excluded.",
    ],
    era_notes="2024: use 'LLM agents', 'tool use', 'policy verification'.",
)

build(2024, context, ov, aif)
