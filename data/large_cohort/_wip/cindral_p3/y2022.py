import sys; sys.path.insert(0, "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3")
from cin_common import build

context = (
    "In FY2022 rising Bank Rate widened Cindral Bank Group plc's margins sharply; profit before tax reached about 1.9bn on "
    "turnover of about 5.5bn, with about 25,600 staff. The cost-of-living shock from mid-year changed customer spending and "
    "credit risk. Nadia Verhoeven joined as Group Chief Technology and Data Officer after Dr Ewan Strachan's retirement. "
    "Several programmes closed with codification notes: WATCHTOWER (graph mule detection and drift adaptation), SLIPSTREAM "
    "(active-active ledger), VEILMIST (federated learning) and ECHO (spoof detection). Production model operations and "
    "monitoring after each close are excluded. TRIPWIRE began, aimed at authorised push payment (APP) scams, where customers "
    "are tricked into sending money themselves; these were rising fast and the regulator was signalling mandatory "
    "reimbursement. PORTCULLIS moved from cryptographic inventory to hybrid post-quantum TLS after NIST announced its "
    "selected algorithms in July. ASSAY tested its cash-flow models against inflation. Verhoeven's portfolio office "
    "consolidated small project codes into programme work streams, so fewer projects are claimed. On the claim process, Group "
    "Head of Tax Philippa Rowntree introduced a formal 'R&D boundary sign-off' by the competent professional at each "
    "programme close, recorded in the evidence pack kept by Daniel Osei. The CCM-agreed time-diary sampling method is "
    "unchanged. Kingsmere Partners LLP (Fiona Kerr) prepares narratives and computations, and the annual methodology note "
    "was sent to the CCM."
)

ov = {}
ov["CIN-2019-001"] = (
    "Final year of WATCHTOWER's graph-based mule detection, and the largest project in the claim. By the end of 2021 temporal "
    "message passing on the 40m-node payment graph found 67% of confirmed mules at the fixed investigator alert volume, "
    "refreshing every 15 minutes. Mules increasingly moved money within minutes, so 15-minute batches still missed fast "
    "cash-outs. In 2022 Dr Henrik Saltmarsh's team moved to true streaming updates, processing about 2m new edges an hour "
    "as they arrive, with memory-state compression so that the model's per-node memory fits in the serving cluster. Recall "
    "reached 74% at the same alert volume, and median time from mule payment to alert fell from 11 minutes to 90 seconds. R&D "
    "ended in December 2022 with a boundary sign-off; model operations from 2023 are excluded and the WATCHTOWER programme "
    "closed."
)
ov["CIN-2020-001"] = (
    "ASSAY's explainable cash-flow underwriting in its third year. By the end of 2021 monotonic gradient-boosted models on "
    "open-banking cash-flow features gave stable reason codes, with only 2.6% of near-identical applicants seeing a different "
    "top reason, at Gini 0.59. In 2022 inflation rose to around 10%, and customers' spending on energy and food changed "
    "sharply. The question was whether models trained on 2019-21 cash-flow behaviour would keep their predictive power, or "
    "whether nominal spending features would mislead them. On second-half 2022 applications, Gini fell to 0.53. The team "
    "developed real-terms features (deflated by category-level price indices) and ratios of essential spend to income, "
    "recovering Gini to 0.58 while keeping reason-code stability at 2.8%. Final validation follows in 2023."
)
ov["CIN-2020-006"] = (
    "Final year of SLIPSTREAM's active-active ledger. By the end of 2021 adaptive headroom allocation between the two "
    "regions kept double-spend exposure within the bound in 99.7% of 1,200 partition tests, including joint and pooled "
    "accounts, with 0.15% of genuine payments declined during partitions. In 2022 the team ran full regional failover "
    "drills, not just simulated partitions, and found that failover under load created brief periods in which both regions "
    "believed they owned the same headroom. Fenced headroom leases fixed this. Across 2,000 partition tests and six live "
    "failover drills, exposure stayed within the bound in 99.93% of tests. R&D ended in Q3 2022, and the SLIPSTREAM programme "
    "closed. Account migration is excluded."
)
ov["CIN-2022-002"] = (
    "New TRIPWIRE work stream on detecting, during a mobile banking session, that a customer is being coached by a scammer, "
    "for example being told on the phone what to type and which warnings to ignore. Authorised push payment scams were "
    "growing quickly, and the payment is made by the genuine customer on their own device, so existing fraud models, which "
    "look for someone other than the customer, did not detect it. No published method addressed coached genuine users. In "
    "2022 Dr Anjali Deshpande's team gathered session telemetry (typing cadence, hesitation, navigation, call-in-progress "
    "signals) from 6,400 confirmed scam sessions and 2m genuine sessions, and built an offline classifier reaching AUC 0.81. "
    "Moving it into real-time journeys follows in 2023."
)
ov["CIN-2022-001"] = (
    "New PORTCULLIS work stream on hybrid key exchange for the bank's internal payment TLS connections: combining classical "
    "elliptic-curve key exchange with a post-quantum key-encapsulation mechanism, so that traffic recorded now cannot be "
    "decrypted by a future quantum computer. In July 2022 NIST announced its selected algorithms, with a lattice-based KEM "
    "for key establishment. Payment hardware security modules (HSMs) did not support it, and its larger keys and "
    "ciphertexts increase handshake size. In 2022 the team built software prototypes in the TLS stack with keys held outside "
    "the HSM for test, and measured an 11 ms handshake overhead at payment-gateway volumes. Moving into the HSM follows in 2023. "
    "Led by Dr Lucia Ferrante."
)
ov["CIN-2020-002"] = (
    "Final phase of WATCHTOWER's concept-drift work. By the end of 2021 drift detection raised alarms about 19 days earlier "
    "than label-based monitoring, and adaptation using bias-corrected proxy labels cut recovery after drift from about 9 weeks "
    "to 3 weeks across three replayed episodes. In the first half of 2022 a new real episode occurred: spending patterns "
    "changed as energy prices rose. The method was validated live on it, detecting the drift 15 days before labels and "
    "recovering performance in 2.8 weeks, without loss on under-reported fraud types. R&D ended in Q2 2022 with a codification "
    "note. Operational monitoring is excluded."
)
ov["CIN-2020-003"] = (
    "Final year of ECHO's synthetic-voice spoof detection, and of the ECHO programme. By the end of 2021 one-class training "
    "with spectro-temporal features had cut the miss rate on synthetic-speech attacks from 18% to 7% (11% on attack tools not "
    "seen in training), with 0.9% false rejection. In 2022 newer neural text-to-speech and voice-conversion tools became "
    "widely available. The team added self-supervised speech representations pre-trained on large unlabelled audio, "
    "fine-tuned for spoof detection through the bank's codec chain. The miss rate fell to 2.6% overall and 4.8% on unseen "
    "tools, with false rejection at 0.8%. R&D ended in Q4 2022."
    " Dr Oluwaseun Adeyemi signed the boundary note."
)
ov["CIN-2021-002"] = (
    "Final year of VEILMIST's cross-bank federated learning, and of the VEILMIST programme. In 2021 three partner banks "
    "trained a shared mule-detection model with secure aggregation that tolerates one bank dropping out; with proximal "
    "regularisation the federated model recovered 78% of the performance of a hypothetical centralised model. The banks' "
    "customer bases differ so much that one global model fits none of them well. In 2022 the team developed personalised "
    "federated layers: shared lower layers trained across banks with bank-specific upper layers. The model recovered 90% "
    "of centralised performance, and each bank's own model improved. R&D ended in Q4 2022."
    " Dr Fen Zhou led the final phase with the partners."
)
ov["CIN-2021-001"] = (
    "Final phase of PORTCULLIS's cryptographic inventory discovery. In 2021 a combined pipeline of source analysis, binary "
    "pattern recognition, runtime tracing and mainframe service-call analysis found 88% of 500 seeded uses of public-key "
    "cryptography, with 4% false positives. Most misses were in vendor binaries with obfuscated code and in rarely executed "
    "paths. In 2022 the team added symbolic execution to reach rarely executed paths, and recognition of cryptographic "
    "constants that survives obfuscation. Discovery reached 96% with 1.5% false positives. R&D ended in Q3 2022; the "
    "inventory was handed over and remediation is excluded."
    " Dr Lucia Ferrante signed the boundary note, and the inventory now feeds the hybrid TLS work stream."
)
ov["CIN-2022-003"] = (
    "New TRIPWIRE work stream on detecting remote-access tools that let a scammer control or view a customer's phone during "
    "a banking session. Earlier detection relied on listing installed apps, which recent mobile operating systems no longer "
    "allow. The question was whether a remote-access session could be detected from signals the app can still see, such as "
    "input-event timing, screen-sharing artefacts and touch patterns that look injected. In 2022 the team captured 3,100 "
    "sessions run through 12 remote-access tools and trained a classifier. It detected 79% of remote-access sessions at a "
    "0.2% false-positive rate. Continues into 2023."
    " Dr Anjali Deshpande leads the work, with security input from Dr Lucia Ferrante."
)
ov["CIN-2022-004"] = (
    "One-off project developing statistical tests to detect silent degradation in the bank's production models when labels "
    "arrive late or never. Model risk teams monitored input distributions, which raised many alerts that did not matter. "
    "The team developed tests that weight input shifts by each feature's contribution to model output, and tested them on "
    "40 historic model incidents. They caught 34 of the incidents with a false-alarm rate a third that of the existing "
    "monitors. Completed in-year, with the tests codified for the model risk function. Building monitoring dashboards is "
    "excluded, as is routine model governance."
    " Dr Kofi Mensah-Barlow's Labs team led the work over seven months."
)
ov["CIN-2021-003"] = (
    "Final phase of ASSAY's thin-file fairness work. In 2021 reject inference and cash-flow features reduced the ratio of "
    "error rates between thin-file and thick-file applicants from 2.3 to 1.6. In the first half of 2022 the team tested "
    "constrained training that equalises error rates across file-thickness groups within a risk tolerance, and evaluated it "
    "on applicants approved through a controlled test that provided outcome data for previously declined profiles. The ratio "
    "fell to 1.15, with no increase in default rate. R&D ended in Q2 2022 with a codification note. Credit policy is excluded."
    " Dr Beatrix Hale signed the boundary note, and the constrained-training method passed to the main ASSAY work stream."
)
ov["CIN-2022-012"] = (
    "One-off project analysing how stable device fingerprints are over time, as a signal for account takeover. A fraudster "
    "logging in from a new device is a strong signal, but genuine devices also change fingerprint after software updates, "
    "browser changes and privacy features, causing false alerts. The team measured fingerprint attribute drift across 4m "
    "devices over a year and developed an entropy-weighted similarity that tolerates expected drift. False 'new device' "
    "alerts fell by 46% while detection of confirmed takeovers stayed level. Completed in-year; findings codified."
    " Dr Anjali Deshpande's team led the work over five months. The attribute-drift tables and the similarity method were written into a codification note for the fraud model teams."
)
ov["CIN-2022-005"] = (
    "New project to extract and cross-check data across multi-document mortgage application packs (payslips, bank "
    "statements, valuations, identity documents). Layout-aware transformer models for document understanding had been "
    "published from 2020, but the bank's packs mix scanned and digital documents of 20-40 pages, and the main need is "
    "consistency checks across documents, for example income on payslips against salary credits on statements. In 2022 the "
    "team fine-tuned a layout-aware model and reached 93% field-extraction accuracy. Cross-document consistency checking "
    "follows in 2023."
    " Main error sources were handwritten annotations and low-quality scans of older payslips, which made up about 8% of documents. The work is led by Dr Beatrix Hale's team with Labs support, and mortgage process changes are excluded."
)
ov["CIN-2022-010"] = (
    "One-off early-warning model for customers likely to fall into financial difficulty during the 2022 cost-of-living "
    "shock. Models trained on earlier years assumed stable prices, so rising energy and food costs looked like "
    "discretionary overspending. The team built features describing the share of income going to essentials, deflated by "
    "price indices, and tested them against arrears up to 120 days ahead. AUC rose from 0.74 to 0.81 against the 2021 "
    "approach. Completed in-year and codified. Customer contact strategies and support processes are excluded."
    " Dr Beatrix Hale's team led the work over six months, using 2.1m anonymised current accounts and the price-index deflation method developed for ASSAY."
)
ov["CIN-2021-009"] = (
    "Final phase of Paycast's risk scoring for open-banking variable recurring payments. In 2021, features from mandate "
    "parameters, payment cadence and payee history detected 76% of seeded misuse at a 1% referral rate, on simulated and "
    "early pilot traffic. In the first half of 2022, real pilot traffic from 40 merchants exposed seasonal merchants with "
    "irregular cadence that the model wrongly flagged. Merchant-level cadence models fixed this, raising detection to 83% at "
    "0.8% referral. R&D ended in Q2 2022 with a codification note, and commercial roll-out is excluded."
    " Elspeth Monro led the final phase, and the merchant cadence models were documented for Paycast's risk team."
)
ov["CIN-2022-007"] = (
    "One-off project on safe schema evolution in the bank's event streams, where hundreds of services publish and consume "
    "events. A change to an event's structure can silently break consumers, and existing compatibility checks only covered "
    "syntax, not meaning (for example a field changing units). The team developed semantic contract tests generated from "
    "consumer usage, and replayed 18 months of schema changes. The tests found 27 of 31 known breaking changes, against 9 "
    "for syntactic checks. Completed in-year and codified; contract governance processes are excluded."
    " Rory McAllister led the work with two platform squads. The four missed changes involved implicit ordering assumptions and were recorded as open questions in the codification note."
)
ov["CIN-2022-008"] = (
    "One-off project distilling WATCHTOWER's graph fraud models into smaller models that can be served on CPUs instead of "
    "GPUs, reducing serving cost and latency for real-time use. Distillation of graph models was a new research area, and "
    "graph structure is hard to compress. The team distilled the temporal graph model into a model using precomputed "
    "neighbourhood summaries, keeping 96% of mule-detection recall at a seventh of the inference cost and p99 latency of 22 "
    "ms on CPU. Completed in-year and codified; production deployment is excluded."
    " Dr Henrik Saltmarsh led the work over five months. The main open question at close was how quickly the summaries go stale between refreshes, which was recorded in the codification note."
)
ov["CIN-2022-006"] = (
    "One-off treasury project forecasting liquidity flows as interest rates rose quickly through 2022. Customers moved "
    "deposits to higher-rate accounts and competitors faster than historical models predicted, because the models had "
    "been trained in a decade of near-zero rates. The team built models with rate-differential and customer-segment "
    "features and stress scenarios, and back-tested them on the 2022 outflows. Forecast error on weekly outflows fell from "
    "31% to 12%. Completed in-year and codified for the treasury quant team at Kestle Wharf; operational use is excluded."
    " Rate-sensitivity features by customer segment were the main source of the gain; older savers moved faster than the models had assumed."
)
ov["CIN-2022-013"] = (
    "One-off project to find the root causes of the small number of balance divergences between the new ledger and the "
    "mainframe during account migration shadow runs, where both systems process the same activity in parallel. Divergences "
    "were rare (about 1 in 400,000 accounts) but each needed explanation before an account could move. The team developed "
    "automated divergence tracing across event lineage and classified 96% of divergences automatically into eight cause "
    "classes. Completed in-year and codified; the migration programme itself is excluded. Led by Rory McAllister."
    " The remaining 4% of divergences were investigated manually and fed back into the classifier. The tracing method was recorded in a codification note."
)

aif = {}
aif["CIN-2019-001"] = dict(
    field="Computer science: machine learning - streaming temporal graph neural networks for real-time money-mule detection at bank scale",
    dates="Continuing project (started March 2019). Final phase January-December 2022; R&D ended December 2022.",
    people=["Dr Henrik Saltmarsh, Principal ML Engineer (competent professional; PhD graph algorithms)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research and WATCHTOWER lead (competent professional)",
            "Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2021 result: temporal message passing with causal ordering and calendar-aware time encodings found 67% of confirmed mules at the fixed alert volume (52% in 2020).",
        "Embeddings were refreshed in 15-minute batches on the 40m-node graph.",
        "Median time from a mule's onward payment to an alert was 11 minutes, while 2021 cases showed fast cash-outs completing within 5 minutes.",
        "New edges arrived at about 2m per hour at peak.",
        "Published temporal graph networks with per-node memory had been evaluated on graphs of millions of edges; memory for 40m nodes exceeded the serving cluster.",
        "No published system did true streaming updates of a temporal GNN at this scale.",
    ],
    advance_facts=[
        "Streaming per-edge updates at 2m edges per hour with alerts within 2 minutes of a payment.",
        "Recall of at least 72% at the fixed alert volume.",
        "Per-node memory compressed to fit the serving cluster without accuracy loss.",
    ],
    uncertainties=[
        ("Whether per-node memory could be compressed enough to fit without losing the temporal signal.",
         "Compression effects on temporal memory had not been studied."),
        ("Whether per-edge streaming updates would remain consistent with periodic retraining.",
         "Streaming and batch states can diverge."),
        ("Whether alerting within 2 minutes would add recall, or only speed.",
         "The recall gain from fresher state was unknown."),
    ],
    work_chronology=[
        ("January 2022", "Memory footprint analysis.", "Uncompressed memory 3.1 TB; cluster limit 1 TB."),
        ("March 2022", "Quantised and pruned node memory.", "0.8 TB; recall loss 0.4 points."),
        ("May 2022", "Per-edge streaming update path.", "Updates at 2.3m edges/hour."),
        ("July 2022", "Reconciliation of streaming and retrained states.", "Divergence under 1%."),
        ("September 2022", "Live shadow evaluation.", "Median time to alert 90 s."),
        ("December 2022", "Final evaluation; boundary sign-off and codification.", "Recall 74% at fixed alert volume; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: streaming temporal GNN with 74% recall and 90-second median alerting.",
        "R&D ended in December 2022 with the competent professional's boundary sign-off; WATCHTOWER closed.",
        "Production model operations, retraining and monitoring from 2023 are excluded.",
    ],
    era_notes="2022: use 'temporal graph networks', 'streaming', 'quantisation'. Avoid 'LLM', 'ChatGPT', 'generative AI', 'agents'.",
)
aif["CIN-2020-001"] = dict(
    field="Computer science: machine learning - robustness of explainable cash-flow credit models under inflationary distribution shift",
    dates="Continuing project (started April 2020). FY2022 phase January-December; planned close Q3 2023.",
    people=["Dr Beatrix Hale, Head of Credit Decision Science and ASSAY lead (competent professional; PhD statistics)",
            "Dr Kofi Mensah-Barlow, Head of Applied Research (competent professional)"],
    baseline_facts=[
        "Cindral's 2021 result: monotonic gradient-boosted models with grouped attribution gave reason-code flips of 2.6% between near-identical applicants, at Gini 0.59.",
        "The models were trained on 2019-2021 cash-flow data with stable prices (inflation about 2%).",
        "UK inflation rose to about 10% in 2022, with energy and food prices rising faster.",
        "On H2 2022 applications Gini fell to 0.53 because nominal spending features drifted.",
        "Published credit-model robustness work addressed population drift but not price-level shifts in transaction-derived features.",
    ],
    advance_facts=[
        "Recover Gini to at least 0.57 on H2 2022 applications.",
        "Keep reason-code flips below 3%.",
        "Features that remain valid across price regimes.",
    ],
    uncertainties=[
        ("Whether deflating spending by category-level price indices restores predictive power.",
         "Category mapping is imperfect and prices vary by household."),
        ("Whether ratio features (essentials/income) remain monotonic in risk under inflation.",
         "Monotonic relationships may break as essentials rise for everyone."),
        ("Whether changes would destabilise reason codes.",
         "New features change attributions."),
    ],
    work_chronology=[
        ("February 2022", "Measured performance by spend category.", "Energy and food features drove most of the loss."),
        ("May 2022", "Real-terms features using category price indices.", "Gini 0.56 on simulated inflation."),
        ("August 2022", "Essential-spend-to-income ratios.", "Gini 0.57."),
        ("October 2022", "Monotonicity tests under inflation.", "Two features failed; replaced."),
        ("December 2022", "Evaluation on H2 2022 applications.", "Gini 0.58; flips 2.8%."),
    ],
    outcome_and_boundary=[
        "Resolved in 2022: inflation-robust features recovering Gini to 0.58 with stable reasons.",
        "Open for 2023: final validation on a full economic cycle sample and codification.",
        "Credit policy and lending decisions are excluded.",
    ],
    era_notes="2022: use 'distribution shift', 'monotonic constraints', 'cost-of-living'. Avoid 'transformer credit model' (2023), 'LLM'.",
)
aif["CIN-2020-006"] = dict(
    field="Computer science: distributed data systems - fenced headroom leases for bounded-exposure active-active ledger failover",
    dates="Continuing project (started June 2020). Final phase January-September 2022; R&D ended September 2022.",
    people=["Rory McAllister, Chief Architect, Core Banking and SLIPSTREAM lead (competent professional)"],
    baseline_facts=[
        "Cindral's 2021 result: adaptive headroom allocation between regions kept exposure within bound in 99.7% of 1,200 partition tests, with 0.15% genuine declines.",
        "Tests used injected partitions; full regional failover drills had not been run.",
        "The programme target was 99.9%.",
        "Failover moves traffic in seconds and can overlap with stale allocation state.",
        "Published lease mechanisms assume a single owner per item, not shared headroom.",
    ],
    advance_facts=[
        "Exposure within bound in at least 99.9% of tests, including live failover drills.",
        "No overlapping headroom ownership during failover.",
        "Genuine declines held below 0.2%.",
    ],
    uncertainties=[
        ("Whether failover under load creates overlapping ownership.",
         "Only live drills could show it."),
        ("Whether fenced leases on headroom shares would avoid it without stalling payments.",
         "Lease expiry adds waits during failover."),
        ("How short leases could be without excessive renewal traffic.",
         "Renewal load across 11m balances was unknown."),
    ],
    work_chronology=[
        ("February 2022", "First live failover drill.", "Overlapping ownership on 0.3% of active balances for up to 4 s."),
        ("April 2022", "Fenced headroom leases.", "No overlap in lab."),
        ("May 2022", "Lease length tuning.", "2-second leases; renewal load acceptable."),
        ("July 2022", "2,000 partition tests and six live drills.", "99.93% within bound; declines 0.14%."),
        ("September 2022", "Boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 99.93% within bound through live failovers.",
        "R&D ended in September 2022; SLIPSTREAM closed.",
        "Account migration and infrastructure operations are excluded.",
    ],
    era_notes="2022: use 'active-active', 'leases', 'failover'. Avoid marketing language.",
)
aif["CIN-2022-002"] = dict(
    field="Computer science: machine learning - detecting coached genuine users in mobile banking sessions from behavioural telemetry",
    dates="Started March 2022; continues to Q3 2025.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science and TRIPWIRE lead (competent professional; PhD anomaly detection)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Authorised push payment (APP) scams, in which customers are tricked into sending money, were among the fastest-growing fraud types in 2021-22; the regulator signalled mandatory reimbursement.",
        "Cindral's fraud models (WATCHTOWER) detect unauthorised activity; in an APP scam the genuine customer acts on their own device, so device and behavioural biometrics show the real user.",
        "Cindral's 2022 analysis: WATCHTOWER models flagged 9% of confirmed APP scam payments at the standard alert ratio.",
        "Behavioural biometrics literature (including OPALINE's 2016-18 work) aimed at telling users apart, not at detecting stress or coaching of the same user.",
        "No published method detected real-time coaching from session telemetry.",
        "Warnings shown to all customers were ignored in most scam cases.",
    ],
    advance_facts=[
        "Offline detection of coached sessions with AUC above 0.80 (2022).",
        "Identification of telemetry signals that indicate coaching rather than ordinary hesitation.",
        "Groundwork for in-journey detection before payment confirmation (2023).",
    ],
    uncertainties=[
        ("Whether coaching leaves a measurable signature in typing, hesitation and navigation.",
         "Coaching had not been studied as a behavioural signal."),
        ("Whether genuine stress or unfamiliarity (e.g. first large payment) would be confused with coaching.",
         "Overlap between these states was unknown."),
        ("Whether labels from confirmed scams are reliable enough.",
         "Scam reports arrive late and some are disputed."),
    ],
    work_chronology=[
        ("March 2022", "Telemetry collection design with privacy review.", "38 signals defined."),
        ("May 2022", "Assembled 6,400 confirmed scam sessions and 2m genuine.", "Labelled set built."),
        ("July 2022", "Baseline classifier on session aggregates.", "AUC 0.72."),
        ("September 2022", "Added call-in-progress and copy-paste-of-payee signals.", "AUC 0.78."),
        ("November 2022", "Sequence features of hesitation before warnings.", "AUC 0.81; first-large-payment confusion remained."),
    ],
    outcome_and_boundary=[
        "Resolved in 2022: coaching is detectable offline (AUC 0.81).",
        "Open for 2023: real-time detection inside the payment journey.",
        "Customer warnings, contact strategies and reimbursement processes are excluded.",
    ],
    era_notes="2022: use 'APP scams', 'behavioural telemetry', 'session signals'. Avoid 'LLM', 'ChatGPT', 'generative AI'.",
)
aif["CIN-2022-001"] = dict(
    field="Computer science: applied cryptography - hybrid classical/post-quantum key exchange for high-volume payment TLS",
    dates="Started August 2022; continues to Q3 2025.",
    people=["Dr Lucia Ferrante, Principal Cryptographer and PORTCULLIS lead (competent professional; PhD cryptography)",
            "Elspeth Monro, Payments Technology Director (competent professional)"],
    baseline_facts=[
        "In July 2022 NIST announced its first selected post-quantum algorithms, including a lattice-based key-encapsulation mechanism (CRYSTALS-Kyber) for key establishment; final standards were expected in 2024.",
        "Hybrid key exchange (classical plus post-quantum) had been trialled in browser experiments, not in payment environments.",
        "Payment HSMs used by Cindral had no post-quantum support.",
        "Lattice KEM public keys and ciphertexts are about 1 KB each, enlarging handshakes compared with elliptic-curve exchange.",
        "Cindral's 2021-22 inventory (CIN-2021-001) identified internal payment TLS as the highest-priority use.",
        "Payment gateways handle about 9,000 new TLS handshakes per second at peak.",
    ],
    advance_facts=[
        "Hybrid key exchange in internal payment TLS with handshake overhead under 5 ms (programme target).",
        "Correct interoperation with legacy endpoints.",
        "A path to HSM-held keys.",
    ],
    uncertainties=[
        ("How much handshake latency hybrid exchange adds at payment volumes.",
         "Published measurements were for web traffic."),
        ("Whether larger handshakes would fragment and fail on legacy network equipment.",
         "Middlebox behaviour was unknown."),
        ("How to hold the post-quantum keys securely without HSM support.",
         "No HSM interface existed."),
    ],
    work_chronology=[
        ("August 2022", "Integrated hybrid exchange into test TLS stack.", "Interoperable with updated endpoints."),
        ("September 2022", "Load test at 9,000 handshakes/s.", "Overhead 14 ms p99."),
        ("October 2022", "Legacy-path testing.", "Fragmentation failures on 2 of 31 network paths."),
        ("November 2022", "Handshake message packing and path fixes.", "All paths passed."),
        ("December 2022", "Optimised implementation.", "Overhead 11 ms p99."),
    ],
    outcome_and_boundary=[
        "Resolved in 2022: working hybrid TLS in software at 11 ms overhead.",
        "Open for 2023: HSM-resident keys and reducing overhead below 5 ms.",
        "Production rollout is excluded and will remain so.",
    ],
    era_notes="2022: use 'post-quantum cryptography', 'NIST selection (July 2022)', 'CRYSTALS-Kyber', 'hybrid key exchange'. Avoid 'ML-KEM' and 'FIPS 203' (names from 2023-24).",
)
aif["CIN-2020-002"] = dict(
    field="Computer science: machine learning - live validation of drift detection and proxy-label adaptation for fraud models",
    dates="Continuing project (started May 2020). Final phase January-June 2022; R&D ended June 2022.",
    people=["Dr Anjali Deshpande, Principal Data Scientist, Financial Crime (competent professional)"],
    baseline_facts=[
        "Cindral's 2020 result: combined drift detection 19 days earlier than labels, 2 false alarms in six months.",
        "Cindral's 2021 result: reweighted proxy-label adaptation cut recovery from about 9 weeks to 3 weeks across three replayed episodes.",
        "All validation had been on replayed episodes.",
        "In early 2022 spending shifted as energy prices rose, giving a new live episode.",
        "Under-reported fraud types were a known risk for proxy-label methods.",
    ],
    advance_facts=[
        "Live detection at least 14 days before labels on a new episode.",
        "Recovery within 3 weeks with no loss on under-reported fraud types.",
        "Codified method for WATCHTOWER models.",
    ],
    uncertainties=[
        ("Whether thresholds tuned on replays would hold live.",
         "Live data includes reporting noise absent from replays."),
        ("Whether adaptation would hold on an episode with a different cause.",
         "Energy-driven shifts differ from lockdown."),
        ("Whether under-reported types stayed protected.",
         "Mix may differ in the new episode."),
    ],
    work_chronology=[
        ("January 2022", "Live monitoring running.", "Baseline stable."),
        ("February 2022", "Drift alarm raised on energy-related spend shift.", "15 days before label-based monitoring."),
        ("March 2022", "Proxy-label adaptation.", "Recovery 2.8 weeks."),
        ("May 2022", "Checked on matured labels by fraud type.", "No loss on under-reported types."),
        ("June 2022", "Boundary sign-off and codification.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: live detection 15 days early and recovery in 2.8 weeks.",
        "R&D ended in June 2022.",
        "Operational monitoring is excluded.",
    ],
    era_notes="2022: use 'concept drift', 'proxy labels'. Avoid 'LLM'.",
)
aif["CIN-2020-003"] = dict(
    field="Computer science: speech processing - self-supervised speech representations for synthetic-voice spoof detection on telephony",
    dates="Continuing project (started March 2020). Final phase January-December 2022; R&D ended December 2022.",
    people=["Dr Oluwaseun Adeyemi, Speech Technology Lead and ECHO lead (competent professional; PhD speech signal processing)"],
    baseline_facts=[
        "Cindral's 2021 result: one-class training with spectro-temporal graph features gave a 7% miss rate overall and 11% on unseen attack tools; false rejection 0.9%.",
        "In 2022 newer neural text-to-speech and voice-conversion tools became freely available, producing more natural speech.",
        "Self-supervised speech representations pre-trained on large unlabelled audio (published 2020-21) had improved many speech tasks; their use for spoof detection on telephony was new.",
        "The 2021 public challenge showed such representations helping on clean audio.",
        "The programme target was under 3% miss on the bank's attack corpus.",
    ],
    advance_facts=[
        "Miss rate under 3% overall and under 5% on unseen tools.",
        "False rejection under 1%.",
        "Robustness to 2022-generation synthesis tools.",
    ],
    uncertainties=[
        ("Whether self-supervised representations trained on wideband audio transfer to 8 kHz telephony.",
         "Bandwidth mismatch could remove useful cues."),
        ("Whether fine-tuning would overfit to known tools.",
         "Large models fine-tuned on small spoof sets often overfit."),
        ("Whether inference cost fits the real-time call path.",
         "These models are large."),
    ],
    work_chronology=[
        ("February 2022", "Corpus extended with 2022 tools.", "2021 model miss on new tools 19%."),
        ("April 2022", "Self-supervised front end, downsampled pre-training.", "Miss 5.1%."),
        ("June 2022", "Codec-chain fine-tuning with regularisation.", "Miss 3.4%; unseen 6.2%."),
        ("September 2022", "Fusion with one-class back end.", "Miss 2.6%; unseen 4.8%; false rejection 0.8%."),
        ("November 2022", "Distillation for real-time.", "Latency 140 ms per decision."),
        ("December 2022", "Boundary sign-off and codification.", "R&D closed; ECHO closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 2.6% miss (4.8% unseen) at 0.8% false rejection.",
        "R&D ended in December 2022; ECHO programme closed.",
        "Contact-centre integration and operations are excluded.",
    ],
    era_notes="2022: use 'self-supervised speech representations', 'anti-spoofing', 'neural text-to-speech'. Avoid 'generative AI', 'LLM', 'voice agents'.",
)
aif["CIN-2021-002"] = dict(
    field="Computer science: machine learning - personalised federated learning across banks with heterogeneous customer populations",
    dates="Continuing project (started April 2021). Final phase January-December 2022; R&D ended December 2022.",
    people=["Dr Fen Zhou, Privacy Engineering Lead and VEILMIST lead (competent professional; PhD statistics)",
            "Dr Henrik Saltmarsh, Principal ML Engineer (competent professional)"],
    baseline_facts=[
        "Cindral's 2021 result: three-party federation with secure aggregation tolerant to one dropout; proximal regularisation reached 78% of centralised performance.",
        "Error analysis showed the shared model underperformed most on the partner with a mainly business customer base.",
        "Personalised federated learning (shared base, local heads) was published from 2019-21, evaluated on image and text benchmarks.",
        "Each bank needed its own model to beat its existing in-house model to justify participation.",
        "Secure aggregation had to remain compatible with any personalisation.",
    ],
    advance_facts=[
        "At least 90% of centralised performance.",
        "Each partner's personalised model better than its own in-house model.",
        "Secure aggregation preserved.",
    ],
    uncertainties=[
        ("Which layers to share and which to personalise.",
         "The split depends on data heterogeneity, unknown in advance."),
        ("Whether personalisation would leak information through local heads.",
         "Local heads are not aggregated; leakage via shared layers needed testing."),
        ("Whether gains would hold for the most different partner.",
         "Largest heterogeneity was hardest."),
    ],
    work_chronology=[
        ("February 2022", "Layer-split experiments.", "Best split: shared lower 3 layers."),
        ("April 2022", "Personalised training rounds.", "86%."),
        ("July 2022", "Partner-weighted aggregation.", "89%; business-heavy partner improved most."),
        ("September 2022", "Leakage tests.", "No measurable leakage beyond 2021 levels."),
        ("December 2022", "Final evaluation; sign-off.", "90%; all partners beat in-house models; R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: personalised federation at 90% of centralised performance.",
        "R&D ended in December 2022; VEILMIST closed.",
        "Any operational data-sharing arrangements are excluded.",
    ],
    era_notes="2022: use 'personalised federated learning', 'secure aggregation'. Avoid 'LLM'.",
)
aif["CIN-2021-001"] = dict(
    field="Computer science: security engineering - symbolic-execution and obfuscation-resistant discovery of cryptographic usage",
    dates="Continuing project (started March 2021). Final phase January-September 2022; R&D ended September 2022.",
    people=["Dr Lucia Ferrante, Principal Cryptographer (competent professional)"],
    baseline_facts=[
        "Cindral's 2021 result: combined source, binary, runtime and mainframe analysis found 88% of 500 seeded crypto uses with 4% false positives.",
        "Remaining misses: obfuscated vendor binaries and rarely executed code paths not covered by test traffic.",
        "Symbolic execution tools could reach rare paths but did not scale to large binaries.",
        "Cryptographic constants (e.g. curve parameters) were usually recognisable but obfuscation transformed them.",
        "Target: 95% discovery for the migration plan.",
    ],
    advance_facts=[
        "At least 95% discovery with under 2% false positives.",
        "Rare-path coverage via targeted symbolic execution.",
        "Constant recognition robust to common obfuscations.",
    ],
    uncertainties=[
        ("Whether targeted symbolic execution would scale on vendor binaries.",
         "Path explosion was likely."),
        ("Whether transformed constants could be recognised reliably.",
         "Obfuscation methods vary."),
        ("Whether false positives could be cut while raising recall.",
         "Broader patterns raise false positives."),
    ],
    work_chronology=[
        ("January 2022", "Targeted symbolic execution from crypto-like entry points.", "Reached 63% of missed paths."),
        ("March 2022", "Obfuscation-tolerant constant recognition.", "Discovery 93%."),
        ("May 2022", "Cross-validation of findings between methods.", "False positives 1.5%."),
        ("July 2022", "Final seeded test.", "96%."),
        ("September 2022", "Boundary sign-off; inventory handed over.", "R&D closed."),
    ],
    outcome_and_boundary=[
        "Resolved: 96% discovery with 1.5% false positives.",
        "R&D ended in September 2022.",
        "Remediation and inventory maintenance are excluded.",
    ],
    era_notes="2022: use 'symbolic execution', 'crypto inventory', 'post-quantum migration'. Avoid 'ML-KEM', 'LLM'.",
)
aif["CIN-2022-003"] = dict(
    field="Computer science: mobile security and machine learning - detecting remote-access control of a banking session from in-app telemetry",
    dates="Started April 2022; continues to Q3 2023.",
    people=["Dr Anjali Deshpande, Head of Scam Prevention Science (competent professional)",
            "Dr Lucia Ferrante, Principal Cryptographer (competent professional; security)"],
    baseline_facts=[
        "In many APP scams the scammer persuades the customer to install a remote-access tool and then views or controls the session.",
        "Earlier detection listed installed apps; recent mobile OS versions restrict app-list visibility for privacy.",
        "OPALINE's 2017-19 work detected overlay and accessibility malware from in-sandbox signals (82% detection), but remote-access tools behave differently.",
        "No published method detected remote-access sessions from in-app telemetry alone.",
        "Cindral's 2022 data: about 23% of APP scam cases involved remote access.",
    ],
    advance_facts=[
        "Detect at least 75% of remote-access sessions (2022) at under 0.3% false positives.",
        "Signals that work across OS versions without app-list access.",
        "Generalisation to tools not seen in training (2023).",
    ],
    uncertainties=[
        ("Whether injected input events can be told apart from genuine touches.",
         "Remote tools differ in how they inject input."),
        ("Whether screen-sharing leaves detectable artefacts inside the app.",
         "Artefacts vary by OS and tool."),
        ("Whether accessibility users would be falsely flagged.",
         "Assistive tools use similar mechanisms."),
    ],
    work_chronology=[
        ("April 2022", "Captured 3,100 sessions through 12 remote-access tools.", "Dataset built."),
        ("June 2022", "Input-timing features.", "Detection 61%."),
        ("August 2022", "Screen-capture state and touch-geometry features.", "73%."),
        ("October 2022", "Exclusions for assistive-technology patterns.", "False positives 0.2%."),
        ("December 2022", "Combined classifier.", "79% at 0.2% false positives."),
    ],
    outcome_and_boundary=[
        "Resolved in 2022: 79% detection at 0.2% false positives.",
        "Open for 2023: generalisation to new remote-access tools.",
        "Customer intervention processes are excluded.",
    ],
    era_notes="2022: use 'remote-access tools', 'APP scams', 'telemetry'. Avoid 'LLM', 'generative AI'.",
)

build(2022, context, ov, aif)
