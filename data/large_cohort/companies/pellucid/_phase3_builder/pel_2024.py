from pel_common import P
FY = 2024

CONTEXT = (
    "Pellucid Networks plc had turnover of £5.31bn in the year to 31 March 2024 and profit before tax of £418m, with "
    "9,400 staff, 1,700 of them in R&D cost centres. Pellucid committed publicly to carrying a third of its traffic on "
    "Open RAN by 2030 and opened an Open RAN Integration Lab at the Ashenfield Park Technology Centre. R&D centred on "
    "three programmes: SONAR (network AI, now adding energy as an objective and trying domain-adapted language models "
    "for fault triage), OPENWAVE (virtualised and multivendor Open RAN, including massive MIMO) and GREENRAN (energy). "
    "Tomasz Kaczmarczyk left in mid-2023 after the slicing programme closed, and Lucy Pemberton-Okafor left in early "
    "2024. CTO Dr Nadia Sorensen-Lowe leads R&D. Head of Tax David Okonkwo-Reid owns the claim, R&D Tax Manager Imran "
    "Shafiq runs it, and Thornleigh Tax LLP prepares the technical narrative. This is the first period in which data "
    "licence and cloud computing costs qualify. Thornleigh included only cloud tenancies tagged to R&D (training, "
    "simulation and test environments), apportioned by account, and excluded production tenancies such as SONAR's "
    "live service. After the first Atlas year, small epics were rolled up to initiatives at the CCM's suggestion, so "
    "the claim covers 291 flagged items. The time-booking basis is unchanged. The RDEC rate is 20%."
)

ERA = ("Period April 2023 to March 2024. Use: 5G-Advanced (Release 18, frozen early 2024), O-RAN, vRAN, Non-RT RIC "
       "and rApps, AI/ML for the air interface as a 3GPP study, transformers, large language models adapted to domain "
       "data, retrieval-augmented generation, post-quantum cryptography (NIST draft standards 2023), and the "
       "data-and-cloud qualifying cost category. Avoid as anachronistic: agentic AI and autonomous LLM agents, the merged "
       "scheme, Release 19 features, 6G as more than early research.")

EXTRA = {
    "PEL-2021-001": "Optimised beamforming kernels, accelerator offload and sub-band reuse of sounding processing cut the compute for three-sector 64T64R massive MIMO from 3.1 to about 1.1 servers per site. Deadline misses were 0.011% at year end.",
    "PEL-2020-001": "Energy was added as an objective, with capacity and coverage held as constraints, which removed dusk oscillation. The policies were packaged as a Non-RT RIC rApp and trialled on 1,000 cells, giving a 10.4% gain plus a 5% energy saving.",
    "PEL-2022-002": "Multivendor category B fronthaul was scaled to 200 sites. Synchronisation holdover across mixed-vendor timing chains was held within 1.1 microseconds by boundary-clock tuning and holdover modelling.",
    "PEL-2021-006": "Wake-up transients were traced to neighbour-list refresh and fixed with staged reintroduction of cells. Sleep was then coordinated with switching of the massive MIMO layer, giving a 13% saving with KPI parity.",
    "PEL-2023-001": "Patching of input series and pre-training across sites stabilised transformer forecasts on sparse cells. Seven-day error fell to 6%, against 9% for the graph-recurrent models.",
    "PEL-2023-002": "Vendor-agnostic power models built from O1 counters let the energy-saving rApp act on two vendors' equipment. A mixed-vendor cluster saved 11% with no KPI loss.",
    "PEL-2022-001": "Spatio-temporal attention captured event-driven surges that the inductive graph models missed. Four-week link-load error fell from 11% to 8%, although rare-event recall remained weak.",
    "PEL-2023-004": "Sharing calibrated SRS channel estimates between a radio from one vendor and a DU from another raised 32T32R multi-user gain from 2 to 3 times against 4T4R.",
    "PEL-2022-003": "Load-modulation tuning co-adapted with the neural predistorter took GaN Doherty efficiency at 200 MHz from 47% to 51% in the lab. Thermal drift of the model remained open.",
    "PEL-2021-008": "Differences between two vendors' E2 service models (KPM reporting, RAN control) were reconciled, and a two-vendor RIC field trial ran on 120 sites with conflict detection working.",
    "PEL-2024-003": "Pooling distributed-unit processing across sites, so that servers can sleep off-peak, needs cell migration inside HARQ deadlines. The first prototypes migrated in 40 ms against a 10 ms frame.",
    "PEL-2020-007": "Final calibration of surrogates and fallback rules brought whole-network prediction error to 6%. The twin closed in November 2023, and its use in change planning is excluded.",
    "PEL-2024-007": "Micro-sleep of amplifier and transceiver chains at symbol level in massive MIMO radios saved energy at low load, but wake-up settling degraded EVM to 4.2%.",
    "PEL-2022-006": "Modelling hidden confounders from shared site power took root-cause accuracy to 84%. The work closed in December 2023 and use in operations is excluded.",
    "PEL-2024-001": "A language model adapted to telecom vocabulary, with retrieval over alarm context, cut fault-ticket misrouting from 35% with hosted general models to 22%.",
    "PEL-2024-002": "Operator intents were translated into configuration across RAN and transport, with formal checks before changes. Conflicting intents were detected in all 60 test cases but not yet resolved automatically.",
    "PEL-2023-006": "Retraining triggers based on drift detection after vendor upgrades and new spectrum cut false retraining alarms by 70%. The work closed in October 2023, and pipeline operation is excluded.",
    "PEL-2023-003": "An ageing-aware dispatch model for site batteries cut energy cost by 9% in a 60-site pilot while preserving backup autonomy. Calibration of the ageing model continues.",
    "PEL-2024-008": "Post-quantum key exchange from the 2023 NIST drafts was tested in IPsec and TLS on network elements with constrained CPUs. Handshake latency exceeded budgets on older elements.",
    "PEL-2024-004": "RedCap devices were tested on live standalone cells for coexistence and power saving. Paging and bandwidth-part configurations were found to interact badly with full-capability devices sharing the cell.",
}

AIF = {}

AIF["PEL-2021-001"] = dict(
    field="Telecommunications engineering and computer science: compute-efficient 64T64R massive MIMO signal processing on virtualised RAN commodity servers",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025 (codified December 2024).",
    people=[P("YD", FY), P("HAS", FY), P("PRH", FY)],
    baseline=[
        "At the start of the year Pellucid's virtualised baseband ran 30 live trial sites at 100 MHz with 0.008% HARQ deadline misses in outdoor cabinets, using frequency pinning and thermal-aware thread placement.",
        "Those sites were 4T4R. Scoping showed 64T64R massive MIMO would need about 3.1 times the cores per site, because of DU-side beamforming weight computation, channel estimation for up to 200 users and SRS processing.",
        "Published vRAN massive MIMO demonstrations in 2023 used multiple servers per sector or dedicated accelerators, and did not meet a one-server-per-site footprint.",
        "Pellucid's category B fronthaul work put weight computation in the DU (1.5 dB loss with 32 beams).",
        "Accelerator cards in 2023 offloaded FEC; beamforming offload was emerging and vendor-specific.",
    ],
    advance=[
        "Three-sector 64T64R at 100 MHz on about one dual-socket server per site.",
        "HARQ deadline misses under 0.01%.",
        "No loss of multi-user gain against an integrated massive MIMO reference.",
    ],
    unc=[
        ("Whether optimised vector kernels for weight computation can cut CPU load enough without losing precision.",
         "Precision and throughput trade-offs for zero-forcing weights at 64 antennas on general-purpose vector units were not published."),
        ("Whether reusing sounding-based channel estimates across sub-bands keeps beamforming accuracy.",
         "Frequency selectivity of real channels limits reuse, by an amount that depends on delay spread and could only be measured."),
        ("Whether accelerator offload of channel estimation can meet deadlines without PCIe bottlenecks.",
         "Data volumes for 64 antennas and 200 users across PCIe within slot deadlines were untested."),
    ],
    chron=[
        ("April 2023", "Compute profiling of three-sector 64T64R", "3.1 servers per site"),
        ("June 2023", "Vector-optimised beamforming kernels", "2.2 servers; weight error under 0.1 dB"),
        ("August 2023", "Accelerator offload of channel estimation", "1.6 servers; PCIe utilisation 71%"),
        ("September 2023", "Single sector in field", "0.006% misses"),
        ("November 2023", "Three sectors", "1.4 servers"),
        ("January 2024", "Sub-band reuse of SRS processing", "1.1 servers; multi-user gain within 3% of reference"),
        ("March 2024", "Three sectors on one server with headroom tuning", "0.011% misses"),
    ],
    outcome=[
        "Compute fell from 3.1 to about 1.1 servers per site, with multi-user gain within 3% of reference.",
        "Deadline misses (0.011%) are just above target and are closed out in FY2025.",
        "Commercial vRAN roll-out beyond trial sites is excluded.",
    ],
)

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - constrained multi-objective multi-agent reinforcement learning for capacity, coverage and energy in radio networks",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("SC", FY), P("KAB", FY), P("FM", FY)],
    baseline=[
        "At the start of the year Pellucid's graph-based multi-agent policies gave an 11.2% coverage and capacity gain on a 5,000-cell region, recovering about two-thirds of the value the action shield had blocked, with no oscillation.",
        "Energy was not an objective, yet energy cost had become the fastest-growing network cost.",
        "Multi-objective RL with scalarised rewards is known to oscillate when the preferred balance shifts with load. Constrained formulations were published but not proven on coupled radio systems.",
        "GREENRAN's carrier and deep-sleep logic was moving into a Non-RT RIC rApp, so the two systems could act on the same cells.",
        "Pellucid's RIC work detected 91% of indirect conflicts between applications in the lab.",
        "The platform ran network-wide closed-loop from July 2022. That service is operation; R&D is the new objective design and its trials.",
    ],
    advance=[
        "Add energy as an objective with stable trade-offs: no oscillation between energy and capacity priorities.",
        "At least 5% energy saving while keeping at least 10% capacity and coverage gain.",
        "Deliver the policy as a Non-RT RIC rApp that coexists with the GREENRAN energy rApp.",
    ],
    unc=[
        ("Whether a scalarised or a constrained multi-objective formulation stays stable as load changes through the day.",
         "Behaviour depends on how objectives conflict at different loads, and the published methods had not been tested on coupled radio control."),
        ("How SONAR and the GREENRAN rApp interact when both act on the same cells.",
         "The combined effect of two learning or rule-based controllers was unknown, and conflict detection had only been validated in the lab."),
        ("Whether O1 data latency in rApp form is adequate for the 15-minute cycle.",
         "Data delivery through standard management interfaces had not been measured at this scale."),
    ],
    chron=[
        ("April 2023", "Energy added to the reward as a weighted term", "Oscillation between energy and capacity priorities at dusk"),
        ("June 2023", "Constrained formulation: energy objective with capacity and coverage constraints", "Stable; 10.4% gain plus 5% energy saving in simulation and on 300 cells"),
        ("September 2023", "Joint operation with the GREENRAN energy rApp under RIC conflict detection", "Two conflicts detected and arbitrated per day on average; no KPI loss"),
        ("November 2023", "Packaging as a Non-RT RIC rApp", "O1 data latency 4 minutes, within the cycle"),
        ("January 2024", "Single-vendor rApp trial on 1,000 cells", "10.4% gain, 5.2% energy saving"),
        ("March 2024", "Review", "Generalisation to a second RAN vendor is the open question"),
    ],
    outcome=[
        "Stable multi-objective control was achieved, with a 10.4% gain plus a 5.2% energy saving, delivered as an rApp.",
        "Generalisation across two RAN vendors is carried into FY2025, when the work stream is expected to close.",
        "Network-wide operation of SONAR is excluded. Only the separate R&D training and simulation cloud tenancy is included in this project's costs.",
    ],
)

AIF["PEL-2022-002"] = dict(
    field="Telecommunications engineering: synchronisation and holdover across mixed-vendor timing chains for O-RAN 7.2x fronthaul at scale",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("HAS", FY), P("YD", FY)],
    baseline=[
        "At the start of the year Pellucid had multivendor category B fronthaul working with 32 beams at 1.5-1.7 dB loss against a single-vendor reference, on lab and small field set-ups.",
        "At 200 sites, fronthaul timing passes through switches and boundary clocks from several vendors. O-RAN timing profiles (LLS-C1 to C4) depend on ITU-T G.8273.2 clock classes.",
        "During GNSS loss, the radio and DU must hold timing within about 1.5 microseconds relative error for TDD. Holdover behaviour of mixed-vendor chains was not published.",
        "Plugfest results covered short chains in labs.",
        "The new Open RAN Integration Lab at Ashenfield could emulate timing faults.",
    ],
    advance=[
        "200-site multivendor deployment trial with relative timing error within 1.5 microseconds during holdover of at least 4 hours.",
        "Category B performance maintained at scale.",
        "Fault-tolerant timing design rules for mixed-vendor chains.",
    ],
    unc=[
        ("Whether mixed-vendor boundary clocks accumulate timing error within budget across 5-7 hops.",
         "Clock-class conformance does not guarantee chain behaviour, and the interaction between vendors' servo algorithms was unknown."),
        ("Whether holdover can be extended by modelling oscillator drift.",
         "Drift models for field oscillators under temperature change were untested."),
        ("Whether category B beam accuracy degrades with timing error at scale.",
         "The link between sub-microsecond timing error and beam quality had not been quantified."),
    ],
    chron=[
        ("May 2023", "Lab chains of 7 hops with three switch vendors", "Relative error 2.3 microseconds"),
        ("July 2023", "Boundary-clock servo tuning", "1.4 microseconds"),
        ("September 2023", "200-site field trial", "Category B loss 1.6 dB maintained"),
        ("November 2023", "GNSS outage holdover tests", "Error budget exceeded after 2.5 hours"),
        ("February 2024", "Temperature-aware oscillator drift modelling", "Holdover within 1.1 microseconds for 4 hours"),
    ],
    outcome=[
        "Targets met at 200 sites.",
        "Energy-aware fronthaul (lane sleep) is the FY2025 question.",
        "Site builds and commercial operation are excluded.",
    ],
)

AIF["PEL-2021-006"] = dict(
    field="Electrical and electronic engineering: radio network energy efficiency - transient-free deep sleep coordinated with massive MIMO layer switching",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("FM", FY), P("KAB", FY)],
    baseline=[
        "At the start of the year Pellucid's forecast-driven deep sleep of radio units saved 9% of RAN energy on trial sites.",
        "Wake-up transients caused call drops at 3% of sites, linked to neighbour-list refresh when units return.",
        "Massive MIMO layers draw the most power, but switching them off independently of sleep logic risked coverage interactions.",
        "3GPP Release 18 network energy saving work (cell DTX/DRX and spatial adaptation) was being specified but not yet in products.",
        "Vendor features handled single-layer sleep only.",
    ],
    advance=[
        "Remove wake-up related call drops.",
        "Coordinate deep sleep with massive MIMO layer switching.",
        "Saving of at least 12% with KPI parity.",
    ],
    unc=[
        ("Whether staged reintroduction of waking cells into neighbour relations eliminates drops.",
         "Handover behaviour during reintroduction was undocumented and vendor-specific."),
        ("How to coordinate sleep across layers without coverage holes.",
         "Interactions between layers depend on local traffic and geometry."),
        ("Whether savings hold across seasons.",
         "Traffic and temperature change seasonally."),
    ],
    chron=[
        ("April 2023", "Root-cause of transients", "Neighbour-list refresh confirmed"),
        ("June 2023", "Staged reintroduction of waking cells", "Drops eliminated at 99.7% of affected sites"),
        ("September 2023", "Coordinated massive MIMO layer switching", "Saving 11.5%"),
        ("December 2023", "Winter validation on 2,000 sites", "12.6%"),
        ("March 2024", "Full-year evaluation", "13% with KPI parity"),
    ],
    outcome=[
        "Targets met.",
        "Network-wide coordination across neighbouring sites in FY2025.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2023-001"] = dict(
    field="Computer science: machine learning - pre-trained transformer models for multi-horizon network KPI forecasting on sparse and heterogeneous cell data",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("KAB", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's transformer forecasters beat its LSTM and graph models by 15% at seven days across 18,000 sites, but were unstable on sparse cells with little traffic.",
        "Published time-series transformer work (2022-2023) introduced patching of input series and pre-training across many series, mostly on public benchmarks.",
        "Sparse cells (rural, new or event sites) make up about a fifth of cells.",
        "Graph-recurrent models gave 9% seven-day error.",
        "Pellucid had two years of 15-minute KPIs for all cells.",
    ],
    advance=[
        "Seven-day error of 6% or less across all cells.",
        "Stable performance on sparse cells.",
        "A pre-trained model reusable across KPI types.",
    ],
    unc=[
        ("Whether patching stabilises transformers on sparse series.",
         "Benchmark results did not include sparse network series."),
        ("Whether pre-training across sites transfers to unusual cells.",
         "Transfer between heterogeneous cell types was untested."),
        ("Whether one model can serve several KPI types.",
         "Different KPIs have different dynamics."),
    ],
    chron=[
        ("May 2023", "Patching of input series", "Sparse-cell instability halved"),
        ("August 2023", "Cross-site pre-training on two years of data (R&D cloud tenancy)", "Seven-day error 7%"),
        ("November 2023", "Fine-tuning per region", "6.4%"),
        ("February 2024", "Evaluation including sparse cells", "6%"),
        ("March 2024", "Multi-KPI test", "Promising but not yet stable"),
    ],
    outcome=[
        "Target met at 6%.",
        "A single pre-trained model across KPI types is the FY2025 question.",
        "Operational forecasting use is excluded.",
    ],
)

AIF["PEL-2023-002"] = dict(
    field="Electrical engineering and computer science: vendor-agnostic power modelling for energy-saving applications on the O-RAN Non-RT RIC",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("FM", FY), P("HAS", FY)],
    baseline=[
        "At the start of the year Pellucid's energy-saving logic ran as an rApp on the Non-RT RIC for a single RAN vendor.",
        "Different vendors expose power and load data differently through O1, and some report power only per site.",
        "O-RAN energy-saving use cases were described, but there were no published vendor-agnostic power models.",
        "GREENRAN's carrier and deep-sleep methods saved 9-13% on single-vendor equipment.",
        "Mixed-vendor clusters were growing with Open RAN.",
    ],
    advance=[
        "Power models valid across two vendors from standard counters.",
        "At least 10% saving on a mixed-vendor cluster.",
        "No KPI loss.",
    ],
    unc=[
        ("Whether per-unit power can be inferred from per-site counters.",
         "Inferring per-unit power from per-site counters is an ill-posed disaggregation problem, and no published method fitted RAN equipment."),
        ("Whether models trained on one vendor transfer to another.",
         "Power-versus-load curves differ by hardware generation and vendor, so transfer could not be assumed."),
        ("Whether rApp actions on two vendors remain coordinated.",
         "The two vendors apply sleep commands with different delays, which could desynchronise coordinated actions."),
    ],
    chron=[
        ("April 2023", "Power data audit for two vendors", "One vendor reports per site only"),
        ("July 2023", "Disaggregation model", "Per-unit error 7%"),
        ("October 2023", "Mixed-vendor cluster trial", "Saving 9%"),
        ("January 2024", "Response-time compensation", "11%"),
        ("March 2024", "KPI review", "Parity"),
    ],
    outcome=[
        "Target met at 11%.",
        "Network-scale coordination with SONAR in FY2025.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2022-001"] = dict(
    field="Computer science: machine learning - spatio-temporal attention for event-driven surges in transport link-load prediction",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025 (closing July 2024).",
    people=[P("KAB", FY)],
    baseline=[
        "At the start of the year Pellucid's inductive graph models predicted four-week transport link loads with 11% error, including after topology changes.",
        "Event-driven surges (concerts, sport, incidents) were under-predicted.",
        "Spatio-temporal attention models were published for traffic forecasting but not tested on rare, sharp events.",
        "Event calendars were available as external features.",
        "Capacity decisions are most sensitive to peaks.",
    ],
    advance=[
        "Four-week error of 8% or less.",
        "Better recall of event-driven surges.",
        "Event calendar features integrated.",
    ],
    unc=[
        ("Whether attention can learn event effects from few examples.",
         "Events are rare and varied, so the model sees few examples of each kind of surge. Learning from few events was unproven."),
        ("Whether event calendar features add signal or noise.",
         "Event calendars are incomplete and approximate, so they might add noise rather than signal."),
        ("Whether surge recall improves without harming normal accuracy.",
         "Weighting peaks could worsen accuracy at normal times, and the size of that trade-off was unknown."),
    ],
    chron=[
        ("May 2023", "Spatio-temporal attention model", "10%"),
        ("August 2023", "Event calendar features", "9%"),
        ("November 2023", "Weighted loss for peaks", "8%"),
        ("February 2024", "Surge recall", "54%"),
        ("March 2024", "Review", "Rare events still weak"),
    ],
    outcome=[
        "8% achieved.",
        "Rare-event recall continues in FY2025.",
        "Planning use excluded.",
    ],
)

AIF["PEL-2023-004"] = dict(
    field="Telecommunications engineering: channel-estimate sharing for multivendor Open RAN 32T32R massive MIMO",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025.",
    people=[P("HAS", FY), P("PRH", FY), P("YD", FY)],
    baseline=[
        "At the start of the year Pellucid's multivendor 32T32R lab system doubled capacity against 4T4R, against about 3 times for integrated vendor systems.",
        "Multi-user gain was limited because the DU's channel estimates did not account for the other vendor's radio calibration.",
        "O-RAN category B lets the DU compute weights, but sharing calibrated channel information between vendors was not standardised in detail.",
        "Pellucid's 7.2x work had solved weight ordering and calibration data exchange for 32 beams.",
        "Published multivendor massive MIMO results were rare.",
    ],
    advance=[
        "Multi-user gain of 3 times against 4T4R.",
        "Calibrated channel-estimate exchange between vendors.",
        "Stability across radio temperature changes.",
    ],
    unc=[
        ("Whether radio calibration data can be applied to DU channel estimates accurately.",
         "Calibration data formats and reference planes were vendor-specific, so applying one vendor's calibration in another vendor's DU had no established method."),
        ("Whether the exchange can be timely enough.",
         "Calibration drifts with temperature. How often it must be refreshed through the management plane to keep multi-user gain was unknown."),
        ("Whether gains hold at scale.",
         "Inter-cell interference in the field differs from the lab and could erode the multi-user gain, which needed a field cluster to measure."),
    ],
    chron=[
        ("May 2023", "Calibration-aware channel estimation", "2.4 times"),
        ("August 2023", "Periodic calibration refresh", "2.7 times"),
        ("November 2023", "Field cluster of 8 sites", "2.8 times"),
        ("February 2024", "User grouping tuned for shared estimates", "3 times"),
        ("March 2024", "Temperature-cycle test of calibration refresh", "Gain held within 4% from 5 to 35 degrees C"),
    ],
    outcome=[
        "Target met.",
        "64T64R with DU pooling in FY2025.",
        "No commercial deployment.",
    ],
)

AIF["PEL-2022-003"] = dict(
    field="Electrical and electronic engineering: co-adaptation of load modulation and neural digital predistortion in wideband GaN Doherty amplifiers",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025 (codified November 2024).",
    people=[P("FM", FY), P("PRH", FY)],
    baseline=[
        "At the start of the year Pellucid and its partner radio maker had a pruned neural predistorter meeting ACLR (-45.3 dBc) at 200 MHz, with 47% efficiency.",
        "Doherty load modulation was set at the factory and not adapted to the predistorter.",
        "Published co-design of load modulation and predistortion was offline and narrowband.",
        "The target remained above 50% efficiency.",
        "Model accuracy drifted as the amplifier warmed.",
    ],
    advance=[
        "Efficiency of at least 50% with ACLR met.",
        "Online co-adaptation of load modulation and predistortion.",
        "Characterise thermal drift.",
    ],
    unc=[
        ("Whether load modulation can be tuned in the field without instability.",
         "Tuning load modulation changes the amplifier the predistorter is modelling, so two adaptive loops interact. Their joint stability had not been shown."),
        ("Whether the predistorter tracks changes from load tuning.",
         "The pruned network had limited capacity, and whether it could track amplifier changes from load tuning was unknown."),
        ("How thermal drift affects the combined system.",
         "How thermal drift affects the combined load-tuning and predistortion system had not been measured."),
    ],
    chron=[
        ("May 2023", "Load-modulation tuning parameters exposed", "Range found"),
        ("August 2023", "Co-adaptation loop", "49%"),
        ("November 2023", "Loop stabilisation", "51%"),
        ("February 2024", "Thermal tests", "ACLR margin lost above 70 degrees C"),
        ("March 2024", "Thermal drift characterisation", "Model error grows 0.4 dB per 10 degrees C above 60 degrees C"),
    ],
    outcome=[
        "51% achieved in the lab.",
        "Thermal drift in FY2025.",
        "Productisation excluded.",
    ],
)

AIF["PEL-2021-008"] = dict(
    field="Telecommunications engineering: multivendor E2 interoperability and conflict management for a RAN intelligent controller field trial",
    dates="Prove phase continuing from FY2023 throughout the year; continues into FY2025 (codified February 2025).",
    people=[P("HAS", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's RIC detected 91% of indirect conflicts between applications in the lab, using learned KPI dependency graphs, with a Non-RT RIC and A1 policies working.",
        "Lab tests used one RAN vendor's E2 implementation.",
        "Vendors implemented E2 service models (KPM reporting, RAN control) with different optional fields and timings.",
        "No published multivendor RIC field trial covered conflict management.",
        "SONAR and GREENRAN were both moving to rApp form.",
    ],
    advance=[
        "Two-vendor E2 interoperability.",
        "A field trial on more than 100 sites with conflict detection working.",
        "Reconciled service-model semantics.",
    ],
    unc=[
        ("Whether service-model differences can be reconciled without vendor changes.",
         "Optional fields and timing in the E2 service models were implemented differently, and the vendors did not document their choices."),
        ("Whether conflict detection works with vendor-specific reporting.",
         "Conflict detection learned from one vendor's reports might fail when the other vendor reports the same KPI differently."),
        ("Whether field load affects RIC timing.",
         "RIC message timing under field load across 120 sites had not been tested."),
    ],
    chron=[
        ("May 2023", "Second vendor E2 integration", "KPM field mismatches"),
        ("August 2023", "Semantic mapping layer", "Reports aligned"),
        ("November 2023", "120-site field trial", "Conflict detection 87%"),
        ("February 2024", "Retrained dependency graphs", "90%"),
        ("March 2024", "E2 reporting timing analysis", "Reports from the two vendors skewed by up to 400 ms"),
    ],
    outcome=[
        "Interoperability achieved.",
        "Timing consistency in FY2025.",
        "No commercial RIC.",
    ],
)
