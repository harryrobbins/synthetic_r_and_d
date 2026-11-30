import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "FY2017 was a good year for Cindral Bank Group plc (about 30,900 staff; turnover up modestly). Brexit planning for an "
    "EU entity absorbed management time but is not R&D. Cindral Labs opened its Kestle Wharf outpost in London and the branch "
    "network fell to 520. In R&D, LODESTONE hit its ledger throughput targets, but the consortium's wish to hide amounts and "
    "counterparties led to a zero-knowledge confidential-transfer project that failed and was abandoned in September. OPALINE "
    "behavioural biometrics moved into field trial and its offline payment credentials closed after a staff pilot. Two new "
    "programmes began: LINCHPIN, after the PSD2 regulatory technical standards on strong customer authentication were "
    "finalised in November, and ECHO voice biometrics at the Ellismoor contact centre. Several 2016 one-off projects closed "
    "with codification notes. The claim is owned by Group Head of Tax Moira Duncan. Daniel Osei joined in March as R&D Tax "
    "Manager to own the evidence pack, including each project's technical question register. Kingsmere Partners LLP (Fiona "
    "Kerr) prepares narratives and computations. After a desk review of FY2015-16, the CCM confirmed the staff-time sampling "
    "method in writing in July 2017: weekly time logs in Labs, quarterly stratified 12% time-diary samples elsewhere, and "
    "role exclusions for product owners, UAT testers and release staff."
)

ov = {}
ov["CIN-2016-001"] = (
    "OPALINE's lead work stream moved from the lab into a field trial in 2017. The 2016 lab model reached 4.1% equal error rate "
    "(EER) on 1,200 users with on-device feature extraction under 15 ms, but only on 12 handset models. In a 6,500-user staff and "
    "friendly-customer trial, EER on handset models not seen in training rose to 9%, because screen sizes, touch sampling rates "
    "and sensor noise differ by manufacturer. The team developed device-normalisation layers and per-model calibration learned "
    "from small amounts of unlabelled data, and brought cross-device EER back to 3.8% across 140 handset models. Robustness to "
    "deliberate imitation remains for 2018. Largest project of the year; led by Marek Wieczny and Dr Saoirse Callaghan."
)
ov["CIN-2016-003"] = (
    "LODESTONE's core ledger moved from 420 tps with 2.6-second finality across six WAN nodes (end of 2016) to 1,350 tps in "
    "2017. The year's two problems were throughput and gridlock. Throughput came from request batching combined with pipelined, "
    "parallel signature verification. Gridlock is the situation where no payment can settle individually because each depends "
    "on another arriving first. Existing interbank systems break it with a central operator's queue-management algorithm. The "
    "team developed a deterministic liquidity-saving algorithm that runs identically on every node, so that all nodes reach the "
    "same set of settled payments without an operator. Privacy-segregated channels and node recovery remain for 2018. Dr Lucia "
    "Ferrante leads."
)
ov["CIN-2017-003"] = (
    "New ECHO work stream: text-independent speaker verification of customers on ordinary phone calls to the Ellismoor contact "
    "centre, so that callers can be verified passively while they talk. Published i-vector systems reported low error rates on "
    "clean, wideband research corpora, but performance on 8 kHz, compressed telephony with channel mismatch between mobile, "
    "landline and internet calls was much worse. Using a consented set of 11,000 calls from 3,200 staff and customer "
    "volunteers, the team built i-vector and probabilistic linear discriminant analysis (PLDA) baselines, added channel "
    "compensation and short-utterance scoring, and reached 6.5% EER by year end. Neural speaker embeddings are to be tested in "
    "2018. Led by Dr Oluwaseun Adeyemi."
)
ov["CIN-2016-005"] = (
    "Final year of the exactly-once streaming platform. At the end of 2016 the checkpointed two-phase sink held exactly-once "
    "under node failures at 35,000 events per second, but broker failures still caused about 0.01% duplicated events. In 2017 "
    "the team developed an offset-reconciliation protocol in which the sink records the broker offsets it has committed, "
    "inside the same transaction as the output, so that recovery can resume from an agreed point. Throughput was raised to "
    "60,000 events per second by partitioning the transaction coordinator. After 1,000 injected node and broker failures with "
    "no loss or duplication, R&D ended in Q2 2017. Onboarding further sources and operations are excluded."
)
ov["CIN-2017-001"] = (
    "LODESTONE project that tried to make transfers on the consortium ledger confidential: hiding amounts and counterparties "
    "from other banks while giving regulators view keys. It used zero-knowledge succinct proofs (zk-SNARKs), which in 2017 had "
    "only recently been shown in a public cryptocurrency, where proving took tens of seconds or minutes. The hypothesis was that "
    "circuits specialised to the ledger's transfer rules could prove in under 2 seconds. Initial proofs took 40-90 seconds. "
    "Three optimisations (circuit flattening, precomputed fixed-base tables and proof batching) brought the best case to about "
    "22 seconds, still more than ten times too slow. The project was abandoned in September 2017 after about nine months, and "
    "its findings were codified."
)
ov["CIN-2016-006"] = (
    "Final year of the card-not-present deep neural fraud model. In 2016 the model beat the incumbent scorecard by 11% of fraud "
    "value detected at the same false-positive ratio in back-test, but 14 features were computed differently in live systems. "
    "In 2017 the team moved it to live shadow scoring alongside the scorecard. The work dealt with batch/live feature skew, "
    "which cut live performance to 4% above the scorecard at first, and with fraud labels that arrive up to 60 days late. "
    "Re-implementing features once for both paths and training with label-maturity weighting recovered a 9% live improvement. "
    "R&D ended in December 2017; the findings seeded the WATCHTOWER programme."
)
ov["CIN-2017-004"] = (
    "New OPALINE work stream to detect screen-overlay and remote-access malware on customers' Android phones from inside the "
    "Cindral Go app sandbox, without elevated permissions. Banking trojans of 2016-17 drew fake login screens over banking apps "
    "or abused accessibility services to read and control the screen. Signature-based detection, the industry baseline, "
    "missed repackaged variants. In 2017 the team built a captured-sample set of 1,900 malware samples. Signature detection "
    "caught 29% of repackaged variants; adding first heuristics for window-focus anomalies raised this to 41% by year end, "
    "with a 0.4% false-positive rate across sessions. Behavioural detection follows in 2018."
    " Marek Wieczny and Dr Lucia Ferrante lead the work, which continues to 2019."
)
ov["CIN-2016-002"] = (
    "Final year of OPALINE's offline payment credentials. At the end of 2016 the key-ladder scheme generated cryptograms in "
    "95 ms and the issuer detected all replays and rollbacks in lab attacks. In 2017 the scheme was tested in a 4,000-user "
    "staff pilot over 14 weeks across 310 handset models, with up to five days and 15 transactions offline. Two unexpected "
    "behaviours appeared: counter resynchronisation failures after OS updates and key loss on some battery-saver modes. Both "
    "were resolved by design changes. Residual replay exposure was bounded to the configured offline limit. R&D ended in Q3 "
    "2017 with the design codified; scheme certification and roll-out are excluded."
)
ov["CIN-2017-002"] = (
    "New LINCHPIN work stream for a real-time transaction risk analysis (TRA) engine. Under PSD2, a payment may be exempt from "
    "strong customer authentication only if the bank's measured fraud rate for that channel stays below reference thresholds. "
    "That requires risk scores that are calibrated, not merely ranked, across card, app and open-banking channels, within "
    "100 ms. Fraud models in 2017 scored one channel at a time and were calibrated offline. The final regulatory technical "
    "standards were only published in November 2017. In 2017 the team built a single-channel engine for card-not-present "
    "payments, measured calibration error (expected calibration error 0.9 percentage points at the exemption band) and "
    "designed the cross-channel approach for 2018."
)
ov["CIN-2016-008"] = (
    "Final year of the AML scenario engine. At the end of 2016, 31 of 46 anti-money-laundering scenarios ran on partitioned "
    "distributed compute within a 3.6-hour nightly window, with 97.8% alert equivalence to the legacy engine. In 2017 the team "
    "translated the remaining 15 scenarios, including the hardest multi-hop counterparty scenarios, and developed a "
    "difference-tracing method that classified every residual mismatch as either a translation error, which was fixed, or "
    "a documented legacy-engine artefact. The work reached 100% explained equivalence over a three-month parallel run, and "
    "R&D ended in Q3 2017. Threshold tuning and investigator workflows are excluded. Led by Rory McAllister."
)
ov["CIN-2017-007"] = (
    "New stand-alone project to resolve about 38m customer records held in 14 legacy systems into single customer entities. "
    "Probabilistic record linkage methods were well known, but pairwise comparison is impossible at this scale, and standard "
    "blocking schemes either missed true matches or produced blocks too large to compare. Names, addresses and dates of birth "
    "were inconsistently formatted across systems. In 2017 the team developed multi-pass blocking with learned blocking keys "
    "and measured recall against a 25,000-pair hand-labelled sample. Recall reached 97.1% with near-linear scaling to the "
    "full data by year end. The target is 99%, which carries into 2018."
    " Dr Kofi Mensah-Barlow's Labs team leads the work."
)
ov["CIN-2016-009"] = (
    "Final year of remote ID liveness verification. At the end of 2016 the combined motion-and-texture check cut printed-photo "
    "attack success from 31% to 14%, with genuine-user rejection of 6.3%. In 2017 the team added a screen-reflection cue "
    "using a brief colour flash from the phone display, and per-camera-model normalisation of texture statistics. In red-team "
    "testing on 3,100 attacks, printed-photo attack success fell to 1.2% and screen-replay success to 1.8%, with genuine "
    "rejection of 4.1%, meeting the targets. R&D ended in Q2 2017; integration into account opening is excluded."
    " The work was led by Dr Saoirse Callaghan, and the per-camera normalisation tables were codified for reuse."
)
ov["CIN-2016-007"] = (
    "Final year of mobile cheque capture on low-end devices. At the end of 2016 the reduced-resolution cascade captured "
    "cheques in 1.1 seconds on 1 GB Android handsets, with 93% agreement between the on-device MICR legibility proxy and "
    "server-side checks. In early 2017 the team reduced frame processing with region-of-interest tracking between frames, "
    "and added a stroke-continuity feature to the legibility proxy. Capture time fell to 0.6 seconds, agreement rose to 97.4%, "
    "and thermal throttling was avoided by duty-cycling the camera. The cascade met its acceptance thresholds and R&D ended "
    "in Q1 2017. Release work is excluded."
    " Marek Wieczny's mobile team led the work, which used a test bench of 22 low-end handsets."
)
ov["CIN-2017-005"] = (
    "New LINCHPIN feasibility project for a consent and token service under the draft financial-grade API (FAPI) security "
    "profile for open banking. Standard OAuth 2.0 servers issue and validate tokens, but open banking requires that when a "
    "customer revokes consent, every resource server stops honouring the token within seconds, at thousands of requests per "
    "second. Token introspection on every call was too slow, while cached tokens could outlive revocation. In 2017 the team "
    "measured both extremes and tested an invalidation-broadcast design, achieving 9-second propagation at 1,000 requests "
    "per second. The target is under 2 seconds at 3,000 requests per second in 2018."
)
ov["CIN-2017-008"] = (
    "New ECHO work stream on natural-language intent recognition for the telephone IVR and the app's chat front door, so that "
    "customers can say what they need in their own words. Recurrent neural networks of 2017 needed many labelled examples per "
    "intent, but the bank's 120 intents were highly unbalanced, and 40 rare intents had fewer than 50 examples each. Transcripts "
    "from telephony speech recognition were also noisy. The team trained word-embedding and recurrent models on 210,000 "
    "labelled utterances and reached 79% overall intent accuracy, with rare-intent recall of 38%. Transfer from general-domain "
    "embeddings follows in 2018."
    " Dr Oluwaseun Adeyemi leads the stream, and noisy transcripts remain an open question."
)
ov["CIN-2017-009"] = (
    "One-off treasury project applying adjoint algorithmic differentiation (AAD) on graphics processors to compute sensitivities "
    "of valuation adjustments to thousands of market inputs in a single pass. AAD on CPUs was established, but on GPUs the "
    "memory needed to record the computation for the reverse pass exceeded device memory for the bank's portfolios. The team "
    "developed checkpointed reverse passes that trade recomputation for memory, and achieved a 40-times speed-up against "
    "finite differences with results matching to six significant figures. Completed in-year; production deployment is "
    "excluded."
    " The work was carried out by the Kestle Wharf quant team with Labs support over seven months. The checkpoint spacing rule, which balances recomputation against memory, was written into a codification note."
)
ov["CIN-2016-004"] = (
    "Final year of LODESTONE's trade-finance escrow work stream. At the end of 2016, 15 of 18 adversarial oracle-timing "
    "scenarios executed deterministically on every node, with a 6-hour dispute window; three scenarios involving conflicting "
    "document versions remained divergent. In 2017 the team developed a version-precedence rule tied to issuer signatures and "
    "ledger timestamps, so that all nodes choose the same version. All 18 scenarios then ran deterministically on the "
    "consortium test network. R&D ended in mid-2017 with a codification note. No production build followed."
    " Dr Lucia Ferrante led the stream. Legal documentation, consortium governance and commercial discussions about a trade-finance service were never part of the claim. The deterministic ordering approach was later reused in the netting ledger's dispute handling."
)
ov["CIN-2017-006"] = (
    "One-off Paycast project on lossless translation between legacy card message formats and newer structured payment "
    "message formats. Many fields have no one-to-one mapping: some legacy fields pack several data elements, and some "
    "structured fields have no legacy equivalent. Round-tripping a message (legacy to structured and back) lost information "
    "in 7% of test messages. The team developed a semantic mapping with reversible encodings for packed fields, and achieved "
    "lossless round-trips on 2.4m sampled messages. Completed in-year; integration into the payment hub is excluded as "
    "routine."
    " Elspeth Monro, Payments Technology Director, led the work. The reversible encodings were documented in a codification note so that future message format versions can be mapped in the same way."
)
ov["CIN-2016-011"] = (
    "Final quarter of the Paycast transit fare aggregation project. At the end of 2016 the deterministic aggregation method "
    "produced matching daily charges for 99.4% of journeys on 14 weeks of pilot data. Residual mismatches came from readers "
    "whose clocks drifted by more than the correction model assumed. In Q1 2017 the team added a per-reader drift model "
    "estimated from overlapping taps, and validated it on a regional transit pilot. Matching rose to 99.97% of journeys. R&D "
    "ended in Q1 2017; commercial roll-out and further operator onboarding are excluded."
    " Elspeth Monro led the work, and the drift model was written up in the codification note."
)
ov["CIN-2017-011"] = (
    "One-off LODESTONE project testing selective disclosure of know-your-customer (KYC) attributes between consortium banks on "
    "the ledger, so that a bank can prove that a customer has been verified without revealing the underlying documents. The "
    "team tested hash-based attribute commitments with per-attribute disclosure. Disclosure worked functionally, but linking "
    "attacks across repeated disclosures re-identified 12% of test customers. Salting reduced this to under 1%, at the cost "
    "of larger records. Completed in-year; the consortium did not proceed to a KYC utility."
    " Dr Lucia Ferrante led the work over five months, using 20,000 synthetic customer profiles. The linking-attack results and the salting trade-off were recorded in a codification note for the consortium."
)

aif = {}
aif["CIN-2016-001"] = dict(
    field="Computer science: pattern recognition and mobile security - cross-device generalisation of on-device behavioural biometric authentication",
    dates="Continuing project (started February 2016). FY2017 phase: field trial January-December 2017; continues into 2018 (attack robustness), planned close 2018.",
    people=["Marek Wieczny, Head of Mobile Engineering and OPALINE lead (competent professional)",
            "Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional; PhD pattern recognition)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)"],
    baseline_facts=[
        "Cindral's own result at the end of 2016: 4.1% equal error rate (EER) on a 1,200-user lab cohort, with on-device feature extraction in 14 ms per gesture and 1.4% added daily battery use, measured on 12 handset models.",
        "Walking sessions were weaker at 5.2% EER; score-level fusion of touch and motion features was the best fusion method found.",
        "Published touch-dynamics work evaluated one or two handset models; no study reported performance on handset models unseen in training.",
        "Touch sampling rates on Android handsets varied from 60 Hz to 240 Hz, and screen sizes and pressure reporting differed by manufacturer, so raw features were not comparable across devices.",
        "Domain-adaptation methods existed in the machine-learning literature but had not been applied to behavioural biometrics on mobile sensors.",
        "Per-device enrolment for every model was impractical: Cindral Go ran on about 1,100 Android and 20 iOS models.",
    ],
    advance_facts=[
        "EER at or below 4.0% on handset models not seen in training, across at least 100 models.",
        "Calibration to a new handset model using only unlabelled data from that model.",
        "Maintain on-device extraction under 15 ms and battery cost under 2% per day.",
        "This extends behavioural biometrics from single-device lab results to fleet-scale operation, which the published state of the art did not show.",
    ],
    uncertainties=[
        ("Whether device-specific differences in touch sampling and sensor noise could be normalised without removing the user-specific signal.",
         "Normalisation risks removing exactly the variation that identifies the user; the balance could only be found experimentally."),
        ("Whether unlabelled data from a new handset model would be enough to calibrate it.",
         "Unsupervised calibration of biometric scores across devices had no published precedent; the amount of data needed was unknown."),
        ("Whether field behaviour (one-handed use, interruptions, cases and screen protectors) would degrade accuracy beyond lab levels.",
         "Lab cohorts did not capture field conditions; their effect on error rates had not been measured at scale."),
    ],
    work_chronology=[
        ("January 2017", "Field trial launched with 6,500 staff and friendly customers on 140 handset models.", "Data from 2.1m sessions by March."),
        ("March 2017", "Measured the 2016 model on unseen handset models.", "EER rose to 9.0% on unseen models (4.3% on the 12 lab models)."),
        ("May 2017", "Tested resampling of touch streams to a common rate and z-score normalisation per model.", "Unseen-model EER 6.8%; normalisation removed some user signal on high-rate devices."),
        ("July 2017", "Device-normalisation layer learned jointly with the user model.", "Unseen-model EER 5.1%."),
        ("September 2017", "Per-model calibration from unlabelled sessions (first 2,000 sessions per model).", "Unseen-model EER 4.2%; 500 sessions insufficient (5.6%)."),
        ("November 2017", "Field-condition features (grip and case detection) added.", "EER 3.8% across 140 models; walking 4.6%."),
        ("December 2017", "Re-measured latency and battery on 20 low-end handsets.", "Extraction 13 ms; battery 1.5% per day."),
    ],
    outcome_and_boundary=[
        "Resolved in 2017: cross-device generalisation, reaching 3.8% EER across 140 handset models with unsupervised per-model calibration.",
        "Open for 2018: resistance to deliberate imitation attacks; a pilot red-team found 12% imitation success.",
        "Trial logistics, customer communications and app interface changes are excluded.",
        "No national roll-out has started; the work remains experimental.",
    ],
    era_notes="2017: use 'behavioural biometrics', 'domain adaptation', 'calibration', 'equal error rate'. Avoid 'federated learning', 'transformer', 'on-device foundation models'.",
)
aif["CIN-2016-003"] = dict(
    field="Computer science: distributed systems - high-throughput BFT consensus and operator-free deterministic gridlock resolution for interbank netting",
    dates="Continuing project (started January 2016). FY2017: throughput phase January-June, gridlock phase May-December; final phase in 2018.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and LODESTONE lead (competent professional; PhD cryptography)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2016 result: 420 tps sustained with 2.6-second finality across six WAN nodes (20-38 ms RTT), using adaptive batching, pipelined rounds and reputation-based leader rotation.",
        "Integer-only netting gave identical net positions on all nodes in 10,000 randomised runs.",
        "Profiling showed signature verification consumed 55% of node CPU at 420 tps; consensus messaging was no longer the only bottleneck.",
        "Published permissioned-ledger results of 2017 reported up to a few thousand tps only on LAN deployments or with relaxed finality.",
        "Existing real-time gross settlement systems break gridlock with a central operator's liquidity-saving algorithm; no published method ran such an algorithm deterministically and independently on every ledger node.",
        "The 2016 corridor simulation (CIN-2016-017) set a target of at least 1,000 tps to support netting cycles under 30 seconds.",
    ],
    advance_facts=[
        "At least 1,000 tps with finality under 3 seconds across six WAN nodes.",
        "A deterministic gridlock-resolution algorithm that every node executes independently and that converges to the same settled set.",
        "Liquidity savings at least 80% of those achieved by a centralised optimiser on the same payment flows.",
    ],
    uncertainties=[
        ("Whether signature verification could be parallelised without breaking the deterministic transaction order.",
         "Parallel verification reorders work; whether ordering could be restored without serial bottlenecks was not known."),
        ("Whether a gridlock-resolution algorithm could be made deterministic given that classical algorithms rely on heuristics and timing.",
         "Centralised algorithms use operator discretion and floating-point optimisation; deterministic, integer-only variants had not been published."),
        ("Whether deterministic resolution would capture enough liquidity saving to be useful.",
         "Restricting the algorithm to deterministic steps may lose much of the optimisation benefit; the size of the loss was unknown."),
        ("Whether running resolution in every netting cycle would fit within the 30-second budget at 1,000+ tps.",
         "Gridlock resolution is combinatorial; runtime at this scale had to be measured."),
    ],
    work_chronology=[
        ("January 2017", "Profiled node CPU at 420 tps.", "Signature verification 55% of CPU; consensus 30%."),
        ("March 2017", "Parallel signature verification with sequence-number reordering.", "780 tps; ordering preserved in all 2,000 test runs."),
        ("May 2017", "Larger adaptive batches combined with parallel verification.", "1,350 tps; finality 2.8 s."),
        ("June 2017", "Implemented a centralised optimiser as reference for liquidity savings.", "Reference saving measured on six months of simulated flows."),
        ("August 2017", "First deterministic gridlock algorithm (greedy, integer-only).", "Converged identically on all nodes; 58% of reference saving."),
        ("October 2017", "Multi-pass deterministic algorithm with ordered queue rotation.", "84% of reference saving; runtime 11 s per cycle at 1,350 tps."),
        ("December 2017", "End-of-year consortium load test.", "1,350 tps, 2.8 s finality, 84% liquidity saving, identical outcomes on all six nodes."),
    ],
    outcome_and_boundary=[
        "Resolved in 2017: 1,350 tps with sub-3-second finality, and deterministic operator-free gridlock resolution achieving 84% of the centralised saving.",
        "Open for 2018: privacy-segregated channels between bank pairs and node recovery without halting the ledger.",
        "The confidential-transfer attempt is a separate project (CIN-2017-001) and its costs are not included here.",
        "Consortium governance, legal and business-case activities are excluded.",
    ],
    era_notes="2017: use 'distributed ledger', 'permissioned blockchain', 'BFT consensus', 'liquidity-saving mechanism'. Avoid 'CBDC', 'DeFi', 'tokenised deposits'.",
)
aif["CIN-2017-003"] = dict(
    field="Computer science: speech processing - text-independent speaker verification on narrow-band compressed telephony",
    dates="Started February 2017; continues into 2018 and 2019 (planned close 2019).",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead and ECHO lead (competent professional; PhD speech signal processing)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "The state of the art for text-independent speaker verification in early 2017 was i-vectors with probabilistic linear discriminant analysis (PLDA) scoring.",
        "Published NIST speaker recognition evaluation results showed strong performance on long, clean utterances, with error rising sharply for utterances under 10 seconds and with channel mismatch.",
        "Commercial voice biometrics deployed by some banks were text-dependent (a fixed passphrase), which interrupts the call; passive verification during free conversation was not established in banking telephony.",
        "Cindral's contact centre receives calls over mobile, landline and internet telephony at 8 kHz with several codecs, producing heavy channel mismatch between enrolment and verification.",
        "Neural speaker embeddings had appeared in research papers in 2016-17 but had not been shown on compressed telephony at scale.",
        "Cindral had no voice data collected for biometrics; a consented collection had to be built.",
    ],
    advance_facts=[
        "Passive, text-independent verification during natural conversation with EER at or below 2% on 8 kHz compressed telephony (programme target, 2019).",
        "2017 interim target: below 7% EER on the bank's own consented call set, including cross-channel trials.",
        "Verification from the first 15 seconds of customer speech.",
    ],
    uncertainties=[
        ("How much i-vector/PLDA performance would degrade on the bank's codecs and channel mixes.",
         "Published results used research corpora; degradation on the specific codec chain had to be measured."),
        ("Whether channel compensation could reduce cross-channel error without needing enrolment on every channel.",
         "Compensation methods were tuned on research data; transfer to banking telephony was unknown."),
        ("Whether reliable scores could be obtained from short, interrupted customer speech segments.",
         "Short-utterance performance was a recognised open problem in the literature."),
    ],
    work_chronology=[
        ("February 2017", "Consent protocol and call collection from staff and volunteer customers.", "11,000 calls from 3,200 speakers by June."),
        ("April 2017", "Speaker diarisation to isolate customer speech from contact-centre colleague speech.", "Diarisation error 7.8%; good enough for experiments."),
        ("June 2017", "Baseline i-vector/PLDA trained on public telephony data.", "EER 11.4% overall; cross-channel 16.0%."),
        ("August 2017", "In-domain PLDA adaptation on the bank's data.", "EER 8.7%."),
        ("October 2017", "Channel compensation (nuisance attribute projection) and codec-aware scoring.", "Cross-channel EER 9.9%; overall 7.3%."),
        ("December 2017", "Short-utterance duration-aware score calibration.", "EER 6.5% on 15-second segments."),
    ],
    outcome_and_boundary=[
        "Resolved in 2017: a working passive baseline at 6.5% EER on the bank's telephony, with cross-channel error reduced.",
        "Open for 2018: reaching the 2% programme target; neural speaker embeddings will be tested.",
        "Contact-centre telephony integration and enrolment journeys are excluded.",
    ],
    era_notes="2017: use 'i-vector', 'PLDA', 'speaker verification', 'channel compensation', 'diarisation'. Avoid 'x-vectors' (late 2017/2018 only), 'deepfake', 'voice cloning', 'transformer'.",
)
aif["CIN-2016-005"] = dict(
    field="Computer science: distributed data systems - exactly-once stateful stream processing with broker-failure recovery",
    dates="Continuing project (started January 2016). Final phase January-June 2017; R&D ended June 2017.",
    people=["Rory McAllister, Chief Architect, Core Banking (competent professional)",
            "Dr Ewan Strachan, Group CTO (competent professional; PhD distributed systems)"],
    baseline_facts=[
        "Cindral's 2016 result: a checkpointed two-phase sink gave exactly-once output under 300 injected node failures at 35,000 events/s.",
        "Unaligned checkpoints cut barrier stalls under uneven streams from 40 s to under 3 s.",
        "Broker failures still produced about 0.01% duplicate events, because the stream engine and the message broker could disagree on committed offsets after a partial failure.",
        "Throughput was limited by a single transaction coordinator, which saturated at about 38,000 events/s.",
        "Exactly-once support in open-source brokers was announced in mid-2017 but was untested and did not cover external sinks.",
        "Peak event rate was forecast at 60,000 events/s by 2018.",
    ],
    advance_facts=[
        "Zero loss and zero duplication under combined node and broker failures.",
        "60,000 events/s sustained with p99 end-to-end latency under 2 seconds.",
        "An offset-reconciliation protocol usable with any transactional external store.",
    ],
    uncertainties=[
        ("How to make broker offsets and sink output commit atomically when they live in different systems.",
         "No published protocol covered this for the bank's broker/sink combination; distributed atomic commit across them had to be designed."),
        ("Whether partitioning the transaction coordinator would preserve exactly-once across partitions.",
         "Partitioned coordinators can split a logical transaction; correctness under failure was not established."),
        ("Whether latency could be kept under 2 seconds with more frequent commits.",
         "Commit frequency trades duplicates against latency; the operating point was unknown."),
    ],
    work_chronology=[
        ("January 2017", "Reproduced broker-failure duplicates under controlled fault injection.", "0.011% duplicates across 200 broker failures."),
        ("February 2017", "Offset-reconciliation protocol writing offsets in the sink transaction.", "Zero duplicates across 300 broker failures at 35,000 events/s."),
        ("March 2017", "Partitioned transaction coordinator (8 partitions).", "Throughput 64,000 events/s; one ordering bug found under failure."),
        ("April 2017", "Fixed cross-partition commit ordering with epoch fencing.", "Bug eliminated in 500 failure runs."),
        ("May 2017", "Final campaign: 1,000 mixed node and broker failures at 60,000 events/s.", "Zero loss, zero duplication; p99 latency 1.6 s."),
        ("June 2017", "Codification note and handover.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: exactly-once end to end, including broker failures, at 60,000 events/s with p99 latency of 1.6 s.",
        "R&D ended in June 2017 when the codification note was signed off.",
        "Onboarding additional source systems, operational monitoring and capacity scaling after June 2017 are excluded as routine.",
    ],
    era_notes="2017: use 'stream processing', 'exactly-once', 'two-phase commit', 'message broker'. Avoid 'Kubernetes', 'cloud-native', 'event mesh', 'data mesh'.",
)
aif["CIN-2017-001"] = dict(
    field="Computer science: applied cryptography - zero-knowledge succinct proofs (zk-SNARKs) for confidential transfers on a permissioned ledger",
    dates="January 2017 to September 2017 (abandoned September 2017).",
    people=["Dr Lucia Ferrante, Principal Cryptographer and LODESTONE lead (competent professional; PhD cryptography, MSc mathematics)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "zk-SNARKs had been deployed in a public cryptocurrency from late 2016, where generating a shielded-transfer proof took tens of seconds to minutes on desktop hardware.",
        "Published proving systems of 2017 required a trusted setup and their proving time scaled with circuit size; general-purpose transfer circuits had millions of constraints.",
        "Permissioned ledgers of the time offered confidentiality only by segregating channels between bank pairs, which prevents multilateral netting over confidential amounts.",
        "The LODESTONE ledger reached 1,350 tps in 2017 (CIN-2016-003); confidential transfers needed proving in under 2 seconds to be usable.",
        "Regulators required view keys so that supervisors could see amounts and parties; no published design combined zk-SNARK transfers with selective regulator access on a permissioned ledger.",
    ],
    advance_facts=[
        "Confidential transfers in which amounts and counterparties are hidden from other banks but validity is proven on-ledger.",
        "Proof generation under 2 seconds on bank-grade servers and verification under 10 ms.",
        "Regulator view keys that reveal transfer details only to the supervisor.",
    ],
    uncertainties=[
        ("Whether circuits specialised to the ledger's simple transfer rules could be made small enough to prove in under 2 seconds.",
         "Proving time for specialised circuits had not been published; the achievable constraint count was unknown."),
        ("Whether precomputation and batching could reduce per-transfer proving cost sufficiently.",
         "The effect of these optimisations on proving time for this circuit class was unknown."),
        ("Whether view keys could be added without enlarging the circuit beyond any gain.",
         "Encrypting to a regulator key inside the proof adds constraints of uncertain size."),
    ],
    work_chronology=[
        ("January 2017", "Hypothesis recorded: specialised transfer circuits can prove in under 2 s. Baseline circuit built.", "1.9m constraints; proof time 40-90 s depending on server."),
        ("March 2017", "Optimisation 1: circuit flattening and removal of general-purpose gadgets.", "1.1m constraints; proof time 31-55 s."),
        ("May 2017", "Optimisation 2: precomputed fixed-base exponentiation tables.", "Proof time 26-41 s."),
        ("June 2017", "Added regulator view-key encryption inside the circuit.", "Constraints rose 18%; proof time 30-47 s."),
        ("July 2017", "Optimisation 3: batching several transfers into one proof.", "Best amortised time about 22 s per transfer; batch latency unacceptable for netting cycles."),
        ("August 2017", "Analysis of the remaining gap against hardware and proving-system roadmaps.", "Gap more than ten times; no published path to close it within the programme's horizon."),
        ("September 2017", "Decision to abandon; codification note written.", "Project closed."),
    ],
    outcome_and_boundary=[
        "Not achieved: the best proving time (about 22 s amortised) was more than ten times the 2-second requirement.",
        "The uncertainty was resolved negatively: with 2017 proving systems, zk-SNARK confidential transfers could not meet interbank netting latency.",
        "The project was abandoned in September 2017; no costs after that date are included.",
        "Knowledge was codified for the consortium, and LODESTONE continued with channel segregation instead.",
    ],
    era_notes="2017: use 'zk-SNARK', 'trusted setup', 'arithmetic circuit', 'constraints', 'proving time'. Avoid 'zk-rollups', 'STARKs in production', 'recursive proofs', 'Layer 2'.",
    hard_negative=(
        "Legitimate failed project (hard negative). Describe the failure honestly and specifically: the hypothesis, the three optimisations "
        "(circuit flattening, precomputed fixed-base tables, proof batching) with their measured results (40-90 s down to about 22 s "
        "amortised against a 2-second target), and the September 2017 decision to abandon after about nine months. Present it as genuine "
        "R&D whose uncertainty was resolved negatively; name Dr Lucia Ferrante as the competent professional. Do not dress up the failure "
        "as a success and do not apologise for it."
    ),
)
aif["CIN-2016-006"] = dict(
    field="Computer science: machine learning - deploying deep neural fraud models under batch/live feature skew and delayed labels",
    dates="Continuing project (started April 2016). FY2017: live shadow scoring January-December; R&D ended December 2017.",
    people=["Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)",
            "Dr Ewan Strachan, Group CTO (competent professional)"],
    baseline_facts=[
        "Cindral's 2016 result: a deep feed-forward network trained stably at 0.08% fraud prevalence using cost-sensitive loss and moderate undersampling.",
        "In time-based back-test it detected 11% more card-not-present fraud value than the incumbent scorecard at the same 1:12 false-positive ratio.",
        "December 2016 analysis found 14 of 120 features computed differently in live systems than in the batch training data.",
        "Fraud labels arrive up to 60 days after the transaction (chargebacks), so recent data is systematically under-labelled.",
        "Published fraud-modelling work reported back-test results; little addressed the gap between back-test and live performance for deep models.",
    ],
    advance_facts=[
        "Live shadow-scoring performance within 3 percentage points of back-test improvement.",
        "A training method that corrects for label delay without discarding the most recent 60 days.",
        "A single feature definition shared by training and live scoring paths.",
    ],
    uncertainties=[
        ("How much of the back-test gain would survive live feature skew.",
         "The sensitivity of deep networks to small feature differences was not known for this data and could only be measured live."),
        ("Whether label-maturity weighting could correct for delayed labels without bias.",
         "Published approaches were for survival models; applicability to deep classifiers was unproven."),
        ("Whether a shared feature definition could meet live latency.",
         "Batch feature logic was not designed for real-time computation."),
    ],
    work_chronology=[
        ("January 2017", "Live shadow scoring started alongside the scorecard.", "Live improvement only 4% against 11% in back-test."),
        ("March 2017", "Traced the gap to the 14 skewed features.", "Skew explained about 5 of the 7 lost points."),
        ("May 2017", "Re-implemented features once for both paths.", "Live improvement 7%; feature latency 18 ms."),
        ("August 2017", "Label-maturity weighting in training.", "Live improvement 9%; no measurable bias on matured labels."),
        ("October 2017", "Retraining cadence tests (weekly vs monthly).", "Monthly sufficient; weekly gave no significant gain."),
        ("December 2017", "Codification note written.", "Findings handed to the new real-time fraud programme."),
    ],
    outcome_and_boundary=[
        "Resolved: live performance of 9% more fraud value detected than the scorecard, within 2 points of back-test.",
        "R&D ended in December 2017; operational use of the model and rule maintenance are excluded.",
        "The findings on skew and label delay form the starting point of the WATCHTOWER programme in 2018.",
    ],
    era_notes="2017: use 'deep neural network', 'shadow scoring', 'feature skew', 'label delay'. Avoid 'feature store' (2018), 'MLOps', 'graph neural network'.",
)
aif["CIN-2017-004"] = dict(
    field="Computer science: mobile security - detection of overlay and accessibility-abuse malware from within an application sandbox",
    dates="Started March 2017; continues into 2018 and 2019 (planned close 2019).",
    people=["Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Dr Lucia Ferrante, Principal Cryptographer (competent professional; security)",
            "Dr Saoirse Callaghan, Behavioural Biometrics Lead (competent professional)"],
    baseline_facts=[
        "Android banking trojans in 2016-17 used screen overlays and accessibility services to capture credentials and control devices.",
        "Industry defence was signature-based scanning of installed packages, which requires knowledge of each sample and misses repackaged variants.",
        "Apps cannot see other apps' processes on recent Android versions without elevated permissions, which a banking app cannot request.",
        "Published academic detectors used system-level traces unavailable to an app in its sandbox.",
        "Cindral's fraud data attributed about 18% of mobile account-takeover cases to overlay or accessibility malware.",
    ],
    advance_facts=[
        "In-sandbox detection of overlay and accessibility abuse catching at least 80% of repackaged variants (programme target).",
        "False-positive rate under 0.05% of sessions.",
        "2017 interim aim: a captured-sample set and first in-sandbox signals above the signature baseline.",
    ],
    uncertainties=[
        ("Which signals observable from inside the sandbox reliably indicate an overlay or accessibility abuse.",
         "The observable signal set had not been mapped; it depends on OS internals that vary by version."),
        ("Whether those signals would separate malware from legitimate overlays (chat heads, accessibility tools) used by genuine customers.",
         "Legitimate apps use the same mechanisms; separability was unknown."),
        ("Whether detection could run continuously without battery or performance impact.",
         "Frequent window-state polling has an unknown cost."),
    ],
    work_chronology=[
        ("March 2017", "Built captured-sample set with a threat-intelligence partner.", "1,900 samples across 23 families."),
        ("May 2017", "Measured signature-based detection on repackaged variants.", "29% detected."),
        ("July 2017", "Mapped in-sandbox observables across 6 OS versions.", "11 candidate signals identified; 4 unavailable on newest OS."),
        ("September 2017", "Window-focus-anomaly heuristics.", "Detection 41% combined with signatures."),
        ("November 2017", "False-positive measurement on 300,000 staff sessions.", "0.4% false-positive rate; legitimate chat-head apps main cause."),
    ],
    outcome_and_boundary=[
        "Resolved in 2017: the observable signal set and a first heuristic layer (41% detection of repackaged variants).",
        "Open for 2018: behavioural detection to reach 80%+, and cutting false positives from 0.4% towards 0.05%.",
        "Fraud-operations handling of detections and app release work are excluded.",
    ],
    era_notes="2017: use 'overlay attacks', 'accessibility service abuse', 'banking trojans', 'heuristics'. Avoid 'on-device ML models', 'remote-access scams' (APP-scam framing is later).",
)
aif["CIN-2016-002"] = dict(
    field="Computer science: applied cryptography - offline host card emulation credentials with bounded replay exposure",
    dates="Continuing project (started March 2016). Staff pilot January-April 2017; design fixes May-August; R&D ended September 2017.",
    people=["Dr Lucia Ferrante, Principal Cryptographer (competent professional)",
            "Marek Wieczny, Head of Mobile Engineering (competent professional)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "Cindral's 2016 result: a key-ladder scheme deriving each limited-use key from its predecessor, with an embedded 16-bit counter.",
        "Cryptogram generation took 95 ms on the lowest-end test handset after background pre-derivation.",
        "Lab attacks: issuer detected all replays on reconnection; clock-rollback attempts detected after binding counters to a keystore-attested monotonic value.",
        "All testing had been on three handset models in the lab; behaviour across the real handset fleet was unknown.",
        "Card scheme guidance still assumed frequent replenishment; no published offline scheme had been field-tested at this duration.",
    ],
    advance_facts=[
        "Offline operation for up to five days and 15 transactions across the handset fleet.",
        "Worst-case replay exposure bounded to the configured offline limit in all observed failure cases.",
        "No counter desynchronisation after OS updates or power management events.",
    ],
    uncertainties=[
        ("Whether the monotonic counter binding would survive OS updates and vendor power-management on real devices.",
         "Vendor keystore behaviour across updates was undocumented."),
        ("Whether resynchronisation after long offline periods could be done without opening a replay window.",
         "Resynchronisation logic interacts with the key ladder in ways that had only been tested in the lab."),
        ("Whether the exposure bound held under combined failure modes seen in the field.",
         "Combined failures were not reproducible in the lab before the pilot."),
    ],
    work_chronology=[
        ("January 2017", "Staff pilot launched: 4,000 users, 310 handset models, 14 weeks.", "61,000 offline transactions recorded."),
        ("March 2017", "Analysis of pilot anomalies.", "Counter desynchronisation after OS updates on 2.1% of devices; key loss in battery-saver mode on 9 models."),
        ("May 2017", "Redesigned resynchronisation using issuer-signed counter checkpoints.", "Desynchronisation eliminated in lab replay of pilot traces."),
        ("June 2017", "Key persistence fix for battery-saver modes.", "Key loss eliminated on the 9 models."),
        ("August 2017", "Second pilot wave of 1,000 users for 6 weeks.", "No desynchronisation; replay exposure stayed within the offline limit in all cases."),
        ("September 2017", "Codification note.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: offline HCE operation with bounded replay exposure across the handset fleet.",
        "R&D ended in September 2017 when the design was codified.",
        "Card scheme certification, issuer host changes and roll-out to customers are excluded.",
    ],
    era_notes="2017: use 'HCE', 'limited-use keys', 'cryptogram', 'tokenisation'. Avoid 'passkeys', 'tap-to-phone'.",
)
aif["CIN-2017-002"] = dict(
    field="Computer science: machine learning and security engineering - calibrated real-time transaction risk scoring for PSD2 exemption thresholds",
    dates="Started June 2017; continues into 2018 and 2019 (planned close 2019).",
    people=["Gareth Llewellyn-Hughes, Head of Open Banking Engineering and LINCHPIN lead (competent professional; CISSP)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional; PhD machine learning)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "PSD2 allows an exemption from strong customer authentication for remote payments only where the provider's fraud rate for that payment type is below reference thresholds (for example 0.13% for transactions up to the lowest value band).",
        "The final regulatory technical standards were published in November 2017, fixing how fraud rates must be measured.",
        "Cindral's fraud models (including the 2016-17 deep network, CIN-2016-006) were optimised for ranking, not calibrated probabilities, and were scored per channel.",
        "Published calibration methods (Platt scaling, isotonic regression) assume stable class balance; fraud rates shift by channel and over time.",
        "Scoring had to happen within 100 ms inside the payment authorisation path.",
    ],
    advance_facts=[
        "Calibrated risk scores whose predicted fraud rate in each exemption band matches observed fraud within 0.05 percentage points, per channel.",
        "One engine across card, app and open-banking channels within 100 ms.",
        "2017 aim: single-channel engine and a measured calibration baseline.",
    ],
    uncertainties=[
        ("Whether calibration could be held stable at the very low rates near the thresholds, where few fraud events are observed.",
         "Calibration error is hard to estimate with rare events; no published method addressed this regime."),
        ("Whether one model could be calibrated across channels with different fraud mixes.",
         "Cross-channel calibration was not covered by published methods."),
        ("Whether calibrated scoring could fit inside 100 ms with the required features.",
         "Calibration layers and cross-channel features add latency of unknown size."),
    ],
    work_chronology=[
        ("June 2017", "Scoping and question register; requirement drafted from consultation texts.", "Calibration target defined."),
        ("August 2017", "Single-channel (card-not-present) engine built on the shadow-scoring features.", "Latency 62 ms p99."),
        ("October 2017", "Measured calibration error at the exemption bands.", "Expected calibration error 0.9 percentage points; far above the 0.05 target."),
        ("November 2017", "Re-scoped to final technical standards.", "Measurement rules updated; per-channel rates confirmed."),
        ("December 2017", "Tested isotonic recalibration with time decay.", "Error 0.4 points; cross-channel design drafted for 2018."),
    ],
    outcome_and_boundary=[
        "Resolved in 2017: a working single-channel engine and a measured calibration gap.",
        "Open for 2018: cross-channel calibration and the 0.05-point target.",
        "Regulatory reporting, policy work and compliance documentation are excluded.",
    ],
    era_notes="2017: use 'PSD2', 'strong customer authentication', 'transaction risk analysis', 'calibration'. Avoid 'open finance', 'VRP', 'APP scams'.",
)
aif["CIN-2016-008"] = dict(
    field="Computer science: distributed computing - alert-level equivalence of partitioned financial-crime detection scenarios",
    dates="Continuing project (started February 2016). Final phase January-September 2017; R&D ended September 2017.",
    people=["Rory McAllister, Chief Architect (competent professional)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2016 result: 31 of 46 AML scenarios translated to partitioned execution with 97.8% alert equivalence.",
        "Partition-aware windowing and two-stage skewed joins ran the nightly 90-day look-back in 3.6 hours.",
        "62% of residual differences were traced to legacy-engine rounding; the rest were unexplained.",
        "The remaining 15 scenarios included multi-hop counterparty patterns needing three-step joins.",
        "Model validation required every differing alert to be fixed or explained.",
    ],
    advance_facts=[
        "100% explained equivalence across all 46 scenarios.",
        "Multi-hop scenarios within the 4-hour window.",
        "A systematic difference-tracing method reusable for future scenario changes.",
    ],
    uncertainties=[
        ("Whether multi-hop joins would fit within the window at 2bn transactions.",
         "Three-step joins multiply intermediate data; scale behaviour was unknown."),
        ("Whether all remaining differences could be attributed.",
         "Some differences had no obvious cause; tracing required new tooling."),
        ("Whether equivalence would hold over a live parallel run with real data changes.",
         "Back-tests do not include late corrections and reprocessing."),
    ],
    work_chronology=[
        ("January 2017", "Translated multi-hop scenarios.", "Runtime 5.4 h with naive three-step joins."),
        ("March 2017", "Bounded-hop join with intermediate pruning.", "Runtime 3.8 h for all 46 scenarios."),
        ("May 2017", "Difference-tracing tool with alert lineage.", "All residual differences classified."),
        ("June 2017", "Fixed 37 translation errors.", "Equivalence 99.6%; remainder documented legacy artefacts."),
        ("July-September 2017", "Three-month parallel run.", "100% explained equivalence; R&D closed September."),
    ],
    outcome_and_boundary=[
        "Resolved: full explained equivalence for 46 scenarios within 3.8 hours.",
        "R&D ended in September 2017.",
        "Threshold tuning, alert handling and investigator workflows are excluded.",
    ],
    era_notes="2017: use 'distributed compute', 'big data', 'batch window'. Avoid 'cloud data platform', 'graph neural networks'.",
)

build(2017, context, ov, aif)
