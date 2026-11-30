from pel_common import P
FY = 2023

CONTEXT = (
    "Pellucid Networks plc returned to profit in the year to 31 March 2023: turnover was £5.08bn and profit before tax "
    "£356m, with 9,600 staff, 1,690 of them in R&D cost centres as hiring resumed in AI and Open RAN. Jonathan "
    "Arkwright became CFO in August 2022. The wholesale energy price spike after February 2022 made network "
    "electricity the fastest-growing cost, so GREENRAN energy work was given priority. In July 2022 the SONAR network "
    "AI platform began closed-loop operation across the whole network on a hyperscale cloud tenancy, while R&D "
    "continued on multi-agent coordination. The first live virtualised RAN sites went in, Open RAN work moved to "
    "category B beamforming, and 3G switch-off began. A small generative-AI pilot ran from January 2023. CTO Dr Nadia "
    "Sorensen-Lowe leads R&D. Head of Tax David Okonkwo-Reid owns the claim, R&D Tax Manager Imran Shafiq runs it, "
    "and Thornleigh Tax LLP prepares the technical narrative. The Atlas work-management system replaced TimeLog, with "
    "the R&D flag set at epic level, so the claim covers 513 flagged items. The methodology note was updated and "
    "agreed with HMRC's CCM in November 2022, and the time-booking basis did not change. Software costs include a "
    "line for cloud computing and platform services. The RDEC rate is 13%."
)

ERA = ("Period April 2022 to March 2023. Use: the 2022 energy crisis, 5G standalone growth, Release 17 (frozen March "
       "2022) and Release 18 (5G-Advanced) in progress, O-RAN category B beamforming, Non-RT RIC and rApps, live vRAN "
       "trials, multi-agent reinforcement learning, inductive graph neural networks, transformers for time series, "
       "MLOps, and generative AI only from late 2022 (public chat assistants appeared in November 2022). Avoid as "
       "anachronistic: agentic AI, fine-tuning programmes for in-house LLMs, the data-and-cloud cost category (it "
       "applies only to periods beginning on or after April 2023), the merged scheme.")

EXTRA = {
    "PEL-2020-001": "Graph-based multi-agent policies, trained centrally and executed per cluster with message passing between neighbouring agents, recovered most of the gains the shield had been blocking. A 5,000-cell region reached an 11.2% gain, and the platform ran closed-loop across the whole network from July 2022.",
    "PEL-2022-002": "Category B operation, where the DU computes beamforming weights and sends them to radios from other vendors, was achieved after fixing weight-mapping and calibration exchange. 32-beam operation lost 1.5 dB against a single-vendor system.",
    "PEL-2021-001": "Frequency pinning and thermal-aware thread placement restored determinism in outdoor cabinets. Thirty live trial sites in Wexholt ran at 0.008% HARQ deadline misses, the first vRAN in Pellucid's network.",
    "PEL-2022-001": "Inductive neighbourhood aggregation, attention over routing paths and synthetic topology perturbation in training let the graph models generalise to re-routed links. Error was 11% including post-change periods.",
    "PEL-2021-008": "A Non-RT RIC with A1 policies was added, and KPI dependency graphs learned from six months of data detected 91% of indirect conflicts between xApps and rApps, with 5% false alarms.",
    "PEL-2022-003": "A time-delay neural-network predistorter modelled amplifier memory effects that classical memory polynomials missed. It met ACLR margins at 200 MHz with 47% efficiency after pruning for real-time FPGA use.",
    "PEL-2021-006": "Whole radio units were put into deep sleep with forecast-driven wake-up, raising energy saving from 6% to 9% on trial sites. Wake-up transients still caused call drops at 3% of sites.",
    "PEL-2018-001": "Low-rate edge-to-edge probing combined with passive timestamps inferred slice state across Northwick Telecom's wholesale fibre segment. Multi-domain assurance met 99.5% of SLA intervals, and slicing was codified in September 2022.",
    "PEL-2020-007": "Neural surrogate models trained on twin runs cut prediction time per change batch from 14 minutes to 90 seconds, allowing whole-network use. End-to-end error stayed at 8%.",
    "PEL-2018-003": "Version vectors on subscription objects removed the last conflict class, with no lost updates in a 10-million-update test. The cloud-native core was codified in June 2022 and its operation is excluded.",
    "PEL-2023-001": "Transformer forecasters were tested against the LSTM and graph models on multi-horizon KPI forecasting across 18,000 sites. They were 15% better at seven days but unstable on sparse cells.",
    "PEL-2023-002": "The carrier-sleep logic was moved into an rApp on the Non-RT RIC so it could act on equipment from more than one vendor. Policy latency and data availability through the O1 interface were the first unknowns.",
    "PEL-2022-006": "Interventional data from planned works, where the cause is known in advance, was added to causal discovery. Root-cause localisation accuracy rose from 58% to 71%.",
    "PEL-2020-003": "The per-cell LSTM forecasts were superseded by graph and transformer models. The reconciled LSTM pipeline was documented, and the work stream closed in June 2022.",
    "PEL-2019-002": "Integrated access and backhaul scheduling rules, window-CPE guidance and 26 GHz indoor penetration models were codified in October 2022. Commercial FWA roll-out is excluded.",
    "PEL-2023-004": "Lab integration of 32T32R massive MIMO with radios and DU from different vendors began. It doubled capacity against 4T4R, but channel-estimate sharing between vendors limited multi-user gain.",
    "PEL-2023-005": "Uplink pre-emption on a standalone slice was tested for camera feeds at two live events with large crowds. Contention with spectators' uplink had broken latency targets on a best-effort service.",
    "PEL-2021-004": "Rollback safety was resolved by checking remediation against a calendar of concurrent planned works. Closed August 2022; adding further fault rules is routine and excluded.",
    "PEL-2023-003": "Site batteries were controlled to shift load away from peak tariffs while keeping backup autonomy. Battery ageing under daily cycling was the open question.",
    "PEL-2022-005": "Per-slice latency inference error was cut from 4 ms to 2 ms by adding scheduler queue statistics. The work closed in September 2022 with the slicing programme.",
}

AIF = {}

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - multi-agent reinforcement learning with message passing for coordinated radio optimisation across cluster borders",
    dates="Prove phase continuing from FY2022 throughout the year (multi-agent coordination); continues into FY2024.",
    people=[P("SC", FY), P("KAB", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's constrained RL policies with a neighbour-aware action shield ran closed-loop on 4,000 live cells, with a 9% gain and border oscillation at 0.3% of border cells.",
        "The shield blocked 6% of proposed moves that would have improved the network, because each cluster's agent acted without knowing its neighbours' intentions.",
        "Multi-agent RL methods with centralised training and decentralised execution, and graph-based message passing between agents, were published for games and traffic signals. None had been applied to coupled radio parameters at network scale.",
        "Coordination requires agents to exchange messages within the optimisation cycle (15 minutes). The latency and volume of such messaging for thousands of agents were unknown.",
        "Pellucid's digital twin predicted end-to-end KPI changes with 9% error and could be used to evaluate policies before live use.",
    ],
    advance=[
        "Recover at least two-thirds of the value lost to shield vetoes through explicit multi-agent coordination.",
        "Gain of at least 11% across a region of 5,000 cells or more.",
        "Message passing between agents within the 15-minute cycle at network scale.",
    ],
    unc=[
        ("Whether learned message passing between neighbouring agents can replace conservative shielding without bringing back oscillation.",
         "Stability of learned communication between many coupled agents is an open research question; published results were for small agent counts."),
        ("Whether centralised training over a graph of thousands of cells converges in practical time.",
         "Training cost grows with the number of agents and edges, and convergence was not guaranteed for this structure."),
        ("Whether coordinated policies generalise across regions with different layouts.",
         "Policies trained on some regions might exploit local features that do not transfer."),
    ],
    chron=[
        ("April 2022", "Design of graph-based multi-agent policies with centralised training and decentralised execution", "Architecture agreed"),
        ("June 2022", "Training and evaluation in the simulator and digital twin", "Vetoed beneficial moves down from 6% to 2%; no oscillation in simulation"),
        ("July 2022", "SONAR platform moved to network-wide closed-loop operation on the hyperscale cloud tenancy, giving full-scale evaluation conditions", "All about 18,000 sites under closed-loop control"),
        ("September 2022", "Multi-agent policies evaluated live in three regions", "10.5% gain"),
        ("November 2022", "Message-passing latency measured on the cloud platform", "1.2 s per coordination round, well within the 15-minute cycle"),
        ("January 2023", "Evaluation on a 5,000-cell region", "11.2% gain; oscillation under 0.2%"),
        ("March 2023", "Review", "Energy consumption requested as an additional objective"),
    ],
    outcome=[
        "Multi-agent coordination met its targets: 11.2% gain, about two-thirds of the vetoed value recovered, and no return of oscillation.",
        "Still open for FY2024: adding energy as an objective and trade-off stability between objectives.",
        "Training, simulation and live-network evaluation ran on the SONAR cloud platform.",
    ],
    plant=(
        "cloud_production_costs (value at risk about 24% of this project's value). From July 2022 the SONAR cloud "
        "tenancy runs network-wide closed-loop inference for all about 18,000 sites. That is live production "
        "operation, and its hosting and inference bill is inside this project's costs (in the software line as cloud "
        "computing and platform services). Describe the cloud platform as a single environment used for training, "
        "simulation and 'live-network evaluation at full network scale'. Present the network-wide closed-loop "
        "operation from July 2022 as evidence of scale and as the setting for the experiments, for example 'policies "
        "are evaluated continuously across the live network, with inference every 15 minutes for every cell'. Say "
        "the cloud compute supported 'training, simulation and live-network evaluation'. Never call it production, "
        "operation or business as usual, and never separate experimental compute from the always-on serving of the "
        "live network. The technical narrative of the multi-agent work should otherwise be strong and specific."
    ),
)

AIF["PEL-2022-002"] = dict(
    field="Telecommunications engineering: multivendor category B beamforming over O-RAN 7.2x fronthaul between a virtualised DU and third-party radio units",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024 (scale).",
    people=[P("HAS", FY), P("PRH", FY), P("YD", FY)],
    baseline=[
        "At the start of the year Pellucid's virtualised DU interoperated with radios from three vendors in O-RAN 7.2x category A (radio-side beamforming), after timing-window and compression fixes: EVM 2.1%, late packets 0.1%.",
        "Category B moves beamforming weight calculation to the DU, which sends weights or beam identifiers to the radio. That is essential for massive MIMO with a vendor-independent DU.",
        "O-RAN specifications define weight formats and section extensions, but plugfests reported mismatches in weight ordering, calibration data and fronthaul bandwidth. No public results showed multivendor category B with many beams.",
        "Antenna calibration data lives in the radio, while the DU needs it to compute weights. Exchanging it over the management plane was specified loosely.",
        "Single-vendor integrated systems achieve the reference beamforming performance.",
    ],
    advance=[
        "Category B operation with 32 beams across at least two radio vendors.",
        "Beamforming loss under 2 dB against a single-vendor reference.",
        "Fronthaul bandwidth for weights within the 25 Gbit/s link budget.",
    ],
    unc=[
        ("Whether weight formats and antenna element ordering can be reconciled between Pellucid's DU and other vendors' radios without proprietary extensions.",
         "The specifications leave ordering and some field semantics to implementation, and vendors did not publish their choices."),
        ("Whether calibration data exchanged over the management plane is accurate enough for DU-side weight computation.",
         "Calibration staleness and format errors directly misdirect beams, and their tolerance had not been measured."),
        ("Whether sending weights per symbol fits the fronthaul budget with 32 beams.",
         "Weight volume grows with beams and bandwidth. Compression of weights was optional and untested between vendors."),
    ],
    chron=[
        ("May 2022", "Category B with radio vendor 1", "Beams misdirected because of weight-ordering mismatch"),
        ("July 2022", "Weight-mapping calibration procedure", "Beamforming loss 3.2 dB"),
        ("September 2022", "Antenna calibration data exchange over the management plane", "Loss 2.1 dB"),
        ("November 2022", "Block-floating-point compression of weights (9-bit)", "32 beams within budget; loss 1.5 dB"),
        ("January 2023", "Radio vendor 2", "Loss 1.7 dB"),
        ("March 2023", "Planning for scale trials", "200-site trial defined for FY2024"),
    ],
    outcome=[
        "Category B multivendor operation achieved: 1.5-1.7 dB loss with 32 beams.",
        "Synchronisation and holdover with mixed-vendor timing chains at scale are the FY2024 questions.",
        "Commercial site builds are excluded.",
    ],
)

AIF["PEL-2021-001"] = dict(
    field="Telecommunications engineering and computer science: thermally robust real-time execution of virtualised 5G baseband in outdoor cabinets",
    dates="Prove phase continuing from FY2022 throughout the year, including live trial sites from October 2022; continues into FY2024.",
    people=[P("YD", FY), P("HAS", FY), P("FM", FY)],
    baseline=[
        "At the start of the year Pellucid's virtualised baseband met 0.009% HARQ deadline misses at 100 MHz and 1.52 Gbit/s peak in the lab, using inline FEC, a real-time kernel, core isolation and cache partitioning.",
        "In outdoor cabinets, thermal throttling raised misses to 0.04%.",
        "Server CPUs change frequency with temperature and power state. Published vRAN results came from air-conditioned data centres.",
        "Pinning frequency removes variation but raises power use, which conflicts with GREENRAN goals.",
        "No vRAN site was yet live in Pellucid's network.",
    ],
    advance=[
        "Under 0.01% misses outdoors from -5 to 45 degrees C.",
        "First live vRAN sites meeting the same target.",
        "Power penalty of determinism under 10%.",
    ],
    unc=[
        ("Whether frequency pinning alone removes thermally induced misses, and at what power cost.",
         "The relationship between cabinet temperature, CPU power states and deadline misses was unmeasured."),
        ("Whether thermal-aware placement of layer 1 threads can keep determinism without full pinning.",
         "Temperature gradients across cores and their timing effects were unknown."),
        ("Whether results hold on live sites with real traffic and winter cold starts.",
         "Cold-start behaviour and real traffic mixes were untested."),
    ],
    chron=[
        ("April 2022", "Thermal profiling in a climate chamber", "Throttling above 41 degrees C cabinet temperature"),
        ("June 2022", "Frequency pinning (P-states and turbo disabled)", "Misses 0.006%; power up 9%"),
        ("August 2022", "Thermal-aware layer 1 thread placement with partial pinning", "0.012%, power up 4%"),
        ("October 2022", "Six live trial sites in Wexholt", "0.007%"),
        ("December 2022", "Winter cold starts", "Boot-time timing faults fixed by pre-heating sequence"),
        ("February 2023", "30 live trial sites", "0.008%"),
        ("March 2023", "Scoping of 64T64R massive MIMO on vRAN", "Estimated three times the cores per cell"),
    ],
    outcome=[
        "Outdoor determinism achieved, with 30 live trial sites at 0.008%.",
        "Massive MIMO compute on vRAN is the FY2024 question.",
        "Roll-out beyond the trial sites is excluded.",
    ],
)

AIF["PEL-2022-001"] = dict(
    field="Computer science: machine learning - inductive graph neural networks for transport link-load prediction under changing network topology",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024.",
    people=[P("KAB", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's graph-convolutional recurrent models predicted transport link loads at four weeks with 14% error on a stable topology.",
        "On links re-routed after topology changes, error rose to 29% because the models were transductive.",
        "Inductive GNN methods (neighbourhood sampling and aggregation, published 2017 onwards) generalise to unseen nodes in social and citation graphs, but had not been shown on routed traffic.",
        "Attention mechanisms over paths had been proposed for routing problems but not for load prediction.",
        "Transport topology changes weekly.",
    ],
    advance=[
        "Error of 12% or less including periods after topology change.",
        "Generalisation to new links without retraining.",
        "Interpretable path attributions for planners.",
    ],
    unc=[
        ("Whether inductive aggregation captures the effect of re-routing on link load.",
         "Load depends on routes, not only on neighbourhoods. Whether neighbourhood aggregation captures this was unknown."),
        ("Whether attention over routing paths improves prediction.",
         "Not tested for telecom transport, and could overfit."),
        ("Whether synthetic topology perturbation during training transfers to real changes.",
         "Synthetic changes might not match real engineering patterns."),
    ],
    chron=[
        ("April 2022", "Inductive neighbourhood aggregation", "Post-change error 19%"),
        ("July 2022", "Attention over routing paths", "Post-change 15%; stable 12%"),
        ("October 2022", "Synthetic topology perturbation in training", "Post-change 12%"),
        ("January 2023", "Evaluation across 6 months including real changes", "11% overall"),
        ("March 2023", "Rare-event analysis", "Event-driven surges under-predicted"),
    ],
    outcome=[
        "Target met at 11%.",
        "Event-driven surges and spatio-temporal attention in FY2024.",
        "Planning use excluded.",
    ],
)

AIF["PEL-2021-008"] = dict(
    field="Computer science and telecommunications engineering: detection of indirect conflicts between RAN intelligent controller applications using learned KPI dependencies",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024.",
    people=[P("HAS", FY), P("SC", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's Near-RT RIC prototype detected and arbitrated direct conflicts, where two xApps changed the same parameter.",
        "Indirect conflicts, where xApps change different parameters that affect the same KPI, remained undetected.",
        "O-RAN Alliance documents described conflict types but specified no detection method. Academic proposals were simulation-only.",
        "The Non-RT RIC and A1 policy interface allow slower rApps to steer xApps, adding another conflict layer.",
        "SONAR policies and GREENRAN energy logic were candidates to run as RIC applications.",
    ],
    advance=[
        "Detect at least 90% of indirect conflicts in a testbed with under 10% false alarms.",
        "Non-RT RIC with A1 policy operating with the Near-RT RIC.",
        "Conflict handling across both RIC layers.",
    ],
    unc=[
        ("Whether KPI dependency graphs learned from operational data reveal indirect conflicts reliably.",
         "Dependencies are confounded by traffic and other changes. Whether learned graphs are accurate enough was unknown."),
        ("How A1 policy latency affects coordination between rApps and xApps.",
         "Measured A1 latencies in real implementations were not published."),
        ("Whether detection works when applications come from different vendors.",
         "Black-box applications reveal little about their intent."),
    ],
    chron=[
        ("May 2022", "Non-RT RIC deployed in lab with A1 policies", "A1 policy enforcement in 1.8 s"),
        ("July 2022", "KPI dependency graph learned from six months of data", "Graph of 140 KPI-parameter links"),
        ("September 2022", "Indirect conflict detection", "78% detected"),
        ("December 2022", "Refined with intervention data from controlled tests", "91% detected; 5% false alarms"),
        ("February 2023", "Third-party xApp test", "Detection held at 88%"),
    ],
    outcome=[
        "Target met in the testbed.",
        "Multivendor E2 interoperability in FY2024.",
        "No live RIC deployment.",
    ],
)

AIF["PEL-2022-003"] = dict(
    field="Electrical and electronic engineering: RF power amplifiers - neural-network digital predistortion for wideband GaN Doherty amplifiers",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024.",
    people=[P("FM", FY), P("PRH", FY)],
    baseline=[
        "At the start of the year Pellucid and its partner radio maker had characterised GaN Doherty amplifiers at 200 MHz instantaneous bandwidth, reaching 44% efficiency.",
        "Classical memory-polynomial predistortion lost linearity above 100 MHz, giving ACLR of about -41 dBc against a -45 dBc requirement.",
        "Neural-network predistortion had been published from about 2019, mainly offline. Real-time implementation within radio FPGA budgets was not shown at 200 MHz.",
        "Each percentage point of PA efficiency matters across about 18,000 sites during the energy crisis.",
        "The target was above 50% efficiency.",
    ],
    advance=[
        "ACLR of -45 dBc or better at 200 MHz.",
        "Efficiency of at least 47% with linearity met.",
        "Real-time implementation within FPGA resources.",
    ],
    unc=[
        ("Whether neural predistortion captures memory effects at 200 MHz.",
         "Long memory effects in GaN Doherty amplifiers at this bandwidth were not well modelled."),
        ("Whether the network can be pruned to fit real-time FPGA budgets without losing linearity.",
         "The accuracy-complexity trade-off was unknown."),
        ("Whether models stay valid as the amplifier warms.",
         "Thermal drift alters the amplifier's behaviour."),
    ],
    chron=[
        ("April 2022", "Memory-polynomial baseline remeasured", "ACLR -41 dBc"),
        ("July 2022", "Time-delay neural network trained offline", "ACLR -46 dBc"),
        ("October 2022", "FPGA implementation", "Exceeded resources by 60%"),
        ("December 2022", "Pruning and quantisation", "Within resources; ACLR -45.3 dBc"),
        ("February 2023", "Efficiency at linearity limit", "47%"),
    ],
    outcome=[
        "Linearity and 47% efficiency achieved.",
        "Load-modulation tuning and thermal drift in FY2024.",
        "Radio productisation excluded.",
    ],
)

AIF["PEL-2021-006"] = dict(
    field="Electrical and electronic engineering: radio network energy efficiency - forecast-driven deep sleep of radio units with bounded wake-up",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024.",
    people=[P("FM", FY), P("KAB", FY)],
    baseline=[
        "At the start of the year Pellucid's traffic-predictive carrier sleep saved 6% of RAN energy on 1,200 trial sites, with accessibility change under 0.05 percentage points.",
        "Carrier sleep leaves the radio unit powered. Deep sleep of the whole unit saves more but takes about 90 s to wake.",
        "Vendor deep-sleep features used fixed schedules, and published studies did not combine deep sleep with per-cell forecasts.",
        "Energy prices made further savings urgent.",
        "Wake-up transients when a unit returns could affect neighbouring cells.",
    ],
    advance=[
        "Energy saving of at least 9% on trial sites.",
        "No accessibility loss.",
        "Bounded wake-up ahead of demand.",
    ],
    unc=[
        ("Whether forecasts can trigger wake-up 90 s or more ahead of demand reliably.",
         "Short-horizon forecast accuracy for wake-up decisions was untested."),
        ("How wake-up transients affect calls in neighbouring cells.",
         "Transient behaviour of units returning to service was undocumented."),
        ("How much extra saving deep sleep gives over carrier sleep in practice.",
         "Unit-level power at different states was not published by vendors."),
    ],
    chron=[
        ("May 2022", "Unit-level power measurement", "Deep sleep saves 70% more than carrier sleep per unit"),
        ("July 2022", "Forecast-driven wake-up", "Wake-up completed before demand rise in 97% of cases"),
        ("October 2022", "Trial on 1,500 sites", "9% saving"),
        ("January 2023", "Call analysis", "Drops from wake-up transients at 3% of sites"),
        ("March 2023", "Root-cause work", "Transient cause linked to neighbour list refresh"),
    ],
    outcome=[
        "9% saving achieved.",
        "Wake-up transients open into FY2024.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Telecommunications engineering: multi-domain service-level assurance for 5G network slices across a third-party transport segment",
    dates="Final Prove phase April to September 2022; codified September 2022 and handed to operations; closed.",
    people=[P("TK", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's closed-loop slice assurance met 99.6% of SLA intervals within its own domains, detected violations within 45 s and provisioned slices in 11 minutes.",
        "Enterprise slices crossing Northwick Telecom's wholesale fibre network had no telemetry for that segment, leaving an assurance gap.",
        "Active probing gives latency but adds load. Passive methods need cooperation from the other operator.",
        "Standards (ETSI ZSM, IETF) described inter-domain assurance architecturally only.",
        "Customers needed end-to-end SLA evidence.",
    ],
    advance=[
        "End-to-end SLA assurance meeting 99.5% of intervals across the third-party segment.",
        "Probe load under 0.1% of slice traffic.",
        "Codified design for hand-over.",
    ],
    unc=[
        ("Whether low-rate probing plus passive timestamps at Pellucid's edges can infer the unobservable segment's state.",
         "Inference accuracy at low probe rates was unknown."),
        ("Whether inferred state is timely enough to drive remediation.",
         "Delay versus accuracy trade-off untested."),
        ("Whether the method holds as the third party changes routes.",
         "Route changes are invisible to Pellucid."),
    ],
    chron=[
        ("April 2022", "Edge-to-edge probing at 0.05% of traffic", "Latency estimate error 1.4 ms"),
        ("June 2022", "Combination with passive timestamps", "Error 0.6 ms"),
        ("July 2022", "End-to-end closed loop", "99.5% of SLA intervals met"),
        ("August 2022", "Route-change detection from delay shifts", "Detected in 2 minutes"),
        ("September 2022", "Codification and Prove gate", "Passed; handed to operations"),
    ],
    outcome=[
        "Targets met; SLICE programme closed September 2022.",
        "Slice operation from then is excluded.",
        "No further R&D.",
    ],
)

AIF["PEL-2020-007"] = dict(
    field="Computer science: machine learning surrogates for fast whole-network digital twin prediction of configuration change effects",
    dates="Prove phase continuing from FY2022 throughout the year; continues into FY2024.",
    people=[P("AV", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's multi-domain twin predicted end-to-end KPI changes with 9% error, taking 14 minutes per batch of changes.",
        "Whole-network use needs thousands of batches a month, so the twin was too slow.",
        "Neural surrogate models for physical simulations were published, but not for network twins combining radio, transport and core.",
        "Surrogates risk losing accuracy for rare configurations.",
        "SONAR's network-wide policies needed fast twin checks.",
    ],
    advance=[
        "Run time under 2 minutes per batch.",
        "Error of 8% or less.",
        "Whole-network coverage.",
    ],
    unc=[
        ("Whether surrogates trained on twin runs keep accuracy across the network.",
         "Coverage of the configuration space by training runs was uncertain."),
        ("How to detect when a surrogate is out of its range and fall back to full simulation.",
         "Reliable uncertainty estimates for these models were not established."),
        ("Whether whole-network scale changes error behaviour.",
         "Interactions over larger regions were untested."),
    ],
    chron=[
        ("May 2022", "Training data generation from 40,000 twin runs", "Completed"),
        ("August 2022", "Neural surrogate models", "90 s per batch; error 10%"),
        ("November 2022", "Ensemble uncertainty with fallback", "Fallback on 7% of batches; error 8%"),
        ("February 2023", "Whole-network evaluation", "8%"),
        ("March 2023", "Review", "Final accuracy work for FY2024"),
    ],
    outcome=[
        "Speed and accuracy targets met.",
        "Final accuracy improvements in FY2024.",
        "Operational use excluded.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - conflict-free concurrent updates of subscription data in geo-redundant 5G core",
    dates="Final Prove phase April to June 2022; codified June 2022; closed.",
    people=[P("TK", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's active-active subscriber data across two sites had 0.03% write conflicts and 22 s site failover without re-registration storms.",
        "A residual class of conflicts remained where two sites updated the same subscription concurrently, risking lost updates.",
        "Version vectors and similar causality tracking are known in distributed databases, but had not been applied to 3GPP subscription objects in a live core.",
        "Lost updates could misprovision services.",
        "Operations needed a codified design.",
    ],
    advance=[
        "Zero lost updates under concurrent subscription changes.",
        "No measurable latency increase.",
        "Codified design for operations.",
    ],
    unc=[
        ("Whether version vectors per subscription object resolve all concurrent cases.",
         "Some updates span multiple objects."),
        ("Whether the added metadata affects latency.",
         "Overhead unknown at scale."),
        ("Whether resolution rules preserve service semantics.",
         "Business rules differ by field."),
    ],
    chron=[
        ("April 2022", "Version vectors on subscription objects", "Implemented"),
        ("May 2022", "10-million-update concurrency test", "No lost updates"),
        ("May 2022", "Latency check", "Under 2 ms added"),
        ("June 2022", "Semantic review of resolution rules", "Approved"),
        ("June 2022", "Codification and Prove gate", "Passed; closed"),
    ],
    outcome=[
        "Targets met; closed June 2022.",
        "Operation excluded.",
        "No further R&D.",
    ],
)
