from pel_common import P
import pel_2016
FY = 2018

CONTEXT = (
    "Pellucid Networks plc had turnover of £4.85bn in the year to 31 March 2018 and profit before tax of £465m, with "
    "11,400 staff, 1,720 of them in R&D cost centres. CityGrid reached about 5,200 street-level small cells and was "
    "declared complete in early 2018, so the DENSE small-cell programme closed at the year end. 5G became the centre "
    "of R&D. The pre-standard New Radio testbed at Kestlemoor was aligned to 3GPP Release 15, whose non-standalone "
    "specifications were frozen in December 2017. EN-DC dual-connectivity work began, and two new programmes "
    "started: SLICE (end-to-end network slicing and a cloud-native 5G core, led by Tomasz Kaczmarczyk) and EDGE "
    "(multi-access edge computing, led by newly hired Marcus Adebayo-Finch). Privacy engineering for network "
    "analytics was prepared ahead of GDPR in May 2018. CTO Dr Alasdair Penhaligon and research director Dr Nadia "
    "Sorensen-Lowe lead R&D. Head of Tax Hannah Kilbride owns the claim and R&D Tax Manager Imran Shafiq runs it, "
    "with Thornleigh Tax LLP preparing the technical narrative. The new 5G work was opened in finer work packages, "
    "so the claim covers 420 flagged packages. The cost method (weekly TimeLog bookings plus the stratified "
    "interview sample agreed with HMRC's CCM in 2015) is unchanged. The RDEC rate rose from 11% to 12% on 1 January "
    "2018, and the claim is split by days."
)

ERA = ("Period April 2017 to March 2018. Use: 3GPP Release 14, Release 15 NR non-standalone (frozen December 2017) "
       "with standalone still being specified, EN-DC, NR numerology and SSB beam sweeping, network slicing as a "
       "concept (NGMN, 3GPP study TR 28.801 and draft TS 23.501), ETSI MEC phase 1, containers and early Kubernetes, "
       "GDPR preparation, NB-IoT. Avoid as anachronistic: commercial 5G launch, Release 15 standalone as complete "
       "(June 2018), Release 16 features, O-RAN fronthaul specifications, dynamic spectrum sharing, COVID, "
       "transformers or BERT, and any event after March 2018.")

EXTRA = {
    "PEL-2016-005": "Pre-commercial 64T64R NR units at Kestlemoor and Wexholt were calibrated per sub-band across 100 MHz. Mixed horizontal and vertical SSB beam patterns cut the uncovered high-rise test points from 34% to 19%.",
    "PEL-2016-001": "The scheduler was extended to the remaining CityGrid clusters, about 5,200 small cells, with re-validation after vendor releases. A study of Release 12 network-assisted interference cancellation (NAICS) handsets ran alongside, and the DENSE programme closed in March 2018.",
    "PEL-2017-001": "This year's campaign found that self-contained slots at 30 kHz spacing need three guard symbols, not two, beyond 3.2 km. Mixed numerologies needed a four-resource-block guard on 100 MHz, and the testbed was re-based on December 2017 Release 15 drafts.",
    "PEL-2018-004": "Lab tests with three prototype handset chipsets measured up to 14 dB desensitisation from dual-uplink intermodulation. Single-uplink operation removed it at a 35% uplink cost, and anchor-selection trials reached 93% NR leg addition.",
    "PEL-2018-001": "A slice information model and a prototype orchestrator were built on the virtualised core. CPU pinning and NUMA separation held one slice's p99 latency within 12% while another ran at 80% load; transport and RAN isolation remain open.",
    "PEL-2018-003": "AMF and SMF prototypes were built from draft TS 23.502. Write-behind caching of externalised state brought registration from 410 ms to 160 ms, but failover still took 2.3 s against a 1 s target.",
    "PEL-2018-002": "Two edge sites at Wexholt and Castlebrook used local breakout from the 4G core, with mirrored charging and interception records. Application round-trip time fell from 45 ms to 14 ms, but sessions broke when users moved between edge sites.",
    "PEL-2016-007": "Sharding with consistent hashing, a replicated in-memory state store and overload admission control took the lab control plane from 6 to 20 million subscribers. Recovery from a simulated regional outage completed without collapse.",
    "PEL-2016-009": "Tuning coverage-class thresholds and NPDCCH search spaces raised capacity by 18% and reached 162.5 dB coverage. The work closed in March 2018 with about 1.1 million meters connected, and the roll-out was excluded.",
    "PEL-2018-007": "Contribution bounding, hierarchical privacy-budget allocation and consistency post-processing reduced ward-level error from 64% to 11% at a daily epsilon of 1. This prepared footfall analytics for GDPR.",
    "PEL-2016-010": "The northern-ring field trial reached 45 ms multi-layer restoration with shared protection. Controller consistency under network partition emerged as the next problem.",
    "PEL-2018-005": "Sidelink and network-assisted hazard warnings were tested on 12 km of dual carriageway near Castlebrook. End-to-end latency through the central core was 85 ms, and edge integration is planned next.",
    "PEL-2018-010": "Measurements at 26 GHz across 900 urban points showed published path-loss models disagreeing by up to 15 dB. Foliage and building penetration data feed ray-tracing calibration next year.",
    "PEL-2017-007": "A heuristic placement algorithm reached solutions within 3% of optimal in under 2 minutes, against 40 minutes for the integer programme. That allows re-placement after failures.",
    "PEL-2016-004": "Eight-hop meshes and frequency planning between neighbouring meshes were resolved, and design rules were codified in October 2017. Installation for small cells is excluded.",
    "PEL-2016-016": "Dynamic sharing of one transponder across 40 remote sites, by demand-driven allocation, met busy-hour voice and data quality targets at all sites. Codified in January 2018.",
    "PEL-2018-006": "Convolutional networks on core signalling counters flagged faults on average 2.5 hours before threshold alarms, with 7% false alarms. The study closed with findings passed to the network-AI planning team.",
    "PEL-2018-008": "Block floating-point compression of CPRI reached 2:1 without exceeding EVM limits. The 3:1 target needs adaptive quantisation, planned for next year.",
    "PEL-2016-003": "Uplink scheduling for LAA in busy venues was resolved and venue design rules were codified in December 2017. Pellucid then decided not to deploy LAA widely.",
    "PEL-2017-003": "Sharding and batching raised ledger throughput from 200 to 4,000 roaming records a second. The pilot stopped in December 2017 when the inter-operator business case lapsed.",
}

AIF = {}

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - wideband reciprocity calibration and SSB beam design for 5G New Radio massive MIMO at 3.5 GHz",
    dates="New Prove phase for NR from April 2017 (4G design rules were handed over in March 2017); continuing into FY2019.",
    people=[P("PRH", FY), P("NSL", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid had achieved 3.4 times 2T2R capacity on 2.6 GHz LTE across 20 sites. It used mutual-coupling calibration (under 0.8 degrees error), channel prediction extending usable channel state to 18 ms, and coordinated nulling. These 4G design rules were handed over in March 2017.",
        "5G NR (Release 15, non-standalone frozen December 2017) uses beam-based access: up to 8 SSB beams below 6 GHz must be swept to let users find the cell, unlike LTE's wide cell-specific reference signals.",
        "NR at 3.5 GHz uses carriers up to 100 MHz, five times Pellucid's LTE TDD carriers; the internal calibration had only been validated over 20 MHz.",
        "Pellucid's 64T64R NR arrays have 4 vertical elements, but published SSB beam designs used horizontal sweeps aimed at street level. High-rise users were reported as a weakness of early NR trials but not quantified.",
        "The UK 3.4 GHz auction was due in April 2018. Pellucid's NR work used test licences at Kestlemoor and one pre-commercial Wexholt site.",
        "Ageing-aware grouping and nulling were designed for LTE's subframe structure; their behaviour with NR slots and beam-based scheduling was unknown.",
    ],
    advance=[
        "Wideband reciprocity calibration with under 1 degree error across 100 MHz NR carriers.",
        "An SSB beam pattern covering high-rise users that halves the uncovered upper-floor test points without losing street-level coverage.",
        "Multi-user gain on NR of at least 4 times a 4T4R NR baseline, carrying the 4G methods across.",
    ],
    unc=[
        ("Whether internal calibration stays flat across 100 MHz, or whether frequency-dependent errors need per-sub-band correction.",
         "The coupling network's frequency response across such a wide band was not specified by the vendor, so it had to be measured on the units."),
        ("How to divide 8 SSB beams between horizontal and vertical coverage for UK urban high-rise geometry.",
         "Coverage depends on building heights and street layout. Published designs targeted different geometries, and no analytical answer exists."),
        ("Whether 4G ageing-aware grouping and nulling transfer to NR slot-based, beam-based scheduling.",
         "NR's slot timing and beam management change the channel-state pipeline, so gains could not be assumed."),
    ],
    chron=[
        ("April 2017", "Discover gate for the NR phase", "Test plan for wideband calibration and SSB design"),
        ("June 2017", "Pre-standard 64T64R NR units installed at Kestlemoor", "Calibration error 1.9 degrees at band edges with single-point calibration"),
        ("August 2017", "Per-sub-band calibration in 10 MHz blocks", "Error 0.7 degrees across 100 MHz"),
        ("October 2017", "Horizontal-only 8-beam SSB sweep measured in Wexholt", "34% of test points above the 8th floor not covered"),
        ("December 2017", "Mixed pattern: 6 horizontal and 2 upper-tilt beams", "Uncovered upper-floor points down to 19%; street-level coverage unchanged"),
        ("February 2018", "Multi-user tests on the Wexholt pre-commercial NR site with ageing-aware grouping", "3.9 times capacity against 4T4R NR"),
        ("March 2018", "Review", "High-rise coverage gap and the 4 times target still open"),
    ],
    outcome=[
        "Wideband calibration was solved (0.7 degrees across 100 MHz).",
        "The high-rise coverage gap was reduced from 34% to 19%, short of the halving target. Vertical-beam codebooks are planned for FY2019 on 3.4 GHz spectrum after the auction.",
        "Multi-user gain reached 3.9 times, close to the 4 times target. The work remains in Prove.",
    ],
)

_b16 = pel_2016.AIF["PEL-2016-001"]
AIF["PEL-2016-001"] = dict(
    field=_b16["field"],
    dates="Presented as the final year of development continuing from FY2016 and FY2017; April 2017 to March 2018, closing with the DENSE programme in March 2018.",
    people=[P("ILS", FY), P("PRH", FY), P("NSL", FY)],
    baseline=list(_b16["baseline"]),
    advance=list(_b16["advance"]),
    unc=list(_b16["unc"]),
    chron=[
        ("April 2017", "Scheduler extended to the remaining CityGrid clusters", "Edge gains of 28-40% in the new clusters"),
        ("June 2017", "Study of Release 12 NAICS-capable handsets (31% of the base) and network signalling of interference parameters", "Optimal ABS ratio reduced further; macro capacity loss 1.9%"),
        ("August 2017", "Re-validation after a major vendor RAN software release", "Two parameter regressions corrected"),
        ("October 2017", "Refinement for event-driven traffic peaks (stadium and concert nights)", "Edge throughput maintained at event peaks"),
        ("December 2017", "Scheduler controlling about 5,200 small cells", "Network-wide edge gain 33%"),
        ("February 2018", "Final NAICS parameter set validated in four cities", "Macro loss held at 1.9-2.1%"),
        ("March 2018", "Close of the DENSE programme", "Scheduler documented"),
    ],
    outcome=[
        "The scheduler covers all CityGrid clusters (about 5,200 small cells) with a 33% network-wide edge gain.",
        "The NAICS study cut macro capacity loss to about 1.9%.",
        "The work stream closed with the DENSE programme in March 2018.",
    ],
    plant=(
        "evergreen_project (value at risk about 65% of this project's value). As in FY2017, reuse the FY2016 baseline, "
        "advance and uncertainty wording almost word for word (the bullets above are copied from FY2016 on purpose). "
        "Keep the Wexholt starting point of 1.1 Mbit/s and the 30% target as if still open, and do not cite the "
        "February 2016 or FY2017 results as the new baseline. In 'how resolved', present national roll-out to about "
        "5,200 cells, re-validation after vendor software and event-traffic refinement as the means of resolving the "
        "uncertainties, in R&D language. The NAICS handset study (June 2017 and February 2018) is the genuinely new "
        "element, about a third of the effort; mention it as one strand among several. Say the work stream closed in "
        "March 2018 with the programme, without describing it as roll-out or Hand-over."
    ),
)

AIF["PEL-2017-001"] = dict(
    field="Wireless communications engineering: physical-layer design - TDD guard periods, mixed numerology and slot structures for 5G New Radio at 3.5 GHz",
    dates="Prove phase continuing from FY2017; testbed re-based to Release 15 drafts in January 2018; continues into FY2019.",
    people=[P("NSL", FY), P("PRH", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's Kestlemoor testbed (8 masts, software-defined radios, built with Tamberley University) had over-the-air NR-like links at 100 MHz and 30 kHz subcarrier spacing, with 1.2 Gbit/s peak.",
        "Pellucid's FY2017 measurements found a phase-noise penalty of 2.3 dB at 15 kHz spacing against 0.6 dB at 30 kHz on 3.5 GHz, supporting 30 kHz for the band.",
        "3GPP approved the NR work item in March 2017. Contributions assumed self-contained TDD slots with a two-symbol guard period and allowed mixed numerologies on one carrier, mostly on the strength of simulation.",
        "No field data existed on interference between numerologies on one carrier, or on guard periods needed at macro range of 3-5 km.",
        "Pellucid's rural sites have cell radii up to 5 km, and its LTE TDD 2.6 GHz layer uses a fixed frame configuration.",
    ],
    advance=[
        "Field-measured guard-period requirements for self-contained NR slots up to 5 km range.",
        "Measured inter-numerology interference and the guard band needed for 15/30 kHz mixing on 100 MHz.",
        "Mini-slot latency under 1 ms one-way on real radios.",
        "A testbed aligned with Release 15 by March 2018.",
    ],
    unc=[
        ("How long the guard period must be at 3-5 km for self-contained slots at 30 kHz spacing.",
         "Propagation delay, timing advance and transceiver switching interact in ways the simulations idealised. Only range measurements could answer it."),
        ("How much interference arises between numerologies on one carrier with real filters.",
         "Inter-numerology leakage depends on filtering and oscillator quality in real hardware."),
        ("Whether HARQ turnaround within a self-contained slot is achievable at range.",
         "Processing and propagation budgets at 5 km had not been tested."),
    ],
    chron=[
        ("May 2017", "Mixed 15/30 kHz numerology on one 100 MHz carrier", "Leakage of -24 dBc at the boundary; a 4-resource-block guard needed"),
        ("July 2017", "Guard-period measurements at 1-5 km", "Two symbols sufficient to 3.2 km only; three symbols needed at 5 km"),
        ("September 2017", "Mini-slot user-plane latency test", "1.1 ms one-way against a 1 ms target"),
        ("November 2017", "Self-contained slot HARQ turnaround at range", "Feasible to 3 km only"),
        ("January 2018", "Testbed software re-based on December 2017 Release 15 drafts", "Testbed aligned with the frozen non-standalone specifications"),
        ("March 2018", "First Release 15-aligned link", "1.6 Gbit/s peak"),
    ],
    outcome=[
        "Guard-period and mixed-numerology requirements were quantified, giving new field evidence beyond the simulation basis of the standards work.",
        "The mini-slot latency target was narrowly missed (1.1 ms).",
        "Still open for FY2019: TDD frame alignment with neighbouring operators in 3.4-3.8 GHz, and final Release 15 alignment.",
    ],
)

AIF["PEL-2018-004"] = dict(
    field="Wireless communications engineering: radio interworking - uplink intermodulation and anchor selection for LTE-NR dual connectivity (EN-DC)",
    dates="Discover gate April 2017; Prove phase from July 2017, continuing into FY2019 ahead of the 5G launch.",
    people=[P("PRH", FY), P("OS", FY), P("NSL", FY)],
    baseline=[
        "3GPP Release 15 non-standalone (frozen December 2017) adds NR as a secondary leg to an LTE anchor (EN-DC). The handset may transmit on both uplinks at once.",
        "For band combinations such as LTE 1800 MHz with NR 3.5 GHz, simultaneous uplinks generate intermodulation products that can desensitise the handset's own LTE receiver. 3GPP allowed single-uplink operation for affected combinations but gave no field figures.",
        "Prototype handset chipsets in 2017 differed widely in RF front-end linearity, and none had been characterised for Pellucid's band combination.",
        "Anchor selection (which LTE cell should host the NR leg) and B1 measurement thresholds were vendor defaults tuned for lab conditions.",
        "Pellucid planned a 2019 launch with NR on 3.4 GHz anchored on its LTE 800, 1800 and 2600 MHz layers.",
    ],
    advance=[
        "Quantify the desensitisation in Pellucid's EN-DC band combination with real chipsets.",
        "An uplink strategy that avoids desensitisation while losing less than 15% of uplink throughput.",
        "NR leg addition success of at least 95% within 200 ms in a dense urban cluster.",
    ],
    unc=[
        ("How severe desensitisation from LTE 1800 plus NR 3.5 GHz uplink intermodulation is on real handsets.",
         "It depends on front-end linearity of unreleased chipsets and could only be measured."),
        ("Whether single-uplink operation can be confined to the conditions where it is needed without large throughput loss.",
         "The trade-off between desensitisation and uplink capacity depends on power headroom distributions not known before launch."),
        ("Which anchor-selection policy and B1 thresholds maximise NR availability when LTE and NR coverage footprints differ.",
         "The footprints differ by band and site, and no published policy covered Pellucid's layer mix."),
    ],
    chron=[
        ("April 2017", "Discover gate", "Band-combination risk analysis"),
        ("July 2017", "Lab intermodulation measurements with three prototype chipsets", "Desensitisation up to 14 dB on LTE 1800 downlink at high uplink power"),
        ("September 2017", "Static single-uplink (time-division) operation", "Desensitisation removed; uplink throughput 35% lower"),
        ("November 2017", "Simulation of switching between single and dual uplink on power headroom", "Predicted loss 9%; design for FY2019"),
        ("January 2018", "Anchor-selection policies trialled in the Wexholt pre-commercial cluster", "NR leg addition 88%"),
        ("March 2018", "B1 threshold and anchor-priority tuning", "NR leg addition 93% within 200 ms"),
    ],
    outcome=[
        "Desensitisation was quantified (up to 14 dB) and a static mitigation proved, at too high an uplink cost.",
        "Dynamic uplink path switching is designed but not yet built; it is the FY2019 work before launch.",
        "NR leg addition reached 93% against a 95% target, so it is still open.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Computer science: distributed systems - resource isolation and orchestration of end-to-end network slices on virtualised mobile core infrastructure",
    dates="Discover gate April 2017; Prove phase from June 2017, continuing into FY2019.",
    people=[P("TK", FY), P("MLG", FY), P("PEN", FY)],
    baseline=[
        "Network slicing was defined as a concept in the 2015 NGMN 5G white paper. 3GPP study TR 28.801 and draft TS 23.501 (2017) specified slice identifiers and selection in the 5G core, but no isolation mechanisms in RAN or transport.",
        "ETSI NFV MANO orchestrated individual VNFs, not multi-domain slices with service-level guarantees.",
        "On shared virtualised infrastructure, noisy-neighbour effects were documented for cloud workloads but not quantified for mobile core functions.",
        "Pellucid's virtualised core (FY2017) reached 41 Gbit/s per server with 0.8% session loss on failover. It could host dedicated core instances (the 4G DECOR feature) as a stand-in for 5G slices.",
        "Enterprise customers (ports, broadcasters) were asking for guaranteed latency that best-effort QoS classes could not promise.",
    ],
    advance=[
        "A slice information model mapping a service-level agreement to per-domain resources.",
        "A prototype orchestrator provisioning isolated slices in under 1 hour.",
        "Isolation such that one slice's p99 latency rises by less than 15% when another slice runs at 80% load.",
    ],
    unc=[
        ("How to translate an end-to-end SLA into resource allocations in each domain.",
         "No standard model existed, and the relationship between allocated resources and achieved latency was unknown."),
        ("Whether a shared virtualised core can isolate slices against noisy neighbours.",
         "Interference through shared caches, memory bandwidth and NICs is workload-specific and could only be measured."),
        ("How to keep orchestration consistent when provisioning across domains partly fails.",
         "Multi-domain transactional orchestration had no reference design."),
    ],
    chron=[
        ("April 2017", "Discover gate", "Scope based on NGMN and 3GPP drafts"),
        ("June 2017", "Slice information model v1", "Model covering core and transport parameters"),
        ("August 2017", "Prototype orchestrator on OpenStack and the virtualised core using dedicated core instances", "Two slices provisioned in 3.5 hours"),
        ("October 2017", "Noisy-neighbour test", "Slice B p99 latency up 140% when slice A at 80% CPU"),
        ("December 2017", "CPU pinning and separate NUMA domains per slice", "Latency increase cut to 12%"),
        ("February 2018", "Automated, transactional provisioning workflow", "Provisioning in 45 minutes; rollback on partial failure"),
        ("March 2018", "Review", "Core isolation achieved; transport and RAN open"),
    ],
    outcome=[
        "Core-domain isolation was achieved (12% p99 increase at 80% neighbour load) and provisioning took 45 minutes.",
        "Still open: transport isolation and RAN resource partitioning, carried into FY2019.",
        "No commercial slices were offered in this period.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - stateless, containerised 5G core network functions on the 3GPP service-based architecture",
    dates="Discover gate June 2017; Prove phase from August 2017, continuing into FY2019.",
    people=[P("TK", FY), P("LPO", FY)],
    baseline=[
        "3GPP's 5G service-based architecture (draft TS 23.501 and TS 23.502 in 2017, frozen June 2018) defines core functions (AMF, SMF, UPF) as services talking over HTTP/2 REST interfaces.",
        "No vendor 5G core products were available in 2017.",
        "Containers and Kubernetes were maturing for IT workloads, but no telco network function had been published running statelessly on them at carrier scale.",
        "Pellucid's VM-based virtualised core kept replicated state inside each instance and saturated at 6 million subscribers per cluster before the FY2018 sharding work.",
        "Moving UE context out of the function into an external store adds a network round trip for every procedure, and the latency cost was unpublished.",
    ],
    advance=[
        "Prototype AMF, SMF and UPF as containers with externalised state.",
        "Registration under 150 ms and failover of any pod in under 1 s.",
        "A containerised user plane above 15 Gbit/s per server.",
    ],
    unc=[
        ("Whether externalising UE context keeps registration latency acceptable.",
         "Each procedure needs several state reads and writes, and their latency under load was unknown."),
        ("How to achieve sub-second failover with Kubernetes, whose scheduler was not designed for it.",
         "Kubernetes liveness and rescheduling timing at the time were seconds or more."),
        ("Whether a container user plane can approach VM data-plane performance.",
         "Container networking for SR-IOV was immature and unmeasured for this workload."),
    ],
    chron=[
        ("June 2017", "Discover gate", "Architecture from draft TS 23.501 and 23.502"),
        ("August 2017", "AMF and SMF prototypes with in-memory state", "Registration 340 ms"),
        ("October 2017", "State moved to an external replicated in-memory store", "Registration 410 ms; failover 6 s"),
        ("December 2017", "Alignment with December 2017 drafts", "Interfaces updated"),
        ("January 2018", "Local caching with write-behind to the store", "Registration 160 ms"),
        ("March 2018", "Containerised UPF with SR-IOV; faster health probing", "18 Gbit/s per server; failover 2.3 s"),
    ],
    outcome=[
        "Feasibility of stateless functions was shown, with registration at 160 ms.",
        "Failover (2.3 s) misses the 1 s target and continues into FY2019.",
        "Remains in Prove.",
    ],
)

AIF["PEL-2018-002"] = dict(
    field="Computer science: distributed and real-time systems - low-latency application hosting and mobility at mobile network edge sites",
    dates="Discover gate April 2017 (following FY2017 feasibility study); Prove phase from June 2017, continuing into FY2019.",
    people=[P("MAF", FY), P("TK", FY)],
    baseline=[
        "ETSI MEC phase 1 specifications (2016-2017) defined a framework and application-enablement APIs for hosting applications near the radio network.",
        "In 4G, breaking traffic out at an edge site needed local gateways or traffic offload that bypassed central charging and lawful intercept, which operators could not accept.",
        "Pellucid's FY2017 feasibility study measured 45 ms application round-trip through the central core.",
        "No published MEC design kept a user's application session alive when the user moved to an area served by a different edge site.",
        "Target applications (vehicle warnings, cloud gaming, video analytics) need under 10-20 ms round trip.",
    ],
    advance=[
        "Application round-trip under 10 ms via edge hosting.",
        "Charging and lawful intercept preserved with local breakout.",
        "Session continuity across edge sites with under 100 ms interruption.",
    ],
    unc=[
        ("How to break out traffic locally in 4G while keeping charging and lawful intercept intact.",
         "The 4G architecture centralised these functions, and no compliant local-breakout design was published."),
        ("Whether application state can move between edge sites fast enough when users move.",
         "Migration timing depends on the application and network path, and had not been measured."),
        ("How clients should discover the nearest edge instance.",
         "DNS and anycast behaviour inside a mobile network was untested for this purpose."),
    ],
    chron=[
        ("April 2017", "Discover gate", "Requirements from three trial applications"),
        ("June 2017", "Two edge sites built at Wexholt and Castlebrook", "OpenStack hosts at aggregation sites"),
        ("August 2017", "Local breakout through a distributed gateway", "Round trip 14 ms"),
        ("October 2017", "Mirrored charging and interception records", "Compliance checks passed"),
        ("December 2017", "Movement between edge sites", "Sessions reset in 100% of cases"),
        ("February 2018", "Anycast discovery with application-level reconnection", "Interruption 2.8 s"),
    ],
    outcome=[
        "14 ms round trip achieved; 10 ms target not met.",
        "Mobility interruption of 2.8 s is far above target. State migration is the FY2019 work.",
        "No commercial edge services in this period.",
    ],
)

AIF["PEL-2016-007"] = dict(
    field="Computer science: distributed systems - horizontally scalable, overload-resilient control plane for virtualised mobile packet core",
    dates="Prove phase continuing from FY2017; continues into FY2019 (geo-redundancy).",
    people=[P("TK", FY), P("LPO", FY)],
    baseline=[
        "At the start of the year Pellucid's virtualised core reached 41 Gbit/s per server, 0.8% session loss on failover and 0.3 ms p99 jitter, and had carried commercial trial traffic since January 2017.",
        "Its control plane saturated at 6 million subscribers in load tests (March 2017), against Pellucid's 20 million.",
        "Published virtualised MME designs scaled by adding whole instances with static subscriber allocation, so rebalancing dropped sessions.",
        "After regional outages, mass re-attachment (signalling storms) can exceed normal attach rates tenfold; hardware cores relied on proprietary overload controls.",
        "3GPP overload mechanisms (for example back-off timers) existed, but their effect on a virtualised core had not been studied.",
    ],
    advance=[
        "A control plane scaling to 20 million subscribers with attach latency under 150 ms.",
        "Scale-out and rebalancing with under 0.5% session disruption.",
        "Recovery from a regional-outage storm without collapse.",
    ],
    unc=[
        ("How to partition and rebalance subscribers across instances without dropping sessions.",
         "Rebalancing interacts with in-flight procedures, and the disruption could not be predicted."),
        ("Whether a distributed state store can meet latency at 20 million subscribers.",
         "Store performance under mobile-core access patterns was unknown."),
        ("How to admit storm traffic without overload collapse.",
         "Admission behaviour combines network timers and device behaviour."),
    ],
    chron=[
        ("June 2017", "Sharded MME with consistent hashing", "11 million subscribers"),
        ("August 2017", "Rebalancing on scale-out", "4% session drops"),
        ("October 2017", "Replicated distributed state store with staged migration", "18 million subscribers; attach 135 ms; drops 0.3%"),
        ("December 2017", "Storm test: 2.1 million attaches in 5 minutes", "Overload collapse"),
        ("February 2018", "Admission control with back-off", "Recovery in 7 minutes with no collapse"),
        ("March 2018", "Lab load test", "20 million subscribers, attach 140 ms"),
    ],
    outcome=[
        "Scale and storm resilience were achieved in the lab.",
        "Geo-redundancy across two data centres remains for FY2019.",
        "Operational expansion of the core is excluded.",
    ],
)

AIF["PEL-2016-009"] = dict(
    field="Wireless communications engineering: narrowband IoT - coverage-enhancement thresholds and control-channel capacity for deep-indoor NB-IoT",
    dates="Final Prove phase April 2017 to March 2018; codified March 2018; project closed.",
    people=[P("TK", FY), P("PRH", FY)],
    baseline=[
        "At the start of the year Pellucid's NB-IoT network delivered 99.1% of mobile-terminated data to power-saving meters, with signalling peaks cut to 2.1 times average by randomised back-off.",
        "Coverage reached 161 dB at repetition level 2, with capacity of about 38,000 devices per cell per day.",
        "3GPP Release 13 defines three coverage-enhancement levels with repetition up to 2,048 times, chosen by RSRP thresholds the operator sets.",
        "Published dimensioning guidance relied on link-level simulation and ignored the capacity cost of devices sitting in high-repetition classes.",
        "In the pilot, 22% of meters sat in the deepest coverage class, consuming most of the radio resources.",
    ],
    advance=[
        "At least 162 dB coverage.",
        "Capacity of at least 30,000 devices per cell per day with a realistic deep-indoor mix.",
        "Validated threshold and control-channel settings.",
    ],
    unc=[
        ("Where to set coverage-class thresholds to minimise the high-repetition population without losing devices.",
         "Threshold effects depend on measurement error of real devices."),
        ("How to configure the NPDCCH search space for mixed classes.",
         "Interaction effects unpublished."),
        ("Whether 162 dB can be achieved without unacceptable capacity cost.",
         "Only field tests could show."),
    ],
    chron=[
        ("June 2017", "Coverage-class threshold tuning", "Deepest-class share from 22% to 14%"),
        ("September 2017", "NPDCCH search-space configuration", "Capacity up 18%"),
        ("November 2017", "Deep-indoor coverage measurements", "162.5 dB"),
        ("January 2018", "Validation with about 1.1 million meters", "Capacity 34,000 per cell per day"),
        ("March 2018", "Prove gate and codification", "Passed"),
    ],
    outcome=[
        "Targets met; project closed March 2018.",
        "Commercial meter roll-out excluded.",
        "No open items.",
    ],
)

AIF["PEL-2018-007"] = dict(
    field="Computer science: data privacy - differentially private aggregation of mobile-network location events at small-area level",
    dates="Discover gate May 2017; Prove phase from July 2017, continuing into FY2019 (closed November 2018).",
    people=[P("LPO", FY), P("TK", FY)],
    baseline=[
        "GDPR applies from 25 May 2018. Network-event location data is personal data, and aggregated footfall products relied on k-anonymity thresholds without formal guarantees.",
        "Differential privacy offers formal guarantees by adding calibrated noise (for example the Laplace mechanism), but published applications to location counts reported very large errors at small areas.",
        "A single user can generate dozens of events per hour, which makes the query's sensitivity large.",
        "Pellucid supplies hourly footfall to local authorities at ward level, about 5,500 residents per ward.",
        "Naive Laplace noise on Pellucid's raw counts gave a 64% median error at ward level at a daily epsilon of 1.",
    ],
    advance=[
        "Formal differential privacy at a daily epsilon of 1 or less.",
        "Median error under 10% at ward level, hourly.",
        "Consistent outputs across a region, ward and output-area hierarchy.",
    ],
    unc=[
        ("How to bound each user's contribution without biasing counts.",
         "Truncation bias depends on mobility patterns."),
        ("How to allocate a privacy budget across hierarchy levels and hours.",
         "Optimal allocation for this data was unknown."),
        ("Whether consistency post-processing improves accuracy.",
         "Effects on small counts not established."),
    ],
    chron=[
        ("May 2017", "Discover gate", "Requirements"),
        ("July 2017", "Laplace noise on raw counts", "64% median error"),
        ("September 2017", "Contribution bounding to 4 events per user per hour", "31%"),
        ("November 2017", "Hierarchical budget allocation", "14%"),
        ("January 2018", "Consistency post-processing", "11%"),
    ],
    outcome=[
        "Error reduced to 11% under formal privacy.",
        "Target of 10% still open into FY2019.",
        "Product launch excluded.",
    ],
)
