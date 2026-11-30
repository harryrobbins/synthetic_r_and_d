import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2016 (calendar year) was a profitable year for Cindral Bank Group plc, a listed UK retail bank and payments group "
    "with about 31,400 staff, 11m personal customers, a 560-branch network, a mortgage book, Aldral heritage business banking "
    "and Paycast, its merchant-acquiring arm. Low interest rates and ring-fencing preparation squeezed margins, but chief "
    "executive Alasdair Fenwick's 'mobile first, branch light' strategy drove technology investment: the Cindral Go app "
    "passed 4m active users as app-only challengers raised customer expectations. Group CTO Dr Ewan Strachan expanded "
    "Cindral Labs, the applied-research unit at the Calder Point campus in Ashbridge, to about 180 people. The two "
    "programmes this year are OPALINE (on-device behavioural biometrics and offline payment credentials) and LODESTONE "
    "(a permissioned ledger for a six-bank interbank netting consortium), alongside one-off projects on the bank's new "
    "distributed compute cluster. The claim is owned by Group Head of Tax Moira Duncan and prepared with Kingsmere "
    "Partners LLP (lead partner Fiona Kerr). Staff time is apportioned on the method agreed with the CCM at a June 2016 "
    "workshop: Labs staff log weekly time against project codes; other engineers are covered by a quarterly stratified "
    "12% sample of two-week time diaries, with product owners, UAT testers and release staff excluded by role. Project "
    "start and end dates follow each project's technical question register."
)

ov = {}
ov["CIN-2016-003"] = (
    "LODESTONE's core work stream: a permissioned distributed ledger on which six consortium banks submit interbank payment "
    "obligations and net them multilaterally with deterministic finality, without a central operator. At the start of 2016 "
    "published Byzantine fault-tolerant (PBFT-family) prototypes reached a few hundred transactions per second on four nodes "
    "in one data centre, and degraded sharply over wide-area links. Cindral Labs supplied the consortium's core engineering. "
    "During 2016 the team built and fault-tested a six-node WAN deployment, tested three batching strategies and two leader "
    "rotation schemes, and reached 420 tps with finality under 3 seconds. Gridlock resolution without an operator remained "
    "open at year end and carries into 2017. Largest project this year."
)
ov["CIN-2016-001"] = (
    "OPALINE's lead work stream: passive, continuous customer authentication in the Cindral Go app from touch dynamics "
    "(swipe pressure, velocity, contact area) and motion-sensor signals, computed entirely on the handset. Published academic "
    "touch-dynamics studies of the time reported 5-10% equal error rates in controlled lab sessions with features computed on a "
    "server, which is unusable for real-time step-up decisions on a phone. In 2016 the team built an on-device feature extractor, "
    "compared four classifier families and ran a 1,200-user lab cohort. It reached 4.1% EER with feature extraction under 15 ms "
    "per gesture. Generalisation to handset models not seen in training was untested at year end; field trials follow in 2017. "
    "Second-largest project."
)
ov["CIN-2016-002"] = (
    "OPALINE work stream on host card emulation (HCE) payment credentials that keep working for several days while the phone "
    "is offline, without a hardware secure element. Published HCE designs used cloud-issued limited-use keys and assumed the "
    "phone reconnects frequently to replenish them; offline use opens a replay window if a device is cloned. During 2016 the "
    "team designed a key-ladder scheme in which each limited-use key is derived from its predecessor with an embedded "
    "cryptogram counter, so the issuer can detect replays after the fact and bound exposure in advance. Prototypes were "
    "tested against cloned-device and clock-rollback attacks in the lab. A staff pilot is planned for 2017. Third-largest project."
)
ov["CIN-2016-006"] = (
    "Stand-alone project to replace hand-built card-not-present fraud rules with a feed-forward deep neural network trained on "
    "raw merchant, device and transaction features. Fraud labels made up about 0.08% of transactions, and in early trials "
    "training diverged or collapsed to predicting 'genuine'. The team trialled cost-sensitive losses, undersampling and "
    "synthetic minority oversampling, and found a combination that trained stably. In back-test on twelve months of "
    "e-commerce authorisations the model detected 11% more fraud than the incumbent scorecard at the same false-positive "
    "rate. Moving it to live shadow scoring, including label delay and batch/live feature differences, is the work for 2017. "
    "These findings later seeded the WATCHTOWER programme."
)
ov["CIN-2016-005"] = (
    "Stand-alone project to build a streaming platform that joins card, app and branch events into per-customer state with "
    "exactly-once guarantees, so downstream fraud and service models see each event once and only once. The micro-batch "
    "stream processors available in 2016 offered at-least-once delivery for the bank's stateful join patterns: on node "
    "failure they either lost or duplicated events. The team designed a checkpointed two-phase sink that commits state and "
    "output atomically, and tested it under systematic fault injection. By year end it held exactly-once at 35,000 events "
    "per second; the target of 60,000 and recovery under broker failure remain for 2017. Onboarding further sources is excluded."
)
ov["CIN-2016-008"] = (
    "Stand-alone project to re-express the bank's anti-money-laundering monitoring scenarios as distributed graph and "
    "time-window computations, so that 90-day look-backs run nightly over about 2bn transactions instead of weekly on "
    "sampled data. The scenarios were written for a single relational engine; partitioning the data changes the order and "
    "grouping in which events are seen, and naive translation produced different alerts. In 2016 the team developed "
    "partition-aware windowing and a cross-partition counterparty join, and translated 31 of 46 scenarios. Equivalence "
    "against the legacy engine reached 97.8% of alerts. Closing the remaining differences and proving full equivalence "
    "carries into 2017."
    " Rory McAllister and Dr Kofi Mensah-Barlow lead the work."
)
ov["CIN-2016-009"] = (
    "Stand-alone project enabling remote account opening with document image forensics and a challenge-response liveness "
    "check on the customer's phone camera. Texture-based liveness methods published at the time worked well under good "
    "lighting but were defeated by printed photographs and screen replays in poor light, which is common in real use. In "
    "2016 the team combined head-motion challenges with texture analysis and built a red-team set of 2,400 attack attempts. "
    "Printed-photo attack success fell from 31% with texture alone to 14% with the combined method by year end, against a "
    "target below 2%. The work continues into 2017. Document-verification vendor integration is excluded."
)
ov["CIN-2016-013"] = (
    "One-off OPALINE feasibility project: binding Cindral Go credentials to keys held in each handset's hardware-backed "
    "keystore and released only after a fingerprint match. Android keystore implementations varied widely across "
    "manufacturers in 2016, and some silently fell back to software keys or invalidated keys when fingerprints were added. "
    "The team built a test harness and characterised 96 handset models, found five failure classes, and designed an "
    "attestation-and-fallback scheme that detects each. The result was codified in a design note that fed the OPALINE "
    "architecture; the project completed in-year. Building the production feature is excluded."
    " Dr Lucia Ferrante and Marek Wieczny led the work, which ran from February to October 2016."
)
ov["CIN-2016-007"] = (
    "Stand-alone project for real-time cheque capture in the Cindral Go app on low-memory Android handsets. The app must "
    "detect cheque edges, correct skew and confirm the MICR line is legible before capture. Desktop-grade image pipelines "
    "needed several hundred megabytes of memory and over 2 seconds per frame on 1 GB devices. The team developed a "
    "reduced-resolution cascade that runs cheap edge detection first and full-resolution legibility checks only on promising "
    "frames. By year end capture took 1.1 seconds on 1 GB handsets with 96% first-time acceptance in the lab. Meeting the "
    "0.6-second target carries into early 2017."
    " Thermal throttling on some low-end handsets also remained open at year end."
)
ov["CIN-2016-004"] = (
    "LODESTONE work stream on smart-contract escrow for documentary trade finance, where release of funds depends on "
    "off-ledger events such as bills of lading and inspection certificates reported by 'oracles'. Contract execution must "
    "give the same result on every node, but oracle inputs can arrive late, out of order or in conflict. In 2016 the team "
    "designed a deterministic event-ordering and dispute-window scheme and tested it on a consortium test network with "
    "simulated document flows. Of 18 adversarial timing scenarios, 15 executed deterministically; three conflict cases "
    "remain open for 2017. No production build is planned."
    " Dr Lucia Ferrante leads the stream within LODESTONE, and legal documentation work is excluded."
)
ov["CIN-2016-011"] = (
    "Paycast stand-alone project for a regional transit contract: aggregating contactless card taps into daily fare caps "
    "when the acquirer holds no account state and tap records from different readers arrive out of order and late. "
    "Published aggregation approaches assumed ordered, complete records. The team developed a deterministic aggregation "
    "method that produces the same daily charge regardless of arrival order, using tap-time reconstruction from reader "
    "clocks with drift correction. Tested on 14 weeks of anonymised pilot data, it produced matching charges for 99.4% of "
    "journeys by year end. Final validation on a regional pilot carries into early 2017. Commercial onboarding is excluded."
)
ov["CIN-2016-010"] = (
    "One-off treasury project moving counterparty exposure Monte Carlo simulation from CPUs to graphics processors while "
    "keeping results reproducible bit-for-bit against the validated CPU engine, which model validation requires. "
    "Floating-point reduction order on GPUs varies between runs, so results drifted in the last digits and failed "
    "reconciliation. The team developed deterministic reduction trees and a counter-based random number scheme, and "
    "achieved bit-identical results on 2,000 test portfolios with a 23-times speed-up. Completed in-year. Deployment into "
    "the overnight risk run is excluded."
    " The deterministic reduction method was written up in a codification note for the quant team, and the CPU engine remains the reference for validation."
)
ov["CIN-2016-023"] = (
    "One-off OPALINE project testing whether coarse location from the Cindral Go app can be used as a card-present fraud "
    "signal, by checking that the phone is near the point of sale, without continuous tracking. Battery limits and privacy "
    "constraints meant location could only be sampled rarely and at low precision. The team designed an event-triggered "
    "sampling scheme and measured its value on 9,000 consenting staff users: it flagged 62% of known counterfeit-card cases "
    "at a 0.4% false-alert rate with under 1% daily battery cost. Completed in-year; results codified for later fraud work."
    " The sampling scheme and its measured trade-offs were written into a codification note, and no customer-facing feature was built."
)
ov["CIN-2016-021"] = (
    "One-off Paycast project on active-active message brokering for card authorisations across two sites. On failover, "
    "in-flight authorisation requests could be processed twice, double-charging cardholders, or dropped. Standard broker "
    "replication of the time did not give exactly-once semantics across sites at authorisation latencies. The team "
    "designed an idempotency-key scheme with a replicated deduplication window and tested it under 400 forced failovers "
    "at peak load, with no duplicate authorisations and median added latency of 4 ms. Completed in-year; production cut-over "
    "is excluded."
    " Elspeth Monro, Payments Technology Director, led the work and signed the codification note, which records the deduplication window sizing rules."
)
ov["CIN-2016-012"] = (
    "One-off project to shorten the overnight mainframe batch window by re-sequencing about 3,400 batch jobs. Only the "
    "dependency-inference tool is claimed. Job dependencies were undocumented and implicit in shared datasets, so the team "
    "built a tool that infers dependencies from dataset access logs and job control language, then checks them against "
    "observed run histories. The inferred graph found 212 dependencies missing from the scheduler and allowed a "
    "re-sequencing that cut the critical path by 47 minutes in test. Completed in-year; the scheduling changes themselves "
    "are routine and excluded."
    " Rory McAllister, Chief Architect, oversaw the work, and the tool was retained for later dependency analysis."
)
ov["CIN-2016-017"] = (
    "One-off LODESTONE project simulating the liquidity savings that ledger-based multilateral netting could deliver on "
    "two cross-border remittance corridors, to set technical targets for the netting ledger. The simulation replayed six "
    "months of anonymised payment flows under different netting cycle lengths and queue rules. It showed that netting "
    "cycles shorter than 30 seconds were needed to capture most of the saving, which set the ledger's throughput and "
    "finality targets. Completed in-year as a scientific and technological planning activity for the main LODESTONE work stream."
    " Dr Lucia Ferrante used the results to set the 1,000 tps programme target and the sub-3-second finality target."
)
ov["CIN-2016-014"] = (
    "One-off project testing whether short, noisy complaint text from letters, emails and call notes could be classified "
    "automatically into the 40 regulatory complaint categories used in the bank's reporting. Keyword rules achieved about "
    "58% accuracy. The team trained word embeddings on internal text and compared convolutional and bag-of-words "
    "classifiers; the convolutional model reached 76% accuracy, with rare categories still poor. Completed in-year; findings "
    "codified. Workflow integration was not pursued and is not claimed."
    " Dr Kofi Mensah-Barlow's Labs team ran the work over five months. The main open question, poor accuracy on rare categories with fewer than 50 examples, was recorded for later language work."
)
ov["CIN-2016-015"] = (
    "One-off project forecasting cash demand for branches and ATMs, where histories are short, distorted by bank holidays "
    "and replenishment outages, and many sites have sparse data. Standard per-site time-series methods performed poorly. The "
    "team tested hierarchical models that pool information across similar sites, cutting forecast error from 22% to 15% on a "
    "hold-out year. Completed in-year; findings codified. Use in cash logistics planning is excluded."
    " Ten-week back-tests across 560 branches and 2,100 ATMs confirmed the gain was consistent across urban and rural sites. Sites with fewer than 40 weeks of history benefited most from pooling, with error falling from 31% to 18%. The Labs team documented the model structure and its limits."
)
ov["CIN-2016-019"] = (
    "One-off project training gradient-boosted credit-limit models on the bank's new distributed compute cluster. The "
    "uncertainty lay in making feature generation reproducible: distributed joins and floating-point aggregation produced "
    "slightly different features on each run, which model validation could not accept. The team developed deterministic "
    "partitioning and aggregation, giving identical features across 50 reruns. Completed in-year. Model governance and "
    "deployment are excluded."
    " Before the change, about 0.3% of feature values differed between reruns, enough to move 1 in 400 applicants across a limit band. The method used fixed partition keys, sorted aggregation and integer accumulation for monetary fields. It was written into a codification note for the credit risk modelling team and reused later in the year."
)
ov["CIN-2016-016"] = (
    "One-off Paycast project on a low-cost Bluetooth Low Energy card reader for small merchants. Bluetooth pairing in 2016 "
    "was vulnerable to interception, and PIN entry on the reader had to be protected from a compromised phone. The team "
    "designed an out-of-band pairing check and an encrypted PIN path terminating inside the reader, and tested both against "
    "lab interception attacks. Completed in-year with no successful interception in 300 attempts; certification and "
    "manufacturing are excluded."
    " Elspeth Monro, Payments Technology Director, led the work over six months. The pairing check uses a short code shown on both devices, and the PIN path was verified with 300 lab interception attempts."
)

PEOPLE_LABS = "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"

aif = {}
aif["CIN-2016-003"] = dict(
    field="Computer science: distributed systems - Byzantine fault-tolerant consensus and deterministic multilateral netting on a permissioned ledger",
    dates="Project started January 2016 (LODESTONE consortium kick-off); continues into 2017. Phase 1 (Jan-Jun 2016) WAN consensus; phase 2 (Jul-Dec 2016) throughput and batching.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and programme lead (competent professional; PhD cryptography)",
            PEOPLE_LABS + ", architecture lead",
            "Elspeth Monro, Payments Technology Director (competent professional; payment systems)"],
    baseline_facts=[
        "Practical Byzantine fault tolerance (PBFT) and its published derivatives were the established method for permissioned ledgers in early 2016; public prototypes reported a few hundred transactions per second on four nodes in a single data centre.",
        "Published evaluations showed throughput falling by more than half once nodes were separated by wide-area links of 20-40 ms round-trip time, because PBFT's all-to-all message rounds are latency-bound.",
        "Open-source permissioned ledger frameworks available in 2016 were early releases; none documented deterministic finality at more than 100 tps across six independently operated WAN nodes.",
        "Multilateral netting in existing interbank systems relied on a central operator to sequence payments and break gridlock; no published design performed netting deterministically on every node without such an operator.",
        "Cindral's own simulation (CIN-2016-017) showed netting cycles shorter than 30 seconds were needed to capture most liquidity savings, implying sustained throughput of about 1,000 tps at peak.",
        "Cindral had no prior ledger code base; the consortium's six banks had agreed only functional requirements.",
    ],
    advance_facts=[
        "Deterministic finality for interbank payment obligations across six independently operated nodes on WAN links, with no central sequencing operator.",
        "Sustained throughput of at least 1,000 tps with finality under 3 seconds (programme target; 2016 interim target 400 tps).",
        "Multilateral netting computed identically on every node from the agreed ledger state, so that no node can disagree on a net position.",
        "Together these would extend the demonstrated capability of BFT consensus for wide-area financial settlement beyond what was published.",
    ],
    uncertainties=[
        ("Whether BFT consensus could reach 400+ tps with sub-3-second finality across six WAN nodes, given message complexity that grows with the square of the node count.",
         "Published results covered four LAN nodes; the effect of WAN latency and six nodes on throughput could not be deduced and had to be measured."),
        ("Which batching and pipelining strategy would raise throughput without breaking the deterministic ordering needed for netting.",
         "Batching trades latency for throughput in ways that depend on the message pattern; no published analysis covered netting workloads."),
        ("How to rotate the consensus leader after a slow or faulty node without stalling finality for longer than a netting cycle.",
         "Standard view-change protocols could take tens of seconds under WAN conditions; the behaviour under the consortium's topology was unknown."),
        ("Whether netting computation could be made fully deterministic across nodes with different hardware and runtime versions.",
         "Floating-point and ordering differences between runtimes are known to cause divergence; whether integer-only netting avoided all cases was not known."),
    ],
    work_chronology=[
        ("January 2016", "Consortium kick-off; technical question register opened with 14 questions; four-node LAN baseline built.", "Baseline 310 tps on LAN, matching published figures."),
        ("March 2016", "Six-node WAN deployment across three consortium data centres (20-38 ms RTT).", "Throughput fell to 120 tps; finality 6.8 s. Confirmed latency-bound behaviour."),
        ("May 2016", "Trialled three request-batching strategies (fixed size, fixed interval, adaptive).", "Adaptive batching best: 260 tps, finality 3.9 s; fixed-size batching broke ordering guarantees in 2 of 40 test runs."),
        ("July 2016", "Pipelined consensus rounds with deterministic ordering preserved by sequence numbers.", "330 tps, finality 3.1 s."),
        ("September 2016", "Compared two leader-rotation schemes under injected slow-node faults.", "Rotation on timeout stalled finality for up to 22 s; reputation-based rotation limited stalls to 4 s."),
        ("October 2016", "Integer-only netting engine; cross-runtime determinism tests on 3 hardware types.", "Identical net positions in 10,000 of 10,000 randomised runs."),
        ("December 2016", "End-of-year load test with all components.", "420 tps sustained, finality 2.6 s, across six WAN nodes."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: WAN BFT consensus at 420 tps with finality under 3 seconds across six nodes, and deterministic integer netting across runtimes.",
        "Open for 2017: raising throughput to the 1,000+ tps target, and resolving payment gridlock deterministically on-ledger without a central operator.",
        "Consortium governance, legal agreements and business-case work were excluded from the claim.",
        "No production deployment is planned at this stage; all work is experimental development on a consortium test network.",
    ],
    era_notes="2016: use 'distributed ledger', 'permissioned blockchain', 'PBFT', 'consortium', 'smart contracts'. Avoid later terms such as 'tokenised deposits', 'DeFi', 'Layer 2', 'NFT', 'CBDC pilots'.",
)
aif["CIN-2016-001"] = dict(
    field="Computer science: pattern recognition and mobile security - continuous behavioural biometric authentication from touch and motion signals on handsets",
    dates="Started February 2016; continues into 2017 (field trial) and 2018 (attack robustness).",
    people=["Marek Wieczny, Head of Mobile Engineering and OPALINE programme lead (competent professional; mobile software engineering)",
            "Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional; PhD pattern recognition)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)"],
    baseline_facts=[
        "Published academic touch-dynamics studies (2012-2015) reported equal error rates (EER) of 5-10% for continuous authentication, measured in controlled lab sessions on one or two handset models.",
        "Those studies computed features on a server or desktop after collecting raw touch data; none reported on-device feature extraction within a per-gesture latency budget.",
        "Commercial behavioural biometric products of 2016 were web-only (keystroke and mouse dynamics); none ran natively on mobile handsets using motion sensors.",
        "Mobile operating systems capped background sensor sampling and penalised battery use, constraining continuous feature collection.",
        "Cindral Go authentication relied on a passcode or fingerprint at login only, with no signal during the session.",
        "Combining touch and accelerometer/gyroscope signals had been explored in a handful of papers, with inconsistent results and small cohorts (under 100 users).",
    ],
    advance_sought=None,
    advance_facts=[
        "EER at or below 4.5% on a cohort of at least 1,000 users, with all feature extraction running on the handset.",
        "Feature extraction under 20 ms per gesture and under 2% additional daily battery use.",
        "A fusion method for touch and motion features that is reliable across sessions and postures (sitting, walking).",
        "This would exceed the published state of the art in both cohort size and on-device operation.",
    ],
    uncertainties=[
        ("Whether discriminative touch and motion features could be computed on-device within 20 ms without losing accuracy relative to server-side features.",
         "Published work had not attempted on-device extraction; the accuracy cost of reduced-precision and windowed features was unknown."),
        ("Whether accuracy would hold across postures and sessions for a large cohort.",
         "Published cohorts were small and mostly seated; intra-user variability at scale had not been characterised."),
        ("Which fusion of touch and motion signals would reduce error rather than add noise.",
         "Published fusion results conflicted; the behaviour depended on sensor quality that varied by handset."),
    ],
    work_chronology=[
        ("February 2016", "Instrumented a lab build of Cindral Go to record raw touch and motion data; consent protocol approved.", "Data capture at 100 Hz with under 1% dropped samples."),
        ("April 2016", "Collected sessions from first 400 users; server-side baseline reproduced from the literature.", "Server-side baseline EER 7.9%, consistent with published figures."),
        ("June 2016", "Compared four classifier families (one-class SVM, Gaussian mixture, random forest, shallow neural network).", "Random forest best at 5.6% EER; one-class SVM failed above 10%."),
        ("August 2016", "Built on-device feature extractor with fixed-point arithmetic.", "Extraction 14 ms per gesture; accuracy loss 0.3 percentage points against server features."),
        ("September 2016", "Tested early, late and score-level fusion of touch and motion.", "Score-level fusion best (4.6% EER); early fusion worse than touch alone (6.1%)."),
        ("November 2016", "Cohort expanded to 1,200 users with walking and seated sessions; posture-aware templates.", "EER 4.1% overall; walking sessions 5.2%."),
        ("December 2016", "Battery measurement on 12 handset models.", "Additional daily battery use 1.4%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: on-device extraction under 15 ms per gesture and 4.1% EER on a 1,200-user lab cohort, beating the 4.5% target.",
        "Open for 2017: whether the model generalises to handset models not in the training set, which requires a field trial.",
        "App user-interface work, customer communications and fraud-operations process changes are excluded.",
        "The project remains in experimental development; no customer deployment has taken place.",
    ],
    era_notes="2016: use 'behavioural biometrics', 'touch dynamics', 'equal error rate', 'random forest', 'shallow neural network'. Avoid 'deep learning on device', 'transformer', 'federated learning', 'on-device ML accelerators'.",
)
del aif["CIN-2016-001"]["advance_sought"]
aif["CIN-2016-002"] = dict(
    field="Computer science: applied cryptography - offline-capable host card emulation payment credentials with bounded replay risk",
    dates="Started March 2016; continues to Q3 2017 (staff pilot and codification).",
    people=["Dr Lucia Ferrante, Principal Cryptographer (competent professional; PhD cryptography)",
            "Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Elspeth Monro, Payments Technology Director (competent professional; payment security)"],
    baseline_facts=[
        "Host card emulation (HCE) became available on mainstream Android versions from 2013; card scheme HCE specifications of 2014-15 relied on cloud-issued limited-use keys (LUKs) replenished frequently.",
        "Published HCE designs assumed connectivity at least every few transactions; in offline use, a cloned device could replay stored LUKs until the next issuer check.",
        "Secure-element-based mobile payments avoided this but required handset or SIM support unavailable to a bank-issued app across the Android fleet.",
        "Scheme guidance limited offline HCE use to very low transaction counts, with no published method to bound exposure for multi-day offline use.",
        "Cindral's own experience: about 6% of Cindral Go users had no connectivity for more than 24 hours each month (commuting, rural areas).",
    ],
    advance_facts=[
        "HCE credentials that support up to five days and 15 transactions offline with issuer-detectable replay.",
        "A bound on worst-case fraud exposure from a cloned device that is fixed in advance and does not depend on reconnection.",
        "Cryptogram generation within 150 ms on low-end handsets, inside contactless terminal time limits.",
    ],
    uncertainties=[
        ("Whether a key-derivation ladder could let the issuer detect a cloned device's replays after the fact without per-transaction connectivity.",
         "No published scheme combined forward-derived LUKs with counters in a way compatible with existing terminal cryptogram formats."),
        ("Whether counters embedded in cryptograms would survive clock rollback and app reinstall attacks.",
         "Software-only storage on Android can be copied or rolled back; the attack surface had to be tested empirically."),
        ("Whether the additional derivation steps would fit within terminal transaction time on low-end devices.",
         "Key-derivation cost on 2016 low-end processors was not documented for this construction."),
    ],
    work_chronology=[
        ("March 2016", "Threat model and question register; analysis of scheme cryptogram fields.", "Identified two spare fields able to carry a 16-bit counter."),
        ("May 2016", "Designed key-ladder scheme where each LUK derives from its predecessor and an issuer secret.", "Paper design reviewed; one flaw found allowing counter reset, fixed."),
        ("July 2016", "Prototype on three handset models.", "Cryptogram generation 210 ms on lowest-end handset; above 150 ms target."),
        ("September 2016", "Precomputed next-key derivation in the background.", "Generation cut to 95 ms."),
        ("October 2016", "Cloned-device and clock-rollback attack campaign (180 attempts).", "Issuer detected 100% of replays on reconnection; rollback attempts detected in 176 of 180 cases."),
        ("December 2016", "Fixed remaining rollback path by binding counter to keystore-attested monotonic value.", "All 4 residual cases detected on retest."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: key-ladder design, 95 ms cryptogram generation, detection of replays and rollback in lab attacks.",
        "Open for 2017: behaviour in a real-world staff pilot across a wide handset population.",
        "Scheme certification, issuer host changes and roll-out are excluded and will remain so.",
    ],
    era_notes="2016: use 'HCE', 'limited-use keys', 'tokenisation', 'contactless', 'cryptogram'. Avoid 'wallet passkeys', 'FIDO passkeys', 'tap-to-phone' (later).",
)
aif["CIN-2016-006"] = dict(
    field="Computer science: machine learning - deep neural networks for extremely imbalanced card-not-present fraud classification",
    dates="Started April 2016; continues into 2017 (live shadow scoring), ending 2017.",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Card-not-present fraud was detected by a logistic scorecard and about 400 hand-built rules, maintained by fraud analysts.",
        "Deep feed-forward networks were achieving strong results in vision and speech by 2016, but published fraud work mostly used logistic regression, random forests or gradient boosting.",
        "Fraud prevalence was about 0.08% of card-not-present transactions; published methods for training deep networks on such extreme imbalance were limited and often unstable.",
        "Raw high-cardinality features (merchant identifiers, device identifiers) could not be used directly by the scorecard and were grouped by hand.",
        "The incumbent scorecard detected about 58% of fraud value at a 1:12 false-positive ratio.",
    ],
    advance_facts=[
        "A deep network trained directly on raw high-cardinality features that trains stably at 0.08% prevalence.",
        "At least 10% more fraud detected than the scorecard at the same false-positive ratio in back-test.",
        "A reproducible training method for extreme imbalance that can be reused across fraud types.",
    ],
    uncertainties=[
        ("Whether a deep network would train stably at 0.08% prevalence without collapsing to the majority class.",
         "Imbalance remedies (resampling, cost-sensitive loss) behave differently in deep networks than in shallow models; results reported in the literature did not transfer predictably."),
        ("How to represent high-cardinality identifiers so that rare merchants and devices are not overfitted.",
         "Learned embeddings for categorical features were new and their behaviour on rare categories was not established."),
        ("Whether gains seen in back-test would survive time-based validation, given fraud pattern drift.",
         "Random-split validation overstates performance under drift; the size of the effect for this data was unknown."),
    ],
    work_chronology=[
        ("April 2016", "Assembled 12 months of labelled e-commerce authorisations; reproduced scorecard baseline.", "Baseline 58% fraud value detected at 1:12."),
        ("May 2016", "First deep network with cross-entropy loss.", "Collapsed to predicting 'genuine' in 7 of 10 runs."),
        ("July 2016", "Trialled undersampling, synthetic oversampling and cost-sensitive loss.", "Cost-sensitive loss plus moderate undersampling trained stably in 10 of 10 runs."),
        ("August 2016", "Learned embeddings for merchant and device identifiers with frequency thresholds.", "Overfitting on rare merchants reduced; validation gap fell from 9 to 3 points."),
        ("October 2016", "Time-based back-test on the final three months.", "11% more fraud value detected at 1:12 compared with the scorecard."),
        ("December 2016", "Analysed batch versus live feature availability.", "Found 14 features computed differently in live systems; shadow-scoring design drafted."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: stable training at extreme imbalance and an 11% back-test improvement.",
        "Open for 2017: live shadow scoring, including label delay of up to 60 days and the batch/live feature differences found in December.",
        "Fraud-operations process changes and rule maintenance are excluded.",
    ],
    era_notes="2016: use 'deep neural network', 'embeddings', 'cost-sensitive learning', 'class imbalance'. Avoid 'graph neural network', 'transformer', 'feature store', 'MLOps' (later terms).",
)
aif["CIN-2016-005"] = dict(
    field="Computer science: distributed data systems - exactly-once stateful stream processing with transactional output",
    dates="Started January 2016; continues to Q2 2017.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional; 20+ years core-banking engineering)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Open-source micro-batch stream processors widely used in 2016 provided exactly-once semantics only for internal state; outputs to external stores were at-least-once.",
        "Published guidance recommended idempotent sinks, but the bank's per-customer state updates (running balances, counts) are not idempotent.",
        "Native streaming engines with distributed snapshots were emerging, but their exactly-once guarantees to external systems were not demonstrated for multi-stream joins at the bank's volumes.",
        "Cindral's card, app and branch events (about 40,000 events/s at peak, forecast 60,000) were joined in overnight batch.",
        "Fault-injection tests of an off-the-shelf configuration in January 2016 showed 0.2% duplicated and 0.05% lost events per node failure.",
    ],
    advance_facts=[
        "End-to-end exactly-once processing, including external output, for stateful multi-stream joins at 60,000 events/s.",
        "Recovery from node or broker failure within 30 seconds without loss or duplication.",
        "A sink design that generalises to non-idempotent stores.",
    ],
    uncertainties=[
        ("Whether a two-phase commit between stream state and an external store could run at 60,000 events/s without unacceptable latency.",
         "Two-phase commit overhead in streaming systems had not been characterised at this throughput."),
        ("Whether checkpoint alignment across three joined streams would hold under uneven event rates.",
         "Uneven streams cause checkpoint barriers to stall; the effect on throughput was not known."),
        ("How to recover correctly after broker failure, when the stream engine and the broker disagree on offsets.",
         "Offset reconciliation after partial failures was a known open issue in the frameworks of the time."),
    ],
    work_chronology=[
        ("January 2016", "Baseline fault-injection on off-the-shelf configuration.", "0.2% duplicates, 0.05% losses per node failure."),
        ("March 2016", "Designed checkpointed two-phase sink committing state and output together.", "Design verified on paper against 9 failure cases."),
        ("June 2016", "Prototype at 20,000 events/s.", "Zero loss or duplication across 500 injected node failures; p99 latency 1.8 s."),
        ("August 2016", "Three-stream join with uneven rates.", "Checkpoint barriers stalled for up to 40 s; throughput fell 60%."),
        ("October 2016", "Unaligned-checkpoint variant with buffered in-flight records.", "Stalls reduced to under 3 s."),
        ("December 2016", "Load test at 35,000 events/s.", "Exactly-once held across 300 injected failures; broker-failure recovery still produced 0.01% duplicates."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: exactly-once with node failures at 35,000 events/s, and checkpoint stalls under uneven streams.",
        "Open for 2017: scaling to 60,000 events/s and broker-failure recovery.",
        "Onboarding of additional source systems and operational run-books are excluded as routine.",
    ],
    era_notes="2016: use 'micro-batch', 'stream processing', 'distributed snapshots', 'Hadoop/Spark-era cluster'. Avoid 'Kubernetes', 'cloud-native', 'data mesh', 'lakehouse'.",
)
aif["CIN-2016-008"] = dict(
    field="Computer science: distributed computing - semantics-preserving partitioned execution of graph and time-window financial-crime detection scenarios",
    dates="Started February 2016; continues to Q3 2017.",
    people=["Rory McAllister, Chief Architect (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning, MSc statistics)"],
    baseline_facts=[
        "The bank's 46 anti-money-laundering (AML) monitoring scenarios ran weekly on a single relational engine over sampled data, because full 90-day look-backs did not fit in the batch window.",
        "Distributed compute frameworks of 2016 could process 2bn transactions per night, but scenario logic depends on global ordering and cross-account joins that partitioning breaks.",
        "Published work on distributed graph processing addressed static analytics (e.g. connected components), not regulatory scenarios with exact alerting semantics.",
        "A naive translation of 10 scenarios in January 2016 produced alert sets that differed from the legacy engine by 6-14%.",
        "Regulatory model validation required alert-level equivalence or an explained difference for every alert.",
    ],
    advance_facts=[
        "Alert-level equivalence (100% or fully explained) between partitioned execution and the legacy engine across all 46 scenarios.",
        "Nightly 90-day look-back over 2bn transactions within a 4-hour window.",
        "Partition-aware windowing and counterparty-join methods that preserve ordering-dependent semantics.",
    ],
    uncertainties=[
        ("How to preserve ordering-dependent window semantics when events for one account are spread across partitions.",
         "No published method gave exact equivalence for sliding-window aggregations with late events in this framework."),
        ("Whether cross-partition counterparty joins could run within the window at 2bn transactions.",
         "Skewed account activity (a few very active accounts) creates hot partitions with unknown effect on runtime."),
        ("Whether every residual difference could be traced and explained to validation standard.",
         "Some differences could arise from legacy-engine quirks; separating these from translation errors had no standard method."),
    ],
    work_chronology=[
        ("February 2016", "Naive translation of 10 scenarios measured against legacy.", "Alert differences 6-14%."),
        ("April 2016", "Partition-aware windowing with per-account event-time ordering.", "Differences on the 10 scenarios fell to 1.1%."),
        ("June 2016", "Counterparty join with skew handling (salted keys for hot accounts).", "Nightly runtime 5.2 h; above 4 h target."),
        ("August 2016", "Two-stage join with pre-aggregation.", "Runtime 3.6 h."),
        ("October 2016", "Translated 31 of 46 scenarios.", "97.8% alert equivalence overall."),
        ("December 2016", "Difference triage tool tracing each mismatched alert.", "62% of residual differences traced to legacy-engine rounding; remainder open."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: partition-aware windowing and skew-tolerant joins within the 4-hour window.",
        "Open for 2017: remaining 15 scenarios and explanation of all residual differences.",
        "Scenario threshold tuning, alert handling and investigator workflows are excluded.",
    ],
    era_notes="2016: use 'big data', 'distributed compute cluster', 'Hadoop/Spark-style', 'batch window'. Avoid 'graph neural networks', 'cloud data warehouse', 'lakehouse'.",
)
aif["CIN-2016-009"] = dict(
    field="Computer science: computer vision - presentation-attack (liveness) detection for remote identity verification on mobile cameras",
    dates="Started March 2016; continues to Q2 2017.",
    people=["Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional; PhD pattern recognition)",
            "Marek Wieczny, Head of Mobile Engineering (competent professional)"],
    baseline_facts=[
        "Published face liveness methods of 2014-2015 used texture analysis (e.g. local binary patterns) to distinguish skin from print or screen.",
        "Public anti-spoofing benchmarks reported low error rates under controlled lighting, but cross-dataset results degraded sharply.",
        "Cindral's January 2016 test of a texture-only method on 600 attacks in mixed home lighting showed 31% printed-photo attack success.",
        "Challenge-response methods (blink, head turn) defeated static prints but were vulnerable to video replay on a second screen.",
        "Phone front cameras of 2016 had limited dynamic range, making low-light texture cues unreliable.",
    ],
    advance_facts=[
        "Printed-photo and screen-replay attack success below 2% in mixed real-world lighting, with genuine-user rejection under 5%.",
        "A method combining motion challenges and texture cues that is robust across at least 50 handset camera models.",
        "Total check time under 8 seconds on the phone.",
    ],
    uncertainties=[
        ("Whether combining motion-challenge and texture cues would reduce attack success in low light, where each fails separately.",
         "Fusion behaviour under low light had not been published; the cues could fail together."),
        ("How to detect screen replay of a recorded challenge video.",
         "Replay detection depended on screen artefacts (moire, refresh) whose visibility on phone cameras was unknown."),
        ("Whether thresholds could hold across camera models without per-device tuning.",
         "Camera pipelines differ in noise and sharpening, which alter texture statistics."),
    ],
    work_chronology=[
        ("March 2016", "Built red-team attack set: prints, screens, masks.", "2,400 attack attempts across 38 handset models."),
        ("May 2016", "Texture baseline re-measured across lighting levels.", "31% print attack success overall; 47% in low light."),
        ("July 2016", "Added randomised head-motion challenge with optical-flow consistency check.", "Print success fell to 19%."),
        ("September 2016", "Moire and refresh-artefact detector for screen replay.", "Screen replay success 22% to 11%."),
        ("November 2016", "Score-level fusion and per-lighting thresholds.", "Print success 14%; genuine rejection 6.3%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: the combined approach works and halves attack success; screen-replay cues are usable.",
        "Open for 2017: reaching below 2% attack success and below 5% genuine rejection.",
        "Integration of the document-verification vendor and account-opening journey design are excluded.",
    ],
    era_notes="2016: use 'liveness detection', 'presentation attack', 'texture analysis', 'optical flow'. Avoid 'deepfake', 'injection attacks', 'generative' (later threats).",
)
aif["CIN-2016-013"] = dict(
    field="Computer science: mobile security engineering - hardware-backed key binding to biometric authentication across fragmented Android keystore implementations",
    dates="February 2016 to October 2016 (one-off feasibility; completed in-year).",
    people=["Dr Lucia Ferrante, Principal Cryptographer (competent professional)",
            "Marek Wieczny, Head of Mobile Engineering (competent professional)"],
    baseline_facts=[
        "Android added a fingerprint API and hardware-backed keystore key authorisation in late 2015; manufacturers implemented them inconsistently.",
        "Public developer reports described keys silently created in software on some devices, and keys invalidated without warning when new fingerprints were enrolled.",
        "No published characterisation of keystore behaviour across the handset population existed.",
        "Cindral Go's 4m users spanned about 1,100 Android handset models; the top 96 covered 80% of users.",
        "Without reliable binding, a fingerprint unlock could not be used to release payment credentials securely.",
    ],
    advance_facts=[
        "A characterisation of failure behaviour across the 96 most common handset models.",
        "An attestation-and-fallback scheme that detects every identified failure class at runtime.",
        "A reusable design for credential binding that does not depend on manufacturer correctness.",
    ],
    uncertainties=[
        ("Which failure classes existed and whether they could be detected from inside the app.",
         "Behaviour was undocumented and varied by firmware version; only testing could reveal it."),
        ("Whether key attestation, where present, could be trusted to confirm hardware backing.",
         "Attestation chains on early devices were incomplete; reliability was unknown."),
        ("How to fall back safely without degrading security below the passcode path.",
         "The fallback had to preserve security on devices where hardware guarantees failed."),
    ],
    work_chronology=[
        ("February 2016", "Built automated test harness exercising keystore operations.", "Harness ran 140 tests per device in 25 minutes."),
        ("April 2016", "Ran harness on 96 handset models.", "Found five failure classes affecting 17 models."),
        ("June 2016", "Evaluated attestation chains.", "Attestation present on 61 models; unreliable on 9 of those."),
        ("August 2016", "Designed runtime detection and fallback scheme.", "Detected all five classes on the 17 affected models."),
        ("October 2016", "Re-test after firmware updates; codification note written.", "Two new firmware variants detected correctly; project closed."),
    ],
    outcome_and_boundary=[
        "Resolved: failure classes characterised and detectable; the design was codified in October 2016 and fed the OPALINE architecture.",
        "R&D ended in October 2016; building the production feature in the app is excluded.",
        "No further work on this project in 2017.",
    ],
    era_notes="2016: use 'hardware-backed keystore', 'fingerprint API', 'key attestation'. Avoid 'passkeys', 'FIDO2 platform authenticators' (later).",
)
aif["CIN-2016-007"] = dict(
    field="Computer science: computer vision - real-time document detection and legibility assessment on low-memory mobile devices",
    dates="Started May 2016; continues to Q1 2017.",
    people=["Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional; image processing)"],
    baseline_facts=[
        "Image-based cheque clearing became law in the UK in 2016-17, requiring capture images that meet strict legibility standards.",
        "Document-capture methods in 2016 used full-resolution edge detection and perspective correction, needing 300-500 MB of memory.",
        "On 1 GB Android handsets (about 22% of Cindral Go users) these pipelines took over 2 seconds per frame and crashed in 8% of attempts.",
        "MICR-line legibility checks were usually performed server-side after upload, causing re-capture in about 18% of cases.",
        "No published method assessed MICR legibility on-device in real time.",
    ],
    advance_facts=[
        "Real-time capture in under 0.6 seconds on 1 GB handsets.",
        "On-device MICR legibility check agreeing with server-side clearing checks in at least 97% of cases.",
        "Re-capture rate below 5%.",
    ],
    uncertainties=[
        ("Whether low-resolution edge detection could reliably find cheque boundaries on cluttered backgrounds.",
         "Reducing resolution loses edge detail; the accuracy trade-off for cheques was unknown."),
        ("Whether MICR legibility could be predicted from features computable on the device.",
         "Server checks used full-resolution OCR; no lightweight proxy had been validated."),
        ("Whether the cascade could meet latency on the slowest handsets without thermal throttling.",
         "Sustained camera processing triggers throttling unpredictably across devices."),
    ],
    work_chronology=[
        ("May 2016", "Baseline full-resolution pipeline on 1 GB handsets.", "2.3 s per frame; 8% crashes."),
        ("July 2016", "Reduced-resolution edge detection stage.", "Boundary found in 94% of frames at quarter resolution."),
        ("September 2016", "Lightweight MICR legibility proxy from contrast and stroke-width features.", "Agreement with server check 93%."),
        ("November 2016", "Cascade running full-resolution checks only on candidate frames.", "1.1 s capture; 96% first-time acceptance in lab."),
        ("December 2016", "Thermal testing on 8 low-end handsets.", "Throttling after 40 s on 3 models; mitigation open."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: the cascade approach works; capture time halved.",
        "Open for 2017: meeting 0.6 s and raising legibility agreement to 97%.",
        "App screens, customer journey and clearing-system integration are excluded.",
    ],
    era_notes="2016: use 'computer vision', 'edge detection', 'cascade', 'OCR'. Avoid 'on-device neural accelerators', 'transformer OCR'.",
)
aif["CIN-2016-004"] = dict(
    field="Computer science: distributed systems - deterministic smart-contract execution with late and conflicting external (oracle) inputs",
    dates="Started April 2016; continues to mid-2017.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and LODESTONE lead (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Smart-contract platforms of 2016 executed contract code deterministically only when all inputs were already on the ledger.",
        "External events (bills of lading, inspection certificates) entered through 'oracles'; published designs assumed timely, single-source oracle inputs.",
        "In documentary trade, documents routinely arrive days late, out of order or in conflicting versions.",
        "Public incidents in 2016 showed smart-contract logic failing in unexpected states, highlighting the difficulty of exhaustive reasoning about contract behaviour.",
        "Cindral's trade-finance team settled about 9,000 documentary credits a year by manual checking.",
    ],
    advance_facts=[
        "A deterministic event-ordering and dispute-window scheme that gives identical contract outcomes on every node for late, out-of-order and conflicting oracle inputs.",
        "Correct handling of all 18 adversarial timing scenarios defined by the consortium.",
        "A method transferable to other contract types on the LODESTONE ledger.",
    ],
    uncertainties=[
        ("Whether ordering oracle events by ledger time rather than arrival time removes divergence without blocking legitimate late documents.",
         "The trade-off between determinism and timeliness had not been analysed for document-driven contracts."),
        ("How to resolve conflicting versions of the same document deterministically.",
         "No published rule set covered conflicting oracle inputs; candidate rules had to be tested."),
        ("Whether dispute windows could be short enough to be useful.",
         "Window length interacts with consensus finality; the minimum safe value was unknown."),
    ],
    work_chronology=[
        ("April 2016", "Defined 18 adversarial timing scenarios with consortium.", "Scenario set agreed."),
        ("June 2016", "Ledger-time ordering of oracle events.", "11 of 18 scenarios deterministic."),
        ("August 2016", "Dispute windows with deterministic expiry.", "14 of 18 deterministic; window 48 h."),
        ("October 2016", "Version-precedence rules for conflicting documents.", "15 of 18 deterministic."),
        ("December 2016", "Window length reduced with finality-linked expiry.", "Window 6 h; three conflict scenarios still divergent."),
    ],
    outcome_and_boundary=[
        "Resolved in 2016: ordering and dispute windows for late and out-of-order inputs.",
        "Open for 2017: three conflicting-input scenarios.",
        "No production build is planned; legal documentation work is excluded.",
    ],
    era_notes="2016: use 'smart contracts', 'oracles', 'permissioned ledger'. Avoid 'DeFi', 'tokenisation platforms', 'stablecoins'.",
)

build(2016, context, ov, aif)
