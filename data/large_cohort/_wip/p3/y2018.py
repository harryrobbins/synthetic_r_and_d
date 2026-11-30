import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2018 brought open banking (live January) and GDPR (May) to Cindral Bank Group plc, which had about 29,800 staff and "
    "rising profits. Two long-running work streams closed with codification notes: OPALINE behavioural biometrics, and the "
    "LODESTONE netting ledger, which met its targets but which the consortium chose not to take into production. Group CTO "
    "Dr Ewan Strachan reorganised Cindral Labs around real-time data. WATCHTOWER began, to score every Faster Payment for "
    "fraud before release, and so did SLIPSTREAM, the posting-consistency engine at the core of the bank's core-banking "
    "modernisation. GDPR prompted VEILMIST (synthetic data and privacy engineering). LINCHPIN continued with the PSD2 risk "
    "engine, the consent service and third-party transaction categorisation, and ECHO's voice biometrics adopted newly "
    "published neural speaker embeddings. A two-day app outage in October during a mainframe change, which was not an R&D "
    "event, sharpened the board's support for SLIPSTREAM. Kingsmere Partners LLP (Fiona Kerr) pressed for consolidation of "
    "small project codes, so there are fewer, larger projects than in 2017. Kingsmere and the CCM agreed a narrow SLIPSTREAM "
    "scope: only the consistency engine is claimed, and migration and re-platforming are excluded. Group Head of Tax Moira "
    "Duncan retired at year-end; Daniel Osei runs the evidence pack. The CCM-agreed time-diary sampling method is unchanged."
)

ov = {}
ov["CIN-2018-001"] = (
    "WATCHTOWER's first and largest work stream: scoring every Faster Payment for fraud before it is released, within a 50 ms "
    "budget. Until 2018 the bank scored payments in hourly batches, so fraud was often found after the money had gone. The 2017 "
    "card-not-present shadow model had shown that features computed differently in batch and live paths cost several points of "
    "performance. The open problem was computing fresh behavioural aggregates (velocity, new-payee patterns, device changes) "
    "at decision time, without batch/live skew and without exceeding latency. In 2018 the team built a streaming aggregate "
    "layer and a single gradient-boosted model, reaching p99 latency of 44 ms and raising detection from 41% to 63% at the same "
    "alert ratio. Extending it to all payment rails follows in 2019. Led by Dr Kofi Mensah-Barlow."
)
ov["CIN-2017-002"] = (
    "LINCHPIN's transaction risk analysis engine in its second year. In 2017 a single-channel (card-not-present) engine scored in "
    "62 ms p99, and time-decayed isotonic recalibration cut calibration error at the PSD2 exemption bands from 0.9 to 0.4 "
    "percentage points, still far from the 0.05-point target. In 2018 the work moved to cross-channel calibration: one engine "
    "serving card, mobile app and open-banking payments whose predicted fraud rate in each band matches observed fraud per "
    "channel. The team developed hierarchical calibration that borrows strength across channels while keeping per-channel "
    "offsets, and reached 0.12 points across card and app at 71 ms. The open-banking channel and the final target remain for "
    "2019. Led by Gareth Llewellyn-Hughes."
)
ov["CIN-2018-002"] = (
    "SLIPSTREAM's core work stream: a posting engine that applies balance-affecting events exactly once across a partitioned "
    "event log, while supporting real-time balance reads. Published event-sourcing practice assumes each aggregate (account) "
    "has a single writer. Joint accounts, pooled business balances and offset mortgages break that assumption, because several "
    "event streams update one balance concurrently. In 2018 the team built a single-region prototype with deterministic "
    "conflict ordering for multi-writer balances, verified it against 30m replayed postings, and reached 12,000 postings per "
    "second across 64 partitions. Rebalancing partitions still pauses postings for about 40 seconds, which is the main open "
    "problem for 2019. Only the consistency engine is claimed; migration work is excluded. Led by Rory McAllister."
)
ov["CIN-2017-003"] = (
    "ECHO's passive voice biometrics in their second year. At the end of 2017 the i-vector/PLDA system reached 6.5% equal error "
    "rate on 15-second segments of the bank's 8 kHz telephony. In 2018 the team adopted the newly published neural speaker "
    "embedding approach (deep networks trained to map variable-length speech to fixed embeddings), which had been shown on "
    "research corpora but not on compressed banking telephony. Training data augmentation with the bank's own codec chain and "
    "noise, plus in-domain adaptation on 26,000 consented calls, brought EER down to 3.1% by year end, with cross-channel "
    "error of 4.0%. Replay-attack detection and the 2% target remain for 2019. Led by Dr Oluwaseun Adeyemi."
)
ov["CIN-2016-001"] = (
    "Final year of OPALINE's behavioural biometrics engine. At the end of 2017 it reached 3.8% equal error rate across 140 "
    "handset models with unsupervised per-model calibration, but a pilot red-team showed that people who had watched a "
    "customer use their phone could imitate their touch behaviour successfully 12% of the time. In 2018 the team recorded "
    "4,800 imitation attempts by trained volunteers, added features that are hard to observe and copy (micro-pressure "
    "dynamics and sensor tremor), and used adversarial training against the recorded imitations. Imitation success fell to "
    "2.5% while genuine EER stayed at 3.8%. The model was codified and R&D ended in Q3 2018. National roll-out is excluded. "
    "Led by Marek Wieczny and Dr Saoirse Callaghan."
)
ov["CIN-2017-005"] = (
    "LINCHPIN's consent and token service moved from feasibility to building its R&D core in 2018. The 2017 feasibility work "
    "measured an invalidation-broadcast design that propagated consent revocation to all resource servers in 9 seconds at "
    "1,000 requests per second, against a target of under 2 seconds at 3,000 requests per second, with token introspection "
    "under 50 ms. In 2018 the team developed a versioned consent cache with push invalidation and bounded-staleness reads, "
    "and tested it under load and network partitions. By December it propagated revocation in 1.6 seconds at 3,000 requests "
    "per second with 41 ms introspection, in the test environment. Proof at production scale follows in early 2019. Standard "
    "OAuth configuration is excluded."
)
ov["CIN-2016-003"] = (
    "Final phase of LODESTONE's interbank netting ledger. At the end of 2017 it ran at 1,350 tps with 2.8-second finality and "
    "deterministic, operator-free gridlock resolution achieving 84% of a centralised optimiser's liquidity saving. Two "
    "requirements remained: privacy-segregated channels, so that bilateral details are visible only to the two banks "
    "concerned, and recovery of a failed node without halting the ledger. In the first half of 2018 the team implemented "
    "channel segregation with cross-channel netting proofs and a state-transfer recovery protocol, keeping 1,350 tps. "
    "Recovery took 38 seconds without stopping settlement. The consortium decided not to proceed to production, and the "
    "programme closed with a codification note in June 2018."
)
ov["CIN-2018-003"] = (
    "New VEILMIST work stream on generating synthetic transaction histories for development and testing, after GDPR "
    "restricted the use of production customer data outside live systems. Synthetic data is only useful if fraud models "
    "trained on it behave like models trained on real data. Generative adversarial networks (GANs) for tabular data, published "
    "from 2017, were tested first. They reproduced simple distributions but lost rare fraud patterns and the ordering of events "
    "in time. Measured by train-on-synthetic, test-on-real, a fraud model scored AUC 0.71 against 0.86 when trained on real "
    "data, and only 22% of known fraud motifs appeared. Conditional and sequence-aware generators follow in 2019. Led by Dr Fen "
    "Zhou."
)
ov["CIN-2018-004"] = (
    "New LINCHPIN work stream to categorise transactions retrieved from other banks through open-banking APIs (for example "
    "'groceries', 'utilities', 'salary'), for budgeting and affordability features. Third-party transaction descriptions "
    "follow no common format: merchant names are truncated, abbreviated or mixed with reference codes. The bank's keyword "
    "rules achieved about 70% accuracy on its own data but 61% on third-party data. In 2018 the team built a labelled set of "
    "180,000 third-party descriptions and tested character-level convolutional networks, which learn from sub-word patterns "
    "and handle truncation. Accuracy on third-party data reached 81% by year end. Rare categories remain weak and carry into "
    "2019. Led by Gareth Llewellyn-Hughes."
)
ov["CIN-2017-004"] = (
    "OPALINE's in-sandbox malware detection in its second year. At the end of 2017 a captured set of 1,900 samples, signature "
    "matching and window-focus heuristics detected 41% of repackaged overlay and accessibility-abuse variants, with a 0.4% "
    "false-positive rate across sessions. In 2018 the team moved to behavioural detection: modelling sequences of window, "
    "focus and accessibility events observable inside the app as a classifier, rather than matching known samples. The "
    "captured set grew to 3,400 samples across 31 families. Detection of repackaged variants rose to 83%, and false positives "
    "fell to 0.09% of sessions. Reaching 0.05% or lower without losing detection is the work for 2019. Led by Marek Wieczny."
)
ov["CIN-2018-005"] = (
    "New WATCHTOWER work stream on a feature store that gives identical feature values in model training and in live scoring, "
    "with point-in-time correctness: when a fraud label arrives weeks later, training must use only the feature values that "
    "were known at the moment of the original payment. The 2017 shadow-scoring work showed that skew between batch and live "
    "features cost several points of detection. Published feature-store designs of 2018 were only beginning to appear and did "
    "not handle back-dated labels. The team built time-versioned feature storage and an as-of join, verifying 9 months of "
    "history by year end. Full verification follows in 2019."
)
ov["CIN-2018-007"] = (
    "New stand-alone project to build name matching for Confirmation of Payee, the industry scheme in which a paying bank "
    "checks the payee's name against the receiving bank's account name before a payment. The bank must return 'match', 'close "
    "match' or 'no match' in real time. Exact matching gives false 'no match' results for nicknames, initials, reordered names, "
    "and business and joint accounts. In 2018 the team developed a hybrid matcher combining phonetic, token and learned "
    "similarity, and measured it on 400,000 labelled name pairs. False 'no match' fell to 6.1% on business accounts by year "
    "end, against a 2.5% target."
)
ov["CIN-2017-008"] = (
    "ECHO's natural-language intent recognition in its second year. At the end of 2017, word-embedding and recurrent models "
    "reached 79% overall accuracy over 120 intents, with only 38% recall on 40 rare intents. In 2018 the team transferred "
    "knowledge from embeddings trained on large general-domain text, fine-tuned on 260,000 banking utterances, and tested "
    "data augmentation for rare intents. Overall accuracy rose to 88%, and rare-intent recall to 57%. Speech recognition "
    "errors in telephony transcripts remained a major source of failure. Rare intents with few examples remain the open "
    "problem for 2019. Led by Dr Oluwaseun Adeyemi."
    " Contact-centre speech transcripts now form a separate test set."
)
ov["CIN-2017-007"] = (
    "Final phase of customer entity resolution across 14 legacy systems and about 38m records. At the end of 2017 multi-pass "
    "learned blocking reached 97.1% recall with near-linear scaling. In the first half of 2018 the team added a second-stage "
    "blocking pass on transliterated and phonetic name forms, and active learning to target hard pairs. Recall reached 99.2% "
    "against the hand-labelled sample, with precision of 99.6% and an end-to-end run of 5 hours on the full data. R&D ended in "
    "Q2 2018 with a codification note. Using the resolved entities in downstream systems is excluded."
    " The work was led by Dr Kofi Mensah-Barlow's Labs team."
)
ov["CIN-2017-014"] = (
    "Final phase of the GDPR personal-data discovery classifier, which finds personal data in about 60,000 unstructured file "
    "shares and database columns. In 2017 the team showed that column names alone were unreliable, and built a classifier "
    "using sampled values and context. In early 2018 it added pattern-and-context features for free-text fields and tested "
    "against a 12,000-column labelled sample. Column-level precision reached 94% and recall 91%. R&D ended at GDPR go-live in "
    "May 2018. Remediation of the data found, retention policy work and data-protection processes are excluded."
    " Dr Fen Zhou, who joined in 2018 as Privacy Engineering Lead, oversaw the final validation."
)
ov["CIN-2018-011"] = (
    "One-off project estimating a customer's essential expenditure (housing, utilities, food, transport) directly from raw "
    "current-account transactions, for affordability assessment. Standard affordability models used declared figures or "
    "national averages. The team combined transaction categorisation with recurring-payment detection, and compared estimates "
    "against declared expenditure for 15,000 consenting customers. Mean absolute error was 13% of declared essential spend. "
    "Seasonal costs and cash spending were the main sources of error. Completed in-year; the work was a precursor to the "
    "ASSAY programme."
    " Dr Kofi Mensah-Barlow led the work. The recurring-payment detector and its error analysis were written into a codification note, and the method later fed the cash-flow underwriting work stream."
)
ov["CIN-2018-012"] = (
    "One-off treasury project forecasting intraday settlement flows, so that the bank holds enough liquidity at each point in "
    "the day. Forecasts were previously based on daily averages. The team tested recurrent neural networks (long short-term "
    "memory networks) on two years of minute-level settlement data against seasonal statistical baselines. The recurrent model "
    "reduced forecast error at the intraday peak by 18%, but was unstable on days with unusual market events. Completed in-year; "
    "findings were codified, and operational use is excluded."
    " The Kestle Wharf treasury quant team ran the work with Labs support. Instability on event days was recorded as an open question in the codification note."
)
ov["CIN-2018-010"] = (
    "One-off project predicting the outcome of card disputes (chargebacks) from card scheme rules and the evidence held, to "
    "decide early which disputes to contest. Scheme rules are complex and change twice a year. The team combined encoded "
    "rules with a gradient-boosted model trained on 140,000 historic disputes, and reached 87% outcome accuracy, against 74% "
    "from the analysts' current triage rules. Rule changes mid-year reduced accuracy until the rule encoding was updated. "
    "Completed in-year; operational use is excluded."
    " Elspeth Monro's payments team led the work with Labs data scientists. The method for re-encoding rule changes was documented in a codification note."
)
ov["CIN-2018-014"] = (
    "One-off VEILMIST project on privacy-preserving record linkage with an insurance partner, finding customers that both "
    "organisations hold without exchanging identifiers. The team used Bloom-filter encodings of names, dates and addresses, "
    "and tested linkage quality and re-identification risk. Linkage recall was 95% at 99% precision. A published "
    "frequency attack on the encodings re-identified 6% of records until per-field salting and balanced encodings reduced "
    "this to below 0.5%. Completed in-year; no data sharing followed."
    " Dr Fen Zhou led the work over six months with 1.1m test records. The salting scheme and the attack results were written into a codification note and later informed VEILMIST's privacy measures."
)
ov["CIN-2018-006"] = (
    "One-off Paycast prototype of request-to-pay message flows, in which a biller sends a payment request that the payer can "
    "accept, decline or pay partly. The technical question was how to apply payer-side fraud checks to requests from unknown "
    "billers before the payer sees them, without false blocks on genuine bills. The team built a prototype risk check using "
    "biller reputation and request-pattern features, and tested it on simulated request traffic: 92% of seeded fraudulent "
    "requests were flagged at a 0.6% false-block rate. Completed in-year; no product was launched."
    " Elspeth Monro led the Paycast team on the work."
    " Findings were codified for later payment-request work."
)

aif = {}
aif["CIN-2018-001"] = dict(
    field="Computer science: machine learning and streaming systems - sub-50 ms real-time fraud scoring with fresh behavioural aggregates",
    dates="Started January 2018; continues into 2019-2021 (planned close 2021).",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research and WATCHTOWER lead (competent professional; PhD machine learning)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional; PhD anomaly detection)",
            "Rory McAllister, Chief Architect (competent professional; streaming infrastructure)"],
    baseline_facts=[
        "Until 2018 Cindral scored Faster Payments for fraud in hourly batches; about 46% of confirmed fraud value had left the bank before the batch flagged it.",
        "The hourly rules detected 41% of unauthorised Faster Payments fraud at an alert ratio of 1 alert in 40 payments.",
        "Cindral's 2017 card-not-present shadow-scoring project (CIN-2016-006) showed that batch/live feature skew cost about 5 points of detection, and that label delay of up to 60 days needed maturity weighting.",
        "Behavioural aggregates (payment velocity, new-payee ratios, device changes over 1 hour to 90 days) were computed overnight; computing them at decision time was not supported by existing systems.",
        "Published real-time fraud systems of the time reported card authorisation scoring with precomputed profiles, not fresh multi-window aggregates for push payments.",
        "Faster Payments must be released within seconds; the scoring budget allocated by payments engineering was 50 ms p99.",
    ],
    advance_facts=[
        "Score every Faster Payment before release with p99 latency under 50 ms, including aggregates updated by the payment immediately before.",
        "Detect at least 60% of unauthorised Faster Payments fraud at the 1:40 alert ratio.",
        "Identical feature values in training and live scoring (no skew).",
    ],
    uncertainties=[
        ("Whether multi-window behavioural aggregates could be maintained incrementally and read within a few milliseconds at peak payment rates.",
         "Sliding-window aggregates over up to 90 days with exact semantics do not have a published incremental method at this scale and latency."),
        ("Whether a model using fresh aggregates would outperform one using hourly aggregates enough to justify real-time scoring.",
         "The value of freshness for push-payment fraud had not been measured."),
        ("Whether the model and feature path could meet 50 ms p99 under peak load, including network and serialisation overhead.",
         "Tail latency in distributed systems depends on interactions that cannot be predicted from component benchmarks."),
    ],
    work_chronology=[
        ("January 2018", "Question register opened; replayed 12 months of Faster Payments to measure the hourly baseline.", "41% detection at 1:40; 46% of fraud value already released."),
        ("March 2018", "Incremental aggregates using bucketed windows with exact boundary correction.", "Aggregate reads 3.1 ms p99; exact against batch on 99.98% of values."),
        ("May 2018", "Offline comparison of fresh against hourly aggregates.", "Fresh aggregates added 9 points of detection."),
        ("July 2018", "Single gradient-boosted model served in-process with the aggregate layer.", "Detection 61% at 1:40 offline; p99 latency 57 ms."),
        ("September 2018", "Latency work: feature vector compaction and pre-allocated scoring.", "p99 44 ms at peak replay load."),
        ("November 2018", "Shadow scoring on live Faster Payments.", "Live detection 63% at 1:40; skew under 0.1% of feature values."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: fresh multi-window aggregates at decision time and a single-model scorer at 44 ms p99 with 63% detection in shadow.",
        "Open for 2019: extending to all payment rails (card, standing orders, internal transfers) with ensemble models under the same 50 ms budget.",
        "Fraud-operations workflow, case management and rule maintenance are excluded.",
    ],
    era_notes="2018: use 'gradient boosting', 'streaming aggregates', 'shadow scoring', 'Faster Payments'. Avoid 'graph neural networks' (WATCHTOWER graph work starts 2019), 'APP scam reimbursement', 'MLOps platform', 'transformer'.",
)
aif["CIN-2017-002"] = dict(
    field="Computer science: machine learning - cross-channel probability calibration of real-time fraud scores at very low base rates",
    dates="Continuing project (started June 2017). FY2018: cross-channel phase January-December; planned close Q3 2019.",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2017 result: a single-channel (card-not-present) engine at 62 ms p99 with expected calibration error of 0.9 percentage points at the exemption bands, reduced to 0.4 points with time-decayed isotonic recalibration.",
        "The PSD2 regulatory technical standards (published November 2017) require fraud rates per payment type to be measured and kept below reference thresholds for the transaction-risk-analysis exemption.",
        "Calibration error needed to be under 0.05 points for the bank to rely on predicted rates near the thresholds.",
        "Mobile app and open-banking payments had different fraud mixes and far fewer fraud events than card payments.",
        "Published calibration methods treat a single population; hierarchical or multi-domain calibration for rare-event classifiers had not been described for this use.",
    ],
    advance_facts=[
        "Calibration error under 0.05 points per channel at the exemption bands (programme target).",
        "One engine serving card, app and open-banking channels within 100 ms p99.",
        "2018 aim: card and app channels within 0.15 points.",
    ],
    uncertainties=[
        ("Whether information could be shared across channels to calibrate low-volume channels without importing bias from the card channel.",
         "Channels differ in fraud type; the degree of transferable structure was unknown."),
        ("Whether calibration would stay stable over months as fraud patterns shifted.",
         "Calibration drift at very low rates is hard to observe; the needed recalibration frequency was unknown."),
        ("Whether cross-channel features could be added within the latency budget.",
         "Joining app session and card data adds lookups of uncertain cost."),
    ],
    work_chronology=[
        ("January 2018", "Extended engine to mobile app payments.", "Per-channel calibration error 0.4 (card), 1.1 (app)."),
        ("March 2018", "Pooled calibration across channels.", "App error 0.5 but card error rose to 0.6: bias imported."),
        ("May 2018", "Hierarchical calibration with per-channel offsets.", "Card 0.18, app 0.24."),
        ("August 2018", "Rolling recalibration with drift monitoring.", "Stability over 4 months; recalibration every 2 weeks needed."),
        ("October 2018", "Cross-channel session features added.", "Card 0.11, app 0.12; latency 71 ms p99."),
        ("December 2018", "Open-banking payment channel onboarded to test data.", "Too few fraud events for calibration; approach for 2019 drafted."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: hierarchical cross-channel calibration (0.11-0.12 points on card and app) within 71 ms.",
        "Open for 2019: the open-banking channel with very few fraud events, and the 0.05 target over a six-month back-test.",
        "Regulatory reporting and exemption policy are excluded.",
    ],
    era_notes="2018: use 'calibration', 'PSD2 RTS', 'transaction risk analysis exemption', 'gradient boosting'. Avoid 'transformer', 'VRP', 'APP scams'.",
)
aif["CIN-2018-002"] = dict(
    field="Computer science: distributed data systems - exactly-once multi-writer balance posting on a partitioned event log",
    dates="Started February 2018; continues into 2019-2021 (planned close 2021).",
    people=["Rory McAllister, Chief Architect, Core Banking and SLIPSTREAM lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Cindral's account balances were posted on a mainframe in overnight batches, with an intraday 'shadow balance' that could diverge from the posted balance.",
        "Published event-sourcing and command-query patterns assume each aggregate (here, an account) is updated by a single writer, so ordering is trivial.",
        "Joint accounts, pooled business balances and offset mortgages (about 2.6m accounts) receive concurrent updates from several streams.",
        "Distributed logs of 2018 guaranteed ordering only within a partition; a balance touched by events in several partitions had no defined order.",
        "Cindral's 2017 streaming work (CIN-2016-005) delivered exactly-once output at 60,000 events/s, but for analytics state, not for balances with overdraft and limit rules.",
    ],
    advance_facts=[
        "Exactly-once posting of balance-affecting events with deterministic ordering for multi-writer balances.",
        "Real-time balance reads consistent with all postings acknowledged so far.",
        "At least 10,000 postings per second in a single region (2018 target).",
    ],
    uncertainties=[
        ("How to order concurrent events for one balance arriving through different partitions so that every replica applies them identically.",
         "Global ordering defeats partitioning; no published method gave deterministic per-balance ordering across partitions at this rate."),
        ("Whether limit and overdraft checks could be applied consistently when events arrive out of order.",
         "Rules depend on the order of debits and credits; reordering could approve payments that should fail."),
        ("Whether throughput targets could be met with the coordination needed.",
         "Coordination costs grow with conflict rates, which were unknown for real account mixes."),
    ],
    work_chronology=[
        ("February 2018", "Measured multi-writer conflict rates from a month of postings.", "0.8% of postings touched multi-writer balances; peaks at 4% on salary days."),
        ("April 2018", "Deterministic conflict ordering using hybrid logical clocks and balance-level sequencing.", "Identical results on 3 replicas for 5m replayed postings."),
        ("June 2018", "Ordered limit checks with provisional holds.", "No incorrect approvals in 1.2m adversarial reorderings."),
        ("August 2018", "Scale test across 64 partitions.", "8,500 postings/s; coordination hot spots on pooled accounts."),
        ("October 2018", "Hot-balance sharding with sub-balances.", "12,000 postings/s."),
        ("December 2018", "Verification against 30m replayed real postings; rebalancing test.", "Exact match; partition rebalancing paused postings for about 40 s."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: deterministic multi-writer ordering, consistent limit checks and 12,000 postings/s in a single-region prototype.",
        "Open for 2019: rebalancing partitions without pausing postings, and formal verification of multi-writer correctness.",
        "Account migration, re-platforming and mainframe decommissioning work are excluded, as agreed with the CCM.",
    ],
    era_notes="2018: use 'event sourcing', 'partitioned log', 'hybrid logical clocks', 'exactly-once'. Avoid 'cloud-native core banking', 'Kubernetes operators', 'active-active multi-region' (2020+).",
)
aif["CIN-2017-003"] = dict(
    field="Computer science: speech processing - neural speaker embeddings for text-independent verification on compressed telephony",
    dates="Continuing project (started February 2017). FY2018 phase January-December; planned close Q2 2019.",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead (competent professional; PhD speech signal processing)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2017 result: i-vector/PLDA with in-domain adaptation, channel compensation and duration-aware calibration reached 6.5% EER on 15-second segments; cross-channel EER 9.9%.",
        "Consented collection stood at 11,000 calls from 3,200 speakers; diarisation error 7.8%.",
        "Research published in 2017-18 introduced deep neural speaker embeddings trained with data augmentation, outperforming i-vectors on research benchmarks, particularly for short utterances.",
        "Those results used wideband or clean telephone corpora; performance on 8 kHz multi-codec banking telephony was unpublished.",
        "Neural embeddings require large training sets; the bank's in-domain data was small relative to published training sets.",
    ],
    advance_facts=[
        "EER below 3.5% on 15-second segments (2018 target) towards 2% (programme target).",
        "Cross-channel EER below 4.5%.",
        "A training recipe for neural embeddings that works with limited in-domain telephony data.",
    ],
    uncertainties=[
        ("Whether neural embeddings trained mostly on public data would transfer to the bank's codec chain.",
         "Domain mismatch effects for neural embeddings on compressed telephony were unreported."),
        ("Which augmentation (codec simulation, noise, reverberation) would close the domain gap.",
         "The contribution of each augmentation type to this domain was unknown."),
        ("Whether in-domain adaptation with about 26,000 calls would be enough without overfitting.",
         "Adaptation data requirements for neural embeddings were not established."),
    ],
    work_chronology=[
        ("January 2018", "Collection extended to 26,000 calls from 6,100 speakers.", "Collection complete by April."),
        ("March 2018", "Neural embedding network trained on public telephone data only.", "EER 7.2%: worse than the tuned i-vector system."),
        ("May 2018", "Augmentation with simulated codec chain and contact-centre noise.", "EER 4.6%."),
        ("July 2018", "In-domain fine-tuning of the embedding network.", "EER 3.8%; signs of overfitting on 2 codecs."),
        ("September 2018", "Regularised fine-tuning and PLDA back-end on embeddings.", "EER 3.3%."),
        ("December 2018", "Score fusion with i-vector system; cross-channel tests.", "EER 3.1%; cross-channel 4.0%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: neural embeddings adapted to compressed banking telephony, reaching 3.1% EER and 4.0% cross-channel.",
        "Open for 2019: reaching the 2% target and detecting replayed recordings.",
        "Telephony platform integration and enrolment journeys are excluded.",
    ],
    era_notes="2018: use 'neural speaker embeddings', 'x-vector-style embeddings', 'data augmentation', 'PLDA'. Avoid 'synthetic voice', 'voice cloning', 'deepfake' (ECHO spoof work starts 2020), 'transformer'.",
)
aif["CIN-2016-001"] = dict(
    field="Computer science: pattern recognition and mobile security - imitation-attack robustness of behavioural biometric authentication",
    dates="Continuing project (started February 2016). Final phase January-September 2018; R&D ended September 2018.",
    people=["Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional; PhD pattern recognition)"],
    baseline_facts=[
        "Cindral's 2017 result: 3.8% EER across 140 handset models with device normalisation and unsupervised per-model calibration; walking sessions 4.6%.",
        "On-device extraction took 13 ms per gesture, with 1.5% daily battery use.",
        "A pilot red-team in late 2017 found that volunteers who watched a customer's recorded usage could imitate it successfully 12% of the time.",
        "Published behavioural-biometric studies evaluated zero-effort impostors; few measured trained imitation, and those reported success rates of 10-30%.",
        "No published defence against imitation existed for on-device continuous authentication.",
    ],
    advance_facts=[
        "Imitation success below 3% while keeping genuine EER at or below 4.0%.",
        "Features resistant to observation, without new sensors or extra battery cost.",
        "Codified model ready for production engineering.",
    ],
    uncertainties=[
        ("Which features are hard for an observer to copy but stable for the genuine user.",
         "The separability of such features had not been characterised."),
        ("Whether adversarial training against recorded imitations would generalise to new imitators.",
         "Overfitting to the volunteers who produced the imitations was a real risk."),
        ("Whether added features would raise genuine EER or battery cost.",
         "Micro-pressure and tremor features are noisy; their effect was unknown."),
    ],
    work_chronology=[
        ("January 2018", "Recorded 4,800 imitation attempts by 60 trained volunteers.", "Baseline imitation success 12%."),
        ("March 2018", "Added micro-pressure dynamics and high-frequency sensor tremor features.", "Imitation 6.4%; genuine EER 4.0%."),
        ("May 2018", "Adversarial training with recorded imitations.", "Imitation 2.1% on seen imitators; 3.4% on held-out imitators."),
        ("July 2018", "Regularised adversarial training with imitator hold-out.", "Held-out imitation 2.5%; genuine EER 3.8%."),
        ("September 2018", "Battery and latency recheck; codification note.", "Extraction 14 ms; battery 1.6%; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: imitation success reduced from 12% to 2.5% with genuine EER held at 3.8%.",
        "R&D ended in September 2018 when the model was codified.",
        "Production engineering and national roll-out from Q4 2018 are excluded.",
    ],
    era_notes="2018: use 'behavioural biometrics', 'adversarial training', 'imitation attacks'. Avoid 'deepfake', 'generative attacks', 'on-device foundation models'.",
)
aif["CIN-2017-005"] = dict(
    field="Computer science: distributed systems and security - sub-2-second consent revocation propagation for financial-grade API tokens at scale",
    dates="Continuing project (started 2017 as feasibility). FY2018 build of the R&D core January-December; planned close Q1 2019.",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering (competent professional; CISSP)",
            "Dr Lucia Ferrante, Principal Cryptographer (competent professional; token security)"],
    baseline_facts=[
        "Cindral's 2017 feasibility result: invalidation broadcast achieved 9-second revocation propagation at 1,000 requests/s; introspection on every call took about 120 ms.",
        "The financial-grade API (FAPI) security profile for open banking was still a draft standard in 2018, and did not specify how revocation should propagate across many resource servers.",
        "Standard OAuth 2.0 approaches either validate tokens by introspection (slow) or accept self-contained tokens until expiry (revocation ignored).",
        "Open banking went live in January 2018; traffic was expected to reach 3,000 requests/s.",
        "Customers must be able to revoke third-party access with immediate effect.",
    ],
    advance_facts=[
        "Revocation honoured by every resource server within 2 seconds at 3,000 requests/s.",
        "Token validation under 50 ms p99.",
        "Correct behaviour under network partition (fail closed for revoked consents).",
    ],
    uncertainties=[
        ("Whether a cache with push invalidation could guarantee bounded staleness under load.",
         "Cache-coherence guarantees under partition and load were not established for this pattern."),
        ("How to fail closed for revoked consents during a partition without blocking valid traffic.",
         "The trade-off between availability and correctness had no published resolution for this use."),
        ("Whether consent versioning could be added to tokens without breaking third-party clients.",
         "Client compatibility under the draft standard was unknown."),
    ],
    work_chronology=[
        ("January 2018", "Versioned consent cache design.", "Design reviewed against 12 failure scenarios."),
        ("March 2018", "Push invalidation prototype.", "Propagation 3.4 s at 3,000 requests/s."),
        ("May 2018", "Bounded-staleness reads with version checks.", "Propagation 2.2 s; introspection 46 ms."),
        ("August 2018", "Partition tests.", "Revoked consents honoured in 3 of 40 partition scenarios: unacceptable."),
        ("October 2018", "Lease-based fail-closed for consents changed in the last 5 minutes.", "All 40 partition scenarios correct."),
        ("December 2018", "Full load test.", "Propagation 1.6 s at 3,000 requests/s; introspection 41 ms."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: sub-2-second propagation and correct partition behaviour in the test environment.",
        "Open for Q1 2019: proof at production scale with real third-party traffic.",
        "Standard OAuth server configuration, developer portal and API product launch are excluded.",
    ],
    era_notes="2018: use 'open banking', 'FAPI', 'OAuth 2.0', 'consent'. Avoid 'open finance', 'VRP' (2021+).",
)
aif["CIN-2016-003"] = dict(
    field="Computer science: distributed systems - privacy-segregated netting and non-halting node recovery on a permissioned BFT ledger",
    dates="Continuing project (started January 2016). Final phase January-June 2018; programme closed June 2018.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and LODESTONE lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Cindral's 2017 result: 1,350 tps with 2.8-second finality across six WAN nodes, and deterministic gridlock resolution achieving 84% of a centralised optimiser's saving.",
        "The 2017 zero-knowledge approach to confidentiality failed (CIN-2017-001), so confidentiality had to come from segregated channels.",
        "Channel segregation in permissioned ledgers of 2018 isolated bilateral data but broke multilateral netting, which needs positions across channels.",
        "Node recovery in BFT ledgers typically required pausing consensus while a node replayed history, stalling settlement.",
        "Consortium requirements: no bank sees another pair's bilateral details; recovery without halting settlement.",
    ],
    advance_facts=[
        "Multilateral netting across privacy-segregated channels, with each bank seeing only its own bilateral details.",
        "Failed-node recovery without halting the ledger, in under 60 seconds.",
        "Throughput maintained at 1,350 tps.",
    ],
    uncertainties=[
        ("Whether net positions could be computed across channels without revealing bilateral amounts.",
         "Combining segregated data for netting had no published method on this ledger type."),
        ("Whether state transfer to a recovering node could proceed concurrently with consensus.",
         "Concurrent state transfer risks inconsistent snapshots."),
        ("Whether the added mechanisms would preserve throughput.",
         "Cross-channel proofs add computation of unknown cost."),
    ],
    work_chronology=[
        ("January 2018", "Channel segregation with per-channel commitments.", "Bilateral data isolated; netting broken as expected."),
        ("February 2018", "Cross-channel netting using committed net totals per channel.", "Netting correct on all test cycles; bilateral detail not exposed."),
        ("March 2018", "Throughput test with segregation.", "1,190 tps; commitment hashing the bottleneck."),
        ("April 2018", "Batched commitments.", "1,350 tps restored."),
        ("May 2018", "Snapshot-based state transfer concurrent with consensus.", "Recovery in 38 s without halting settlement."),
        ("June 2018", "Final consortium test and codification note.", "All requirements met; programme closed."),
    ],
    outcome_and_boundary=[
        "Resolved: segregated-channel netting and non-halting recovery at 1,350 tps.",
        "The consortium chose not to take the ledger to production; R&D ended in June 2018 with a technical report.",
        "No costs after June 2018 are included; consortium wind-down activities are excluded.",
    ],
    era_notes="2018: use 'permissioned ledger', 'channels', 'BFT', 'state transfer'. Avoid 'CBDC', 'tokenised deposits', 'DeFi'.",
)
aif["CIN-2018-003"] = dict(
    field="Computer science: machine learning - generative models for synthetic financial transaction sequences preserving rare fraud patterns",
    dates="Started March 2018; continues into 2019-2021 (planned close 2021).",
    people=["Dr Fen Zhou, Privacy Engineering Lead and VEILMIST lead (competent professional; PhD statistics, differential privacy)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "GDPR (applying from May 2018) led Cindral to restrict production customer data in development and testing environments.",
        "Rule-based test-data generators produced plausible-looking records with no realistic behaviour; fraud models trained on them were useless.",
        "Generative adversarial networks (GANs) for tabular data were published from 2017; they modelled marginal distributions but had known difficulty with rare categories (mode collapse).",
        "Published synthetic-data work treated rows independently; transaction histories are ordered sequences where timing carries the fraud signal.",
        "No standard utility measure existed; train-on-synthetic, test-on-real (TSTR) was proposed in research but not established.",
    ],
    advance_facts=[
        "Synthetic transaction histories on which a fraud model reaches within 0.05 AUC of a model trained on real data (programme target).",
        "At least 80% of known fraud motifs represented.",
        "2018 aim: establish the utility measures and a first generator.",
    ],
    uncertainties=[
        ("Whether GANs could reproduce rare fraud patterns that make up less than 0.1% of records.",
         "Mode collapse on rare categories was a known open problem."),
        ("How to preserve the order and timing of events within a customer's history.",
         "Row-wise generators ignore sequence; sequence generation for mixed tabular data was immature."),
        ("How to measure utility in a way that predicts usefulness for model development.",
         "No agreed measure existed; validity had to be tested."),
    ],
    work_chronology=[
        ("March 2018", "Defined TSTR and fraud-motif coverage measures on a 2m-customer sample.", "Real-data fraud model AUC 0.86."),
        ("May 2018", "Row-wise tabular GAN.", "TSTR AUC 0.63; motif coverage 9%."),
        ("July 2018", "Mode-specific normalisation for continuous fields.", "TSTR AUC 0.68."),
        ("September 2018", "Added per-customer sequence context as conditioning.", "TSTR AUC 0.71; motif coverage 22%."),
        ("November 2018", "Analysed failure: generator ignored rare merchant categories and inter-event timing.", "Conditional and sequence-aware design drafted for 2019."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: utility measures established; row-wise GANs shown inadequate (TSTR AUC 0.71, 22% motif coverage).",
        "Open for 2019: conditional tabular generators combined with sequence models.",
        "Provisioning synthetic data to test environments and data-governance processes are excluded.",
    ],
    era_notes="2018: use 'generative adversarial networks', 'synthetic data', 'GDPR', 'mode collapse'. Avoid 'diffusion models', 'foundation models', 'LLM-generated data'.",
)
aif["CIN-2018-004"] = dict(
    field="Computer science: machine learning - character-level neural classification of heterogeneous third-party transaction descriptions",
    dates="Started March 2018; continues into 2019 and 2020 (planned close 2020).",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Open banking (January 2018) gave access to other banks' transaction data with customer consent, but each bank formats descriptions differently.",
        "Cindral's keyword rules categorised its own transactions with about 70% accuracy across 38 categories, and third-party transactions with 61%.",
        "Merchant names in descriptions are truncated (often to 18-22 characters), abbreviated or mixed with reference numbers and locations.",
        "Word-level text classifiers of the time failed on truncated and concatenated tokens; character-level convolutional networks (published 2015) handled noisy text in other domains.",
        "No labelled third-party transaction dataset existed.",
    ],
    advance_facts=[
        "Accuracy of at least 80% on third-party descriptions across 38 categories (2018 target), towards 90% (programme target).",
        "Robustness to unseen bank formats.",
        "A labelled benchmark set for evaluation.",
    ],
    uncertainties=[
        ("Whether character-level models would generalise to formats from banks not in training.",
         "Format diversity was unknown and generalisation could not be predicted."),
        ("Whether rare categories with few examples could be learned.",
         "Character models need many examples; rare-category behaviour was uncertain."),
        ("Whether amount and timing features would help disambiguate descriptions.",
         "Their interaction with text features had not been studied."),
    ],
    work_chronology=[
        ("March 2018", "Built labelled set of 180,000 third-party descriptions from 9 banks.", "Inter-annotator agreement 93%."),
        ("May 2018", "Word-level baseline classifier.", "68% on third-party data."),
        ("July 2018", "Character-level CNN.", "77%."),
        ("September 2018", "Added amount, day-of-month and recurrence features.", "80%."),
        ("November 2018", "Leave-one-bank-out evaluation.", "81% overall; 72% on held-out banks; rare categories 44%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: character-level models reach 81% on third-party data.",
        "Open for 2019: unseen-bank generalisation (72%) and rare categories (44%).",
        "Budgeting app features and user interface are excluded.",
    ],
    era_notes="2018: use 'character-level CNN', 'text classification', 'open banking'. Avoid 'BERT' and 'pre-trained language models' (trialled late 2019), 'transformer', 'LLM'.",
)
aif["CIN-2017-004"] = dict(
    field="Computer science: mobile security and machine learning - behavioural detection of overlay and accessibility-abuse malware inside an app sandbox",
    dates="Continuing project (started March 2017). FY2018 phase January-December; planned close mid-2019.",
    people=["Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Dr Lucia Ferrante, Principal Cryptographer (competent professional; security)"],
    baseline_facts=[
        "Cindral's 2017 result: a captured set of 1,900 malware samples (23 families); signatures detected 29% of repackaged variants, and window-focus heuristics raised this to 41%.",
        "False-positive rate was 0.4% of sessions, mainly caused by legitimate chat-head and accessibility apps.",
        "Of 11 in-sandbox signals mapped in 2017, 4 were unavailable on the newest Android version.",
        "Published malware classifiers relied on system-level traces or static analysis of installed packages, neither available to a sandboxed app.",
        "New banking-trojan families appeared at a rate of 2-3 a month in 2018.",
    ],
    advance_facts=[
        "Detection of at least 80% of repackaged variants using only in-sandbox event sequences.",
        "False positives below 0.1% of sessions (2018), towards 0.05% (programme).",
        "Detection that holds for families not seen in training.",
    ],
    uncertainties=[
        ("Whether sequences of in-sandbox window and accessibility events carry enough signal to classify malware behaviour.",
         "The signal had only been shown for simple heuristics; its sufficiency for a classifier was unknown."),
        ("Whether the classifier would generalise to unseen families.",
         "Family diversity could defeat sequence patterns learned from known families."),
        ("Whether legitimate apps using the same mechanisms could be separated.",
         "The overlap in event sequences was unmeasured."),
    ],
    work_chronology=[
        ("January 2018", "Extended captured set.", "3,400 samples, 31 families."),
        ("March 2018", "Logged in-sandbox event sequences from samples and 500,000 staff sessions.", "Sequence dataset built."),
        ("May 2018", "Sequence classifier (n-gram features with gradient boosting).", "Detection 71%; false positives 0.3%."),
        ("August 2018", "Added timing features and legitimate-app allowlist signatures.", "Detection 79%; false positives 0.12%."),
        ("October 2018", "Leave-family-out evaluation.", "Unseen-family detection 74%."),
        ("December 2018", "Combined with heuristics layer.", "83% detection; 0.09% false positives."),
    ],
    outcome_and_boundary=[
        "Resolved in 2018: behavioural detection at 83% on repackaged variants with 0.09% false positives.",
        "Open for 2019: cutting false positives towards 0.02-0.05% and handling the newest OS restrictions.",
        "Fraud-operations handling and app release work are excluded.",
    ],
    era_notes="2018: use 'overlay attacks', 'accessibility abuse', 'behavioural detection', 'gradient boosting'. Avoid 'remote-access scams', 'APP fraud' framing, 'on-device neural networks'.",
)

build(2018, context, ov, aif)
