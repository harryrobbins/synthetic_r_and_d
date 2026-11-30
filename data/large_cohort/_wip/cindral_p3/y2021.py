import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2021 was a recovery year for Cindral Bank Group plc (about 25,900 staff). Profits rebounded as pandemic impairment "
    "provisions were released, and the Resilience Programme's branch closures and role reductions completed. The second data "
    "centre at Ferrisby went live, enabling active-active ledger testing. Several long-running work streams closed with "
    "codification notes: WATCHTOWER real-time scoring, the SLIPSTREAM consistency engine and mainframe reconciliation, and "
    "VEILMIST's synthetic data generator and private analytics service. WATCHTOWER graph mule detection was the year's "
    "largest project. PORTCULLIS began, led by Dr Lucia Ferrante, to prepare for post-quantum cryptography as the NIST "
    "standardisation process reached its third round. VEILMIST's federated learning went ahead with three partner banks. "
    "Group CTO Dr Ewan Strachan retired at year-end. On the claim process, Group Head of Tax Stephen Brandsma left in June, "
    "and Philippa Rowntree (ex-Kingsmere, CTA) joined in July. She restored a formal annual methodology note to the CCM, "
    "and a new CCM took over the relationship in 2021. The time-diary sampling method used for FY2020 (12% rotating two-week "
    "diaries in squads, with role exclusions for product owners, UAT testers and release staff) was documented and accepted, "
    "and it is used unchanged for FY2021. Kingsmere Partners LLP (Fiona Kerr) prepares narratives and computations, and "
    "Daniel Osei maintains the technical question registers and evidence pack."
)

ov = {}
ov["CIN-2019-001"] = (
    "WATCHTOWER's graph-based mule detection in its third year, and the largest project in the claim. By the end of 2020 "
    "incremental embedding updates refreshed the 40m-node graph within 14 minutes of new payments, and recall of confirmed "
    "mules reached 52% at the fixed investigator alert volume. Remaining misses were mostly accounts whose structure looked "
    "like busy legitimate accounts; what distinguishes mules is the order and timing of fund movements, such as money "
    "arriving and leaving within minutes in a fan-out pattern. In 2021 Dr Henrik Saltmarsh's team developed temporal message "
    "passing, in which each edge carries its time and messages respect causal order, using time-encoding methods newly "
    "published in 2020. Recall rose to 67% at the same alert volume. Streaming updates at full scale follow in 2022."
)
ov["CIN-2018-001"] = (
    "Final year of WATCHTOWER's real-time payment scoring. In 2020 label-free online recalibration restored the alert ratio "
    "from 1:17 to 1:38 after lockdown, with Faster Payments detection of 70%, but had only been tested on the downturn. In "
    "2021 behaviour shifted back as restrictions eased, which is a second, different shift. The team validated recalibration "
    "through the recovery and added guards against over-correction when shifts reverse. Using labels that matured through "
    "2021, the alert ratio held at 1:39 and detection at 72%, with p99 latency of 39 ms. R&D ended in Q3 2021 with a "
    "codification note. Model operations, retraining and monitoring after that are excluded."
)
ov["CIN-2018-002"] = (
    "Final phase of SLIPSTREAM's posting-consistency engine. By the end of 2020 the engine interleaved bulk events with "
    "real-time postings deterministically, keeping real-time p99 latency at 118 ms during an 11m-balance interest run, with "
    "a model-checked protocol extended to bulk work. In the first half of 2021 the team verified the combined protocol "
    "(multi-writer balances, rebalancing and bulk interleaving together) at larger model-checking bounds using symmetry "
    "reduction, found and fixed one rare violation, and ran a 30-day replay of all production postings. Throughput reached "
    "22,000 postings per second with zero ordering errors. R&D ended in Q2 2021 with a codification note. Account migration, "
    "which began in 2021, is excluded."
)
ov["CIN-2020-001"] = (
    "ASSAY's explainable cash-flow underwriting in its second year. In 2020 a stability measure was defined, and "
    "stability-regularised gradient-boosted models cut the share of near-identical applicants whose top reason code changed "
    "from 17% to 9%. In 2021 the team tested monotonic constraints, which force the model to respond in a consistent "
    "direction to features such as income stability or overdraft use, combined with feature grouping so that attributions "
    "do not split across correlated features. Reason-code changes fell to 2.6%, meeting the 3% target, with Gini falling "
    "only from 0.60 to 0.59. Robustness to changing economic conditions is the next question, for 2022. Led by Dr Beatrix Hale."
)
ov["CIN-2020-006"] = (
    "SLIPSTREAM's active-active ledger in its second year. In 2020 a two-region prototype pre-allocated each balance's "
    "headroom between regions so that both could accept postings during a network partition. Exposure stayed within the "
    "bound in 97% of partition tests, and reconciliation on heal was deterministic. In 2021 the new Ferrisby data centre "
    "allowed testing across real regions. The team developed reallocation that adapts to each account's spending pattern and "
    "extended the scheme to multi-writer balances (joint and pooled accounts). In 1,200 partition tests exposure stayed "
    "within the bound in 99.7%, with 0.15% of genuine payments declined. Proof under regional failover drills follows in 2022."
)
ov["CIN-2020-002"] = (
    "WATCHTOWER's concept-drift work in its second year. In 2020 a combined detector using feature shift, score shift and "
    "bias-corrected customer disputes raised drift alarms 19 days earlier than label-based monitoring, with 2 false alarms "
    "in six months. Detection alone is not enough: models must then adapt before mature labels arrive. In 2021 the team "
    "developed adaptation using proxy labels from disputes and fast-confirmed cases, weighted to correct for their bias "
    "towards certain fraud types. On three replayed drift episodes the time to recover pre-drift performance fell from about "
    "9 weeks to 3 weeks. Final validation follows in 2022. Led by Dr Anjali Deshpande."
)
ov["CIN-2020-003"] = (
    "ECHO's synthetic-voice spoof detection in its second year. By the end of 2020 a codec-aware countermeasure fused with "
    "the replay detector missed 18% of synthetic-speech attacks in the bank's corpus, with 0.9% false rejection. Most misses "
    "came from attack tools not represented in training, which was also the main open problem in published anti-spoofing "
    "research. In 2021 the team trained on 14 attack systems and evaluated on 6 held out, using spectro-temporal graph "
    "features and one-class training that models genuine speech rather than known attacks. The miss rate fell to 7% "
    "overall and 11% on unseen tools, with false rejection held at 0.9%. Led by Dr Oluwaseun Adeyemi."
)
ov["CIN-2019-002"] = (
    "Final phase of SLIPSTREAM's mainframe change-data-capture reconciliation. By the end of 2020 causal ordering inferred "
    "from batch-program lineage had cut the misapplication of batch reversals from 0.2% to 0.02%, with reconciliation p99 of "
    "0.9 seconds. All remaining errors involved batch chains that run over several nights. In Q1 2021 the team extended "
    "lineage tracking across batch cycles with persistent chain identifiers and a bounded multi-day holding store. "
    "Misapplication fell to 0.004%, and the remaining cases were routed for automatic correction. R&D ended in Q1 2021 with a "
    "codification note, before large-scale account migration began. Migration itself is excluded."
    " Rory McAllister led the work."
)
ov["CIN-2021-001"] = (
    "New PORTCULLIS work stream to find every use of public-key cryptography across about 4,000 applications, including "
    "mainframe code and third-party vendor binaries. This inventory is the basis for migrating to post-quantum algorithms, "
    "which NIST was standardising (finalists announced in July 2020). Existing tools scanned source code for known library "
    "calls and missed custom implementations, embedded cryptography in vendor binaries and mainframe crypto services. In "
    "2021 Dr Lucia Ferrante's team combined source analysis, binary pattern recognition and runtime tracing in test "
    "environments. In a seeded test with 500 known cryptographic uses, 88% were found by year end. Finishing this follows in "
    "2022."
)
ov["CIN-2021-002"] = (
    "New VEILMIST work stream training a shared money-mule detection model with three partner banks using federated "
    "learning with secure aggregation, so no bank sees another's data or model updates. The 2020 feasibility study showed "
    "standard federated averaging lost 18% of centralised performance because the banks' customer bases differ greatly. "
    "In 2021 the team built the federation with partner banks, implemented secure aggregation that tolerates a bank "
    "dropping out of a round, and tested methods to handle non-identical data. The federated model recovered 78% of the "
    "performance of a hypothetical centralised model by year end. Personalisation follows in 2022. Led by Dr Fen Zhou."
)
ov["CIN-2021-003"] = (
    "New ASSAY work stream on fairness for thin-file applicants: people with little credit history, such as young adults "
    "and recent arrivals in the UK, who are more often wrongly declined. Bureau-based models had error rates for thin-file "
    "applicants 2.3 times those of thick-file applicants. The question was whether cash-flow features could narrow that gap "
    "without increasing risk, and how to measure fairness when outcomes for declined applicants are unknown. In 2021 the team "
    "used reject-inference methods and cash-flow features, reducing the error-rate ratio to 1.6. Led by Dr Beatrix Hale; "
    "continues to 2022."
    " The work used 310,000 historic applications."
    " Credit policy is excluded."
)
ov["CIN-2018-003"] = (
    "Final phase of VEILMIST's synthetic transaction data generator. By the end of 2020 differentially private training gave "
    "a train-on-synthetic, test-on-real AUC of 0.79 at epsilon 4, but at epsilon 1 rare fraud-motif coverage fell from 71% to "
    "38%. In the first half of 2021 the team tested privacy-budget allocation that spends more of the budget on rare motifs, "
    "and public-data pre-training of the sequence model so that less private budget is needed. At epsilon 2, TSTR AUC was "
    "0.77 and motif coverage 58%. The privacy-utility trade-off was characterised and R&D ended in Q2 2021. Data provisioning "
    "is excluded."
    " Dr Fen Zhou signed the codification note."
)
ov["CIN-2019-003"] = (
    "Final phase of VEILMIST's differentially private analytics service. In 2020 adaptive budget allocation, reuse of earlier "
    "noisy answers and a private synthetic summary extended analyst budgets from 3 to 19 days, and an external reviewer found "
    "no accounting errors. In 2021 the service was tested on production-scale workloads from 400 analysts, which revealed "
    "join-heavy queries that the summary could not answer. The team added private join statistics, and budgets lasted 22 days "
    "with 95% of queries within accuracy targets. R&D ended in Q3 2021. Analyst tooling is excluded. Led by Dr Fen Zhou."
    " The accounting audit was repeated before closure."
)
ov["CIN-2021-007"] = (
    "One-off project building a digital twin of payment operations: a simulation of payment flows, systems, queues and staff "
    "used to test operational-resilience scenarios that cannot be tried on live systems. The uncertainty was whether the "
    "simulation could reproduce real incidents closely enough to be trusted. The team calibrated the model on 18 months of "
    "operational telemetry and replayed four past incidents; simulated recovery times were within 12% of actual for three of "
    "them, while the fourth exposed an unmodelled dependency. Completed in-year; use in resilience testing is excluded."
    " Rory McAllister led the work, and the unmodelled dependency was recorded as an open question."
)
ov["CIN-2021-005"] = (
    "One-off project on an on-device model in the Cindral Go app that detects scam pop-ups and fake browser pages shown to "
    "customers just before they make a payment. The model had to run within the app's memory limits and without sending "
    "screen content off the device. The team trained a compact image and text classifier on 22,000 captured scam screens "
    "and compressed it to 3 MB. It detected 84% of scam screens at a 0.3% false-alert rate in a staff trial. Completed in-year; "
    "this work informed TRIPWIRE."
    " Marek Wieczny had left by then, so the mobile squad worked with Labs. The compression method was codified."
)
ov["CIN-2021-009"] = (
    "New Paycast project on risk scoring for open-banking variable recurring payments, in which a customer authorises a "
    "merchant to take repeated payments within limits. These payments have no card-style data such as merchant category or "
    "terminal, so existing card fraud models do not apply. The team developed features from mandate parameters, payment "
    "cadence and payee history, and tested them on simulated and early pilot traffic. Detection of seeded misuse reached "
    "76% at a 1% referral rate by year end. Continues into 2022. Led by Elspeth Monro."
    " Commercial launch of the payment type is excluded."
    " The work used 60,000 simulated mandates and early pilot traffic."
)
ov["CIN-2021-013"] = (
    "One-off ECHO project on real-time detection of expressions of dissatisfaction in contact-centre calls, so that "
    "complaints are recorded even when the customer does not use the word 'complaint'. The uncertainty was whether "
    "streaming speech recognition plus a text classifier could detect dissatisfaction reliably within seconds, given "
    "transcription errors. Using 2,600 annotated calls, the team combined text and prosody features and detected 78% of "
    "complaint calls at a 5% false-flag rate. Completed in-year; process changes are excluded."
    " Dr Oluwaseun Adeyemi led the work over five months. Prosody features added 9 points of recall over text alone, mainly on calls where customers were polite but clearly unhappy. The method was codified."
)
ov["CIN-2021-008"] = (
    "One-off project detecting early signs of financial difficulty from transaction data, such as increased use of "
    "high-cost credit, missed bills or gambling spikes, so that the bank can offer support earlier. Labels are imperfect, "
    "because many customers in difficulty never contact the bank. The team trained models against later arrears as an "
    "outcome and found that cash-flow volatility features predicted arrears 90 days ahead with AUC 0.78. Completed in-year; "
    "customer contact strategies and support processes are excluded."
    " Dr Beatrix Hale's team ran the work on 2.4m anonymised accounts. Seasonal patterns caused false signals in December, and these were corrected with calendar normalisation. The approach was codified for later early-warning work."
)
ov["CIN-2021-004"] = (
    "One-off pilot of settling wholesale payments between two banks using tokenised deposits on a shared ledger, at the "
    "height of interest in tokenisation. The question was whether atomic delivery-versus-payment could be achieved across "
    "two banks' ledgers without a central operator, using hashed time-locked contracts. The pilot settled 4,000 test "
    "transactions atomically, but time-lock expiry created liquidity lock-ups of up to 40 minutes. Completed in-year; the bank "
    "did not proceed."
    " Dr Lucia Ferrante led the pilot with one partner bank. The time-lock lock-up problem and a proposed fix based on shorter, finality-linked expiry were recorded in a codification note. Legal and commercial assessments are excluded, as is the decision not to proceed."
)
ov["CIN-2021-011"] = (
    "One-off project inferring a mortgage applicant's verified income from open-banking transaction data instead of "
    "payslips. Salary payments are often split, irregular or paid by several employers, and descriptions vary by employer. "
    "The team developed recurring-income detection with employer clustering, and compared it with payslip income for "
    "6,000 consenting applicants: 91% were within 5% of payslip income, and self-employed applicants were the main source of "
    "error. Completed in-year; mortgage process changes are excluded."
    " Dr Beatrix Hale led the work. For self-employed applicants only 64% were within 5%, because income arrives irregularly from many payers. That was recorded as an open question, and the employer-clustering method was codified for later ASSAY work."
)

aif = {}
aif["CIN-2019-001"] = dict(
    field="Computer science: machine learning - temporal graph neural networks for money-mule detection from the order of fund movements",
    dates="Continuing project (started March 2019). FY2021 phase January-December; planned close December 2022.",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research and WATCHTOWER lead (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: incremental GNN embeddings on the 40m-node, 600m-edge payment graph refreshed within 14 minutes of new payments, with drift held under 3% by weekly full retraining.",
        "Recall of confirmed mules was 52% at the fixed investigator alert volume (34% in 2019; 19% for rules).",
        "Analysis of 2020 misses: 58% were accounts whose static neighbourhood resembled busy legitimate accounts (small businesses, students sharing rent).",
        "The 2020 model aggregated neighbours without regard to the time order of payments.",
        "Temporal graph learning methods with learnable time encodings were published in 2020, evaluated on graphs of a few million edges.",
        "No published work had applied temporal message passing to a payment graph of this size under a 15-minute refresh constraint.",
    ],
    advance_facts=[
        "Recall of at least 65% at the fixed alert volume using the order and timing of fund movements.",
        "Temporal message passing that respects causal order at 40m-node scale within the 15-minute refresh budget.",
        "Better separation of mules from busy legitimate accounts (false-positive share from that group halved).",
    ],
    uncertainties=[
        ("Whether causal ordering in message passing would separate mules from busy legitimate accounts.",
         "The discriminative value of order and timing for this task had not been measured."),
        ("Whether temporal message passing could fit the 15-minute refresh at full scale.",
         "Published temporal methods were far slower per edge than the static incremental approach."),
        ("How to encode time so the model generalises across salary days, weekends and holidays.",
         "Time encodings learned on short windows may not handle calendar effects."),
    ],
    work_chronology=[
        ("January 2021", "Analysis of 2020 misses.", "58% resembled busy legitimate accounts."),
        ("March 2021", "Temporal message passing with learnable time encodings on a 4m-node subgraph.", "Recall on subgraph 64% (vs 51% static)."),
        ("May 2021", "Causal-order constraint on messages.", "Further 2 points; false positives from busy accounts down 38%."),
        ("July 2021", "Full-scale run.", "Refresh took 41 minutes: budget broken."),
        ("September 2021", "Bounded temporal neighbourhoods and memory compression.", "Refresh 16 minutes."),
        ("October 2021", "Calendar features in time encoding.", "Salary-day false positives down 30%."),
        ("December 2021", "Evaluation on Q4 2021 confirmed mules.", "Recall 67% at fixed alert volume; refresh 15 minutes."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: temporal message passing at full scale, recall 67%.",
        "Open for 2022: true streaming updates at the rate of new edges (about 2m per hour) rather than 15-minute batches.",
        "Investigator workflows and account actions are excluded.",
    ],
    era_notes="2021: use 'temporal graph neural networks', 'message passing', 'time encoding'. Avoid 'LLM', 'foundation model', 'APP reimbursement'.",
)
aif["CIN-2018-001"] = dict(
    field="Computer science: machine learning - validation of label-free fraud score recalibration through reversing behavioural shifts",
    dates="Continuing project (started January 2018). Final phase January-September 2021; R&D ended September 2021.",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: label-free online recalibration restored the Faster Payments alert ratio from 1:17 to 1:38 and detection to 70% after lockdown.",
        "Recalibration used score-distribution matching per segment, bias-corrected fast-confirmed cases and damped updates; latency 39 ms p99.",
        "It had been validated only on a one-directional shift (into lockdown).",
        "As restrictions eased in 2021, behaviour partly reverted, which risked over-correction (alert volumes collapsing and fraud missed).",
        "Published recalibration studies did not address reversing shifts.",
    ],
    advance_facts=[
        "Stable alert ratio (1:40 +/- 3) and detection of at least 70% through the 2021 reversal.",
        "Guards that prevent over-correction when shifts reverse.",
        "Codified method for future shifts.",
    ],
    uncertainties=[
        ("Whether the damped update would over-correct on reversal.",
         "Behaviour under reversal had not been observed."),
        ("Whether matured 2021 labels would confirm that recalibration did not hide new fraud.",
         "Label-free methods could mask fraud types that changed in the same period."),
        ("How to detect reversal quickly enough.",
         "Reversal is gradual and uneven by segment."),
    ],
    work_chronology=[
        ("January 2021", "Simulated reversal on 2019 data.", "Damped updates over-corrected: alert ratio 1:61, detection 64%."),
        ("March 2021", "Reversal-aware guards bounding update direction by segment.", "Simulated ratio 1:42; detection 70%."),
        ("May 2021", "Live operation through reopening.", "Ratio 1:37-1:41."),
        ("July 2021", "Evaluation on matured labels to May.", "Detection 72%."),
        ("September 2021", "Codification note; latency check.", "p99 39 ms; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: recalibration stable through reversal (alert ratio 1:39, detection 72%).",
        "R&D ended in September 2021.",
        "Model operations, retraining and monitoring after September 2021 are excluded.",
    ],
    era_notes="2021: use 'distribution shift', 'recalibration', 'reopening'. Avoid 'LLM'.",
)
aif["CIN-2018-002"] = dict(
    field="Computer science: distributed data systems - formal verification at scale of a multi-writer, rebalancing, bulk-interleaving ledger protocol",
    dates="Continuing project (started February 2018). Final phase January-June 2021; R&D ended June 2021.",
    people=["Rory McAllister, Chief Architect, Core Banking and SLIPSTREAM lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Cindral's 2020 result: deterministic interleaving of bulk and real-time postings, with real-time p99 of 118 ms during an 11m-balance interest run.",
        "Each mechanism (multi-writer ordering, rebalancing, bulk interleaving) had been model-checked separately at small bounds (4 nodes, 3 balances, 2 failures).",
        "Model checking had found errors in 2019 and 2020 that testing had missed, so small bounds were not considered sufficient.",
        "State-space explosion prevented checking the combined protocol at useful bounds.",
        "Throughput stood at 18,000 postings/s; account migration needed 20,000 by mid-2021.",
    ],
    advance_facts=[
        "Model-checked combined protocol at bounds of at least 6 nodes, 5 balances and 3 failures.",
        "30-day production replay with zero ordering errors.",
        "At least 20,000 postings/s.",
    ],
    uncertainties=[
        ("Whether symmetry and partial-order reduction could make the combined state space tractable.",
         "Reductions must be sound for this protocol; their effect was unknown."),
        ("Whether the combination would expose new interleavings.",
         "Mechanisms verified separately can interact unsafely."),
        ("Whether throughput could rise without breaking verified properties.",
         "Optimisations can invalidate proofs."),
    ],
    work_chronology=[
        ("January 2021", "Combined model; naive checking.", "Did not finish at 5 nodes after 7 days."),
        ("February 2021", "Symmetry reduction over balances and nodes.", "Checked 6 nodes, 5 balances, 3 failures in 31 hours."),
        ("March 2021", "One violation found (rebalancing during bulk chunk).", "Fixed and re-checked clean."),
        ("April 2021", "Batched sequence-slot allocation.", "22,000 postings/s."),
        ("May-June 2021", "30-day production replay; codification note.", "Zero ordering errors; R&D closed June."),
    ],
    outcome_and_boundary=[
        "Resolved: combined protocol verified at larger bounds; 22,000 postings/s with zero ordering errors.",
        "R&D ended in June 2021.",
        "Account migration (2021-2024), operations and capacity scaling are excluded.",
    ],
    era_notes="2021: use 'model checking', 'symmetry reduction', 'event sourcing'. Avoid 'cloud-native core banking' marketing.",
)
aif["CIN-2020-001"] = dict(
    field="Computer science: machine learning - monotonic gradient-boosted credit models with stable reason codes on cash-flow features",
    dates="Continuing project (started April 2020). FY2021 phase January-December; planned close Q3 2023.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: a reason-code stability measure accepted by model risk; stability-regularised models cut top-reason flips between near-identical applicants from 17% to 9%, Gini 0.60.",
        "Cash-flow features gave Gini 0.61 against 0.57 for bureau-only on 2020 applications.",
        "Most remaining flips came from correlated features (e.g. income level and income regularity) splitting attribution.",
        "Monotonic constraints in gradient boosting were available in open-source libraries, but their effect on attribution stability had not been published.",
        "The target was under 3% flips with less than 0.02 Gini loss.",
    ],
    advance_facts=[
        "Top-reason flips below 3% between near-identical applicants.",
        "Gini loss no more than 0.02 compared with unconstrained models.",
        "Monotonic behaviour on all features used in reason codes.",
    ],
    uncertainties=[
        ("Whether monotonic constraints would reduce flips enough on correlated features.",
         "Constraints act per feature; correlated features may still trade attribution."),
        ("How to group correlated features without losing information.",
         "Grouping choices affect both accuracy and explanations."),
        ("Whether constrained models would still capture non-linear cash-flow risk.",
         "Some risk patterns are not monotonic."),
    ],
    work_chronology=[
        ("January 2021", "Monotonic constraints on 24 reason-code features.", "Flips 5.8%; Gini 0.58."),
        ("April 2021", "Grouped attribution for correlated feature families.", "Flips 3.9%."),
        ("June 2021", "Non-monotonic interaction terms kept out of reason codes.", "Gini 0.59."),
        ("September 2021", "Combined approach on 2021 applications.", "Flips 2.6%; Gini 0.59."),
        ("December 2021", "Model-risk review.", "Approach accepted for development models."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: stable reason codes (2.6% flips) with Gini 0.59.",
        "Open for 2022: whether cash-flow features keep predictive power as economic conditions change.",
        "Credit policy and lending operations are excluded.",
    ],
    era_notes="2021: use 'monotonic constraints', 'gradient boosting', 'Shapley values', 'open banking'. Avoid 'transformer credit models', 'LLM'.",
)
aif["CIN-2020-006"] = dict(
    field="Computer science: distributed data systems - adaptive headroom allocation for partition-tolerant active-active ledger posting across regions",
    dates="Continuing project (started June 2020). FY2021 phase January-December; planned close Q3 2022.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: pre-allocating each balance's headroom between two regions kept exposure within the bound in 97% of 400 partition tests, with deterministic reconciliation on heal.",
        "Dynamic reallocation by spending history declined 0.4% of genuine payments during partitions.",
        "Testing had used a simulated second region; the Ferrisby data centre became available in 2021.",
        "Multi-writer balances (joint and pooled accounts) were not covered by the 2020 scheme.",
        "Published escrow methods assume single-writer items.",
    ],
    advance_facts=[
        "Exposure within bound in at least 99.5% of partition tests (2021) towards 99.9% (programme).",
        "Genuine declines below 0.2% during partitions.",
        "Support for multi-writer balances.",
    ],
    uncertainties=[
        ("Whether real cross-region latency would change allocation behaviour seen in simulation.",
         "Simulated latency did not reflect real jitter."),
        ("How to share headroom for balances with writers in both regions.",
         "Multi-writer escrow had no published method."),
        ("Whether adaptive allocation could react fast enough to spending spikes.",
         "Spikes (e.g. salary-day bills) are sudden."),
    ],
    work_chronology=[
        ("February 2021", "Migrated tests to Ferrisby and primary region.", "Within-bound 95.8% under real jitter."),
        ("April 2021", "Per-account adaptive reallocation using spending forecasts.", "98.9%; declines 0.22%."),
        ("June 2021", "Multi-writer headroom shares with per-writer sub-allocations.", "Joint accounts within bound 98.1%."),
        ("September 2021", "Fast reallocation on spending spikes.", "99.5% overall."),
        ("December 2021", "1,200 partition tests.", "99.7% within bound; declines 0.15%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: 99.7% within bound across real regions, including multi-writer balances.",
        "Open for 2022: proof under full regional failover drills and the 99.9% target.",
        "Data-centre build-out and infrastructure provisioning are excluded.",
    ],
    era_notes="2021: use 'active-active', 'partition tolerance', 'escrow'. Avoid marketing terms.",
)
aif["CIN-2020-002"] = dict(
    field="Computer science: machine learning - fraud-model adaptation after concept drift using bias-corrected proxy labels",
    dates="Continuing project (started May 2020). FY2021 phase January-December; planned close Q2 2022.",
    people=["Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: a combined drift detector raised alarms 19 days earlier than label-based monitoring, with 2 false alarms in six months; it detected two held-out episodes 12 and 16 days early.",
        "After detection, models still took about 9 weeks to recover pre-drift performance, waiting for mature labels.",
        "Customer disputes cover about 35% of eventual fraud and over-represent card fraud.",
        "Published domain-adaptation methods assume either unlabelled target data only or unbiased labels.",
        "WATCHTOWER needed recovery within 4 weeks of an alarm.",
    ],
    advance_facts=[
        "Recovery of pre-drift performance within 4 weeks of a drift alarm.",
        "Bias correction for proxy labels so adaptation does not neglect under-reported fraud types.",
        "Method validated on at least three drift episodes.",
    ],
    uncertainties=[
        ("Whether biased proxy labels could be reweighted to approximate the true fraud mix.",
         "The bias varies by fraud type and over time."),
        ("Whether adapting on proxy labels would degrade performance on fraud types they miss.",
         "Adaptation could overfit to reported types."),
        ("How much proxy data is needed.",
         "Early after drift there are few proxy labels."),
    ],
    work_chronology=[
        ("January 2021", "Estimated dispute coverage by fraud type.", "Coverage 18-61% by type."),
        ("March 2021", "Inverse-coverage reweighting of proxy labels.", "Reweighted mix within 7% of matured mix."),
        ("May 2021", "Fine-tuning on reweighted proxies after alarms.", "Recovery 4.5 weeks on episode 1."),
        ("August 2021", "Combined proxies with fast-confirmed cases and regularisation to the pre-drift model.", "Recovery 3 weeks; no loss on under-reported types."),
        ("November 2021", "Tested on three episodes.", "Recovery 2.6-3.4 weeks."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: proxy-label adaptation cut recovery from about 9 weeks to 3 weeks.",
        "Open for 2022: final validation on a new drift episode and codification.",
        "Operational monitoring is excluded.",
    ],
    era_notes="2021: use 'concept drift', 'proxy labels', 'domain adaptation'. Avoid 'LLM'.",
)
aif["CIN-2020-003"] = dict(
    field="Computer science: speech processing - generalisation of synthetic-speech countermeasures to unseen attack systems on telephony",
    dates="Continuing project (started March 2020). FY2021 phase January-December; planned close Q4 2022.",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead and ECHO lead (competent professional; PhD speech signal processing)"],
    baseline_facts=[
        "Cindral's 2020 result: a codec-aware countermeasure with constant-Q features, fused with the replay detector, missed 18% of synthetic attacks; false rejection 0.9%.",
        "Most misses came from attack tools not used in training.",
        "The 2021 public anti-spoofing challenge focused on channel effects and generalisation; leading systems still degraded on unseen attacks.",
        "Spectro-temporal graph attention approaches were newly published in 2021.",
        "New open-source voice-conversion tools appeared every few months.",
    ],
    advance_facts=[
        "Overall miss rate below 10% and below 15% on attack systems not seen in training.",
        "False rejection held under 1%.",
        "A training approach that relies less on known attacks.",
    ],
    uncertainties=[
        ("Whether one-class training on genuine speech would generalise better than discriminative training.",
         "Evidence in the literature was mixed and on clean audio."),
        ("Whether spectro-temporal graph features survive telephony compression.",
         "New method, untested on codecs."),
        ("How to keep false rejection low with a stricter genuine model.",
         "One-class models tend to reject unusual genuine callers."),
    ],
    work_chronology=[
        ("January 2021", "Expanded corpus: 14 training and 6 held-out attack systems.", "Held-out miss 34%."),
        ("April 2021", "Spectro-temporal graph features through codec chain.", "Held-out miss 22%."),
        ("July 2021", "One-class loss focused on genuine speech.", "Held-out miss 13%; false rejection 1.4%."),
        ("September 2021", "Calibration per channel.", "False rejection 0.9%."),
        ("December 2021", "Final evaluation.", "Overall miss 7%; held-out 11%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: miss rate cut from 18% to 7% (11% on unseen tools).",
        "Open for 2022: reaching under 3% on the bank's attack corpus.",
        "Contact-centre process changes are excluded.",
    ],
    era_notes="2021: use 'anti-spoofing', 'voice conversion', 'one-class learning'. Avoid 'generative AI', 'LLM'.",
)
aif["CIN-2019-002"] = dict(
    field="Computer science: distributed data systems - multi-cycle lineage tracking for reconciliation of mainframe batch reversals",
    dates="Continuing project (started April 2019). Final phase January-March 2021; R&D ended March 2021.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: causal ordering from batch-program lineage cut reversal misapplication from 0.2% to 0.02%, with reconciliation p99 0.9 s.",
        "All residual errors involved batch chains spanning several overnight cycles.",
        "Lineage tracking ended at each cycle boundary.",
        "Large-scale account migration was due to start in Q2 2021.",
        "Published CDC tooling had no multi-cycle causality support.",
    ],
    advance_facts=[
        "Misapplication below 0.01% including multi-day chains.",
        "Automatic correction for any remaining cases.",
        "Sub-second reconciliation maintained.",
    ],
    uncertainties=[
        ("Whether chain identifiers could be inferred across cycles without mainframe changes.",
         "Cross-cycle links are implicit in data."),
        ("How long a multi-day holding store must keep reversals.",
         "Chain length distribution was unknown."),
        ("Whether holding would affect reconciliation latency.",
         "Store lookups add latency."),
    ],
    work_chronology=[
        ("January 2021", "Measured chain lengths.", "99.9% of chains within 3 cycles."),
        ("February 2021", "Persistent chain identifiers across cycles.", "Misapplication 0.006%."),
        ("February 2021", "Bounded 3-cycle holding store.", "0.004%; p99 0.9 s."),
        ("March 2021", "Automatic correction routing for residuals.", "All residuals corrected in test."),
        ("March 2021", "Codification note.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: misapplication 0.004% with automatic correction.",
        "R&D ended in March 2021.",
        "Account migration from Q2 2021 is excluded.",
    ],
    era_notes="2021: use 'change data capture', 'lineage'. Avoid 'cloud migration' framing.",
)
aif["CIN-2021-001"] = dict(
    field="Computer science: security engineering - automated discovery of public-key cryptography in source, binaries and mainframe code for post-quantum migration",
    dates="Started March 2021; continues to Q3 2022.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and PORTCULLIS lead (competent professional; PhD cryptography)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "NIST's post-quantum standardisation reached its third round in July 2020, with finalists for key establishment and signatures; standards were expected around 2024.",
        "Migration requires knowing every place public-key cryptography is used.",
        "Existing commercial and open-source scanners searched source code for known library calls.",
        "In a 2021 pilot, source scanning found 54% of uses in a seeded test of 500 known cryptographic uses.",
        "Vendor binaries, embedded custom implementations and mainframe crypto services were invisible to source scanning.",
        "Cindral ran about 4,000 applications, about a third of them vendor-supplied.",
    ],
    advance_facts=[
        "Find at least 95% of public-key cryptography uses in the seeded test (programme target).",
        "Detect custom implementations in binaries by pattern, not by library name.",
        "Cover mainframe crypto services.",
    ],
    uncertainties=[
        ("Whether cryptographic operations can be recognised in compiled binaries without symbols.",
         "Pattern signatures for compiled crypto vary by compiler and optimisation."),
        ("Whether runtime tracing in test environments would cover rarely used paths.",
         "Coverage of test traffic was unknown."),
        ("How to identify crypto use in mainframe programs calling system services.",
         "Service calls are indirect and undocumented in many programs."),
    ],
    work_chronology=[
        ("March 2021", "Seeded test of 500 known uses.", "Source scanning found 54%."),
        ("May 2021", "Binary constant and instruction-pattern recognition.", "71%."),
        ("July 2021", "Runtime tracing of TLS and signing calls in test.", "80%."),
        ("October 2021", "Mainframe service-call analysis.", "86%."),
        ("December 2021", "Combined pipeline.", "88%; false positives 4%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: combined discovery finding 88% of seeded uses.",
        "Open for 2022: reaching 95% and reducing false positives.",
        "Remediation and inventory governance are excluded.",
    ],
    era_notes="2021: use 'post-quantum cryptography', 'NIST round 3', 'crypto-agility'. Avoid naming final standards (FIPS 203/204 are 2024), 'ML-KEM'.",
)
aif["CIN-2021-002"] = dict(
    field="Computer science: machine learning - cross-bank federated learning with secure aggregation on highly non-identical data",
    dates="Started April 2021; continues to Q4 2022.",
    people=["Dr Fen Zhou, Privacy Engineering Lead and VEILMIST lead (competent professional; PhD statistics)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 feasibility study: simulated across three 'banks', standard federated averaging lost 18% of centralised model performance.",
        "Mules often hold accounts at several banks, so a shared model should see patterns that no single bank sees.",
        "Published federated learning deployments involved many similar clients (phones); few involved a handful of very different organisations.",
        "Secure aggregation protocols (published 2017) assumed many clients; with three banks, dropout of one could reveal another's update.",
        "Three partner banks signed a research agreement in March 2021.",
    ],
    advance_facts=[
        "A federated mule model recovering at least 75% (2021) and 90% (programme) of centralised performance.",
        "Secure aggregation safe with only three participants and dropout.",
        "No raw data or individual updates leave any bank.",
    ],
    uncertainties=[
        ("Whether secure aggregation could stay secure with three parties and one dropping out.",
         "Published protocols needed more participants."),
        ("Which method handles non-identical data best.",
         "Methods were compared mainly on image benchmarks."),
        ("Whether communication and compute limits at partners allow enough rounds.",
         "Partner infrastructure varied."),
    ],
    work_chronology=[
        ("April 2021", "Federation set-up with three partners.", "Connectivity and governance established."),
        ("June 2021", "Secure aggregation with masking and dropout recovery.", "Secure under single dropout in protocol analysis."),
        ("August 2021", "Federated averaging baseline.", "70% of centralised performance (estimated by joint evaluation)."),
        ("October 2021", "Proximal regularisation for non-identical data.", "76%."),
        ("December 2021", "Tuned rounds and local steps.", "78%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2021: secure three-party federation, 78% of centralised performance.",
        "Open for 2022: personalisation layers to reach 90%.",
        "Legal agreements and partner onboarding are excluded.",
    ],
    era_notes="2021: use 'federated learning', 'secure aggregation', 'non-IID data'. Avoid 'LLM', 'foundation model'.",
)

build(2021, context, ov, aif)
