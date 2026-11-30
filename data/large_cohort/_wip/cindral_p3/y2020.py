import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2020 was dominated by COVID-19. Cindral Bank Group plc's profit before tax fell sharply on expected-credit-loss "
    "provisions. Payment holidays and government-backed emergency lending stretched operations, and staff moved to home "
    "working within three weeks. Harriet Okafor-Lindqvist became Group Chief Executive in January (Alasdair Fenwick retired), "
    "and Malcolm Pryde became CFO. In June she announced the Resilience Programme: about 400m of annual cost savings, 120 "
    "branch closures (to about 380), 2,000 roles removed (headcount about 26,700) and a group R&D budget cut of about 15%, "
    "with a six-month freeze on new squad starts. WATCHTOWER and SLIPSTREAM were protected because fraud and operational "
    "resilience were board priorities. Fraud patterns shifted abruptly with lockdown, which created the concept-drift work. "
    "LINCHPIN closed. VEILMIST's federated-learning idea was cut back to a feasibility study. ASSAY began because payment "
    "holidays made credit bureau data unreliable. ECHO turned to synthetic-voice spoofing after voice-conversion fraud "
    "attempts. Emergency loan platforms were built at speed; this was routine engineering and is excluded, except a one-off "
    "on detecting fabricated documents. For FY2020, Group Head of Tax Stephen Brandsma reinstated time-diary sampling adapted "
    "to squads: 12% of squad members complete rotating two-week diaries, with role exclusions for product owners, UAT testers "
    "and release staff. Kingsmere Partners LLP (Fiona Kerr) returned to full scope at the CFO's request."
)

ov = {}
ov["CIN-2019-001"] = (
    "WATCHTOWER's graph-based mule detection in its second year, and the largest project in the claim. In 2019 graph neural "
    "networks trained on daily snapshots of the 40m-node payment graph found 34% of confirmed mules at the fixed investigator "
    "alert volume, against 19% for rules. Daily snapshots, however, missed mules that receive and pass on funds within hours, "
    "which became more common as lockdown fraud grew. In 2020 Dr Henrik Saltmarsh's team developed incremental embedding "
    "updates: when new edges arrive, only the affected neighbourhoods are recomputed, with periodic full retraining to "
    "control drift in the embedding space. Embeddings were refreshed within 15 minutes of new payments, and recall rose to 52% "
    "at the same alert volume. Capturing the order of fund movements is the next question, for 2021."
)
ov["CIN-2018-001"] = (
    "WATCHTOWER's real-time payment scoring in its third year. At the end of 2019 all payment rails were scored on one "
    "platform at 38 ms p99, with Faster Payments fraud detection of 71% at a 1:40 alert ratio. In spring 2020 lockdown changed "
    "customer behaviour within weeks: online spending, new payees and large transfers surged, and alerts rose to 1 in 17 "
    "payments while detection fell, because the model read normal pandemic behaviour as risky. Fraud labels arrive 30-90 days "
    "late, so the model could not simply be retrained. The team developed online recalibration using unlabelled score "
    "distributions and a small stream of fast-confirmed cases, all within the 50 ms budget. The alert ratio was restored to "
    "1:38, with detection at 70%."
)
ov["CIN-2018-002"] = (
    "SLIPSTREAM's posting-consistency engine in its third year. By the end of 2019 the engine rebalanced partitions with "
    "pauses of 180 ms, its multi-writer ordering protocol had been verified by model checking, and it handled 18,000 postings "
    "per second. In 2020 payment holidays, interest recalculations and fee waivers produced bulk events that touch millions of "
    "balances at once; the first payment-holiday run touched 1.9m mortgage and loan balances in one operation. Bulk events "
    "starved real-time postings and broke the engine's latency guarantees. The team developed priority-aware bulk application "
    "with deterministic interleaving, so that bulk and real-time postings apply in the same order on every replica. Real-time "
    "p99 latency stayed under 120 ms during an 11m-balance interest run. Only the engine is claimed."
)
ov["CIN-2020-002"] = (
    "New WATCHTOWER work stream on detecting and adapting to abrupt fraud-pattern drift when fraud labels arrive 30-90 days "
    "late. The pandemic showed that models can degrade for weeks before labels reveal it. Published drift-detection methods "
    "mostly assumed labels arrive promptly, or detected changes in inputs that may not affect fraud risk. In 2020 the team "
    "developed detectors combining shifts in feature distributions, score distributions and early fraud signals such as "
    "customer-reported disputes. On replayed 2020 data the detector raised drift alarms 19 days earlier than label-based "
    "monitoring, with two false alarms in six months. Adapting models once drift is detected follows in 2021. Led by Dr Anjali "
    "Deshpande."
)
ov["CIN-2019-002"] = (
    "SLIPSTREAM's mainframe coexistence work in its second year. At the end of 2019 business events were reconstructed from "
    "change-data-capture streams with 99.3% accuracy and single postings reconciled between the mainframe and the new ledger "
    "in 0.7 seconds p99. Batch reversals arriving before the postings they reverse were still misapplied in 0.2% of cases. "
    "In 2020 the team developed causal ordering for reversals using batch-program lineage, and a holding buffer that waits "
    "for the original posting within a bounded window. Misapplication fell to 0.02%. The remaining cases involve multi-day "
    "batch chains and carry into Q1 2021. Pandemic payment holidays were used as a stress test. Migration is excluded."
)
ov["CIN-2018-003"] = (
    "VEILMIST's synthetic transaction data generator in its third year. By the end of 2019 coupled conditional and sequence "
    "generators reached 0.82 AUC under train-on-synthetic, test-on-real, with 71% of fraud motifs represented and a "
    "membership-inference advantage of 1.5%. That showed limited leakage but gave no formal guarantee. In 2020 the team "
    "trained the generators with differential privacy (adding calibrated noise to gradients) and measured the cost to utility "
    "at different privacy levels. At epsilon 4, TSTR AUC was 0.79; at epsilon 1, it was 0.72, and rare motifs suffered most. "
    "Characterising and reducing this trade-off carries into 2021. Led by Dr Fen Zhou."
)
ov["CIN-2020-001"] = (
    "New ASSAY work stream on underwriting from open-banking cash-flow data, with explanations that stay stable. In 2020 "
    "payment holidays and furlough made credit bureau data unreliable as a guide to affordability, so the bank wanted to "
    "assess income and spending directly from current-account transactions. Lenders must give reasons for declines, but "
    "gradient-boosted models produced reason codes that changed between nearly identical applicants. The team defined a "
    "stability measure, built cash-flow features from 2018-19 categorisation and affordability work, and tested "
    "stability-regularised training. The top reason code changed for 17% of near-identical pairs at first and 9% by year end. "
    "Led by Dr Beatrix Hale."
)
ov["CIN-2020-003"] = (
    "New ECHO work stream on detecting synthetic and converted speech used against the bank's voice biometric system. The "
    "2019 system verified callers at 1.9% equal error rate and detected 94% of replayed recordings, but had no defence "
    "against voice-conversion and text-to-speech attacks, which fraudsters attempted from early 2020. Public anti-spoofing "
    "challenge data from 2019 covered such attacks on clean audio, not compressed telephony. The team built an attack corpus "
    "of 9,000 synthetic attempts through the bank's codec chain and trained spectral countermeasure models. The miss rate on "
    "synthetic attacks fell from 63% (no countermeasure) to 18% by year end. Led by Dr Oluwaseun Adeyemi."
)
ov["CIN-2020-006"] = (
    "New SLIPSTREAM work stream on active-active posting across two data-centre regions, so that either can accept postings "
    "if the other fails. The 2019 engine was consistent within a single region. Across regions, a network partition could let "
    "both sides approve debits against the same balance, which is a double-spend. Published geo-distributed databases either "
    "stopped accepting writes during partitions or allowed conflicts. In 2020 the team designed a bounded-exposure scheme in "
    "which each region holds a pre-allocated share of each balance's available headroom. A two-region prototype was built, "
    "and fault injection showed exposure stayed within the allocated share in 97% of partition tests. Continues in 2021."
)
ov["CIN-2019-003"] = (
    "VEILMIST's differentially private analytics service in its second year. In 2019 a prototype with per-analyst privacy "
    "budgets and query rewriting worked, but typical analyst workloads used up the budget in about 3 days. In 2020 the team "
    "developed adaptive budget allocation: queries are answered from a privately released synthetic summary where possible, "
    "repeated queries reuse earlier noisy answers, and the budget is spent mainly on new questions. On logs of 140 analysts' "
    "workloads, budgets lasted 19 days at the same accuracy. Validating this for production-scale workloads follows in 2021. "
    "Led by Dr Fen Zhou."
    " Dr Fen Zhou's team used an external academic reviewer to audit the privacy accounting."
)
ov["CIN-2018-004"] = (
    "Final phase of LINCHPIN's third-party transaction categorisation. At the end of 2019 accuracy across 38 categories was "
    "86%, and 80% on banks not seen in training, using fine-tuned pre-trained language representations. In the first half of "
    "2020 the team addressed rare categories with label-efficient training and distillation into a smaller model fast enough "
    "for real-time use. Overall accuracy reached 92%, unseen-bank accuracy 88% and rare categories 74%. R&D ended in Q2 2020 "
    "with a codification note. The LINCHPIN programme closed in 2020. Budgeting features using the categories are excluded."
    " Gareth Llewellyn-Hughes signed off the close, and the final model processes 4,000 descriptions per second."
)
ov["CIN-2020-005"] = (
    "One-off project on detecting fabricated bank statements and company accounts submitted with government-backed emergency "
    "loan applications in 2020. Applications arrived at very high volume, and forged PDF documents were common. The question "
    "was whether structural features of the documents (font and layout inconsistencies, edit traces, arithmetic errors in "
    "balances) could flag fabrication reliably without manual review of every document. The team trained a classifier on "
    "3,800 confirmed genuine and forged documents, detecting 81% of forgeries at a 2% referral rate. Completed in-year; the "
    "loan platform itself is excluded."
    " Dr Anjali Deshpande led the work over four months, and the feature set was codified for later document-fraud work."
)
ov["CIN-2020-004"] = (
    "One-off project on liveness detection for video account opening while branches were closed in 2020. Customers joined "
    "video calls from home in poor lighting, and existing liveness checks rejected many genuine customers. The team "
    "developed low-light enhancement before liveness scoring and an adaptive challenge based on measured light levels. Genuine "
    "rejection fell from 14% to 5% while attack detection was maintained on a 1,500-attempt red-team set. Completed in-year; "
    "the video onboarding journey and staffing are excluded. Led by the identity squad with Labs support."
    " The low-light enhancement method was written into a codification note, and later onboarding work reused it."
)
ov["CIN-2019-004"] = (
    "Final year of LINCHPIN's decoupled strong customer authentication. In 2019 a split-key scheme between phone and "
    "wearable bound the authentication code to the payment's amount and payee, but 2 of 120 relay attacks succeeded. In 2020 "
    "the team added distance bounding between phone and watch and a transaction-display check, then repeated the red-team "
    "campaign with 300 attacks. No relay attack succeeded, and dynamic linking was verified on four wearable platforms. R&D "
    "ended in 2020 and the LINCHPIN programme closed. Product release is excluded."
    " Gareth Llewellyn-Hughes and Dr Lucia Ferrante led the final phase, and the distance-bounding parameters were recorded in the codification note."
)
ov["CIN-2017-008"] = (
    "Final phase of ECHO's intent recognition. At the end of 2019, metric-learning few-shot methods gave 91% overall accuracy "
    "over 120 intents and 70% recall on rare intents. In the first half of 2020 the team fine-tuned pre-trained transformer "
    "encoders on banking utterances and on speech recognition output, and distilled them for real-time use in the telephone "
    "front door. Overall accuracy reached 93% and rare-intent recall 79%, with 45 ms inference. R&D ended in Q2 2020 with a "
    "codification note. Front-door configuration and call routing changes are excluded."
    " Dr Oluwaseun Adeyemi signed the codification note, and the distillation recipe was later reused for speech analytics."
)
ov["CIN-2019-008"] = (
    "Final year of Paycast's PIN entry on commodity phones. In 2019 a randomised keypad with sensor-noise injection and "
    "screen-capture detection limited side-channel PIN recovery to 3% of attempts, against a target below 0.5%. In 2020 the "
    "team found that touch-timing patterns leaked digit positions, and added timing equalisation and decoy touch events. In "
    "lab testing of 2,000 attacks, recovery fell to 0.3%. R&D ended in Q3 2020. Security certification and merchant roll-out "
    "are excluded. Led by Elspeth Monro."
    " The timing-equalisation method and the attack results were written into a codification note. The work used a lab of 40 commodity handsets and was the final project before Paycast's certification work, which is excluded."
)
ov["CIN-2020-008"] = (
    "One-off project testing whether COBOL modules machine-translated to Java behave identically, as part of reducing "
    "mainframe dependency. Translation tools produced code that compiled, but subtle differences in decimal arithmetic, "
    "rounding and record layouts could change results. The team developed differential testing: generated inputs run "
    "through both versions, with coverage guided by COBOL paragraph structure. Across 140 modules it found 23 behavioural "
    "differences, 19 of them in packed-decimal rounding. Completed in-year; the translation programme itself is excluded."
    " Rory McAllister's team led the work over six months. The differential-testing harness was codified so that later translation work could reuse it."
    " It was run in a segregated test environment."
)
ov["CIN-2020-010"] = (
    "One-off VEILMIST feasibility study of federated learning for fraud detection across banks: training a shared model "
    "without exchanging customer data. Federated learning had been shown on mobile keyboards with many similar clients, but "
    "a handful of banks with very different customer bases is a different setting. The study simulated three banks by "
    "splitting Cindral's data by region and product, and found that standard federated averaging lost 18% of the "
    "centralised model's performance. It concluded that personalisation was needed. A planning activity for VEILMIST, scaled "
    "back by the budget cut."
    " Dr Fen Zhou led the study, which informed the 2021 partner-bank project."
)
ov["CIN-2020-011"] = (
    "One-off project on ranking fraud alerts for investigators after redeployment cut fraud-operations capacity by about "
    "30% in 2020. The question was whether a learning-to-rank model could order alerts so that the most valuable cases are "
    "worked first, using sparse investigator outcomes as training signal. On replayed alerts, the ranked queue recovered 91% "
    "of confirmed fraud value in the top 70% of alerts, against 74% for time-ordered queues. Completed in-year; operational "
    "queue changes are excluded."
    " Dr Anjali Deshpande led the work over three months using 14 months of alert history. The ranking features and the bias correction for unworked alerts were written into a codification note."
)
ov["CIN-2020-013"] = (
    "One-off pilot testing whether quantum annealing hardware, accessed through a cloud provider, could solve the treasury "
    "portfolio optimisation problem better than classical solvers. The problem was formulated as a quadratic binary "
    "optimisation with 200-600 variables. At all problem sizes the annealer's solutions were no better than classical "
    "heuristics, and worse above 300 variables because of embedding limits. Completed in-year as a negative result, recorded "
    "in a codification note."
    " The Kestle Wharf treasury quant team ran the pilot over four months with Labs support. Embedding the problem onto the annealer's qubit graph needed chains of physical qubits per variable, and chain breaks above 300 variables degraded solutions. Only experimental work is claimed."
)

aif = {}
aif["CIN-2019-001"] = dict(
    field="Computer science: machine learning - incremental graph neural network embeddings for money-mule detection on a rapidly changing payment graph",
    dates="Continuing project (started March 2019). FY2020 phase January-December; planned close December 2022.",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research and WATCHTOWER lead (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2019 result: GNNs with degree-capped importance sampling trained on the full 40m-node, 600m-edge payment graph in 9 hours.",
        "Recall of confirmed mules was 34% at the fixed investigator alert volume, against 19% for single-account rules.",
        "Models used daily snapshots; analysis of 2019 misses showed 41% of missed mules received and forwarded funds within the same day.",
        "Lockdown fraud from March 2020 increased fast 'in-and-out' mule activity.",
        "Published GNN methods recomputed embeddings over the whole graph; incremental update methods for inductive GNNs were early research and untested at this scale.",
        "Recomputing all embeddings took about 4 hours, too slow to act on same-day mule activity.",
    ],
    advance_facts=[
        "Refresh affected embeddings within 15 minutes of new payments on the 40m-node graph.",
        "Recall of confirmed mules of at least 50% at the fixed alert volume.",
        "Bounded drift between incrementally updated and fully recomputed embeddings.",
    ],
    uncertainties=[
        ("Whether recomputing only affected neighbourhoods would give embeddings close enough to full recomputation.",
         "Changes propagate through multiple hops; the error from truncated propagation was unknown."),
        ("How often full retraining is needed to stop the embedding space drifting.",
         "Drift behaviour under continuous incremental updates had not been characterised."),
        ("Whether fresher embeddings would improve recall enough to justify the cost.",
         "The value of freshness for mule detection had not been measured."),
    ],
    work_chronology=[
        ("January 2020", "Measured miss patterns on 2019 model.", "41% of misses were same-day mules."),
        ("March 2020", "Two-hop affected-neighbourhood recomputation.", "Embedding error vs full recompute 6% (cosine distance)."),
        ("May 2020", "Three-hop recomputation with pruning for high-degree nodes.", "Error 2.4%; refresh 22 minutes."),
        ("July 2020", "Streaming edge ingestion and parallel recomputation.", "Refresh 14 minutes."),
        ("September 2020", "Weekly full retraining with alignment of embedding spaces.", "Drift held under 3%."),
        ("December 2020", "Evaluation on Q4 2020 confirmed mules.", "Recall 52% at fixed alert volume (34% in 2019)."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: incremental embeddings refreshed within 14 minutes with bounded drift; recall 52%.",
        "Open for 2021: the model ignores the order of fund movements, which distinguishes mules from busy legitimate accounts.",
        "Investigator workflows and account closure processes are excluded.",
    ],
    era_notes="2020: use 'graph neural networks', 'incremental embeddings', 'COVID-19', 'lockdown'. Avoid 'temporal message passing' (2021), 'APP reimbursement', 'LLM'.",
)
aif["CIN-2018-001"] = dict(
    field="Computer science: machine learning - online recalibration of real-time fraud scores under abrupt behavioural shift without timely labels",
    dates="Continuing project (started January 2018). FY2020 phase January-December; planned close Q3 2021.",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2019 result: all payment rails scored on one platform at 38 ms p99 using a two-stage ensemble with early exit; Faster Payments detection 71% at a 1:40 alert ratio.",
        "In March-April 2020, lockdown shifted behaviour: new-payee payments rose 140%, and online card spend rose 60% in four weeks.",
        "The alert ratio worsened to 1:17 by mid-April and detection fell to 58%, because the model scored normal lockdown behaviour as anomalous.",
        "Fraud labels arrive 30-90 days after payment, so supervised retraining could not respond for months.",
        "Published recalibration methods required labelled data; label-free recalibration under shift for fraud models was not established.",
    ],
    advance_facts=[
        "Restore the alert ratio to 1:40 or better within weeks of an abrupt shift, without waiting for labels.",
        "Recover detection to at least 69% at that ratio.",
        "Online recalibration that runs inside the 50 ms budget.",
    ],
    uncertainties=[
        ("Whether unlabelled score distributions contain enough information to recalibrate without suppressing true fraud.",
         "Shifting thresholds to restore alert volume could hide new fraud types; the risk was unknown."),
        ("Whether a small stream of quickly confirmed cases (customer call-backs) could anchor recalibration.",
         "Such cases are biased towards certain fraud types; their usefulness was untested."),
        ("Whether recalibration would remain stable through further lockdown changes.",
         "Repeated shifts could cause oscillation."),
    ],
    work_chronology=[
        ("April 2020", "Measured degradation.", "Alert ratio 1:17; detection 58%."),
        ("May 2020", "Score-distribution matching per segment.", "Alert ratio 1:35; detection 63%."),
        ("June 2020", "Added fast-confirmed cases as anchors with bias correction.", "Detection 67%."),
        ("August 2020", "Damped online update to prevent oscillation.", "Stable through two local lockdown changes."),
        ("October 2020", "Latency check with recalibration in path.", "p99 39 ms."),
        ("December 2020", "Evaluation against matured labels for April-September.", "Alert ratio 1:38; detection 70%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: label-free online recalibration restored the alert ratio to 1:38 and detection to 70%.",
        "Open for 2021: validation through the recovery period as behaviour normalises.",
        "Fraud-operations staffing and rule changes are excluded.",
    ],
    era_notes="2020: use 'COVID-19', 'lockdown', 'distribution shift', 'recalibration'. Avoid 'LLM', 'APP reimbursement'.",
)
aif["CIN-2018-002"] = dict(
    field="Computer science: distributed data systems - deterministic interleaving of bulk and real-time postings in a partitioned ledger engine",
    dates="Continuing project (started February 2018). FY2020 phase January-December; planned close Q2 2021.",
    people=["Rory McAllister, Chief Architect, Core Banking and SLIPSTREAM lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Cindral's 2019 result: rebalancing with 180 ms p99 pauses, a model-checked multi-writer protocol, 18,000 postings/s with zero ordering errors in 50m postings.",
        "The engine was designed and tested for streams of individual postings.",
        "In 2020 payment holidays, interest recalculations and fee waivers required single operations touching up to 11m balances.",
        "The first payment-holiday run (1.9m balances) raised real-time posting p99 latency from 40 ms to 9 s.",
        "Published approaches to mixing bulk and transactional work (resource isolation, separate queues) do not preserve a single deterministic order across replicas.",
    ],
    advance_facts=[
        "Apply bulk events to millions of balances while keeping real-time posting p99 under 150 ms.",
        "Deterministic interleaving of bulk and real-time postings, identical on every replica.",
        "Correct limit checks for balances changed by bulk events mid-flight.",
    ],
    uncertainties=[
        ("Whether bulk work could be split and interleaved deterministically without central coordination.",
         "Priority scheduling usually introduces non-determinism across replicas."),
        ("How to apply limit checks to real-time debits on balances part-way through a bulk adjustment.",
         "Interaction between partial bulk state and limit rules was not defined."),
        ("Whether the model-checked protocol remained correct with bulk interleaving.",
         "New interleavings could violate verified properties."),
    ],
    work_chronology=[
        ("April 2020", "Measured impact of first payment-holiday run.", "Real-time p99 9 s."),
        ("June 2020", "Chunked bulk application with deterministic chunk boundaries.", "p99 1.2 s."),
        ("August 2020", "Priority-aware deterministic interleaving using sequence slots.", "p99 140 ms; replicas identical."),
        ("September 2020", "Limit checks against provisional bulk state.", "No incorrect decisions in 2m test debits."),
        ("October 2020", "Extended model-checking.", "One violation found and fixed."),
        ("December 2020", "11m-balance interest run test.", "Real-time p99 118 ms."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: deterministic bulk interleaving with real-time p99 under 120 ms.",
        "Open for Q1-Q2 2021: final verification and codification.",
        "Account migration and payment-holiday operational processes are excluded.",
    ],
    era_notes="2020: use 'payment holidays', 'bulk events', 'deterministic scheduling'. Avoid 'cloud-native core' marketing terms.",
)
aif["CIN-2020-002"] = dict(
    field="Computer science: machine learning - early detection of concept drift in fraud models under 30-90-day label delay",
    dates="Started May 2020; continues into 2021 and 2022 (planned close Q2 2022).",
    people=["Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional; PhD anomaly detection)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's lockdown experience: WATCHTOWER detection degraded for several weeks before label-based monitoring showed it, because labels arrive 30-90 days late.",
        "Published drift detectors (e.g. error-rate-based methods) require prompt labels.",
        "Input-distribution monitoring flagged many changes that did not affect fraud risk; in 2020 it raised 31 alarms in six months, of which 4 mattered.",
        "No published method combined unlabelled shift signals with partial early labels for fraud.",
        "Customer-reported disputes provide an early but biased fraud signal (about 35% of eventual fraud).",
    ],
    advance_facts=[
        "Detect performance-relevant drift at least 14 days earlier than label-based monitoring.",
        "No more than 3 false alarms per six months.",
        "A detector usable across WATCHTOWER models.",
    ],
    uncertainties=[
        ("Which combination of feature, score and early-label signals predicts performance loss.",
         "The relation between unlabelled shift and fraud-model performance was not understood."),
        ("How to correct for bias in dispute-based early signals.",
         "Disputes over-represent certain fraud types."),
        ("Whether thresholds tuned on 2020 would generalise to other shifts.",
         "2020 was an extreme event."),
    ],
    work_chronology=[
        ("May 2020", "Assembled 2018-2020 replay with known drift episodes.", "7 episodes identified."),
        ("July 2020", "Score-distribution and feature-importance-weighted shift detectors.", "Earlier detection by 11 days; 12 false alarms."),
        ("September 2020", "Added bias-corrected dispute signal.", "Earlier by 17 days; 5 false alarms."),
        ("November 2020", "Combined detector with sequential testing.", "Earlier by 19 days; 2 false alarms in six months."),
        ("December 2020", "Tested on the two earlier episodes not used in tuning.", "Detected both, 12 and 16 days early."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: a combined detector raising alarms 19 days earlier with 2 false alarms in six months.",
        "Open for 2021: adapting models after detection, using proxy labels.",
        "Operational monitoring dashboards are excluded.",
    ],
    era_notes="2020: use 'concept drift', 'label delay', 'sequential testing', 'COVID-19'. Avoid 'MLOps platform' product terms, 'LLM'.",
)
aif["CIN-2019-002"] = dict(
    field="Computer science: distributed data systems - causal ordering of batch reversals in mainframe-to-ledger change-data-capture reconciliation",
    dates="Continuing project (started April 2019). FY2020 phase January-December; planned close Q1 2021.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)"],
    baseline_facts=[
        "Cindral's 2019 result: business-event reconstruction from CDC streams was 99.3% correct, and single postings reconciled in 0.7 s p99.",
        "Batch reversals arriving before their original postings were misapplied in 0.2% of cases.",
        "Mainframe batch output order is not guaranteed across programs; reversals can be produced by a different program than the original posting.",
        "Published CDC replication tools offered no causal ordering across source programs.",
        "Pandemic payment-holiday batches in 2020 increased reversal volumes about 6-fold.",
        "Account migration was planned to start in 2021, so reconciliation needed to be resolved before it began.",
    ],
    advance_facts=[
        "Misapplication of reversals below 0.01%.",
        "Causal ordering inferred from batch-program lineage without changing mainframe programs.",
        "Sub-second reconciliation maintained.",
    ],
    uncertainties=[
        ("Whether causal links between reversals and originals could be inferred from lineage and data alone.",
         "Batch programs do not record causality; inference accuracy was unknown."),
        ("How long to hold a reversal before applying it without breaking sub-second reconciliation.",
         "The distribution of reversal lead times was unknown."),
        ("How to handle multi-day batch chains.",
         "Some chains span overnight cycles."),
    ],
    work_chronology=[
        ("January 2020", "Lineage graph of 40 batch programs.", "Lineage for 92% of reversal paths."),
        ("April 2020", "Payment-holiday stress test.", "Misapplication rose to 0.9% under volume."),
        ("June 2020", "Causal-link inference from keys and lineage.", "Misapplication 0.08%."),
        ("September 2020", "Bounded holding buffer (5 s).", "0.02%; reconciliation p99 0.9 s."),
        ("December 2020", "Analysis of residual cases.", "All residuals in multi-day chains."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: causal ordering cut misapplication from 0.2% to 0.02%.",
        "Open for Q1 2021: multi-day batch chains.",
        "Account migration is excluded.",
    ],
    era_notes="2020: use 'change data capture', 'lineage', 'causal ordering'. Avoid 'cloud migration' framing.",
)
aif["CIN-2018-003"] = dict(
    field="Computer science / mathematics: differentially private training of generative models for synthetic financial data",
    dates="Continuing project (started March 2018). FY2020 phase January-December; planned close Q2 2021.",
    people=["Dr Fen Zhou, Privacy Engineering Lead and VEILMIST lead (competent professional; PhD statistics, differential privacy)"],
    baseline_facts=[
        "Cindral's 2019 result: coupled conditional tabular and sequence generators reached TSTR AUC 0.82 (real-data model 0.86) and 71% motif coverage.",
        "Membership-inference attack advantage was 1.5% after regularisation; this was an empirical measure with no formal guarantee.",
        "Differentially private stochastic gradient descent (published 2016) gives formal guarantees but degrades utility; results were reported on images, not mixed tabular sequences.",
        "Rare fraud motifs are the most likely to be harmed by gradient clipping and noise.",
        "Data protection officers asked for a formal guarantee before wider use of synthetic data.",
    ],
    advance_facts=[
        "Generators with formal differential-privacy guarantees (epsilon at or below 4).",
        "TSTR AUC at least 0.78 at epsilon 4.",
        "Quantified utility cost across privacy levels, especially for rare motifs.",
    ],
    uncertainties=[
        ("Whether DP training could be made stable for the coupled generator.",
         "GAN training is unstable already; noise and clipping could prevent convergence."),
        ("How much rare-motif coverage would be lost.",
         "Effect of DP on rare modes was unmeasured for this data."),
        ("How to allocate the privacy budget between sequence and tabular components.",
         "No published guidance existed for split allocation."),
    ],
    work_chronology=[
        ("February 2020", "DP training of tabular component only.", "Training diverged in 6 of 10 runs."),
        ("April 2020", "Adaptive clipping and larger batches.", "Stable in 10 of 10 runs."),
        ("June 2020", "Full coupled generator under DP, epsilon 4.", "TSTR 0.77."),
        ("September 2020", "Budget split favouring tabular component.", "TSTR 0.79 at epsilon 4."),
        ("November 2020", "Privacy-utility curve.", "Epsilon 1: TSTR 0.72; rare-motif coverage fell from 71% to 38%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: stable DP training; TSTR 0.79 at epsilon 4.",
        "Open for 2021: the steep loss of rare motifs at low epsilon.",
        "Data provisioning is excluded.",
    ],
    era_notes="2020: use 'differential privacy', 'DP-SGD', 'epsilon', 'synthetic data'. Avoid 'diffusion models', 'LLM'.",
)
aif["CIN-2020-001"] = dict(
    field="Computer science: machine learning - stable, explainable credit models on open-banking cash-flow features",
    dates="Started April 2020; continues to Q3 2023.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "From March 2020 payment holidays and furlough distorted credit bureau data: missed payments under holidays were not reported, so bureau scores stopped reflecting affordability.",
        "Cindral's 2018 affordability one-off (CIN-2018-011) estimated essential spend from transactions with 13% mean absolute error; LINCHPIN categorisation reached 86% accuracy on third-party data by 2019.",
        "Cindral's 2019 credit-line one-off (CIN-2019-011) found that the top reason code from gradient-boosted models changed for 14% of near-identical customers.",
        "Published attribution methods (Shapley-value based) explain a single prediction but give no guarantee of stability between similar applicants.",
        "Adverse-action reasons must be consistent and defensible.",
    ],
    advance_facts=[
        "Reason codes that change for fewer than 3% of near-identical applicants, without material loss of predictive power (programme target).",
        "A stability measure suitable for model validation.",
        "Cash-flow models usable when bureau data is unreliable.",
    ],
    uncertainties=[
        ("How to measure explanation stability in a way validators accept.",
         "No standard measure existed for reason-code stability."),
        ("Whether stability could be trained into models without large accuracy loss.",
         "Regularising explanations was an early research idea."),
        ("Whether cash-flow features remain predictive under pandemic disruption.",
         "Income and spending patterns shifted abruptly."),
    ],
    work_chronology=[
        ("April 2020", "Defined near-identical pairs and stability measure.", "Baseline top-reason flip 17%."),
        ("June 2020", "Cash-flow feature set from categorised transactions.", "Gini 0.61 vs 0.57 for bureau-only on 2020 applications."),
        ("August 2020", "Feature grouping to reduce attribution splitting.", "Flip 13%."),
        ("October 2020", "Stability-regularised training.", "Flip 9%; Gini 0.60."),
        ("December 2020", "Validation review of the measure.", "Measure accepted by model risk for development use."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: a stability measure and a first reduction of reason-code flips from 17% to 9%.",
        "Open for 2021: reaching under 3%, for example via monotonic constraints.",
        "Credit policy and lending decisions are excluded.",
    ],
    era_notes="2020: use 'gradient boosting', 'Shapley values', 'explainability', 'open banking'. Avoid 'transformer credit models' (2023+), 'LLM'.",
)
aif["CIN-2020-003"] = dict(
    field="Computer science: speech processing - detection of voice-conversion and synthetic speech attacks on telephony speaker verification",
    dates="Started March 2020; continues into 2021 and 2022 (planned close Q4 2022).",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead and ECHO lead (competent professional; PhD speech signal processing)"],
    baseline_facts=[
        "Cindral's 2019 voice biometrics reached 1.9% EER with 94% replay detection, but had no synthetic-speech countermeasure.",
        "From early 2020 fraudsters attempted voice-conversion attacks on the contact centre.",
        "The 2019 public anti-spoofing challenge covered text-to-speech and voice conversion on clean audio; leading countermeasures degraded on unseen attack types.",
        "Telephony compression removes spectral detail used by published countermeasures.",
        "Without countermeasures, 63% of synthetic attacks in the bank's test corpus were accepted.",
    ],
    advance_facts=[
        "Synthetic-attack miss rate below 20% (2020) towards 3% (programme).",
        "Countermeasure robust to the bank's codec chain.",
        "False rejection of genuine callers below 1%.",
    ],
    uncertainties=[
        ("Which spectral cues survive telephony compression.",
         "Compression effects on spoofing artefacts were not published."),
        ("Whether countermeasures trained on known attack tools generalise to new ones.",
         "Generalisation was the main open problem in the literature."),
        ("Whether false rejection could be kept below 1%.",
         "Genuine telephony noise resembles some artefacts."),
    ],
    work_chronology=[
        ("March 2020", "Built 9,000-attempt synthetic attack corpus through codec chain.", "No-countermeasure miss rate 63%."),
        ("May 2020", "Published countermeasure baseline.", "Miss 41% on telephony."),
        ("July 2020", "Codec-aware training with augmentation.", "Miss 27%."),
        ("September 2020", "Constant-Q spectral features.", "Miss 21%."),
        ("December 2020", "Score fusion with replay detector.", "Miss 18%; false rejection 0.9%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: telephony countermeasure reducing miss rate from 63% to 18%.",
        "Open for 2021: generalisation to unseen attack tools.",
        "Contact-centre process changes are excluded.",
    ],
    era_notes="2020: use 'spoofing countermeasures', 'voice conversion', 'text-to-speech attacks'. Avoid 'deepfake' as main term (acceptable sparingly), 'generative AI', 'voice cloning services'.",
)
aif["CIN-2020-006"] = dict(
    field="Computer science: distributed data systems - partition-tolerant active-active ledger posting with bounded double-spend exposure",
    dates="Started June 2020; continues to Q3 2022.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Cindral's SLIPSTREAM engine (2019) was consistent within one region at 18,000 postings/s.",
        "A second data centre at Ferrisby was planned to become active in 2021.",
        "Published geo-distributed databases either refused writes during a partition (losing availability) or allowed conflicting writes (risking double-spend).",
        "Escrow and reservation techniques existed in database research but had not been applied to bank balances with overdrafts and limits under partition.",
        "The October 2018 outage showed the cost of a single active region.",
    ],
    advance_facts=[
        "Both regions accept postings during a partition with exposure bounded by a pre-allocated share of headroom.",
        "Exposure bound held in at least 99.9% of partition tests (programme).",
        "Automatic reconciliation when the partition heals.",
    ],
    uncertainties=[
        ("How to allocate headroom between regions without blocking legitimate payments.",
         "Allocation depends on spending patterns per account; the policy was unknown."),
        ("Whether reconciliation after partitions could be deterministic.",
         "Conflicting postings must be ordered identically in both regions."),
        ("Whether bounds hold with bulk events and multi-writer balances.",
         "Interaction with the existing protocol was untested."),
    ],
    work_chronology=[
        ("June 2020", "Design of headroom pre-allocation.", "Design reviewed against 18 scenarios."),
        ("August 2020", "Two-region prototype.", "Postings accepted in both regions under partition."),
        ("October 2020", "Fault injection, 400 partition tests.", "Exposure within bound in 91%."),
        ("November 2020", "Dynamic re-allocation by spending history.", "97% within bound; 0.4% of genuine payments declined."),
        ("December 2020", "Reconciliation on heal.", "Deterministic in 100% of healed tests."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: the bounded-exposure approach works and reconciliation is deterministic.",
        "Open for 2021: reaching 99.9% within bound and handling multi-writer balances.",
        "Data-centre build-out and infrastructure provisioning are excluded.",
    ],
    era_notes="2020: use 'active-active', 'partition tolerance', 'escrow', 'reservation'. Avoid 'cloud-native' marketing language.",
)
aif["CIN-2019-003"] = dict(
    field="Computer science / mathematics: differential privacy - adaptive privacy-budget allocation for interactive analyst queries",
    dates="Continuing project (started 2019). FY2020 phase January-December; planned close Q3 2021.",
    people=["Dr Fen Zhou, Privacy Engineering Lead (competent professional; PhD statistics)"],
    baseline_facts=[
        "Cindral's 2019 result: a differentially private query service with per-analyst budgets and query rewriting.",
        "Typical analyst workloads exhausted their budgets in about 3 days.",
        "Published DP deployments released fixed statistics; interactive systems in research reused budgets poorly across related queries.",
        "Analysts' queries are highly repetitive and overlapping (about 60% of queries are near-repeats).",
        "Accuracy needs: relative error under 5% for counts above 1,000.",
    ],
    advance_facts=[
        "Budgets lasting at least 14 days for typical workloads at the same accuracy.",
        "Reuse of earlier noisy answers for overlapping queries with correct privacy accounting.",
        "Private synthetic summaries answering common queries without spending further budget.",
    ],
    uncertainties=[
        ("Whether answers to overlapping queries could be reused with sound privacy accounting.",
         "Accounting for derived answers is subtle; errors break the guarantee."),
        ("Whether a private summary could answer enough queries accurately.",
         "Coverage of real analyst workloads by summaries was unknown."),
        ("Whether accuracy targets would be met.",
         "Noise accumulates with reuse."),
    ],
    work_chronology=[
        ("February 2020", "Workload analysis of 140 analysts.", "60% near-repeat queries."),
        ("April 2020", "Answer-reuse cache with accounting.", "Budgets lasted 8 days."),
        ("July 2020", "Private synthetic summary for common dimensions.", "Budgets lasted 15 days."),
        ("October 2020", "Adaptive allocation favouring novel queries.", "19 days; accuracy within target for 94% of queries."),
        ("December 2020", "Accounting audit by external academic reviewer.", "No accounting errors found."),
    ],
    outcome_and_boundary=[
        "Resolved in 2020: adaptive allocation extending budgets from 3 to 19 days.",
        "Open for 2021: validation at production workloads.",
        "Analyst tooling and access governance are excluded.",
    ],
    era_notes="2020: use 'differential privacy', 'privacy budget', 'synthetic summary'. Avoid 'LLM'.",
)

build(2020, context, ov, aif)
