from pel_common import P
FY = 2021

CONTEXT = (
    "Pellucid Networks plc had turnover of £4.78bn in the year to 31 March 2021, down from £5.02bn as roaming revenue "
    "collapsed and handset sales slumped in the pandemic. Profit before tax was £289m, and there were 11,200 staff, "
    "1,780 of them in R&D cost centres. Lockdown moved traffic from city centres to homes and towards the uplink. "
    "Engineering worked remotely, with the Kestlemoor range kept open by a small crew. The government's July 2020 "
    "decision to remove high-risk vendor equipment by 2027 started a RAN swap-out programme, mostly capital roll-out. "
    "It also led Pellucid to start OPENWAVE (Open RAN and virtualised RAN, under Dr Henrik Aalto-Sloane) and, with "
    "Dr Fiona Marchetti, GREENRAN (RAN energy). The board protected the R&D budget. SONAR moved from simulation to "
    "live closed-loop trials, and the first 5G standalone customers were connected in March 2021. CTO Dr Alasdair "
    "Penhaligon (retiring June 2021) and Dr Nadia Sorensen-Lowe lead R&D. Head of Tax David Okonkwo-Reid owns the "
    "claim, R&D Tax Manager Imran Shafiq runs it, and Thornleigh Tax LLP prepares the technical narrative from "
    "remote interviews. While teams worked remotely, work packages were merged into fewer, larger ones, so the claim "
    "covers 257 flagged packages. The cost basis (weekly TimeLog bookings plus the stratified interview sample agreed "
    "with HMRC's CCM) is unchanged. The RDEC rate is 13% for the whole period."
)

ERA = ("Period April 2020 to March 2021. Use: COVID-19 lockdowns and remote working, 3GPP Release 16 (frozen July "
       "2020) including IAB and URLLC enhancements, 5G standalone (first customers March 2021), dynamic spectrum "
       "sharing, O-RAN Alliance specifications (7.2x fronthaul, E2), virtualised RAN, Kubernetes at scale, deep "
       "reinforcement learning, LSTMs, change-point detection, the July 2020 high-risk-vendor removal decision. Avoid "
       "as anachronistic: transformers for time series, large language models, generative AI, foundation models, "
       "Release 17 as complete, the 2022 energy crisis.")

EXTRA = {
    "PEL-2020-001": "Safe exploration bounded to one degree of tilt and 1 dB of power, with automatic rollback, took the policies live on 600 cells in three clusters. The real gain was 7% with no safety breaches, but tilt oscillated at 9% of cluster-border cells.",
    "PEL-2018-001": "The orchestrator was integrated with the standalone core's slice selection. An admission model based on effective bandwidth and traffic forecasts admitted up to 40 mixed-SLA slices with 99.1% of SLA intervals met.",
    "PEL-2019-002": "Lockdown raised daytime FWA traffic by 70% and uplink demand from video calls. A 26 GHz cluster with one donor and four Release 16 IAB nodes showed throughput halving per hop until access and backhaul partitioning cut two-hop loss to 32%.",
    "PEL-2018-003": "CPU pinning with isolated cores for signalling transport and NUMA-aligned NIC queues brought p99 signalling latency at 5 million subscribers from 290 ms to 185 ms. The first standalone customers followed in March 2021.",
    "PEL-2018-002": "Uplink-classifier traffic steering on the standalone core put user-plane functions at 10 edge sites. Separating CPU partitions between UPF and applications kept p99 at 13 ms when the UPF ran hot.",
    "PEL-2016-005": "Handsets anchored on DSS carriers reduced sounding power by 1.8 dB, and user-specific power-control offsets recovered 1.5 dB of it. Massive MIMO design rules were validated in suburban clusters (3.9 times) and codified in December 2020.",
    "PEL-2020-002": "Sharing ratios driven by each cell's NR device share and load, plus two-port reference signals, cut sharing overhead from 13% to 9% and LTE busy-hour loss to 3.1%. Codified January 2021.",
    "PEL-2020-003": "Lockdown pushed forecast error from 14% to 41%. Online change-point detection, regime features and transfer learning for new sites brought it back to 15% overall, and the second lockdown was detected in six days.",
    "PEL-2021-001": "A COTS server with software layer 1 met HARQ deadlines at 20 MHz but missed 4% of them at 100 MHz. Lookaside and early inline FEC accelerators cut misses to 0.08% and exposed OS jitter as the next problem.",
    "PEL-2020-007": "Live KPI streaming and Bayesian calibration of propagation parameters per cluster cut the error in predicting KPI changes for 300 planned changes from 27% to 15%. Transport and core are not yet modelled.",
    "PEL-2021-006": "Coverage-overlap models for 2,000 multi-layer sites identified carriers that could sleep off-peak without losing coverage. Vendor static timers were found to waste 40% of the available sleep opportunity.",
    "PEL-2021-003": "Building on Pellucid's differential-privacy work, mobility indicators were aggregated for public-health analysts with formal guarantees. Daily ward-level indicators kept error under 9% at an epsilon of 1.",
    "PEL-2021-002": "The R&D element was X2 and EN-DC interoperability between the replacement RAN vendor and the incumbent's neighbouring cells and core. Inter-vendor EN-DC addition failures fell from 6% to 0.7% at borders.",
    "PEL-2020-004": "Tuning the TDD pattern and grant-free uplink scheduling removed the jitter that held reliability at 99.9%. A lab cell reached 99.99% within 1 ms one-way.",
    "PEL-2019-005": "Conditional handover between the port's slice cells and public cells removed control interruptions at the quay ends, and the 99.99% design was codified. Closed December 2020.",
    "PEL-2021-007": "Multi-cluster lifecycle management of containerised network functions with SR-IOV and multiple interfaces was prototyped across three data centres. In-service upgrades of data-plane functions still dropped packets.",
    "PEL-2020-006": "Pruning and quantisation halved GPU use per camera stream with under 1% accuracy loss, allowing eight streams per GPU on the shared edge hosts. Closed September 2020; camera deployment excluded.",
    "PEL-2021-005": "Alternative TDD patterns and uplink-weighted scheduling were studied for residential cells, under the frame-alignment constraints with neighbouring operators. Uplink median rose 22% in trials without breaking synchronisation.",
    "PEL-2021-004": "Alarm-to-fault models trained on five years of trouble tickets reached 64% top-1 diagnostic accuracy, supporting remote operations while field teams were restricted.",
    "PEL-2020-008": "Lab results on Release 16 integrated access and backhaul routing and resource partitioning were handed to the HOMEWAVE programme, and the study closed in August 2020 with a written design note.",
}

AIF = {}

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - safe reinforcement learning transferred from simulation to a live cellular network for tilt and power optimisation",
    dates="Prove phase continuing from FY2020; first live closed-loop actions June 2020; continues into FY2022.",
    people=[P("SC", FY), P("KAB", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's actor-critic policies with action masking achieved a 12% coverage and capacity gain in a simulator of 600 cells calibrated to 4 dB RMS received-power error.",
        "Off-policy replay on historical network states predicted only a 5% gain, so the simulation-to-reality gap was large and unexplained.",
        "No published work had run deep RL closed-loop on antenna tilt and power in a live national network. Academic safe-RL methods (constrained policy optimisation, shielding) had been shown only on benchmark tasks.",
        "Vendor SON tools remained rule-based, with one parameter at a time.",
        "COVID-19 lockdown in March 2020 shifted traffic to residential areas, so the traffic maps used to train the policies were suddenly unrepresentative.",
        "Pellucid's operations rules prohibit changes that drop accessibility or retainability KPIs beyond tight bounds.",
    ],
    advance=[
        "Closed-loop RL on at least 600 live cells with zero KPI-breaching actions left in place.",
        "A real gain of at least 7% on the combined coverage and capacity objective, narrowing the simulation-to-reality gap.",
        "A method to adapt policies quickly when traffic regimes change.",
    ],
    unc=[
        ("How to explore safely on a live network so that learning continues without causing coverage holes.",
         "Safe-exploration methods from the literature had not been used on coupled multi-cell radio problems. The size of safe action bounds that still allow learning could only be found experimentally."),
        ("Why simulated gains did not transfer, and whether live feedback can correct the simulator.",
         "The gap could come from propagation, traffic or interference modelling errors. Separating them required live experiments."),
        ("Whether policies stay valid after a sudden traffic regime change such as lockdown.",
         "Robustness of RL policies to non-stationary traffic was an open research question."),
        ("How independently optimised clusters interact at their borders.",
         "Neighbouring agents change each other's environment, and the stability of such coupled loops was unknown."),
    ],
    chron=[
        ("April 2020", "Retraining with domain randomisation over pre- and post-lockdown traffic maps", "Simulated gain fell to 10% but became robust across traffic regimes"),
        ("June 2020", "First live closed loop on 150 cells, actions bounded to 1 degree tilt and 1 dB power, with automatic rollback", "4% real gain; 2 rollbacks, no breaches"),
        ("August 2020", "Residual model learned from live feedback to correct the simulator", "6% real gain on 150 cells; gap to simulation halved"),
        ("October 2020", "Extended to 600 cells in three clusters", "7% real gain"),
        ("December 2020", "Analysis of cluster borders", "Tilt oscillation at 9% of border cells, where neighbouring agents undo each other's changes"),
        ("February 2021", "Second lockdown period", "Policies held their gain without retraining"),
        ("March 2021", "Review", "Zero safety breaches across the year; 3 rollbacks"),
    ],
    outcome=[
        "Live closed-loop operation was proven on 600 cells with a 7% gain and no lasting KPI breaches.",
        "Border oscillation is the main open problem. Constrained RL with action shielding is planned for FY2022.",
        "The system remains a Prove-phase trial. There was no network-wide operation in this period.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Telecommunications engineering and computer science: admission control and lifecycle automation for many concurrent 5G standalone network slices",
    dates="Prove phase continuing from FY2020 throughout the year; continues into FY2022.",
    people=[P("TK", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's end-to-end slices held p99 latency within 13% of baseline at 95% load, with dynamic radio quotas wasting 9% of resource blocks.",
        "Isolation degraded once more than 12 slices ran concurrently, because nothing controlled admission.",
        "Release 16 (frozen July 2020) added slice-specific features, but admission control for mixed-SLA slices remained implementation-specific.",
        "Published effective-bandwidth admission methods came from ATM and IP networks and had not been validated for slices spanning radio, transport and core.",
        "Slices were provisioned in 45 minutes via the orchestrator on the virtualised core. Integration with the standalone core's slice selection (NSSF) was not done.",
    ],
    advance=[
        "Admission control that supports at least 40 concurrent mixed-SLA slices with 99% of SLA intervals met.",
        "Integration with standalone core slice selection.",
        "Lifecycle automation from request to active slice in under 30 minutes.",
    ],
    unc=[
        ("Whether effective-bandwidth estimates can predict multi-domain slice demand accurately enough for admission.",
         "Slice traffic is bursty and spans domains with different bottlenecks, and no published validation existed."),
        ("Whether traffic forecasts can tighten admission without SLA breaches.",
         "Forecast errors change the risk of overbooking in ways that needed testing."),
        ("How to integrate the orchestrator with standalone core slice selection while keeping consistency during failures.",
         "Early standalone core implementations differed from the specifications, which needed experiment."),
    ],
    chron=[
        ("May 2020", "Integration with standalone core slice selection in the lab", "Slices selectable by S-NSSAI end to end"),
        ("July 2020", "Effective-bandwidth admission model", "25 slices admitted; 99% of SLA intervals met"),
        ("September 2020", "Lifecycle automation", "Provisioning in 28 minutes"),
        ("November 2020", "40-slice stress test", "SLA met in 97.5% of intervals"),
        ("January 2021", "Admission using per-slice traffic forecasts", "99.1% at 40 slices"),
        ("March 2021", "Review", "First standalone customers connected (commercial service excluded)"),
    ],
    outcome=[
        "Admission control and automation targets were met: 40 slices, 99.1% SLA, 28-minute provisioning.",
        "Closed-loop SLA assurance from per-slice telemetry is the FY2022 question.",
        "Commercial slice sales are excluded.",
    ],
)

AIF["PEL-2019-002"] = dict(
    field="Wireless communications engineering: integrated access and backhaul scheduling for millimetre-wave 5G fixed wireless access clusters",
    dates="Prove phase continuing from FY2020 throughout the year; continues into FY2022.",
    people=[P("RT", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's FWA prototypes reached a 262 Mbit/s indoor median at 3.5 GHz with change-triggered beam refinement and guided placement. A window-mounted 26 GHz CPE reached 780 Mbit/s through low-emissivity glazing (25-40 dB loss).",
        "26 GHz coverage per site is short, and running fibre to every 26 GHz node is uneconomic in residential streets.",
        "Release 16 (frozen July 2020) standardised integrated access and backhaul (IAB), letting NR nodes relay over NR. Pre-commercial equipment arrived in mid-2020.",
        "Published IAB results were simulations, which predicted moderate per-hop losses depending on resource partitioning.",
        "Lockdown raised daytime FWA traffic by 70% and made uplink (video calls) much more important than the downlink-heavy design assumed.",
    ],
    advance=[
        "Two-hop IAB at 26 GHz with under 30% throughput loss compared with fibre-fed nodes.",
        "Per-hop latency under 5 ms.",
        "An FWA scheduler that serves daytime uplink demand: median uplink of at least 40 Mbit/s.",
    ],
    unc=[
        ("How to partition 26 GHz resources between access and backhaul to limit multi-hop throughput loss.",
         "The optimal split depends on real traffic and link qualities, which the simulations idealised."),
        ("Whether per-hop latency can be kept low with half-duplex IAB constraints.",
         "Half-duplex timing in real equipment was unmeasured."),
        ("How FWA scheduling should change for residential daytime uplink demand.",
         "The traffic profile was new and had no published reference."),
    ],
    chron=[
        ("April 2020", "Analysis of lockdown traffic on 120 trial homes", "Daytime traffic up 70%; uplink share doubled"),
        ("June 2020", "Lab tests of pre-commercial Release 16 IAB, two hops", "Throughput halves per hop with default partitioning"),
        ("August 2020", "Field cluster: one donor and four IAB nodes at Ashenfield", "Two-hop throughput loss 50%"),
        ("October 2020", "Dynamic access and backhaul partitioning", "Two-hop loss 32%"),
        ("December 2020", "Uplink-weighted FWA scheduling at 3.5 GHz", "Median uplink 38 Mbit/s"),
        ("February 2021", "Latency measurement across hops", "9 ms per hop"),
    ],
    outcome=[
        "Two-hop loss reduced from 50% to 32%, close to the 30% target. Uplink reached 38 Mbit/s against 40.",
        "Per-hop latency (9 ms) is well above target. Multi-hop scheduling continues in FY2022.",
        "Commercial FWA installations are excluded.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - deterministic signalling latency for containerised 5G standalone core at carrier scale",
    dates="Prove phase continuing from FY2020; Prove gate for single-site design February 2021; multi-site work continues into FY2022.",
    people=[P("TK", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's containerised standalone core handled 5 million subscribers, with p99 signalling latency of 290 ms after static CPU management, topology-aware placement and NRF caching. The target was 200 ms.",
        "Remaining spikes occurred when signalling-transport (SCTP) and HTTP/2 threads shared cores with other workloads, and during pod rescheduling.",
        "Kubernetes topology-manager and CPU-manager features reached beta in 2020, but their behaviour under telco signalling loads was unpublished.",
        "Kernel SCTP handling, used on the radio-facing N2 interface, was a known latency source on general-purpose Linux.",
        "No standalone commercial service could start until latency was predictable.",
    ],
    advance=[
        "p99 signalling latency under 200 ms at 5 million subscribers and above, including during rescheduling.",
        "A deployment profile ready for first standalone customers.",
        "Headroom to 7 million subscribers.",
    ],
    unc=[
        ("Whether pinning signalling-transport threads to isolated cores removes kernel-induced latency spikes.",
         "Kernel scheduling interactions in containers were not documented for this workload."),
        ("Whether NUMA-aligned NIC queues plus topology management keep latency stable during rescheduling.",
         "The beta features' behaviour under node churn was unknown."),
        ("Whether the design holds at 7 million subscribers.",
         "Scaling behaviour beyond tested loads could not be extrapolated."),
    ],
    chron=[
        ("April 2020", "Isolated cores for signalling-transport and HTTP/2 threads", "Testing begins"),
        ("June 2020", "5 million subscriber test", "p99 230 ms"),
        ("August 2020", "NUMA-aligned NIC queues with topology manager", "p99 185 ms"),
        ("October 2020", "Rescheduling under load", "p99 195 ms during pod moves"),
        ("December 2020", "7 million subscriber test", "p99 198 ms"),
        ("February 2021", "Prove gate for single-site design", "Passed"),
    ],
    outcome=[
        "The latency target was met at 7 million subscribers.",
        "Active-active operation across sites (shared subscriber data) continues in FY2022.",
        "Commercial standalone service from March 2021 is excluded.",
    ],
)

AIF["PEL-2018-002"] = dict(
    field="Computer science: distributed and real-time systems - user-plane function placement and traffic steering for low-latency 5G standalone edge applications",
    dates="Prove phase continuing from FY2020 throughout the year; continues into FY2022.",
    people=[P("MAF", FY), P("AV", FY), P("TK", FY)],
    baseline=[
        "At the start of the year Pellucid's edge platform shared GPUs among four tenants with 18% latency inflation, and p99 round trip under contention was 16 ms. That ran over 4G local breakout.",
        "5G standalone lets operators place user-plane functions (UPFs) at the edge and steer selected traffic using uplink classifiers or branching points (Release 15/16).",
        "Published results for UPF selection used lab traffic. Co-location of UPFs with applications on shared edge servers was untested.",
        "Ten of 38 regional edge data centres were live.",
        "COVID-19 paused enterprise edge trials, so testing used emulated tenants.",
    ],
    advance=[
        "Edge steering through standalone UPFs adding under 3 ms.",
        "p99 round trip under 12 ms under contention between UPF and applications.",
        "UPF selection policy for 10 edge sites.",
    ],
    unc=[
        ("Whether uplink-classifier steering adds acceptable latency.",
         "Implementation overhead was unknown."),
        ("How UPF and application workloads interfere on shared edge servers.",
         "Interference through CPU caches and NICs depends on traffic mix and had not been measured."),
        ("How to choose UPFs across 10 sites for mobile users.",
         "Selection affects latency and continuity."),
    ],
    chron=[
        ("June 2020", "Uplink-classifier steering on the standalone core in the lab", "Adds 3 ms"),
        ("September 2020", "UPFs placed at 10 edge sites", "p99 14 ms"),
        ("November 2020", "Contention test with UPF saturated", "p99 22 ms"),
        ("January 2021", "CPU partitioning between UPF and applications", "p99 13 ms"),
        ("March 2021", "Selection policy for mobile users", "Interruption on UPF change 60 ms"),
    ],
    outcome=[
        "Steering overhead target met; p99 of 13 ms is just above the 12 ms target.",
        "Latency under contention remains for FY2022.",
        "Edge data-centre roll-out excluded.",
    ],
)

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - sounding robustness of 5G NR massive MIMO alongside dynamic spectrum sharing anchors",
    dates="Final Prove phase April to December 2020; design rules codified and Prove gate passed December 2020; work stream closed.",
    people=[P("PRH", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's SRS multiplexing and hybrid CSI-RS grouping scheme sustained 4.1 times 4T4R capacity at 200 connected users per cell.",
        "Trials in February 2020 noted an unexplained interaction with carriers used for LTE-NR dynamic spectrum sharing (DSS).",
        "Handsets with EN-DC anchors on DSS carriers share uplink power between legs, and their SRS transmission power on 3.4 GHz was not characterised.",
        "Pellucid's earlier work established reciprocity calibration (0.7 degrees over 100 MHz), vertical beam sets and coordinated SSB planning.",
        "Lockdown moved peak traffic into suburban areas, where the design had not been validated.",
    ],
    advance=[
        "Quantify and remove the DSS interaction with SRS-based beamforming.",
        "Validate the design in suburban clusters at 4 times gain or close to it.",
        "Codify the full NR massive MIMO design rules.",
    ],
    unc=[
        ("Why sounding quality drops for users anchored on DSS carriers.",
         "Handset power sharing is vendor-specific and undocumented."),
        ("Whether user-specific power-control offsets can recover the loss without raising interference.",
         "Offsets raise uplink interference at neighbouring cells by an amount that depends on geometry."),
        ("Whether urban-derived grouping and beam designs hold in suburban geometry.",
         "Lower density and different scattering change channel statistics."),
    ],
    chron=[
        ("May 2020", "Measurement campaign on DSS-anchored users", "SRS SNR 1.8 dB lower"),
        ("July 2020", "Root cause in handset uplink power sharing", "Confirmed on 4 chipsets"),
        ("September 2020", "User-specific SRS power-control offsets", "1.5 dB recovered; interference rise under 0.3 dB"),
        ("October 2020", "Suburban cluster validation", "3.9 times capacity"),
        ("December 2020", "Codification and Prove gate", "Passed; closed"),
    ],
    outcome=[
        "The DSS interaction was resolved (1.5 of 1.8 dB recovered), and suburban gain is 3.9 times.",
        "The work stream closed in December 2020. Configuration roll-out is excluded.",
        "Further radio work moves to OPENWAVE and GREENRAN.",
    ],
)

AIF["PEL-2020-002"] = dict(
    field="Wireless communications engineering: spectrum sharing - traffic-aware LTE-NR dynamic spectrum sharing with reduced reference-signal overhead",
    dates="Final Prove phase April 2020 to January 2021; codified January 2021; closed.",
    people=[P("PRH", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's DSS on 1800 MHz had 13% overhead with the vendor's per-millisecond split, and LTE busy-hour throughput fell 11% in a 30-site trial.",
        "MBSFN-based sharing had 14% overhead and caused failures on 2% of legacy devices.",
        "Vendors quoted 5-10% overhead; no published field method set sharing ratios by traffic.",
        "Four-port LTE reference signals consume more resource elements than two-port.",
        "Lockdown changed the NR device share per cell.",
    ],
    advance=[
        "Overhead under 10%.",
        "LTE busy-hour loss of 3% or less.",
        "No legacy device failures.",
    ],
    unc=[
        ("Whether sharing ratios driven by local NR device share and load improve on vendor splits.",
         "Ratio dynamics against traffic were unknown."),
        ("Whether two-port reference signals reduce overhead without hurting LTE MIMO.",
         "Trade-off unmeasured."),
        ("Whether the CRS approach is safe for all legacy devices.",
         "Needed checking across the base."),
    ],
    chron=[
        ("June 2020", "Traffic-aware ratio updated every 10 s", "Overhead 10.5%"),
        ("August 2020", "Two-port LTE reference signals on shared carriers", "Overhead 9%; LTE MIMO rank loss small"),
        ("October 2020", "Busy-hour validation", "LTE loss 3.1%"),
        ("December 2020", "Legacy device check", "No failures"),
        ("January 2021", "Codification", "Closed"),
    ],
    outcome=[
        "Overhead target met; LTE loss 3.1%, essentially at target.",
        "Closed January 2021; roll-out excluded.",
        "No further R&D.",
    ],
)

AIF["PEL-2020-003"] = dict(
    field="Computer science: machine learning - regime-robust recurrent neural network forecasting of cellular traffic for capacity planning",
    dates="Prove phase continuing from FY2020 throughout the year; continues into FY2022.",
    people=[P("KAB", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's LSTM models forecast 12-month per-cell traffic across 18,000 sites with 14% mean error, against 19% for seasonal statistical models.",
        "The models were unstable for new sites with short histories.",
        "Published LSTM traffic forecasting assumed stationary seasonality. Methods for abrupt regime changes were in the change-point detection literature, not combined with deep forecasting.",
        "Lockdown in March 2020 broke all historical patterns overnight.",
        "Capacity planning decisions rely on these forecasts.",
    ],
    advance=[
        "Forecast error back under 15% after a regime shock.",
        "Detection of regime changes within 2 weeks.",
        "New-site error under 20%.",
    ],
    unc=[
        ("How quickly online change-point detection can flag traffic regime changes without false alarms.",
         "Detection delay versus false alarms on noisy per-cell data was unknown."),
        ("Whether regime indicators let one LSTM serve both regimes.",
         "Not established."),
        ("Whether transfer learning from similar clusters fixes new-site instability.",
         "Similarity measures for cells were untested."),
    ],
    chron=[
        ("April 2020", "Lockdown impact", "Error rose to 41%"),
        ("May 2020", "Bayesian online change-point detection", "Detection within 9 days"),
        ("July 2020", "Retraining with regime-indicator features", "21%"),
        ("September 2020", "Transfer learning for new sites", "New-site error 18%"),
        ("December 2020", "Second lockdown", "Detected in 6 days; error 16%"),
        ("February 2021", "Full-network evaluation", "15%"),
    ],
    outcome=[
        "Targets met at 15% overall and 18% for new sites.",
        "Hierarchical reconciliation across 18,000 sites continues in FY2022.",
        "Use in planning decisions is excluded.",
    ],
)

AIF["PEL-2021-001"] = dict(
    field="Telecommunications engineering and computer science: real-time virtualised 5G NR baseband on commodity servers with forward-error-correction acceleration",
    dates="Discover gate July 2020; Prove phase from September 2020, continuing into FY2022.",
    people=[P("YD", FY), P("HAS", FY), P("PRH", FY)],
    baseline=[
        "Virtualised RAN demonstrations in 2019-2020 ran layer 1 and 2 on commodity servers at 20 MHz LTE or NR. Published results did not cover 100 MHz NR carriers.",
        "At 30 kHz subcarrier spacing NR slots are 0.5 ms long, and HARQ processing deadlines leave little time for LDPC decoding.",
        "Software LDPC decoding on 2020 server CPUs could not keep up with 100 MHz carriers. Lookaside accelerators (over PCIe) and inline accelerators were emerging, with unpublished latency.",
        "O-RAN Alliance specifications defined the 7.2x split and interfaces, but not real-time behaviour on general-purpose operating systems.",
        "After the July 2020 high-risk-vendor decision, Pellucid wanted RAN options not tied to integrated vendor hardware.",
    ],
    advance=[
        "Virtualised baseband for 100 MHz NR cells meeting HARQ deadlines with under 0.01% misses.",
        "Cell peak throughput of at least 1.5 Gbit/s.",
        "Quantified acceleration requirements for commodity servers.",
    ],
    unc=[
        ("Whether lookaside FEC acceleration over PCIe meets slot deadlines at 100 MHz.",
         "PCIe round-trip latency under load was not published for this use."),
        ("Whether operating-system jitter on commodity servers can be bounded enough for layer 1.",
         "Jitter sources in Linux under mixed loads are many and workload-specific."),
        ("How to schedule layer 1 threads across cores to meet deadlines under full load.",
         "No reference design existed for 100 MHz."),
    ],
    chron=[
        ("July 2020", "Discover gate", "Requirements"),
        ("September 2020", "Software layer 1 at 20 MHz and 100 MHz", "20 MHz fine; 4% HARQ deadline misses at 100 MHz"),
        ("November 2020", "Lookaside FEC accelerator", "Misses 0.6%; PCIe round trip 140 microseconds"),
        ("January 2021", "Inline accelerator samples", "Misses 0.08%"),
        ("March 2021", "Jitter analysis", "Kernel interrupts identified; misses 0.05%"),
    ],
    outcome=[
        "Misses reduced from 4% to 0.05%; target of 0.01% not met.",
        "Real-time jitter control and full inline FEC continue in FY2022.",
        "No live vRAN sites in this period.",
    ],
)

AIF["PEL-2020-007"] = dict(
    field="Computer science: simulation and machine learning - calibrated network digital twin for predicting the effect of configuration changes",
    dates="Prove phase continuing from FY2020 throughout the year; continues into FY2022.",
    people=[P("AV", FY), P("SC", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid had a prototype digital twin of 200 cells, derived from the SONAR simulator, but its predictions had not been tested against live changes.",
        "The SONAR simulator was calibrated to 4 dB RMS received-power error and 15% throughput error.",
        "Commercial planning tools predicted coverage but not KPI changes (throughput, drops) from configuration changes.",
        "Published network digital twin work was conceptual or small-scale.",
        "COVID traffic changes made historical traffic maps unreliable.",
    ],
    advance=[
        "Predict KPI changes from planned configuration changes with under 15% error.",
        "Continuous calibration from live KPIs.",
        "Scale to more regions.",
    ],
    unc=[
        ("Whether per-cluster Bayesian calibration can reduce prediction error enough.",
         "Parameter identifiability from KPIs was unknown."),
        ("How to model traffic when patterns have just changed.",
         "Historical data no longer represented demand."),
        ("Whether predictions hold for different change types (tilt, power, carrier).",
         "Each affects KPIs differently."),
    ],
    chron=[
        ("May 2020", "Live KPI streaming into the twin", "Built"),
        ("July 2020", "Prediction on 300 planned changes", "27% error"),
        ("September 2020", "Bayesian per-cluster calibration", "19%"),
        ("November 2020", "Traffic model rebuilt from lockdown-era data", "16%"),
        ("February 2021", "Evaluation", "15%"),
    ],
    outcome=[
        "Target reached at 15%.",
        "Adding transport and core in FY2022.",
        "Use by operations excluded.",
    ],
)
