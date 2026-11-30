from pel_common import P
FY = 2025

CONTEXT = (
    "Pellucid Networks plc had turnover of £5.46bn in the year to 31 March 2025 and profit before tax of £452m, with "
    "9,350 staff, 1,760 of them in R&D cost centres. This is Pellucid's first period under the merged R&D scheme. R&D "
    "is concentrated in three programmes: SONAR (network AI), OPENWAVE (Open RAN and virtualised RAN) and GREENRAN "
    "(energy). During the year SONAR's main multi-agent optimisation work stream, the virtualised baseband work and "
    "the RIC framework were codified and closed. New work began on constrained agentic AI for network operations, "
    "neural receivers and 6G spectrum studies. CTO Dr Nadia Sorensen-Lowe leads R&D. Head of Tax David Okonkwo-Reid "
    "owns the claim, R&D Tax Manager Imran Shafiq runs it, and Thornleigh Tax LLP prepares the technical narrative. "
    "For the merged scheme, Thornleigh reviewed every vendor and customer contract for decision-maker status. "
    "Pellucid funds and directs its own R&D, and customer-facing private-network work was excluded where the customer "
    "had contemplated R&D. Subcontract and externally provided worker costs incurred abroad (vendor labs) were "
    "excluded because no exception applied. Vendor-joint and customer-facing work was split into separate items to "
    "support that review, so the claim covers 564 flagged items. Cloud costs cover R&D-tagged tenancies only. The "
    "time-booking basis is unchanged, and the rate is 20%."
)

ERA = ("Period April 2024 to March 2025. Use: 5G-Advanced (Release 18 in products, Release 19 in progress), early 6G "
       "research and upper 6 GHz spectrum studies, Open RAN, AI-native RAN concepts, large language models, "
       "tool-calling and agentic AI, AI safety evaluation, post-quantum cryptography (NIST standards published August "
       "2024), the merged R&D scheme. Avoid anything after March 2025.")

EXTRA = {
    "PEL-2023-004": "The work moved to 64T64R with radios and DU from different vendors on pooled DU servers. Sharing calibrated estimates and splitting fronthaul lanes reached 3.8 times the capacity of 4T4R in an eight-site field cluster.",
    "PEL-2020-001": "An action-space normalisation layer and light domain adaptation let the multi-objective policies run on two RAN vendors' equipment across 2,000 cells. The result was a 9.8% gain plus 4.9% energy saving, and the work stream was codified in September 2024.",
    "PEL-2023-002": "Conflict-aware coordination with SONAR policies scaled the vendor-agnostic energy rApp to a 4,000-cell region. It saved 14% of RAN energy with KPI parity.",
    "PEL-2021-001": "Deadline-aware scheduling of beamforming and channel-estimation tasks across cores and accelerator brought three-sector 64T64R on one server to 0.007% HARQ misses. The vRAN baseband was codified in December 2024.",
    "PEL-2022-002": "Fronthaul lanes and switch ports that carry no traffic at low load were put to sleep without breaking synchronisation. This worked with two of three radio vendors and saved 31% of fronthaul power at night.",
    "PEL-2024-007": "Scheduling that groups transmissions to lengthen idle periods, together with pre-emptive bias settling, let massive MIMO radios micro-sleep at symbol level. It saved 18% of radio energy at low load with EVM back under 3.5%.",
    "PEL-2021-008": "Timestamp alignment and buffered fusion of the two vendors' E2 reports removed up to 400 ms of skew, and conflict detection reached 92% in the field. The RIC framework was codified in February 2025.",
    "PEL-2023-001": "One pre-trained forecasting model was trained across KPI types with light adaptation heads. On new KPIs with no training data it came within 18% of dedicated models, and its seven-day error on traffic stayed at 6%.",
    "PEL-2024-003": "State pre-staging and slot-boundary handover between pooled servers cut DU cell migration from 40 ms to under one 10 ms radio frame. Off-peak server sleep saved 28% of compute energy.",
    "PEL-2025-001": "Language-model agents were connected to 14 OSS tools behind a formal constraint checker, with every action simulated in the digital twin before execution. Shadow-mode and limited live trials resolved 44% of tier-1 incidents end to end, and no unsafe action was executed.",
    "PEL-2021-006": "Network-wide joint optimisation of sleep across neighbouring sites from different vendors saved 16% in a 3,000-site region. Cross-vendor wake signalling was still being studied at year end.",
    "PEL-2024-001": "Grounding the domain-adapted model on topology graphs and calibrating when it should abstain cut misrouting from 22% to 12%, with abstention on 8% of tickets.",
    "PEL-2022-003": "Temperature-aware switching between predistortion models resolved thermal drift above 60 degrees C, keeping 51% efficiency with ACLR met. Codified November 2024; productisation by the radio maker is excluded.",
    "PEL-2025-002": "Learned channel estimation and detection replaced classical receiver blocks for the uplink on vRAN servers. Block error rate improved by 1.2 dB within real-time compute budgets on two of four test channels.",
    "PEL-2025-003": "Per-component power models were added to the SONAR digital twin so that energy effects of configuration changes can be predicted before roll-out. First validation gave 9% energy prediction error.",
    "PEL-2022-001": "Synthetic augmentation of rare events from the digital twin raised surge recall from 54% to 78% without harming normal accuracy. The work closed in July 2024.",
    "PEL-2024-002": "Verification of conflicting intents was resolved by priority-aware formal checking before configuration is pushed. The work closed in October 2024 after 200 conflicting-intent cases were verified, and later rule authoring is excluded.",
    "PEL-2024-008": "Hybrid classical and post-quantum key exchange, using the August 2024 NIST standards, met handshake latency budgets on four of six network-element types. Older elements with constrained CPUs remain the open problem.",
    "PEL-2025-004": "Propagation and coexistence measurements were taken in the upper 6 GHz band at the Kestlemoor range for possible future wide-area use, with incumbent fixed links nearby.",
    "PEL-2023-003": "Calibration of the battery ageing model was completed with 18 months of cycling data, and the hybrid site-power dispatch was codified in June 2024.",
}

AIF = {}

AIF["PEL-2023-004"] = dict(
    field="Telecommunications engineering: multivendor Open RAN 64T64R massive MIMO with pooled virtualised distributed units",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("HAS", FY), P("PRH", FY), P("YD", FY)],
    baseline=[
        "At the start of the year Pellucid's multivendor 32T32R system reached 3 times 4T4R capacity, using calibration-aware channel-estimate sharing between a radio from one vendor and a DU from another. Gain held within 4% from 5 to 35 degrees C.",
        "Integrated single-vendor 64T64R systems reach about 4 times 4T4R in Pellucid's urban clusters.",
        "64T64R doubles fronthaul and DU compute against 32T32R. Pellucid's vRAN work had fitted three-sector 64T64R into about one server per site, but only with a single radio vendor.",
        "Published multivendor 64T64R results did not exist; plugfests had stopped at 32 elements.",
        "DU pooling across sites (a parallel OPENWAVE work stream) changes where weight computation runs.",
    ],
    advance=[
        "Multivendor 64T64R reaching at least 3.8 times 4T4R capacity.",
        "Fronthaul within two 25 Gbit/s lanes per sector.",
        "Operation on pooled DU servers.",
    ],
    unc=[
        ("Whether calibration-aware estimate sharing scales from 32 to 64 elements without losing accuracy.",
         "Calibration error accumulates with more elements, and the vendor reference planes differ. Scaling was not predictable from 32-element results."),
        ("Whether fronthaul for 64-element category B fits two lanes without dropping beam quality.",
         "Weight and IQ volumes roughly double, and compression limits at this scale were unknown."),
        ("Whether pooled DU execution adds latency that breaks beam timing.",
         "Pooling moves computation between servers, and its effect on beam-weight timeliness had not been measured."),
    ],
    chron=[
        ("April 2024", "64T64R lab integration with two radio vendors", "2.9 times capacity"),
        ("June 2024", "Per-panel calibration exchange", "3.3 times"),
        ("August 2024", "Fronthaul lane split with weight compression", "Two lanes per sector; beam loss under 0.4 dB"),
        ("October 2024", "Operation on pooled DU servers", "Weight latency within budget in 99.9% of slots"),
        ("December 2024", "Eight-site field cluster", "3.6 times"),
        ("February 2025", "User-grouping refinement for 64 elements", "3.8 times"),
    ],
    outcome=[
        "Target met at 3.8 times in the field.",
        "Open beyond FY2025: wider-area interference coordination for multivendor massive MIMO clusters.",
        "Site builds and procurement are excluded.",
    ],
)

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - cross-vendor generalisation of multi-objective multi-agent reinforcement learning for radio network optimisation",
    dates="Final Prove phase April to September 2024; codified and Prove gate passed September 2024; work stream closed.",
    people=[P("SC", FY), P("KAB", FY), P("FM", FY)],
    baseline=[
        "At the start of the year Pellucid's constrained multi-objective policies, packaged as a Non-RT RIC rApp, gave a 10.4% coverage and capacity gain plus a 5.2% energy saving on 1,000 cells of one RAN vendor.",
        "The second RAN vendor exposes tilt with different granularity, power in different steps, and different counter definitions.",
        "Published RL transfer methods (domain randomisation, adaptation layers) had not been shown across real RAN vendors.",
        "Retraining from scratch per vendor would double effort and weaken the multivendor Open RAN strategy.",
        "Network-wide closed-loop operation has run since July 2022 and is operation, not R&D.",
    ],
    advance=[
        "Policies running on both vendors with at most light adaptation.",
        "Gain within 10% (relative) of single-vendor results.",
        "Codified design for hand-over.",
    ],
    unc=[
        ("Whether an action-space normalisation layer can map one learned policy onto both vendors' parameter semantics.",
         "Differences in granularity and response dynamics could make a single policy suboptimal or unsafe on one vendor, which could only be found by trial."),
        ("Whether counter-definition differences cause the policy to misread state.",
         "Counters with the same name measure different things, and the effect on learned policies was unknown."),
        ("How much adaptation data is needed for the second vendor.",
         "The data efficiency of adaptation on live networks had not been measured."),
    ],
    chron=[
        ("April 2024", "Audit of the second vendor's parameters and counters", "14 semantic differences found"),
        ("June 2024", "Action-space normalisation and counter harmonisation layer", "Simulated gain on second vendor 8.9%"),
        ("July 2024", "Live mixed-vendor trial on 2,000 cells", "9.3% gain, 4.6% energy saving"),
        ("August 2024", "Light domain adaptation with two weeks of data", "9.8% gain, 4.9% energy saving"),
        ("September 2024", "Codification and Prove gate", "Passed; handed to operations"),
    ],
    outcome=[
        "Cross-vendor target met (9.8% plus 4.9% energy, within 6% relative of single-vendor results).",
        "The work stream closed in September 2024. Later operation and parameter maintenance are excluded.",
        "SONAR research continues in other work streams (forecasting, fault triage, agentic operations).",
    ],
)

AIF["PEL-2023-002"] = dict(
    field="Electrical engineering and computer science: conflict-aware network-scale coordination of RAN energy-saving applications with optimisation policies",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("FM", FY), P("HAS", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's vendor-agnostic energy rApp saved 11% on a mixed-vendor cluster, using per-unit power disaggregated from per-site counters (7% error) and compensating for vendors' different response times.",
        "SONAR's multi-objective rApp also acts on energy-related parameters, so the two applications could conflict.",
        "Pellucid's RIC conflict detection reached 90-92% in the field.",
        "O-RAN energy-saving use cases had been described, but there were no published network-scale results.",
        "Region-scale coordination involves thousands of cells and two vendors.",
    ],
    advance=[
        "Saving of at least 14% across a region of 4,000 cells or more.",
        "KPI parity.",
        "Coordinated operation with SONAR policies without oscillation.",
    ],
    unc=[
        ("How to divide control between the energy rApp and SONAR so they do not fight over shared cells.",
         "The two applications optimise overlapping objectives, and the stable division of authority was unknown."),
        ("Whether the savings scale from cluster to region.",
         "Interactions across larger areas, and their effect on neighbouring sites, could not be extrapolated."),
        ("Whether disaggregation error grows with more site types.",
         "New hardware types bring unknown power curves."),
    ],
    chron=[
        ("April 2024", "Authority split: energy rApp sets sleep, SONAR sets tilt and power within energy constraints", "No conflicts in simulation"),
        ("July 2024", "1,500-cell trial", "12.5%"),
        ("October 2024", "Disaggregation update for 3 new site types", "Error held at 7%"),
        ("December 2024", "4,000-cell region", "13.6%"),
        ("February 2025", "Winter evaluation", "14% with KPI parity"),
    ],
    outcome=[
        "Target met at 14%.",
        "Network-wide extension continues after FY2025.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2021-001"] = dict(
    field="Computer science: real-time systems - deadline-aware task scheduling for single-server three-sector 64T64R virtualised baseband",
    dates="Final Prove phase April to December 2024; codified December 2024; work stream closed.",
    people=[P("YD", FY), P("HAS", FY)],
    baseline=[
        "At the start of the year Pellucid ran three-sector 64T64R virtualised baseband on about 1.1 servers per site, with 0.011% HARQ deadline misses against a 0.01% target.",
        "The remaining misses came from contention between beamforming and channel-estimation tasks at slot boundaries.",
        "Published real-time schedulers for vRAN used static core allocation.",
        "Accelerators handle FEC and part of channel estimation.",
        "A one-server footprint was needed for the Open RAN business case.",
    ],
    advance=[
        "Under 0.01% misses on one server per site.",
        "Codified design for hand-over.",
        "No loss of multi-user gain.",
    ],
    unc=[
        ("Whether deadline-aware dynamic task scheduling removes slot-boundary contention.",
         "Dynamic scheduling adds overhead and could itself cause misses. The net effect was unknown."),
        ("Whether accelerator queue depth can be tuned to avoid head-of-line blocking.",
         "Accelerator queue behaviour under mixed loads was undocumented."),
        ("Whether results hold over seasons in outdoor cabinets.",
         "Thermal effects had previously reopened jitter."),
    ],
    chron=[
        ("April 2024", "Deadline-aware task scheduler prototype", "0.009% in lab"),
        ("June 2024", "Accelerator queue-depth tuning", "0.007%"),
        ("August 2024", "Summer field run on 12 sites", "0.008%"),
        ("October 2024", "Multi-user gain check", "Within 2% of reference"),
        ("December 2024", "Codification and Prove gate", "Passed; closed"),
    ],
    outcome=[
        "Target met.",
        "Closed December 2024; roll-out excluded.",
        "Pooling work continues separately.",
    ],
)

AIF["PEL-2022-002"] = dict(
    field="Telecommunications engineering: energy-aware O-RAN fronthaul with lane and port sleep under strict synchronisation",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("HAS", FY), P("FM", FY)],
    baseline=[
        "At the start of the year Pellucid's multivendor category B fronthaul ran on 200 sites with relative timing error within 1.1 microseconds through 4 hours of holdover.",
        "Fronthaul links and switch ports stay powered at full rate even when radios carry little traffic at night.",
        "Putting lanes or ports to sleep risks breaking PTP synchronisation, which must be continuous.",
        "Energy-efficient Ethernet exists, but is not used on fronthaul because of timing concerns. There were no published results for O-RAN fronthaul.",
        "GREENRAN's radio sleep methods already reduce radio power at night.",
    ],
    advance=[
        "Fronthaul power saving of at least 30% at low load.",
        "No synchronisation degradation beyond the 1.5 microsecond budget.",
        "Support across three radio vendors.",
    ],
    unc=[
        ("Whether lanes can sleep while timing packets stay on a dedicated lane.",
         "Timing and data share links in vendor implementations, and separating them was untested."),
        ("Whether switch port sleep perturbs boundary-clock servos.",
         "Servo response to link state changes was not documented."),
        ("Whether all radio vendors tolerate lane changes.",
         "Vendor support was uncertain."),
    ],
    chron=[
        ("May 2024", "Dedicated timing lane design", "Timing held with data lanes asleep"),
        ("July 2024", "Switch port sleep", "Servo disturbance 0.3 microseconds"),
        ("October 2024", "Vendor 1 and 2", "Working; 31% fronthaul power saving at night"),
        ("January 2025", "Vendor 3", "Lane changes cause radio resets"),
        ("March 2025", "Review", "Vendor 3 continues"),
    ],
    outcome=[
        "Saving of 31% achieved on two vendors.",
        "Third vendor continues after FY2025.",
        "No roll-out.",
    ],
)

AIF["PEL-2024-007"] = dict(
    field="Electrical and electronic engineering: symbol-level micro-sleep of power amplifier and transceiver chains in massive MIMO radios",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("FM", FY), P("PRH", FY)],
    baseline=[
        "At the start of the year Pellucid's symbol-level micro-sleep of amplifier and transceiver chains saved energy at low load, but bias and thermal settling on wake-up degraded EVM to 4.2%, beyond the 3.5% limit for 256QAM.",
        "Release 18 network energy saving work defined cell DTX and spatial adaptation, but left radio micro-sleep to implementation.",
        "Published micro-sleep studies were simulation-based, with idealised wake-up.",
        "Scheduling decides when symbols are empty, so the scheduler can lengthen sleep windows.",
        "Massive MIMO radios are the largest power draw at sites.",
    ],
    advance=[
        "Radio energy saving of at least 15% at low load.",
        "EVM under 3.5%.",
        "No throughput loss at low load.",
    ],
    unc=[
        ("Whether pre-emptive bias settling removes EVM degradation.",
         "Bias and thermal settling in GaN amplifier chains at microsecond scale were not characterised by vendors or in the literature."),
        ("Whether grouping transmissions lengthens sleep without adding latency.",
         "Holding transmissions to group them adds latency, and the acceptable trade-off at low load was unknown."),
        ("Whether the method works with category B multivendor beamforming.",
         "With category B the DU and a radio from another vendor must agree on sleep timing, which tightens the control margin."),
    ],
    chron=[
        ("April 2024", "Settling characterisation", "Bias settles in 2.1 microseconds"),
        ("June 2024", "Pre-emptive bias settling", "EVM 3.3%"),
        ("September 2024", "Transmission grouping in scheduler", "Saving 18% at low load; latency +0.3 ms"),
        ("December 2024", "Category B multivendor test", "Works on one radio vendor"),
        ("March 2025", "Field cluster", "18% held"),
    ],
    outcome=[
        "Targets met on one vendor.",
        "Further vendors continue after FY2025.",
        "Roll-out excluded.",
    ],
)

AIF["PEL-2021-008"] = dict(
    field="Telecommunications engineering: timing-consistent fusion of multivendor E2 reports for RAN intelligent controller conflict management",
    dates="Final Prove phase April 2024 to February 2025; codified February 2025; work stream closed.",
    people=[P("HAS", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's RIC ran a 120-site, two-vendor field trial with 90% indirect-conflict detection.",
        "Reports from the two vendors' E2 implementations were skewed by up to 400 ms, which confused the dependency models.",
        "O-RAN E2 specifications include timestamps, but their reference and accuracy are implementation-dependent.",
        "No published method fused asynchronous multivendor E2 reports.",
        "Codification was needed before onboarding more applications.",
    ],
    advance=[
        "Report alignment within 20 ms.",
        "Detection of at least 92% in the field.",
        "Codified framework.",
    ],
    unc=[
        ("Whether timestamp alignment can correct vendor skew.",
         "Vendors used different, undocumented timestamp references, so it was unclear whether the skew could be corrected after the fact."),
        ("Whether buffered fusion adds too much delay for near-real-time control.",
         "Near-real-time control has a budget of tens of milliseconds, and buffering to align reports eats into it."),
        ("Whether detection improves after alignment.",
         "Whether detection accuracy improves once reports are aligned, or is limited by other factors, had not been tested."),
    ],
    chron=[
        ("April 2024", "Skew characterisation", "Skew up to 400 ms, drifting"),
        ("July 2024", "Timestamp alignment from PTP-referenced probes", "Within 15 ms"),
        ("September 2024", "Buffered fusion", "Added delay 25 ms"),
        ("November 2024", "Field detection", "92%"),
        ("February 2025", "Codification and Prove gate", "Passed; closed"),
    ],
    outcome=[
        "Targets met.",
        "Closed February 2025; app onboarding routine and excluded.",
        "No further R&D.",
    ],
)

AIF["PEL-2023-001"] = dict(
    field="Computer science: machine learning - single pre-trained time-series model transferable across network KPI types",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("KAB", FY), P("SC", FY)],
    baseline=[
        "At the start of the year Pellucid's pre-trained transformer forecasters gave 6% seven-day traffic error across all cells, including sparse cells.",
        "Separate models were trained for each KPI type (traffic, accessibility, latency, energy), at high training cost.",
        "Public time-series foundation models (2024) claimed zero-shot forecasting, but were trained on generic data and untested on network KPIs.",
        "A multi-KPI test in March 2024 was unstable.",
        "Energy KPIs were needed quickly for GREENRAN.",
    ],
    advance=[
        "One pre-trained model across KPI types.",
        "Zero-shot error within 20% of dedicated models on new KPIs.",
        "No loss on traffic forecasting.",
    ],
    unc=[
        ("Whether one model can handle KPIs with very different dynamics.",
         "KPIs differ by orders of magnitude in scale and in seasonality, and whether one model can represent them all without one dominating was unknown."),
        ("Whether public time-series foundation models help or hurt.",
         "Public foundation models were trained on generic series, and the size of the gap to network KPIs had not been measured."),
        ("Whether zero-shot performance is reliable.",
         "Zero-shot performance on KPIs the model has never seen was untested, and errors could be unpredictable."),
    ],
    chron=[
        ("April 2024", "Public time-series foundation models evaluated zero-shot", "35-60% worse than dedicated models"),
        ("July 2024", "Pellucid pre-training across KPI types with adaptation heads", "Stable training"),
        ("October 2024", "Zero-shot test on energy KPIs", "Within 22%"),
        ("January 2025", "Scale normalisation per KPI", "Within 18%"),
        ("March 2025", "Traffic check", "6% held"),
    ],
    outcome=[
        "Target met at 18%.",
        "Continues after FY2025.",
        "Use in operations excluded.",
    ],
)

AIF["PEL-2024-003"] = dict(
    field="Telecommunications engineering and computer science: sub-frame cell migration between pooled virtualised distributed-unit servers",
    dates="Prove phase continuing from FY2024 throughout the year; continues beyond FY2025.",
    people=[P("YD", FY), P("HAS", FY), P("FM", FY)],
    baseline=[
        "At the start of the year Pellucid's DU pooling prototypes migrated a cell between servers in 40 ms, four times longer than a 10 ms radio frame, so users lost HARQ state.",
        "Pooling would let servers sleep off-peak, but only if migration is invisible to users.",
        "Published vRAN pooling relied on stateless restarts or long interruptions.",
        "Pellucid's single-server vRAN design and accelerator scheduling were codified.",
        "Compute energy is a growing share of Open RAN site power.",
    ],
    advance=[
        "Cell migration within one 10 ms frame.",
        "At least 25% compute energy saving off-peak.",
        "No HARQ state loss.",
    ],
    unc=[
        ("Whether HARQ and scheduler state can be pre-staged on the target server.",
         "HARQ and scheduler state change every 0.5 ms slot, so pre-staging state on the target server without it going stale had no known solution."),
        ("Whether migration can be aligned to slot boundaries.",
         "Switching processing between servers on a slot boundary leaves microseconds of margin, and fronthaul re-pointing timing was unmeasured."),
        ("Whether pooled sleep saves enough given wake costs.",
         "Server wake-up energy and latency could cancel the saving from sleeping, and the net effect at real off-peak patterns was unknown."),
    ],
    chron=[
        ("April 2024", "State pre-staging", "Migration 22 ms"),
        ("July 2024", "Slot-boundary handover", "9 ms"),
        ("October 2024", "HARQ continuity test", "No state loss"),
        ("January 2025", "Off-peak server sleep", "28% compute energy saving"),
        ("March 2025", "Field trial planning", "Six sites selected"),
    ],
    outcome=[
        "Targets met in lab.",
        "Field validation after FY2025.",
        "No roll-out.",
    ],
)

AIF["PEL-2025-001"] = dict(
    field="Computer science: artificial intelligence - safety-constrained language-model agents for multi-step network fault diagnosis and remediation",
    dates="Discover gate May 2024; Prove phase from July 2024, continuing beyond FY2025.",
    people=[P("SC", FY), P("KAB", FY), P("AV", FY)],
    baseline=[
        "Tool-calling language-model agents were published in 2023-2024, but benchmark studies reported multi-step task failure rates of 30-50%, and the frameworks gave no guarantee that actions were safe.",
        "Pellucid's domain-adapted triage model (FY2024) routed fault tickets, misrouting 22% at the start of the year. It classified but did not act.",
        "Pellucid's digital twin predicted end-to-end KPI effects of changes with 6% error, and its RIC conflict detection reached 90-92%.",
        "Automated remediation in Pellucid ran only fixed rules for 20 fault types (81% success when eligible).",
        "Unsafe automated actions on a live national network can cause outages, so 'mostly correct' is not acceptable.",
    ],
    advance=[
        "An agent that plans and executes multi-step diagnosis and remediation through OSS tools, resolving at least 40% of tier-1 incidents end to end.",
        "Zero unsafe actions executed, enforced by a formal constraint checker and twin simulation before any change.",
        "Measured comparison against rule-based remediation.",
    ],
    unc=[
        ("Whether every proposed action can be checked for safety before execution, given that agent plans are open-ended.",
         "Published agent frameworks offered no safety verification. Whether formal constraints plus twin simulation can cover the action space was unknown."),
        ("Whether planning reliability can reach useful levels on real incidents.",
         "Benchmark failure rates were high, and network incidents need long tool chains with noisy evidence."),
        ("Whether grounding on topology and runbooks reduces wrong diagnoses.",
         "The effect of structured grounding on agent errors had not been measured in this domain."),
        ("Whether twin gating keeps response time acceptable.",
         "Simulating each step adds delay, and the total for multi-step plans was unknown."),
    ],
    chron=[
        ("May 2024", "Discover gate", "Safety requirements and success metrics set"),
        ("July 2024", "Read-only tool interface to 14 OSS tools", "Agent can gather evidence"),
        ("September 2024", "Shadow mode on historical and live incidents", "31% correct end-to-end plans; 6% of proposals unsafe"),
        ("November 2024", "Formal constraint checker and twin-gated execution", "All unsafe proposals blocked; correct plans 38%"),
        ("January 2025", "Grounding with topology graph and runbook retrieval", "44% correct; median plan time 6 minutes"),
        ("March 2025", "Limited live execution on 20 low-risk fault types", "No unsafe actions executed; 46% resolved end to end"),
    ],
    outcome=[
        "The 40% target was met (44-46%), with no unsafe action executed.",
        "Still open: extending to higher-risk fault types and reducing plan time.",
        "Use of hosted model services for non-R&D purposes is excluded. The work ran on an R&D cloud tenancy, with Pellucid as decision-maker.",
    ],
)
