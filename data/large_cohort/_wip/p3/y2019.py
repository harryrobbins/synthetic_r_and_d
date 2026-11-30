import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "In FY2019 Cindral Bank Group plc (about 29,100 staff) saw profit dip on final PPI provisions before the August deadline. "
    "Ring-fencing went live on 1 January. In April, Group CTO Dr Ewan Strachan's agile transformation moved most engineers "
    "into about 140 cross-functional squads in 18 tribes. Cindral Labs became a 60-person research core, and programme "
    "work streams are now delivered by squads: WATCHTOWER in the Financial Crime tribe, LINCHPIN in the Open Banking tribe, "
    "SLIPSTREAM in Core Banking. Several work streams closed with codification notes: the LINCHPIN risk engine and consent "
    "service, ECHO voice biometrics, the WATCHTOWER feature store and OPALINE malware detection, which ended OPALINE. New "
    "work began on graph-based mule detection and mainframe coexistence for the new ledger. Cindral Go was rebuilt as a "
    "native app, and Marek Wieczny moved to lead the Payments tribe. Stephen Brandsma joined as Group Head of Tax in January, "
    "with a brief to make the tax function self-sufficient. The tax function now prepares the staff-cost apportionment "
    "in-house. Kingsmere Partners LLP (Fiona Kerr) drafted the technical narratives and reviewed the arithmetic. With the move "
    "to squads, the time-recording basis changed this year: staff costs are apportioned using contemporaneous delivery-tool "
    "data. Each squad's quarterly work items are tagged R&D or non-R&D, and squad costs are allocated on that basis. This "
    "replaces the quarterly time-diary sampling used to 2018. Daniel Osei maintains the technical question registers."
)

ov = {}
ov["CIN-2018-001"] = (
    "WATCHTOWER's real-time payment scoring in its second year, and the largest project in the claim. In 2018 a single "
    "gradient-boosted model scored every Faster Payment before release at 44 ms p99, detecting 63% of unauthorised fraud at "
    "a 1:40 alert ratio in shadow. In 2019 the work extended scoring to all payment rails: card, standing orders, internal "
    "transfers and Faster Payments. The difficulty was that each rail has different fraud patterns and data, yet the ensemble "
    "of rail-specific and shared models had to stay inside the same 50 ms budget. The Financial Crime squads developed shared "
    "streaming aggregates across rails, a two-stage ensemble with early exit for low-risk payments, and latency-aware model "
    "compression. By December, all rails were scored at 38 ms p99, and Faster Payments detection rose to 71%."
)
ov["CIN-2018-002"] = (
    "SLIPSTREAM's posting-consistency engine in its second year. At the end of 2018 the single-region prototype posted 12,000 "
    "events per second across 64 partitions with deterministic ordering for multi-writer balances (joint and pooled accounts), "
    "but rebalancing partitions paused postings for about 40 seconds, which is unacceptable for a real-time ledger. In 2019 the "
    "team developed live partition hand-off, in which ownership of a balance moves between nodes using fenced epochs and dual "
    "reads during the transfer. They also verified the multi-writer ordering protocol formally by model checking, which found "
    "two subtle interleavings that testing had missed. By year end rebalancing paused postings for under 200 ms, and "
    "throughput reached 18,000 postings per second. Only the engine is claimed; migration is excluded."
)
ov["CIN-2017-002"] = (
    "Final year of LINCHPIN's transaction risk analysis engine. In 2018 hierarchical cross-channel calibration brought "
    "calibration error at the PSD2 exemption bands to 0.11 points for card and 0.12 for app payments at 71 ms, but "
    "open-banking-initiated payments had too few fraud events to calibrate. In 2019 the team developed a Bayesian hierarchical "
    "prior that lets the sparse channel borrow calibration structure from the others, with uncertainty bounds that set "
    "conservative exemption limits when evidence is thin. Over a six-month back-test, calibration error was 0.04 points for "
    "card and app and 0.05 for open banking, meeting the target. R&D ended in Q3 2019. Regulatory reporting and the eventual "
    "roll-out are excluded. Led by Gareth Llewellyn-Hughes."
)
ov["CIN-2018-003"] = (
    "VEILMIST's synthetic transaction data generator in its second year. In 2018 row-wise generative adversarial networks "
    "reached only 0.71 AUC under train-on-synthetic, test-on-real (against 0.86 for a model trained on real data), and only "
    "22% of known fraud motifs appeared in the synthetic data. In 2019 the team combined conditional tabular generators, "
    "which sample rare categories deliberately, with a recurrent sequence model that generates each customer's history event "
    "by event with realistic gaps between transactions. By year end the synthetic data gave a TSTR AUC of 0.82, and 71% of "
    "fraud motifs were represented. Formal privacy guarantees are the next question, for 2020. Led by Dr Fen Zhou."
)
ov["CIN-2019-001"] = (
    "New WATCHTOWER work stream to detect money-mule networks: accounts that receive and pass on the proceeds of fraud. "
    "Mules are hard to spot one account at a time but form recognisable structures in the payment graph. Graph neural network "
    "methods published from 2017 (inductive neighbourhood sampling) learn from those structures, but had been shown on static "
    "graphs of under a million nodes. Cindral's account graph has about 40m nodes and changes by millions of edges a day. In "
    "2019 Dr Henrik Saltmarsh's team built daily graph snapshots, scalable neighbourhood sampling and a labelled set of 18,000 "
    "confirmed mules. Recall of confirmed mules reached 34% at the fixed investigator alert volume, against 19% for the "
    "existing rules. Incremental updates follow in 2020."
)
ov["CIN-2017-003"] = (
    "Final year of ECHO's passive voice biometrics. At the end of 2018 neural speaker embeddings adapted to the bank's "
    "compressed telephony reached 3.1% equal error rate, with 4.0% across channels. In 2019 the team added embeddings trained "
    "with additional codec and far-field augmentation, plus score normalisation against a cohort of similar speakers. Replay "
    "attacks, where a fraudster plays a recording of the customer, were also addressed with a detector based on channel and "
    "loudspeaker artefacts. EER reached 1.9%, meeting the 2% target, and 94% of replay attempts were detected. R&D ended in Q2 "
    "2019; contact-centre enrolment and roll-out are excluded. Led by Dr Oluwaseun Adeyemi."
)
ov["CIN-2019-002"] = (
    "New SLIPSTREAM work stream for two-way coexistence between the new real-time ledger and the mainframe ledger during the "
    "multi-year migration. Both must agree on every balance within a second, but the mainframe posts in batches that reorder, "
    "reverse and re-apply transactions, and change-data-capture (CDC) tools capture database row changes, not the business "
    "meaning of a batch. In 2019 the team developed semantic event reconstruction from CDC streams and a reconciliation "
    "protocol with idempotent replays. Single postings reconciled in 0.7 seconds at p99 by year end. Correct ordering of batch "
    "reversals is still open and carries into 2020. Account migration itself is excluded. Led by Rory McAllister."
)
ov["CIN-2017-005"] = (
    "Final phase of LINCHPIN's consent and token service. At the end of 2018, push invalidation with bounded-staleness reads "
    "and lease-based fail-closed behaviour propagated consent revocation in 1.6 seconds at 3,000 requests per second, with "
    "41 ms token introspection, in the test environment. In Q1 2019 the team proved the design under production-scale load "
    "with replayed third-party traffic, including bursty patterns from aggregator clients that had not been modelled, which "
    "required adaptive batching of invalidations. Propagation held at 1.4 seconds at 3,400 requests per second. R&D ended in "
    "Q1 2019; API product launch work is excluded."
    " Gareth Llewellyn-Hughes signed the codification note."
)
ov["CIN-2018-005"] = (
    "Final year of WATCHTOWER's point-in-time feature store. In 2018 time-versioned storage and an as-of join were built and "
    "verified on 9 months of history. In 2019 the team extended verification to 18 months of back-dated fraud labels and "
    "solved two problems that appeared at that scale: late-arriving corrections to source data, which changed past feature "
    "values, and storage growth of version history. Bitemporal versioning separated 'when it happened' from 'when we knew', "
    "and compaction cut storage by 63%. Training features matched live values exactly in every sampled case. R&D ended in Q3 "
    "2019."
    " Dr Anjali Deshpande and Rory McAllister led the work. Operating the store after September 2019 is excluded."
)
ov["CIN-2018-007"] = (
    "Final year of Confirmation of Payee name matching. In 2018 a hybrid matcher combining phonetic, token and learned "
    "similarity reduced false 'no match' results on business accounts to 6.1%, against a 2.5% target. Business names are "
    "hard because trading names, abbreviations and legal suffixes differ from the registered account name. In 2019 the team "
    "added a learned business-name normaliser trained on 90,000 trading-name pairs, and confidence calibration for the 'close "
    "match' band. False 'no match' fell to 2.4% for business accounts and 0.9% for personal accounts. R&D ended in 2019, ahead "
    "of the 2020 scheme launch."
    " The work was led by Elspeth Monro with Labs support; scheme onboarding is excluded."
)
ov["CIN-2018-004"] = (
    "LINCHPIN's third-party transaction categorisation in its second year. In 2018 character-level convolutional networks "
    "reached 81% accuracy on descriptions from other banks, but only 72% on banks not seen in training and 44% on rare "
    "categories. In 2019 the team tested multi-task training with merchant identification, and late in the year trialled "
    "newly published pre-trained bidirectional language representations, fine-tuned on banking descriptions. By year end "
    "overall accuracy was 86% and unseen-bank accuracy 80%; rare categories remain the open problem for 2020. Budgeting "
    "features are excluded."
    " The labelled set grew to 260,000 descriptions from 14 banks. Gareth Llewellyn-Hughes leads, and the work closes in 2020."
)
ov["CIN-2017-004"] = (
    "Final year of OPALINE's in-sandbox malware detection, and of the OPALINE programme. In 2018 behavioural detection "
    "reached 83% of repackaged overlay and accessibility-abuse variants with 0.09% false positives across sessions. In the "
    "first half of 2019 the team adapted the detector to restrictions in the newest Android version, which removed two "
    "signals, and reduced false positives with per-app behavioural profiles for common legitimate overlay apps. False "
    "positives fell to 0.02% of sessions, with detection held at 82%. R&D ended in mid-2019 with a codification note handed "
    "to the mobile product teams."
    " Marek Wieczny led the final phase before moving to the Payments tribe. Fraud-operations handling is excluded."
)
ov["CIN-2017-008"] = (
    "ECHO's intent recognition in its third year. In 2018 transfer from general-domain embeddings raised overall accuracy over "
    "120 intents to 88%, with rare-intent recall of 57%. In 2019 the team developed few-shot methods for rare intents, using "
    "metric learning so that a new intent can be recognised from 10-20 examples, and trained on speech recognition output to "
    "reduce the effect of transcription errors. Overall accuracy reached 91% and rare-intent recall 70%. Pre-trained "
    "transformer encoders, published in late 2018, will be tested in 2020. Led by Dr Oluwaseun Adeyemi."
    " Transcription errors remain a large share of residual failures, so the work now uses 1,800 hours of consented call audio."
)
ov["CIN-2019-003"] = (
    "New VEILMIST work stream on a query service that gives analysts differentially private aggregates (counts, sums, "
    "averages) over customer data, with a tracked privacy budget so that repeated queries cannot reveal individuals. "
    "Differential privacy had been used in a handful of public deployments for fixed statistics, but not for interactive, "
    "ad hoc analyst workloads, where budgets are exhausted quickly. In 2019 the team built a prototype with per-analyst "
    "budgets and query rewriting, and measured that typical workloads used up the budget in 3 days. Adaptive budget "
    "allocation follows in 2020."
    " Dr Fen Zhou leads the work, which continues to 2021. Analyst tooling outside the privacy mechanism is excluded."
)
ov["CIN-2019-004"] = (
    "New LINCHPIN work stream on decoupled strong customer authentication: approving a payment started on one device (for "
    "example a laptop) on a second device, including smartwatches. PSD2 requires 'dynamic linking', meaning the "
    "authentication code must be cryptographically bound to the exact amount and payee. On wearables with small screens and "
    "limited key storage, showing and binding the details securely was not established. In 2019 the team prototyped a "
    "split-key scheme between phone and wearable and tested it against relay attacks, with 2 of 120 attacks succeeding. "
    "Fixes follow in 2020."
    " Gareth Llewellyn-Hughes and Dr Lucia Ferrante lead the work, which closes in 2020."
)
ov["CIN-2019-011"] = (
    "One-off project on explainable credit-line management, where models increase or reduce customers' card limits. Lenders "
    "must give reasons for adverse decisions, but attributions from gradient-boosted models flipped between near-identical "
    "customers. The team tested monotonic constraints on key features and measured attribution stability: the top reason "
    "code changed for 14% of near-identical pairs without constraints and 5% with them, at a cost of 0.6 points of Gini. "
    "Completed in-year; this work was a precursor to the ASSAY programme. Led by Dr Beatrix Hale, who joined in 2019."
    " Attribution stability was measured on 40,000 matched pairs, and the results were codified."
    " Production use is excluded."
)
ov["CIN-2019-008"] = (
    "New Paycast project on PIN entry on commodity phones ('PIN on glass') for small merchants who accept cards on an "
    "ordinary phone. An industry security standard for this was published in 2018, but the bank's implementation had to "
    "resist side-channel attacks: inferring PIN digits from motion sensors, touch timing or screen recording. In 2019 the "
    "team built a randomised keypad with sensor-noise injection and screen-capture detection, and red-teamed it. Inference "
    "attacks recovered 4-digit PINs in 3% of attempts, against a target below 0.5%. Continues into 2020. Led by Elspeth Monro."
    " Merchant onboarding and certification are excluded."
    " The work closes in 2020."
)
ov["CIN-2019-013"] = (
    "One-off project detecting synthetic identities at account opening: fake people assembled from real and invented data, "
    "who build a credit footprint before defaulting. Each element looks plausible on its own. The team developed features "
    "from inconsistencies in the bureau footprint (address history versus age, thin files with sudden activity) and linkage "
    "between applications. On 2,300 confirmed synthetic identities it detected 58% at a 0.5% referral rate, against 21% for "
    "existing rules. Completed in-year; findings codified."
    " Dr Anjali Deshpande led the work, using 1.4m historic applications. The linkage features and their measured lift were recorded in a codification note, and operational use in the onboarding journey is excluded."
)
ov["CIN-2019-005"] = (
    "One-off ECHO project adapting the contact centre's telephony speech recognition to strong regional accents served by "
    "the Ellismoor centre, where word error rates were much higher than average. The team adapted acoustic models using 300 "
    "hours of consented, transcribed calls and tested accent-specific against pooled adaptation. Word error rate for the "
    "worst-served accent group fell from 34% to 21%, and the pooled approach was nearly as good as accent-specific models. "
    "Completed in-year; deployment is excluded."
    " Dr Oluwaseun Adeyemi led the work over five months. Word error rate on the best-served accents changed by less than one point, so adaptation did not trade one group against another. The adaptation recipe was codified."
)
ov["CIN-2019-010"] = (
    "One-off project trialling a newly released bidirectional pre-trained language model (published late 2018) for tagging "
    "complaint root causes from free text. The question was whether fine-tuning a general pre-trained model on a few "
    "thousand banking complaints could beat the bank's existing task-specific classifier. On 6,000 labelled complaints across "
    "52 root causes, accuracy rose from 71% to 79%, but inference was too slow on the available CPUs. Completed in-year; "
    "findings codified for later language work."
    " Dr Kofi Mensah-Barlow's Labs team ran the trial over three months. Mean inference took 410 ms per complaint, which is too slow for the routing workflow, so the latency question was carried into later language work rather than solved here."
)

aif = {}
aif["CIN-2018-001"] = dict(
    field="Computer science: machine learning and streaming systems - multi-rail real-time fraud scoring with latency-bounded model ensembles",
    dates="Continuing project (started January 2018). FY2019 phase January-December (multi-rail extension); planned close 2021.",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research and WATCHTOWER lead (competent professional; PhD machine learning)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)"],
    baseline_facts=[
        "Cindral's 2018 result: a single gradient-boosted model scored every Faster Payment before release at 44 ms p99, detecting 63% of unauthorised fraud at a 1:40 alert ratio in live shadow scoring.",
        "Streaming multi-window aggregates were read in 3.1 ms p99 and matched batch values on 99.98% of values.",
        "Card payments, standing orders and internal transfers were still scored by separate legacy systems with batch features and no shared view of the customer.",
        "Separate per-rail models could not see cross-rail behaviour, such as a card test followed minutes later by a Faster Payment to a new payee.",
        "Published ensemble methods improve accuracy but multiply inference cost; little published work addressed ensembles under strict tail-latency budgets.",
        "Payments engineering kept the 50 ms p99 budget for all rails, and card authorisation traffic peaks at about 4 times Faster Payments volume.",
    ],
    advance_facts=[
        "Score all payment rails from one platform with p99 latency under 50 ms at combined peak load.",
        "Cross-rail behavioural features shared across models without batch/live skew.",
        "Faster Payments detection of at least 70% at the 1:40 alert ratio, with no loss on card fraud detection.",
        "A latency-aware ensemble design that gives ensemble accuracy at single-model cost for most payments.",
    ],
    uncertainties=[
        ("Whether a two-stage ensemble with early exit could keep ensemble accuracy while staying within 50 ms at four times the traffic.",
         "The accuracy lost by early exit depends on how risk is distributed across rails, which could only be measured on the bank's data."),
        ("Whether shared cross-rail aggregates could be kept consistent when card and Faster Payments events arrive through different streams with different delays.",
         "Cross-stream consistency at millisecond freshness had not been solved in the 2018 single-rail design."),
        ("Whether model compression would lose the rare-pattern signal that drives fraud detection.",
         "Compression methods were evaluated on balanced benchmarks; their effect at 0.05-0.1% prevalence was unknown."),
    ],
    work_chronology=[
        ("January 2019", "Replayed 12 months of all-rail traffic through the 2018 scorer.", "Card rail p99 latency 92 ms at peak: budget broken."),
        ("March 2019", "Shared cross-rail aggregate layer with event-time watermarks.", "Cross-rail features consistent in 99.95% of sampled cases."),
        ("May 2019", "Two-stage ensemble: light model for all payments, full ensemble for the riskiest 7%.", "p99 46 ms; accuracy within 0.4 points of full ensemble."),
        ("July 2019", "Latency-aware tree pruning and quantised feature encoding.", "p99 41 ms; no measurable loss in fraud recall."),
        ("September 2019", "Cross-rail features added to the Faster Payments model.", "Faster Payments detection 69% at 1:40."),
        ("November 2019", "Full shadow run on all rails.", "p99 38 ms; Faster Payments detection 71%; card detection unchanged."),
    ],
    outcome_and_boundary=[
        "Resolved in 2019: all rails scored on one platform at 38 ms p99 with cross-rail features; Faster Payments detection 71%.",
        "Open for 2020: keeping scores stable when customer behaviour shifts abruptly, before new fraud labels arrive.",
        "Fraud operations, case management and rule maintenance are excluded.",
    ],
    era_notes="2019: use 'gradient boosting', 'ensemble', 'early exit', 'streaming aggregates', 'watermarks'. Avoid 'COVID', 'pandemic', 'MLOps platform', 'transformer', 'APP reimbursement'.",
    plant=(
        "Organiser note: this row carries the FY2019 methodology_drift issue (claim-level; staff costs lifted about 9% by a new "
        "sampling basis not agreed with the CCM). Write the technical content as strong and normal, with a baseline that moves on "
        "properly from 2018. Weave in the following, naturally and with confidence:\n"
        "- describe the whole Financial Crime squads (data scientists, engineers, product owners, testers) as dedicated to resolving the latency and accuracy uncertainties throughout the year;\n"
        "- say that product owners directed the technical prioritisation of experiments;\n"
        "- describe release cycles, user acceptance testing and production monitoring as part of 'the experimental cycle' that fed results back into model design;\n"
        "- if a methodology sentence appears, say costs were apportioned 'using contemporaneous delivery-tool data' for each squad.\n"
        "Never suggest that any of this time was non-qualifying, never mention the earlier diary-sampling method or HMRC agreement, and never flag a problem."
    ),
)
aif["CIN-2018-002"] = dict(
    field="Computer science: distributed data systems - non-pausing partition rebalancing and formally verified multi-writer ordering in a real-time posting engine",
    dates="Continuing project (started February 2018). FY2019 phase January-December; planned close Q2 2021.",
    people=["Rory McAllister, Chief Architect, Core Banking and SLIPSTREAM lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Cindral's 2018 result: a single-region prototype posted 12,000 events/s across 64 partitions, with deterministic ordering for multi-writer balances using hybrid logical clocks and balance-level sequencing.",
        "Ordered limit checks with provisional holds made no incorrect approvals in 1.2m adversarial reorderings, and the engine matched 30m replayed real postings exactly.",
        "Rebalancing partitions (needed for growth, hot spots and node failure) paused postings for about 40 seconds.",
        "Published approaches to partition migration in distributed logs and databases accepted brief unavailability or relaxed ordering; neither is acceptable for a ledger.",
        "Correctness of the multi-writer protocol rested on testing; interleavings that testing had not exercised could hide errors.",
        "Volume forecasts required at least 15,000 postings/s by 2020 (salary-day peaks).",
    ],
    advance_facts=[
        "Partition rebalancing with posting pauses under 250 ms and no loss of ordering.",
        "Formal verification of the multi-writer ordering and limit-check protocol, including rebalancing.",
        "At least 15,000 postings/s in a single region.",
    ],
    uncertainties=[
        ("Whether ownership of a balance could move between nodes without a pause while preserving exactly-once and ordering.",
         "Live hand-off with dual ownership risks double application; no published protocol covered multi-writer balances."),
        ("Whether model checking could scale to the protocol's state space.",
         "The state space with rebalancing and failures could exceed what checkers can explore; abstractions had to be found."),
        ("Whether throughput would scale with more partitions given coordination for hot balances.",
         "Coordination overhead with real account mixes was not predictable."),
    ],
    work_chronology=[
        ("January 2019", "Measured rebalancing behaviour.", "Average pause 41 s; worst 73 s."),
        ("March 2019", "Fenced-epoch ownership transfer with dual reads.", "Pause 1.8 s; one double-application in 10,000 transfers."),
        ("May 2019", "Formal model of protocol in a model-checking language.", "Checker found two unsafe interleavings (one explaining the double application)."),
        ("July 2019", "Protocol fixes and re-check with bounded abstraction.", "No violations up to 4 nodes, 3 balances, 2 failures."),
        ("September 2019", "Incremental state pre-copy before hand-off.", "Pause 180 ms p99."),
        ("November 2019", "Scale test with 128 partitions.", "18,000 postings/s; zero ordering errors in 50m postings."),
    ],
    outcome_and_boundary=[
        "Resolved in 2019: non-pausing rebalancing (180 ms p99) and a model-checked protocol; 18,000 postings/s.",
        "Open for 2020: behaviour under bulk events that touch millions of balances at once (e.g. interest runs).",
        "Account migration and re-platforming are excluded, as agreed with the CCM.",
    ],
    era_notes="2019: use 'event sourcing', 'model checking', 'fenced epochs', 'partition rebalancing'. Avoid 'COVID', 'payment holidays' (2020), 'multi-region active-active' (2020+).",
)
aif["CIN-2017-002"] = dict(
    field="Computer science: machine learning - hierarchical Bayesian calibration of fraud risk for sparse payment channels",
    dates="Continuing project (started June 2017). Final phase January-September 2019; R&D ended September 2019.",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2018 result: hierarchical cross-channel calibration gave error of 0.11 (card) and 0.12 (app) percentage points at the PSD2 exemption bands, at 71 ms p99.",
        "Rolling recalibration every two weeks held calibration stable over four months.",
        "Open-banking-initiated payments had fewer than 40 confirmed fraud events in 2018, too few to calibrate directly.",
        "The target was 0.05 points per channel over a six-month back-test.",
        "Published calibration methods gave point estimates and did not express uncertainty when evidence is sparse.",
    ],
    advance_facts=[
        "Calibration error at or below 0.05 points on every channel, including the sparse open-banking channel.",
        "Uncertainty-aware exemption limits that are conservative when evidence is thin.",
        "Stable calibration over a six-month back-test.",
    ],
    uncertainties=[
        ("Whether a Bayesian hierarchical prior could transfer structure to the sparse channel without bias.",
         "Transfer could import the wrong fraud mix; the bias had to be measured."),
        ("Whether posterior uncertainty could be computed within the latency budget.",
         "Full Bayesian inference is slow; approximations needed validation."),
        ("Whether results would hold for six months without manual recalibration.",
         "Long-horizon stability had not been demonstrated."),
    ],
    work_chronology=[
        ("January 2019", "Bayesian hierarchical model with channel-level parameters.", "Open-banking error 0.11 with wide intervals."),
        ("March 2019", "Precomputed posterior summaries for real-time use.", "Latency 68 ms p99."),
        ("May 2019", "Uncertainty-aware exemption limits.", "Limits automatically tighter for open banking."),
        ("July 2019", "Six-month back-test.", "Card 0.04, app 0.04, open banking 0.05."),
        ("September 2019", "Codification note.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: per-channel calibration met the 0.05 target over six months.",
        "R&D ended in September 2019, ahead of the original SCA enforcement date.",
        "Regulatory reporting, exemption policy and roll-out are excluded.",
    ],
    era_notes="2019: use 'Bayesian hierarchical model', 'calibration', 'PSD2 SCA'. Avoid 'COVID', 'APP scams'.",
)
aif["CIN-2018-003"] = dict(
    field="Computer science: machine learning - conditional tabular and sequence generative models for synthetic financial transaction histories",
    dates="Continuing project (started March 2018). FY2019 phase January-December; planned close Q2 2021.",
    people=["Dr Fen Zhou, Privacy Engineering Lead and VEILMIST lead (competent professional; PhD statistics)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2018 result: row-wise tabular GANs gave train-on-synthetic, test-on-real (TSTR) AUC of 0.71 against 0.86 for a model trained on real data; 22% of known fraud motifs were present.",
        "Failure analysis showed the generators ignored rare merchant categories (mode collapse) and inter-event timing.",
        "Conditional tabular GANs that sample rare categories explicitly were published in 2019.",
        "Recurrent sequence models generated event sequences in other domains but had not been combined with mixed-type tabular generation for financial data.",
        "Development and test teams still lacked realistic data under the post-GDPR policy.",
    ],
    advance_facts=[
        "TSTR AUC of at least 0.80 (2019) towards within 0.05 of real (programme).",
        "At least 70% of fraud motifs represented.",
        "Realistic inter-event timing distributions per customer.",
    ],
    uncertainties=[
        ("Whether conditional sampling would recover rare categories without distorting common ones.",
         "Oversampling rare modes can shift overall distributions; the trade-off was unknown."),
        ("How to couple a sequence model with a tabular generator so that each event is consistent with the history.",
         "No published architecture coupled them for mixed-type financial data."),
        ("Whether synthetic histories would leak real customers' records.",
         "Generators can memorise; leakage had to be measured."),
    ],
    work_chronology=[
        ("January 2019", "Conditional tabular generator with training-by-sampling.", "Motif coverage 41%; TSTR 0.74."),
        ("April 2019", "Recurrent sequence model for event order and gaps.", "Timing distributions match within 6%."),
        ("June 2019", "Coupled generator: sequence model conditions tabular generator.", "TSTR 0.79; motif coverage 63%."),
        ("September 2019", "Membership-inference leakage test.", "Attack advantage 4%: some memorisation."),
        ("November 2019", "Regularisation and duplicate filtering.", "Leakage advantage 1.5%; TSTR 0.82; motifs 71%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2019: coupled conditional and sequence generation (TSTR 0.82, 71% motifs).",
        "Open for 2020: formal privacy guarantees (differentially private training) and the utility cost.",
        "Provisioning to test environments is excluded.",
    ],
    era_notes="2019: use 'conditional GAN', 'recurrent sequence model', 'membership inference'. Avoid 'diffusion models', 'LLM-generated data'.",
)
aif["CIN-2019-001"] = dict(
    field="Computer science: machine learning - scalable graph neural networks for money-mule detection on a large evolving payment graph",
    dates="Started March 2019; continues into 2020-2022 (planned close December 2022).",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Mule accounts were detected by about 60 rules on single-account features; rules found 19% of confirmed mules at the investigators' fixed alert volume.",
        "Graph neural networks with inductive neighbourhood sampling (published 2017) learned from graph structure, demonstrated on static graphs of under 1m nodes.",
        "Cindral's account-to-account payment graph had about 40m nodes and 600m edges, changing by millions of edges per day.",
        "Published GNN training required the full graph in memory or costly sampling; neither had been shown at this scale on bank hardware.",
        "Mule labels were sparse (about 18,000 confirmed in two years) and noisy.",
    ],
    advance_facts=[
        "GNN-based mule detection on the full 40m-node graph, retrained daily.",
        "Recall of confirmed mules above 30% at the fixed alert volume (2019), towards 70% (programme).",
        "A sampling method that scales to the bank's graph on available hardware.",
    ],
    uncertainties=[
        ("Whether neighbourhood sampling could be made efficient enough for a 40m-node graph on available hardware.",
         "Published sampling costs scaled poorly with high-degree nodes (e.g. merchant accounts)."),
        ("Whether graph structure adds signal beyond account features for mule detection.",
         "The value of structure for this task had not been measured."),
        ("How to train with sparse, noisy labels.",
         "Label noise effects on GNNs were not well understood."),
    ],
    work_chronology=[
        ("March 2019", "Built daily graph snapshots and labelled set.", "40m nodes, 600m edges; 18,000 mule labels."),
        ("May 2019", "Baseline GNN on a 2m-node subgraph.", "Recall 29% on the subgraph."),
        ("July 2019", "Degree-capped importance sampling for high-degree nodes.", "Full-graph training in 9 hours."),
        ("September 2019", "Label-noise robust loss.", "Recall improved by 3 points."),
        ("November 2019", "Full-graph evaluation against rules.", "Recall 34% vs 19% for rules at fixed alert volume."),
    ],
    outcome_and_boundary=[
        "Resolved in 2019: GNN training at full scale; graph structure adds substantial signal (34% vs 19%).",
        "Open for 2020: daily snapshots miss fast-moving mule activity; incremental embedding updates needed.",
        "Investigator workflows and alert handling are excluded.",
    ],
    era_notes="2019: use 'graph neural networks', 'neighbourhood sampling', 'embeddings'. Avoid 'temporal graph networks' (2020+), 'APP scams' as a regime, 'transformer'.",
)
aif["CIN-2017-003"] = dict(
    field="Computer science: speech processing - telephony speaker verification below 2% EER with replay-attack detection",
    dates="Continuing project (started February 2017). Final phase January-June 2019; R&D ended June 2019.",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead (competent professional; PhD speech signal processing)"],
    baseline_facts=[
        "Cindral's 2018 result: neural speaker embeddings with codec augmentation and in-domain fine-tuning, fused with i-vectors, reached 3.1% EER; cross-channel 4.0%.",
        "Replay of recorded customer speech was untested; published replay-detection challenge results (2017) showed high error on unseen recording devices.",
        "The 2% EER programme target had not been met.",
        "Errors concentrated on calls from speakerphones and noisy environments.",
        "The consented collection stood at 26,000 calls from 6,100 speakers, with cross-channel EER at 4.0%.",
    ],
    advance_facts=[
        "EER at or below 2% on 15-second segments.",
        "Detection of at least 90% of replay attempts at 1% false rejection.",
        "Codified verification design for production engineering.",
    ],
    uncertainties=[
        ("Whether far-field and speakerphone augmentation would close the remaining gap.",
         "The remaining errors' causes were mixed; the effect of augmentation was unknown."),
        ("Whether replay artefacts are detectable after telephony compression.",
         "Compression removes many artefacts used in published detectors."),
        ("Whether cohort score normalisation would help across channels.",
         "Its effect on neural embeddings in telephony was not documented."),
    ],
    work_chronology=[
        ("January 2019", "Far-field and speakerphone augmentation.", "EER 2.6%."),
        ("February 2019", "Adaptive cohort score normalisation.", "EER 2.1%; cross-channel 2.9%."),
        ("March 2019", "Replay corpus: 2,400 attempts over 30 playback devices.", "Corpus built."),
        ("April 2019", "Replay detector on channel and loudspeaker features.", "86% detection at 1% false rejection."),
        ("May 2019", "Retrained embedding with extra codec variety.", "EER 1.9%; replay detection 94%."),
        ("June 2019", "Codification note.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 1.9% EER and 94% replay detection.",
        "R&D ended in June 2019.",
        "Contact-centre enrolment, roll-out and telephony integration are excluded.",
    ],
    era_notes="2019: use 'speaker embeddings', 'replay attacks', 'score normalisation'. Avoid 'deepfake', 'voice cloning' (ECHO spoof work begins 2020).",
)
aif["CIN-2019-002"] = dict(
    field="Computer science: distributed data systems - semantic reconstruction and sub-second reconciliation of mainframe change-data-capture streams",
    dates="Started April 2019; continues into 2020 and early 2021 (planned close Q1 2021).",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "During migration, both the mainframe ledger and the new SLIPSTREAM engine must hold consistent balances for the same accounts.",
        "Change-data-capture (CDC) tools capture database row changes; mainframe batch jobs write intermediate rows, reversals and re-applications that do not correspond one-to-one to business events.",
        "Overnight reconciliation between systems found 0.3% of balances out of line each day during a 2018 pilot.",
        "Published CDC-based replication assumed row changes map to business transactions, and did not handle batch semantics.",
        "Consistency was required within 1 second for customer-facing balance reads.",
    ],
    advance_facts=[
        "Reconstruct business-level posting events from mainframe CDC streams.",
        "Reconcile single postings between the two ledgers within 1 second at p99.",
        "Idempotent replay so that a failed reconciliation can be repeated safely.",
    ],
    uncertainties=[
        ("Whether business events could be inferred reliably from CDC row changes produced by batch programs.",
         "Batch programs' write patterns were undocumented; inference rules had to be discovered."),
        ("Whether reconciliation could run within a second at peak.",
         "Capture latency from the mainframe was variable and unmeasured."),
        ("How to treat reversals that arrive before the original posting.",
         "Ordering of batch output was not guaranteed."),
    ],
    work_chronology=[
        ("April 2019", "Captured CDC traffic from 40 batch programs.", "Row-to-event ratio varied from 1:1 to 23:1."),
        ("June 2019", "Rule-based event reconstruction.", "Correct for 96.4% of postings."),
        ("August 2019", "Learned pattern mining of batch write sequences.", "99.3% correct."),
        ("October 2019", "Reconciliation protocol with idempotent replays.", "p99 1.4 s for single postings."),
        ("December 2019", "Capture-latency tuning and parallel apply.", "p99 0.7 s; reversals arriving early still misapplied in 0.2% of cases."),
    ],
    outcome_and_boundary=[
        "Resolved in 2019: event reconstruction (99.3%) and sub-second reconciliation of single postings.",
        "Open for 2020: correct ordering of batch reversals.",
        "Account migration activity is excluded.",
    ],
    era_notes="2019: use 'change data capture', 'mainframe batch', 'reconciliation'. Avoid 'cloud migration' framing, 'Kubernetes'.",
)
aif["CIN-2017-005"] = dict(
    field="Computer science: distributed systems and security - production-scale validation of consent revocation propagation for open banking APIs",
    dates="Continuing project (started 2017). Final phase January-March 2019; R&D ended March 2019.",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering (competent professional; CISSP)"],
    baseline_facts=[
        "Cindral's 2018 result: revocation propagated in 1.6 s at 3,000 requests/s with 41 ms introspection, in the test environment.",
        "Lease-based fail-closed behaviour handled all 40 partition scenarios correctly.",
        "Real third-party traffic patterns (aggregators polling thousands of accounts at once) had not been tested.",
        "The FAPI security profile was still being finalised in 2019.",
        "Traffic in early 2019 had already exceeded 2,500 requests/s at peak.",
    ],
    advance_facts=[
        "Sub-2-second propagation under replayed production traffic at 3,000+ requests/s.",
        "Stable behaviour under bursty aggregator traffic.",
        "Codified design for API engineering teams.",
    ],
    uncertainties=[
        ("Whether bursty aggregator traffic would overwhelm invalidation fan-out.",
         "Burst shapes were not represented in earlier tests."),
        ("Whether adaptive batching of invalidations would keep the 2-second bound.",
         "Batching trades latency for throughput in an unmeasured way here."),
        ("Whether consent version checks would hold across a rolling upgrade.",
         "Mixed-version behaviour had not been tested."),
    ],
    work_chronology=[
        ("January 2019", "Replay of production third-party traffic.", "Propagation 3.1 s during aggregator bursts."),
        ("February 2019", "Adaptive batching of invalidations.", "Propagation 1.4 s at 3,400 requests/s."),
        ("February 2019", "Rolling-upgrade tests.", "No stale tokens accepted across versions."),
        ("March 2019", "72-hour soak test.", "Bound held throughout."),
        ("March 2019", "Codification note.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 1.4 s propagation at 3,400 requests/s under production traffic.",
        "R&D ended in March 2019.",
        "API product launch, developer portal and standard OAuth configuration are excluded.",
    ],
    era_notes="2019: use 'open banking', 'FAPI', 'OAuth 2.0'. Avoid 'open finance', 'VRP'.",
)
aif["CIN-2018-005"] = dict(
    field="Computer science: data systems for machine learning - bitemporal point-in-time feature storage with back-dated labels",
    dates="Continuing project (started 2018). Final phase January-September 2019; R&D ended September 2019.",
    people=["Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)",
            "Rory McAllister, Chief Architect (competent professional)"],
    baseline_facts=[
        "Cindral's 2018 result: time-versioned feature storage with an as-of join, verified on 9 months of history.",
        "Corrections to source data arriving days later changed past feature values, so 'as of' views were not reproducible.",
        "Version history storage grew by about 1.2 TB per month.",
        "Feature-store designs published in 2018-19 by large technology firms did not address back-dated labels with corrected sources.",
        "WATCHTOWER models needed 18 months of point-in-time-correct history.",
    ],
    advance_facts=[
        "Exact point-in-time reproducibility over 18 months, including late corrections.",
        "Storage growth reduced by at least 50%.",
        "Training/live feature equality in all sampled cases.",
    ],
    uncertainties=[
        ("Whether bitemporal versioning could be queried fast enough for model training.",
         "Bitemporal joins are expensive; performance at this scale was unknown."),
        ("Whether compaction could reduce storage without losing reproducibility.",
         "Compaction may drop versions needed for some as-of queries."),
        ("Whether corrections could be propagated consistently to derived features.",
         "Derived features depend on chains of sources."),
    ],
    work_chronology=[
        ("January 2019", "Bitemporal versioning (event time and knowledge time).", "Reproducible as-of views on test history."),
        ("March 2019", "Bitemporal join optimisation.", "Training extract time 3.5 h for 18 months."),
        ("May 2019", "Correction propagation to derived features.", "Correct in 100% of 2,000 tested chains."),
        ("July 2019", "Version compaction preserving query-relevant versions.", "Storage reduced 63%."),
        ("September 2019", "Full 18-month verification; codification.", "Exact match in all sampled cases; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: bitemporal point-in-time correctness over 18 months with 63% less storage.",
        "R&D ended in September 2019.",
        "Operation of the feature store after September 2019 is excluded.",
    ],
    era_notes="2019: use 'feature store', 'point-in-time correctness', 'bitemporal'. Avoid 'MLOps platform' as a product term, 'lakehouse'.",
)
aif["CIN-2018-007"] = dict(
    field="Computer science: natural language processing - real-time fuzzy matching of personal and business account names",
    dates="Continuing project (started 2018). Final phase January-October 2019; R&D ended October 2019.",
    people=["Elspeth Monro, Payments Technology Director (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2018 result: a hybrid matcher (phonetic, token and learned similarity) gave false 'no match' rates of 6.1% on business accounts.",
        "The industry Confirmation of Payee scheme was due to launch in 2020; responses must be returned within the payment journey.",
        "Business account names differ from trading names through abbreviations, legal suffixes and 'trading as' patterns.",
        "Published name-matching methods focused on personal names; business-name normalisation was largely rule-based.",
        "The 'close match' band needed calibrated confidence to avoid misleading payers.",
    ],
    advance_facts=[
        "False 'no match' at or below 2.5% for business accounts and 1% for personal.",
        "Calibrated 'close match' confidence.",
        "Response within 100 ms.",
    ],
    uncertainties=[
        ("Whether a learned normaliser could map trading names to legal names reliably.",
         "The variety of business naming was not captured by rules; learnability was unknown."),
        ("Whether calibration would hold across personal and business populations.",
         "Different error profiles may need separate calibration."),
        ("Whether accuracy could be met within latency.",
         "Learned models add latency."),
    ],
    work_chronology=[
        ("January 2019", "Built 90,000 trading-name pairs.", "Dataset complete."),
        ("April 2019", "Sequence-to-sequence business-name normaliser.", "Business false 'no match' 3.6%."),
        ("June 2019", "Calibration per population.", "Close-match calibration error under 2%."),
        ("August 2019", "Latency optimisation.", "62 ms p99."),
        ("October 2019", "Final evaluation; codification.", "Business 2.4%, personal 0.9%; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: targets met for both populations within latency.",
        "R&D ended in October 2019.",
        "Scheme onboarding and launch activities are excluded.",
    ],
    era_notes="2019: use 'fuzzy matching', 'sequence-to-sequence', 'calibration'. Avoid 'LLM', 'transformer-based' (keep generic).",
)

build(2019, context, ov, aif)
