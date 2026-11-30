from pel_common import P
FY = 2022

CONTEXT = (
    "Pellucid Networks plc had turnover of £4.86bn in the year to 31 March 2022 but a loss before tax of £1.14bn, "
    "with 10,300 staff, 1,610 of them in R&D cost centres. Dr Alasdair Penhaligon retired in June 2021 and Dr Nadia "
    "Sorensen-Lowe became CTO. Anders Kjeldsen became CEO in September 2021 and ran a strategic review. At the "
    "results for this year the group took a £1.42bn non-cash write-down: £640m on the edge-computing estate, whose "
    "38 sites were under 15% utilised; £520m on legacy 3G radio and transmission ahead of 3G switch-off; and £260m "
    "of Corvane goodwill. A restructuring removed about 900 roles, 170 of them in R&D. The Castlebrook site closed in "
    "March 2022, and the EDGE programme ended once its last technical question was answered. R&D was refocused on "
    "network AI (SONAR), Open RAN and virtualised RAN (OPENWAVE), and energy (GREENRAN), and rising wholesale energy "
    "prices late in the year raised GREENRAN's priority. Head of Tax David Okonkwo-Reid owns the claim, R&D Tax "
    "Manager Imran Shafiq runs it, and Thornleigh Tax LLP prepares the technical narrative. The claim covers 250 "
    "flagged work packages, the low point of the decade. The edge estate's running costs and restructuring costs are "
    "not in the claim. The cost basis (weekly TimeLog bookings plus the stratified interview sample agreed with "
    "HMRC's CCM) is unchanged. The RDEC rate is 13%."
)

ERA = ("Period April 2021 to March 2022. Use: Release 16 in networks, Release 17 frozen in March 2022, O-RAN 7.2x "
       "plugfests and multivendor integration, vRAN with inline acceleration, real-time Linux, Kubernetes, constrained "
       "and safe reinforcement learning, graph neural networks, LSTMs, causal discovery, 3G switch-off planning, rising "
       "energy prices from late 2021. Avoid as anachronistic: ChatGPT, generative AI, large language models, "
       "transformer foundation models, agentic AI, network-wide SONAR operation (July 2022), the merged scheme.")

EXTRA = {
    "PEL-2020-001": "Lagrangian constrained policy optimisation and a neighbour-aware action shield cut cluster-border oscillation from 9% of border cells to 0.3%. Scaling to 4,000 live cells gave a 9% gain, though the shield vetoed some beneficial moves.",
    "PEL-2018-003": "Active-active subscriber data across two sites, with session-preserving failover and merge rules for selected fields, cut write conflicts to 0.03% and site failover to 22 s without a re-registration storm.",
    "PEL-2018-001": "Per-slice radio and transport telemetry fed a closed loop that adjusts radio quotas, meeting 99.6% of SLA intervals. Pre-validated templates cut provisioning to 11 minutes, and third-party transport left an assurance gap.",
    "PEL-2021-001": "Production inline FEC cards, a real-time kernel with core isolation and cache partitioning brought HARQ deadline misses to 0.009% at 1.52 Gbit/s cell peak in the lab. Thermal throttling in outdoor cabinets reopened jitter.",
    "PEL-2021-006": "Per-cell 15-minute traffic forecasts drove carrier sleep on 1,200 sites, with coverage overlap and capacity-layer coordination checked first. It saved 6% of RAN energy with accessibility change under 0.05 percentage points.",
    "PEL-2020-003": "Hierarchical reconciliation across cells, sites, regions and the national total made forecasts coherent. Regional error fell to 5.8%, while per-cell models were kept as inputs to the new graph models.",
    "PEL-2022-001": "A graph of about 9,000 transport links was used to train graph-convolutional models with recurrent units and routing features, giving 14% error at four weeks. Error rose to 29% on links re-routed after topology changes.",
    "PEL-2022-002": "Radios from three vendors were integrated with Pellucid's DU over the 7.2x split. Fixing timing-window and compression-bitwidth mismatches gave category A operation with all three; category B beamforming is next.",
    "PEL-2020-007": "Transport queueing and core load models were added to the RAN twin. The error in predicting end-to-end KPI changes fell from 15% (RAN only) to 9% across 410 planned changes.",
    "PEL-2019-002": "Coordinated half-duplex slot patterns across IAB hops cut per-hop latency from 9 ms to 4.6 ms and two-hop throughput loss to 27%. Uplink-aware scheduling raised the FWA median uplink to 44 Mbit/s.",
    "PEL-2021-007": "A make-before-break upgrade sequence with traffic draining over secondary interfaces allowed in-service upgrade of data-plane functions without packet loss. Closed December 2021; platform operation excluded.",
    "PEL-2018-002": "Admission control between UPF and application CPU partitions brought p99 under contention to 11.6 ms, answering the last open question. The programme closed in the restructuring, and later edge work is excluded.",
    "PEL-2021-008": "Detecting conflicts between xApps that act on shared parameters and arbitrating between them stopped direct conflicts in the lab RIC. Indirect conflicts through coupled KPIs remain open.",
    "PEL-2022-006": "Causal discovery on alarm sequences, using network topology as a prior, localised root causes in alarm floods with 58% accuracy against 41% for correlation rules.",
    "PEL-2022-003": "Characterisation of GaN Doherty amplifiers with a partner radio maker found classical predistortion losing linearity above 100 MHz. Efficiency at 200 MHz was 44% against a 50% target.",
    "PEL-2021-004": "Closed-loop remediation of the 20 commonest fault types, with pre-action safety checks, succeeded in 81% of eligible cases. Rollback during concurrent planned works was still unsafe.",
    "PEL-2021-002": "The remaining interoperability issue, ANR between vendors at swap-out borders, was resolved. The project closed in October 2021 after 140 border sites were validated, and the swap-out roll-out itself was excluded.",
    "PEL-2022-005": "Per-slice latency was inferred from cell-level radio counters and transport telemetry without active probes. The first models reached 4 ms error against a 2 ms target.",
    "PEL-2020-004": "A lab cell reached 99.999% reliability within 1 ms by combining duplication with tuned configured-grant uplink. The project closed in November 2021 with design notes.",
    "PEL-2022-004": "Undocumented fallback behaviour of legacy and IoT devices was modelled from network logs to predict which would fail at 3G switch-off. About 140,000 devices at risk were identified.",
}

AIF = {}

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - constrained multi-cell reinforcement learning with action shielding for live radio network optimisation",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023.",
    people=[P("SC", FY), P("KAB", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's RL policies ran closed-loop on 600 live cells in three clusters, with a 7% real gain and no lasting KPI breaches. Bounded actions and automatic rollback kept them safe.",
        "At cluster borders, neighbouring agents undid each other's changes, so tilt oscillated at 9% of border cells.",
        "Constrained RL methods (for example Lagrangian policy optimisation) and shielding had been published for robotics and benchmarks, not for coupled multi-cell radio control.",
        "Pellucid's residual-corrected simulator had halved the simulation-to-reality gap. Policies survived the second lockdown without retraining.",
        "Scaling from 600 to thousands of cells multiplies border interactions and training cost.",
    ],
    advance=[
        "Remove border oscillation (under 1% of border cells) without losing the gain.",
        "Scale closed-loop operation to 4,000 cells with at least 9% gain.",
        "Keep simulated constraint violations under 0.5%.",
    ],
    unc=[
        ("Whether Lagrangian constrained optimisation can keep KPI constraints satisfied during learning across thousands of cells.",
         "Convergence of constrained RL with many coupled constraints was not established, and multiplier tuning is problem-specific."),
        ("How to design a neighbour-aware shield that blocks conflicting moves without blocking too many good ones.",
         "No published shield for radio parameters existed. The right veto rules depend on interference coupling."),
        ("Whether gains hold at 4,000 cells across different city and rural clusters.",
         "Policies trained on urban clusters might not generalise."),
    ],
    chron=[
        ("April 2021", "Lagrangian constrained policy optimisation in simulator", "Simulated constraint violations from 3.1% to 0.4%"),
        ("June 2021", "Neighbour-aware action shield vetoing conflicting moves at borders", "Border oscillation from 9% to 1.2% on 600 cells"),
        ("August 2021", "Extension to 1,500 cells", "8% real gain"),
        ("October 2021", "Training moved to an R&D cluster on a hyperscale cloud tenancy; extension to 4,000 cells", "9% real gain"),
        ("December 2021", "Shield refinement", "Border oscillation 0.3%"),
        ("February 2022", "Analysis of vetoed actions", "Shield blocked 6% of moves that would have helped"),
    ],
    outcome=[
        "Targets met: 9% gain on 4,000 cells, oscillation 0.3%.",
        "The shield's 6% veto of beneficial moves points to a need for true multi-agent coordination across borders, which is the FY2023 question.",
        "Operation of the trial clusters is part of Prove. Network-wide operation was decided for July 2022 and is outside this period.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - geo-redundant active-active subscriber data and session-preserving failover for a cloud-native 5G core",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023.",
    people=[P("TK", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's containerised standalone core met p99 signalling latency under 200 ms at 7 million subscribers on a single site, and first standalone customers were live.",
        "Resilience across sites used active-standby subscriber data (UDR), so failover forced re-registration.",
        "3GPP specifies the UDR interfaces but not its replication. Published multi-master database methods trade consistency for latency.",
        "A site failure with active-standby would trigger re-registration of up to 7 million subscribers.",
        "Merge techniques for conflicting replicated writes (for example conflict-free replicated data types) were known in distributed systems, but not applied to subscriber data with telecom semantics.",
    ],
    advance=[
        "Active-active subscriber data across two sites with conflicting writes under 0.05%.",
        "Site failover under 30 s without a re-registration storm.",
        "Replication lag under 100 ms.",
    ],
    unc=[
        ("Which subscriber data fields can be merged automatically and which need ordering.",
         "Subscriber data fields have different semantics (counters, sets, last-writer values), and a wrong merge would corrupt service. No published mapping of 3GPP subscriber data to merge types existed."),
        ("Whether session context can be replicated fast enough to avoid re-registration.",
         "Session context changes at very high rates. Whether cross-site replication could keep lag under 100 ms at 7 million subscribers was unknown."),
        ("How to prevent overload on the surviving site.",
         "How a surviving site behaves when it suddenly takes all traffic had not been tested for a containerised core, and overload controls were designed for gradual load."),
    ],
    chron=[
        ("May 2021", "Two-site active-active subscriber data with asynchronous multi-master", "Conflicts on 0.2% of writes"),
        ("July 2021", "Site failover test", "7 million re-registrations over 11 minutes; overload"),
        ("September 2021", "Session-preserving failover with replicated context", "96% of subscribers kept sessions"),
        ("November 2021", "Merge rules for selected fields", "Conflicts 0.03%"),
        ("January 2022", "Failover time measurement", "22 s"),
        ("March 2022", "Residual conflict analysis", "Concurrent subscription updates still conflict"),
    ],
    outcome=[
        "Failover and conflict targets met.",
        "The residual conflict class for concurrent subscription updates continues into FY2023.",
        "Commercial operation excluded.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Telecommunications engineering: closed-loop service-level assurance for 5G network slices from per-slice radio and transport telemetry",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023.",
    people=[P("TK", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's orchestrator admitted up to 40 mixed-SLA slices, met 99.1% of SLA intervals, and provisioned slices in 28 minutes on the standalone core.",
        "Assurance was open-loop: violations were found after the fact from reports.",
        "Release 16 added slice-level performance counters in parts of the RAN. Transport telemetry was per-link, not per-slice.",
        "Published closed-loop assurance (ETSI ZSM, TM Forum) was architectural, with no measured results.",
        "Some enterprise slices cross a third-party wholesale fibre network (Northwick Telecom) with no telemetry access.",
    ],
    advance=[
        "Detect per-slice SLA violations within 60 s.",
        "Closed-loop remediation meeting at least 99.5% of SLA intervals.",
        "Provisioning under 15 minutes.",
    ],
    unc=[
        ("Whether per-slice state can be inferred quickly from mixed-granularity counters.",
         "Many radio counters are per cell rather than per slice. Separating slice behaviour from shared counters quickly and accurately enough had not been demonstrated."),
        ("Whether automated quota changes improve SLA without oscillation.",
         "Automatic quota changes alter the load that the next measurement sees. The stability of this loop across many slices could only be found by experiment."),
        ("How to assure segments without telemetry.",
         "Segments run by another operator give no telemetry, and no published method inferred SLA state across an unobservable domain."),
    ],
    chron=[
        ("April 2021", "Per-slice telemetry pipeline from RAN and transport", "Built"),
        ("June 2021", "Closed loop adjusting radio quotas", "99.6% of SLA intervals"),
        ("August 2021", "Violation detection", "45 s"),
        ("October 2021", "Pre-validated templates", "Provisioning 11 minutes"),
        ("December 2021", "Slices crossing third-party transport", "Assurance gap"),
    ],
    outcome=[
        "Targets met within Pellucid's domains.",
        "Multi-domain assurance across third-party transport in FY2023.",
        "Commercial slice operation excluded.",
    ],
)

AIF["PEL-2021-001"] = dict(
    field="Telecommunications engineering and computer science: deterministic real-time execution of virtualised 5G NR baseband on commodity servers",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023 (field sites).",
    people=[P("YD", FY), P("HAS", FY)],
    baseline=[
        "At the start of the year Pellucid's virtualised baseband missed 0.05% of HARQ deadlines at 100 MHz, using lookaside and early inline FEC accelerators. Kernel interrupts were the main jitter source.",
        "The target was under 0.01% misses and 1.5 Gbit/s cell peak.",
        "Production inline FEC accelerator cards became available in 2021.",
        "Real-time Linux (PREEMPT_RT), core isolation and cache allocation technology were known tools, but there was no published recipe for 100 MHz NR layer 1 with co-located workloads.",
        "Outdoor cabinets reach high temperatures, and server thermal behaviour there was unknown.",
    ],
    advance=[
        "HARQ deadline misses under 0.01% at 100 MHz.",
        "Peak of at least 1.5 Gbit/s.",
        "Determinism with co-located monitoring workloads.",
    ],
    unc=[
        ("Whether real-time kernel plus isolation bounds jitter enough.",
         "Jitter comes from interrupts, timers, memory management and power states together. Their combined tail at the microsecond level could only be measured."),
        ("Whether cache partitioning protects layer 1 from co-located workloads.",
         "Cache and memory-bandwidth contention from co-located workloads on layer 1 deadlines was not published for 100 MHz NR."),
        ("Whether thermal throttling breaks determinism in cabinets.",
         "Server thermal management in hot outdoor cabinets was unmeasured, and frequency changes alter execution time unpredictably."),
    ],
    chron=[
        ("April 2021", "Production inline accelerator cards", "Misses 0.02%"),
        ("June 2021", "Real-time kernel, core isolation, IRQ affinity", "0.008% with no co-located load"),
        ("August 2021", "With co-located monitoring workloads", "0.03%"),
        ("October 2021", "Cache allocation partitioning", "0.009%"),
        ("December 2021", "Peak test", "1.52 Gbit/s"),
        ("February 2022", "Outdoor cabinet test", "Thermal throttling raised misses to 0.04%"),
    ],
    outcome=[
        "Lab targets met.",
        "Field thermal determinism continues in FY2023.",
        "No live vRAN sites yet.",
    ],
)

AIF["PEL-2021-006"] = dict(
    field="Electrical and electronic engineering: radio network energy efficiency - traffic-predictive carrier sleep on multi-layer cellular sites",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023.",
    people=[P("FM", FY), P("KAB", FY)],
    baseline=[
        "At the start of the year Pellucid had coverage-overlap models for 2,000 multi-layer sites, identifying carriers that could sleep off-peak without coverage loss.",
        "Vendor carrier-sleep features used static timers and load thresholds that wasted about 40% of the available sleep opportunity.",
        "Published energy-saving studies (3GPP energy-efficiency study items, academic work) mostly used simulation, and few reported live accessibility impact.",
        "Pellucid's LSTM forecasts reached 15% error at 12-month horizons. Short-horizon (15-minute) per-cell forecasting accuracy was unknown.",
        "Energy prices began rising sharply in late 2021.",
    ],
    advance=[
        "At least 5% RAN energy saving on trial sites.",
        "Accessibility change under 0.1 percentage points.",
        "Forecast-driven wake-up before demand rises.",
    ],
    unc=[
        ("Whether 15-minute per-cell forecasts are accurate enough to decide sleep.",
         "Pellucid's forecasting work had targeted 12-month horizons. Accuracy at 15 minutes per cell, where noise dominates, was unknown."),
        ("Whether waking ahead of demand avoids accessibility drops.",
         "Carriers take time to wake, and morning demand ramps differ by cell. The lead time needed to avoid accessibility loss could only be measured live."),
        ("How capacity-layer sleep interacts with coverage layers.",
         "Sleeping a capacity carrier pushes load onto coverage layers. Whether that load then breaks coverage-layer KPIs depends on local traffic and could not be predicted."),
    ],
    chron=[
        ("April 2021", "Programme set up under Dr Marchetti", "Scope"),
        ("June 2021", "15-minute per-cell forecasts", "82% of night intervals correctly classified"),
        ("August 2021", "Predictive sleep on 400 sites", "4.1% saving; accessibility -0.05 points"),
        ("October 2021", "Overlap-aware extension to 1,200 sites", "5.4%"),
        ("December 2021", "Capacity-layer coordination", "6%"),
    ],
    outcome=[
        "6% saving achieved.",
        "Deep sleep of whole radio units in FY2023.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2020-003"] = dict(
    field="Computer science: machine learning and statistics - hierarchically reconciled probabilistic forecasting of cellular traffic across 18,000 sites",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023 (closing June 2022).",
    people=[P("KAB", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's LSTM forecasts had 15% mean error per cell (18% for new sites), with change-point detection flagging regime changes within six days.",
        "Forecasts at cell, site, region and national level were produced separately and did not add up, so planners got conflicting numbers.",
        "Statistical reconciliation methods (for example minimum-trace reconciliation, published 2019) existed but had been applied to retail and tourism series, not to tens of thousands of noisy network series.",
        "Regional planning needs error under about 6%.",
        "Graph-based models were being started for transport.",
    ],
    advance=[
        "Coherent forecasts across all levels.",
        "Regional error of 6% or less.",
        "Reconciliation scalable to 18,000 sites.",
    ],
    unc=[
        ("Whether reconciliation scales to this hierarchy size.",
         "Optimal reconciliation needs an error covariance over tens of thousands of series, which is ill-conditioned. Published applications used hundreds of series."),
        ("Whether reconciliation improves or harms cell-level accuracy.",
         "Reconciliation can pull noisy bottom-level forecasts towards aggregates and can help or harm them. The net effect on network data had not been measured."),
        ("How to treat regime changes in reconciliation.",
         "Published reconciliation assumes stable error structure. The pandemic regime changes broke that assumption."),
    ],
    chron=[
        ("May 2021", "Minimum-trace reconciliation prototype", "Coherent outputs"),
        ("July 2021", "Shrinkage covariance for scale", "Runs for 18,000 sites"),
        ("October 2021", "Regional evaluation", "Regional error 6.4%"),
        ("January 2022", "Regime-aware weighting", "5.8%"),
        ("March 2022", "Cell-level check", "Cell error 15% unchanged"),
    ],
    outcome=[
        "Target met at 5.8%.",
        "Closing in FY2023 as graph and transformer models take over.",
        "Planning use excluded.",
    ],
)

AIF["PEL-2022-001"] = dict(
    field="Computer science: machine learning - spatio-temporal graph neural networks for predicting load on mobile transport network links",
    dates="Discover gate June 2021; Prove phase from August 2021, continuing into FY2023.",
    people=[P("KAB", FY), P("SC", FY), P("MLG", FY)],
    baseline=[
        "Pellucid's per-cell LSTM forecasts (15% error) do not model how traffic routes through the transport network. Link loads were estimated by summing cells along static routes, with about 22% error at four weeks.",
        "Spatio-temporal graph neural networks were published from 2018 to 2021 for road traffic. Applications to telecom transport topologies were rare.",
        "The transport network has about 9,000 links and changes topology as routes are re-engineered, especially after the restructuring.",
        "Published GNNs were transductive: trained on a fixed graph and not tested after topology change.",
        "Capacity upgrades of transport links take months, so four-week forecasts matter.",
    ],
    advance=[
        "Link-load prediction at four weeks with under 15% error.",
        "Use routing information explicitly.",
        "Measure behaviour after topology changes.",
    ],
    unc=[
        ("Whether GNNs over transport topology beat summed per-cell forecasts.",
         "Graph models were proven on road networks, whose dynamics differ from routed packet traffic. Whether they beat summed per-cell forecasts here had not been shown."),
        ("How to encode routing in graph features.",
         "Routes change with traffic engineering. How to represent routing as graph features so the model learns traffic flow, not just topology, had no established answer."),
        ("How models behave after topology change.",
         "Published graph models were trained and tested on a fixed graph. Their behaviour on re-routed or new links was unknown."),
    ],
    chron=[
        ("June 2021", "Discover gate", "Scope"),
        ("August 2021", "Graph of 9,000 links built", "With two years of counters"),
        ("October 2021", "Graph-convolutional model with recurrent units", "17%"),
        ("December 2021", "Routing features", "14%"),
        ("February 2022", "Topology change evaluation", "29% on re-routed links"),
    ],
    outcome=[
        "14% error met for stable topology.",
        "Generalisation after topology change in FY2023.",
        "No planning use.",
    ],
)

AIF["PEL-2022-002"] = dict(
    field="Telecommunications engineering: multivendor interoperability of O-RAN 7.2x fronthaul between radio units and a virtualised distributed unit",
    dates="Discover gate April 2021; Prove phase from June 2021, continuing into FY2023.",
    people=[P("HAS", FY), P("YD", FY), P("PRH", FY)],
    baseline=[
        "O-RAN Alliance fronthaul specifications define the 7.2x split, with control, user, synchronisation and management planes, beamforming categories A and B, and options for block-floating-point compression.",
        "Plugfests from 2019 to 2021 reported timing, compression and management-plane mismatches between vendors. Few results were public.",
        "Pellucid's virtualised DU (OPENWAVE) met real-time targets in the lab with a single radio vendor.",
        "Multivendor operation is required for supply diversity after the high-risk-vendor decision.",
        "No UK operator had published multivendor 7.2x interoperability results.",
    ],
    advance=[
        "Category A interoperability between Pellucid's DU and radios from three vendors.",
        "EVM under 2.5% with mismatched default compression.",
        "Late-packet rate under 0.1%.",
    ],
    unc=[
        ("Why timing windows differ between vendors.",
         "The specifications allow ranges for transmission and reception windows, and vendors chose different defaults that were not documented publicly."),
        ("Whether compression mismatches can be negotiated.",
         "Compression options are optional and implementation-specific. Whether management-plane negotiation could reconcile them without EVM loss was unknown."),
        ("Whether management-plane differences block automation.",
         "Management-plane data models differed in practice, which might prevent automated configuration across vendors."),
    ],
    chron=[
        ("June 2021", "Radio vendor 1", "12% of control-plane packets late"),
        ("August 2021", "Timing-window negotiation over the management plane", "0.1%"),
        ("October 2021", "Radio vendor 2", "Compression bitwidth mismatch; EVM 5.8%"),
        ("December 2021", "Adaptive compression configuration", "EVM 2.1%"),
        ("February 2022", "Radio vendor 3", "Category A working"),
    ],
    outcome=[
        "Category A with three vendors.",
        "Category B beamforming in FY2023.",
        "No live sites.",
    ],
)

AIF["PEL-2020-007"] = dict(
    field="Computer science: simulation and machine learning - multi-domain network digital twin spanning radio, transport and core",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023.",
    people=[P("AV", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's RAN digital twin predicted KPI changes from planned configuration changes with 15% error.",
        "Transport and core were not modelled, so end-to-end effects (for example congestion after re-routing) were missed.",
        "Published digital twin work for networks was small-scale.",
        "Pellucid's new GNN link-load models and core load data were available as inputs.",
        "Planned changes per month run into thousands.",
    ],
    advance=[
        "End-to-end KPI change prediction under 10% error.",
        "Transport queueing and core load models integrated.",
        "Run time compatible with change planning.",
    ],
    unc=[
        ("Whether composing domain models keeps error low.",
         "Errors in radio, transport and core models compound when chained, and how they combine for end-to-end KPIs was unknown."),
        ("Whether queueing models capture transport congestion.",
         "Mobile traffic is bursty, and simple queueing models under-predict congestion. Which model fits Pellucid's transport was untested."),
        ("Whether runs are fast enough.",
         "Predictions must run on thousands of planned changes a month, and the model's cost at network scale was unknown."),
    ],
    chron=[
        ("May 2021", "Transport queueing model", "Integrated"),
        ("August 2021", "Core load model", "Integrated"),
        ("November 2021", "Evaluation on 410 changes", "11%"),
        ("February 2022", "Calibration of transport model", "9%"),
        ("March 2022", "Run time", "14 minutes per change batch"),
    ],
    outcome=[
        "9% error achieved.",
        "Scale to whole network in FY2023.",
        "Operational use excluded.",
    ],
)

AIF["PEL-2019-002"] = dict(
    field="Wireless communications engineering: multi-hop latency and uplink scheduling for millimetre-wave integrated access and backhaul in 5G FWA",
    dates="Prove phase continuing from FY2021 throughout the year; continues into FY2023 (closing October 2022).",
    people=[P("RT", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's 26 GHz IAB cluster had 32% two-hop throughput loss and 9 ms latency per hop. FWA median uplink was 38 Mbit/s.",
        "Release 16 IAB nodes are half-duplex: they cannot transmit and receive at once, so slot patterns on successive hops must be coordinated.",
        "Published coordination schemes were simulated with idealised timing.",
        "Residential uplink demand remained high after lockdowns.",
        "Ofcom had published proposals for 26 GHz licensing.",
    ],
    advance=[
        "Per-hop latency under 5 ms.",
        "Two-hop loss under 30%.",
        "Median uplink of at least 40 Mbit/s.",
    ],
    unc=[
        ("Whether coordinated slot patterns reduce per-hop latency in real equipment.",
         "Half-duplex switching and synchronisation margins in real IAB equipment could defeat coordination schemes designed in simulation."),
        ("Whether coordination raises throughput loss.",
         "Aligning slot patterns across hops reduces scheduling freedom, and its effect on throughput loss could only be measured."),
        ("Whether uplink scheduling changes affect backhaul.",
         "Uplink access traffic and backhaul share the same half-duplex resources, so changing one alters the other."),
    ],
    chron=[
        ("May 2021", "Coordinated half-duplex slot patterns", "6 ms per hop"),
        ("August 2021", "Pattern refinement", "4.6 ms"),
        ("October 2021", "Throughput check", "Two-hop loss 27%"),
        ("December 2021", "Uplink-aware scheduling", "Median 44 Mbit/s"),
        ("March 2022", "Review", "Design-rule drafting planned"),
    ],
    outcome=[
        "All targets met.",
        "Design rules to be codified in FY2023.",
        "Roll-out excluded.",
    ],
)
