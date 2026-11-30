from pel_common import P
FY = 2016

CONTEXT = (
    "Pellucid Networks plc is a FTSE 100 UK mobile operator with about 19 million mobile connections, Corvane fixed "
    "wireless broadband, enterprise and wholesale businesses. Turnover for the year to 31 March 2016 was £4.62bn, "
    "with 11,800 staff, 1,650 of them in R&D cost centres in the Networks and Technology division. 4G data traffic "
    "grew about 70% in the year and city-centre macro cells were running out of capacity, so CEO Rebecca Thornbury "
    "launched CityGrid, a plan for 6,000 small cells on street furniture by 2018. R&D, led by CTO Dr Alasdair "
    "Penhaligon, concentrated on spectral efficiency (massive MIMO on Pellucid's 2.6 GHz TDD holding), "
    "densification (the DENSE programme), a virtualised core (VCORE) and backhaul (LIGHTPATH), mostly at the "
    "Ashenfield Park Technology Centre and the Kestlemoor outdoor test range. Every work package passes Discover, "
    "Prove and Hand-over gates, and only Discover and Prove work is flagged as R&D. The claim covers 418 flagged "
    "work packages. Head of Tax Hannah Kilbride owns it, and Thornleigh Tax LLP prepares the technical narrative "
    "after interviewing programme leads. Staff costs come from weekly TimeLog bookings, plus a stratified interview "
    "sample for non-booking staff, under a methodology agreed with HMRC's Customer Compliance Manager in November "
    "2015."
)

ERA = ("Period April 2015 to March 2016. Use: LTE-Advanced, 3GPP Releases 10-13, eICIC/FeICIC, almost-blank "
       "subframes, small cells, SON, ETSI NFV, OpenStack, SDN and OpenFlow, VoLTE, Wi-Fi calling, Hadoop/Spark, "
       "GSMA FS.11. Avoid as anachronistic: 5G NR as deployable technology, Release 15 or later, O-RAN, Kubernetes, "
       "cloud-native, network slicing, deep learning or AI for networks, and any event after March 2016.")

EXTRA = {
    "PEL-2016-001": "The work ran from Discover in April 2015 to a Prove gate in March 2016 in the 64-cell Wexholt cluster. It combined a central scheduler, cell-range-expansion tuning and backhaul signalling measurements, and the Hand-over gate for national CityGrid roll-out followed.",
    "PEL-2016-007": "By March 2016 a hybrid state-replication design had cut session loss on failover from 100% to 6% at 140 ms attach latency. Data-plane throughput (11 Gbit/s per server) remained the main open problem.",
    "PEL-2016-005": "Two pre-commercial 64-transmitter units on Wexholt rooftops and an 1,800-point channel-sounding campaign traced the shortfall to channel-state ageing and calibration drift. That diagnosis sets the agenda for FY2017.",
    "PEL-2016-002": "Measurement reports from the Wexholt and Ashenfield business-park clusters were turned into interference graphs. Adding 12 cells forced a re-plan of 58% of PCIs, so incremental methods are needed next year.",
    "PEL-2016-008": "A 2.3-million-call trace campaign found three race conditions between IMS session transfer and circuit-switched bearer set-up. Timer redesign brought SRVCC drops to 1.8%, and Wi-Fi-to-LTE handover drops linked to IPsec rekeying were found.",
    "PEL-2016-004": "Accelerometers on 30 lamp posts measured sway of up to 2.4 degrees in gusts. A first steerable-array prototype reached 99.7% availability on a four-hop chain, short of the 99.95% target.",
    "PEL-2016-006": "Error-vector measurements on six generations of remote radio units showed that phase noise capped usable SINR. Hardware-aware CQI offsets and an adaptive outer loop raised 256QAM use to 17% in the lab.",
    "PEL-2016-010": "A six-ROADM, eight-router lab at Ashenfield tested an OSNR-aware abstraction that cut optically infeasible paths from 18% to 2%. Centralised restoration still took 340 ms.",
    "PEL-2016-012": "Fourteen days of interconnect traffic (about 9 billion messages) trained a sequence model with roaming-partner baselines. It ran at 34,000 messages per second in shadow mode with a 3% false-positive rate.",
    "PEL-2016-009": "Work began after the September 2015 3GPP work item, using pre-standard test equipment. In-band operation degraded adjacent LTE resource blocks by 0.8 dB, and coverage of 158 dB was measured against 164 dB claimed.",
    "PEL-2016-003": "Lab and venue coexistence tests found Wi-Fi throughput losses of 30-45% under the energy-detection thresholds then proposed, far worse than published simulations. The next step is an adaptive contention scheme.",
    "PEL-2016-013": "The prototype streaming pipeline on Spark achieved 12-minute end-to-end latency at 9 TB a day. The work continues next year to reach sub-minute latency with partitioning by cell and time.",
    "PEL-2016-020": "Trackside measurements on a main-line corridor found that standard handover parameters failed at 200 km/h because of Doppler and short dwell times. Predictive approaches using train position from the rail operator's signalling feed are planned for the following year.",
    "PEL-2016-011": "The flow-statistics classifier reached 81% accuracy in identifying video quality tiers without payload inspection. That was not enough for optimisation decisions, and the project closed at year end.",
    "PEL-2016-015": "Crowdsourced MDT measurements were biased by handset model and uncertain reported location. Bias correction was scoped for the following year and coverage-map error remained above 6 dB against drive-test ground truth on 400 km of routes.",
    "PEL-2016-016": "Geostationary latency of about 600 ms broke TCP throughput and VoLTE quality at remote sites. Header compression and TCP acceleration were trialled at four sites in the year.",
    "PEL-2016-014": "Field tests in 12 buildings combined handset GNSS, Wi-Fi and cell-timing data. Errors were within 50 m in 64% of calls, and the study closed with design recommendations for the handset location protocol.",
    "PEL-2016-017": "Passive intermodulation and uplink noise rise limited capacity in one stadium. Digital DAS mitigation recovered part of the uplink margin, and the project closed after one event season with findings passed to venue planning.",
    "PEL-2016-021": "Measurements of narrow LTE carriers beside residual UMTS carriers in 2100 MHz needed guard bands; measurements set the minimum separation for Pellucid's equipment mix, including two older UMTS radio generations, before the project closed in March 2016.",
    "PEL-2016-019": "Mostly integration with handset makers. The R&D element was recovering profile downloads interrupted mid-session, which failed in 7% of early attempts and was fixed by a resumable transfer design tested on 40 handset models.",
}

AIF = {}

AIF["PEL-2016-001"] = dict(
    field="Wireless communications engineering: radio resource management - inter-layer interference coordination in LTE heterogeneous networks",
    dates="Discover gate April 2015; Prove phase June 2015 to February 2016; Prove gate passed March 2016. The R&D in this period ends in March 2016.",
    people=[P("ILS", FY), P("PRH", FY), P("NSL", FY)],
    baseline=[
        "3GPP Release 10 eICIC and Release 11 FeICIC define almost-blank subframes (ABS) that a macro cell mutes so small cells can serve edge users, but the standards leave the choice of ABS pattern to the operator and vendor.",
        "As of April 2015, vendor features and published field results used static or slowly configured ABS patterns (for example a fixed 2/8 ratio), tuned per cluster by hand and changed at most weekly.",
        "Published adaptive ABS schemes were simulation-only and assumed ideal X2 links with under 1 ms latency; Pellucid's street-level small cells reach the macro layer over backhaul with 8-25 ms X2 latency and occasional loss.",
        "In Pellucid's 64-cell Wexholt trial cluster under nine macro sectors, 5th-percentile (cell-edge) downlink throughput was 1.1 Mbit/s with static ABS and a 6 dB cell-range-expansion bias.",
        "A large CRE bias moved users onto small cells but left them in strong macro interference whenever the ABS pattern did not match load, so static patterns either wasted macro capacity or failed edge users.",
        "No published method jointly adapted ABS ratio and CRE bias at second-level timescales across a live multi-layer cluster with realistic backhaul.",
    ],
    advance=[
        "A centralised, load-adaptive ABS scheduler that recomputes per-macro ABS ratios every second from load reports and coordinates them with CRE bias across a whole cluster.",
        "Target: at least a 30% gain in 5th-percentile throughput compared with the static configuration.",
        "Constraint: macro-layer capacity loss under 5%, and coordination signalling under 1% of small-cell backhaul capacity.",
        "This advances the field because it shows load-adaptive inter-layer coordination working over non-ideal backhaul. The literature had only shown this in simulation with ideal X2.",
    ],
    unc=[
        ("Whether ABS patterns could be recomputed centrally and applied fast enough to track load with 8-25 ms X2 latency and one-second reporting, without control-loop oscillation.",
         "Stability of a centralised loop with variable delay over many coupled cells is not given in the standards or literature; published schemes assumed ideal backhaul, and the behaviour could only be found by experiment."),
        ("How to protect macro users when the ABS ratio rises, because each muted subframe removes macro capacity, and where the trade-off lies at real traffic mixes.",
         "The trade-off depends on the spatial load distribution of a real network, which simulation models of the time represented poorly."),
        ("Whether coordination signalling across 64 small cells would fit within constrained street-level backhaul.",
         "Signalling volume depends on the reporting design and load dynamics; there was no published measurement for a cluster of this size."),
        ("How ABS adaptation interacts with CRE bias and handover, since changing either moves users between layers and changes the load the other responds to.",
         "The joint behaviour is a coupled system effect that vendors' separate features did not model."),
    ],
    chron=[
        ("April 2015", "Discover gate; review of 3GPP Rel-10/11 specifications and published adaptive-ABS studies", "Gap confirmed: no field evidence for adaptive ABS over non-ideal backhaul"),
        ("June 2015", "System simulator calibrated against 14 days of drive-test and counter data from the Wexholt cluster", "Simulator matched measured edge throughput to within 8%"),
        ("August 2015", "Scheduler v1 deployed at 1 s update period", "Oscillation in ABS ratio in 3 of 9 macro sectors; edge gain 12%"),
        ("October 2015", "Scheduler v2 with hysteresis and exponential load smoothing", "Oscillation eliminated; edge gain 21%; macro capacity loss 4.1%"),
        ("December 2015", "Joint optimisation of CRE bias (4-9 dB) with ABS ratio", "Edge gain 31%; handover failure rate unchanged at 0.9%"),
        ("February 2016", "Six-week full-cluster trial at busy-hour load", "Cell-edge throughput up 38% (1.1 to 1.52 Mbit/s); macro loss 3.2%; X2 signalling 0.4% of backhaul"),
        ("March 2016", "Prove gate review of trial results", "Gate passed; design documented for Hand-over"),
    ],
    outcome=[
        "The central question (stable second-level ABS adaptation over non-ideal backhaul) was answered positively in February 2016. Targets were met: +38% edge throughput, 3.2% macro loss and 0.4% signalling overhead.",
        "The Prove gate was passed in March 2016 and the design was codified for Hand-over to network engineering for CityGrid roll-out from FY2017. Roll-out and per-city tuning are not R&D.",
        "One narrower question stays open for FY2017: whether FeICIC gains hold for the new handset category with CRS-interference-cancellation receivers, which changes the interference model.",
    ],
)

AIF["PEL-2016-007"] = dict(
    field="Computer science: distributed systems - fault-tolerant state replication for virtualised mobile packet-core functions",
    dates="Discover gate April 2015; Prove phase continuing at year end (March 2016) into FY2017.",
    people=[P("TK", FY), P("PEN", FY), P("LPO", FY)],
    baseline=[
        "ETSI NFV ISG phase 1 (2013-2014) proofs of concept showed virtualised EPC functions (MME, S-GW, P-GW) running on commodity servers, but keeping subscriber session state in VM memory, so a VM or host failure lost all sessions on it.",
        "Published NFV availability work treated a VNF as a stateless service behind a load balancer, which does not hold for mobility-management state such as bearer contexts and tracking-area data.",
        "Hardware EPC platforms achieved 99.999% availability with proprietary active-standby state mirroring over dedicated backplanes, which have no equivalent in an OpenStack environment.",
        "Vendor virtualised gateways on OpenStack in 2015 reached 8-10 Gbit/s per server against about 80 Gbit/s for hardware gateways, with hypervisor jitter affecting latency-sensitive traffic.",
        "Pellucid's target attach latency is under 150 ms; synchronous replication approaches from database practice added hundreds of milliseconds.",
    ],
    advance=[
        "A virtualised core design in which session state survives VM or host failure: under 1% of sessions lost and recovery within 3 s.",
        "Overall service availability of 99.999% on commodity servers, matching hardware EPC.",
        "Replication that keeps attach latency under 150 ms at 1.2 million simulated subscribers.",
        "Groundwork for data-plane throughput of 40 Gbit/s per server (FY2017 objective).",
    ],
    unc=[
        ("How to replicate session state without pushing attach and handover latency beyond 150 ms.",
         "Mobile-core state changes at high rates and with strict ordering; the latency cost of different replication strategies on virtualised infrastructure had not been published and depended on the hypervisor and network behaviour."),
        ("How to keep state consistent when the network partitions between replicas (split-brain) without dropping or duplicating bearers.",
         "Standard consensus protocols assume tolerance of latency that the core cannot accept, so a competent architect could not simply apply them."),
        ("Whether OpenStack scheduling and hypervisor jitter allowed predictable failover times.",
         "Failover timing depended on the interaction of the cloud scheduler with VNF health-checking, which vendors had not characterised."),
    ],
    chron=[
        ("April 2015", "Discover gate; review of ETSI NFV PoC reports and vendor VNF designs", "Session-loss-on-failover identified as the blocking issue"),
        ("June 2015", "24-server NFV lab built at Ashenfield with OpenStack", "Baseline: 100% session loss on host failure"),
        ("August 2015", "Synchronous replication of all session state", "Session loss 0%, but attach latency 410 ms (target 150 ms)"),
        ("October 2015", "Asynchronous checkpointing every 200 ms", "Attach latency 120 ms but 14% session loss on failover"),
        ("December 2015", "Hybrid design: synchronous replication for bearer state, asynchronous for mobility state", "Session loss 6%; attach latency 140 ms"),
        ("February 2016", "72-hour soak test with 1.2 million simulated subscribers and injected failures", "Availability 99.997%; failover time 2.4 s"),
        ("March 2016", "Data-plane benchmarking of the same design", "11 Gbit/s per server: far below the 40 Gbit/s needed"),
    ],
    outcome=[
        "Session loss on failover fell from 100% to 6% while attach latency stayed at 140 ms. The 1% loss target was not met.",
        "Availability reached 99.997% against a 99.999% target.",
        "Data-plane throughput (11 Gbit/s per server) emerged as the second uncertainty; it is carried into FY2017.",
        "The work remains in Prove; no virtualised core carried commercial traffic in this period.",
    ],
)

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - multi-user massive MIMO in LTE TDD field conditions",
    dates="Discover gate April 2015; field Prove phase July 2015 to March 2016; continues into FY2017.",
    people=[P("PRH", FY), P("NSL", FY), P("PEN", FY)],
    baseline=[
        "Theory of non-cooperative massive MIMO published from 2010 predicted large multi-user gains from many antennas using uplink-downlink channel reciprocity in TDD.",
        "3GPP Release 13 FD-MIMO (2015-16) standardised up to 16 CSI-RS ports; 64-element arrays relied on SRS-based reciprocity outside the codebook framework.",
        "Published system simulations predicted about 4.5 times the cell spectral efficiency of 2T2R with 64 antennas, assuming ideal channel state information and perfectly calibrated RF chains.",
        "Field results published by 2015 were mostly with stationary users or in lab environments; dense urban measurements with moving users were scarce.",
        "Pellucid holds 40 MHz of 2.6 GHz TDD spectrum (configuration 2) and its city-centre sites were capacity-limited.",
    ],
    advance=[
        "Measure the multi-user MIMO gain achievable from 64T64R arrays in dense urban field conditions and explain any gap from theory.",
        "Achieve at least 3 times the cell capacity of 2T2R in the field (FY2016-17 target).",
        "Produce a quantified model of channel-state ageing and calibration drift that does not exist in the public literature.",
    ],
    unc=[
        ("How quickly SRS-derived channel state ages for pedestrian and vehicle users at 2.6 GHz with 5-10 ms SRS periodicity, and how much MU-MIMO gain this destroys.",
         "Ageing depends on real scattering and user mobility; simulation channel models of the time were not validated for 64-element arrays in UK city streets."),
        ("Whether reciprocity calibration of 64 RF chains could stay accurate as temperature and component ageing change.",
         "Calibration drift behaviour of pre-commercial arrays was not documented and could only be measured."),
        ("How users should be grouped for co-scheduling when real angular spread is wider than models assume.",
         "Grouping algorithms in the literature assumed idealised geometry; it was not known how they would perform on measured channels."),
    ],
    chron=[
        ("April 2015", "Discover gate; literature and Rel-13 review", "Test plan defined for 64T64R field evaluation"),
        ("July 2015", "Two pre-commercial 64T64R units installed on Wexholt rooftops", "Units live on 20 MHz TDD carriers"),
        ("September 2015", "Single-user beamforming tests", "Beamforming gain 5.1 dB, close to prediction"),
        ("November 2015", "Multi-user MIMO with up to 8 layers at busy hour", "Capacity gain 2.1 times 2T2R against 4.5 times simulated"),
        ("January 2016", "Channel-sounding campaign at 1,800 measurement points", "Channel correlation fell below 0.7 within 10 ms for users at 30 km/h; calibration drift 2.5 degrees per 10 degrees C"),
        ("March 2016", "Root-cause analysis and model fitting", "CSI ageing and calibration drift explain about 80% of the gap"),
    ],
    outcome=[
        "The field gain was measured at 2.1 times against a 4.5 times prediction, and the causes were identified and quantified. That is new knowledge, not available in published sources.",
        "The 3 times capacity target was not reached in this period.",
        "FY2017 will develop SRS-based reciprocity calibration and grouping robust to channel ageing.",
    ],
)

AIF["PEL-2016-002"] = dict(
    field="Wireless communications engineering: self-organising networks - automatic PCI and neighbour planning for dense LTE small-cell clusters",
    dates="Discover gate May 2015; Prove phase continuing at March 2016; closes in FY2017.",
    people=[P("ILS", FY), P("PRH", FY)],
    baseline=[
        "3GPP Release 8/9 SON defines automatic neighbour relations (ANR) and physical cell ID (PCI) selection, with 504 PCIs available.",
        "Vendor ANR and PCI tools were designed for macro densities; above about 40 small cells per km2 Pellucid saw PCI confusion (two neighbours sharing a PCI), with handover failures of 4.5% in affected areas.",
        "Published graph-colouring approaches to PCI allocation assumed a known neighbour graph from planning tools, which is inaccurate at street level.",
        "Reference-signal collisions (PCI mod 3 and mod 30) further constrain allocations and were not handled by the vendor tools in small-cell layers.",
        "CityGrid plans up to 120 small cells per km2 in city centres.",
    ],
    advance=[
        "Automatic PCI and neighbour planning valid at more than 100 cells per km2 with handover failure under 1% and no manual planning.",
        "A method to derive the interference and neighbour graph from UE measurement reports rather than planning predictions.",
        "Allocation that remains stable as cells are added.",
    ],
    unc=[
        ("Whether a usable neighbour and interference graph could be built from sparse, location-biased UE measurement reports.",
         "Measurement reports are sampled by where users are, not uniformly; the error of graphs built this way was unknown."),
        ("How to satisfy mod-3 and mod-30 constraints and confusion-free constraints at once in dense graphs.",
         "The combined colouring problem had not been studied for small-cell densities; it was unclear whether feasible solutions existed with 504 PCIs."),
        ("Whether allocations could stay stable when cells are added, avoiding network-wide re-plans.",
         "Graph-colouring re-plans are globally coupled; no published incremental method fitted these constraints."),
    ],
    chron=[
        ("May 2015", "Discover gate", "Problem framed against Rel-9 SON"),
        ("July 2015", "Harvesting measurement reports from Wexholt (64 cells) and Ashenfield business-park (38 cells) clusters", "3.1 million reports collected"),
        ("September 2015", "Graph construction and greedy colouring", "PCI collisions down 55%"),
        ("November 2015", "Mod-3 and mod-30 constraints added", "Collisions down 70%; handover failure 1.6%"),
        ("January 2016", "Addition of 12 cells to Wexholt cluster", "Re-plan changed 58% of PCIs: unstable"),
        ("March 2016", "Incremental re-colouring approach scoped", "Design for FY2017"),
    ],
    outcome=[
        "Measurement-based graphs proved workable, cutting collisions by 70% and handover failures to 1.6%.",
        "Stability under cell additions was unresolved at year end and carries into FY2017.",
        "Operational planning use is not part of the R&D.",
    ],
)

AIF["PEL-2016-008"] = dict(
    field="Telecommunications engineering: mobility management - voice call continuity between VoLTE, Wi-Fi calling and circuit-switched networks",
    dates="Discover gate April 2015; Prove phase to March 2016; final work in FY2017 (closed July 2016).",
    people=[P("TK", FY), P("LPO", FY)],
    baseline=[
        "3GPP Release 8/9 single radio voice call continuity (SRVCC) defines handover of IMS voice calls to 3G/2G circuit-switched networks; Pellucid launched VoLTE in 2015.",
        "In mixed-vendor border areas (Nordic-vendor LTE, East Asian-vendor 3G) SRVCC dropped 4-6% of calls against under 1% on single-vendor islands.",
        "Specifications define the procedures but not the interplay of IMS, MSC-server and eNodeB timers across vendors; no vendor documentation covered the combination.",
        "Wi-Fi calling via an ePDG uses IPsec tunnels; handover from Wi-Fi to LTE was specified but field drop rates were undocumented.",
        "Industry reports of the time cited SRVCC drop rates of 2-3% as typical.",
    ],
    advance=[
        "SRVCC drop rate below 0.5% in mixed-vendor areas.",
        "Wi-Fi to LTE handover drops below 0.5%.",
        "A documented model of the cross-vendor timer interactions behind the drops.",
    ],
    unc=[
        ("Which race conditions between IMS session transfer and circuit-switched bearer set-up cause the drops.",
         "The causes span three vendors' implementations; they were not documented and could only be found by tracing."),
        ("Whether timer changes could remove the races without increasing other failures.",
         "Timers interact; changing one shifts failures elsewhere in ways not predictable from the specifications."),
        ("Why Wi-Fi to LTE handover failed when IPsec rekeying coincided with handover, and how to avoid it.",
         "The interaction of IPsec rekey timing with handover was not described in standards or vendor material."),
    ],
    chron=[
        ("April 2015", "Discover gate", "Drop rate baseline confirmed at 4-6%"),
        ("June 2015", "Trace campaign across 2.3 million calls", "Data for root-cause analysis"),
        ("August 2015", "Root-cause analysis", "Three race conditions identified"),
        ("October 2015", "Timer redesign trialled in two regions", "Drops fell to 2.6%"),
        ("December 2015", "Pre-emptive measurement-gap scheduling added", "Drops fell to 1.8%"),
        ("February 2016", "ePDG handover tests", "IPsec rekey collisions caused 2.7% drops on Wi-Fi to LTE"),
        ("March 2016", "Rekey timing changes tested in lab", "Wi-Fi to LTE drops 0.9% in lab"),
    ],
    outcome=[
        "SRVCC drops fell from 4-6% to 1.8%; the 0.5% target remained open.",
        "Wi-Fi to LTE handover cause found; lab fix at 0.9%.",
        "Remaining work is carried into FY2017; deployment of timer settings across the network is excluded.",
    ],
)

AIF["PEL-2016-004"] = dict(
    field="Microwave and millimetre-wave communications engineering: multi-hop 60 GHz backhaul on non-rigid street-furniture mounts",
    dates="Discover gate May 2015; Prove phase continuing at March 2016.",
    people=[P("EVP", FY), P("MLG", FY), P("ILS", FY)],
    baseline=[
        "The 57-66 GHz V-band is licence-exempt in the UK; commercial 60 GHz links in 2015 were single-hop rooftop products with 1-2 degree beamwidths.",
        "Oxygen absorption of about 15 dB/km limits hop length; availability models (ITU-R rain and propagation recommendations) assume rigid mounts.",
        "Lamp posts sway 0.5-2 degrees or more in wind, which was not characterised in published link-availability work.",
        "No commercial or published multi-hop 60 GHz mesh had been demonstrated on street furniture at carrier-grade availability.",
        "Pellucid needs fibre-free backhaul for CityGrid small cells.",
    ],
    advance=[
        "Multi-hop 60 GHz mesh on lamp posts with 99.95% availability over a 4-hop chain at at least 1 Gbit/s.",
        "Characterise lamp-post sway against beamwidth and define compensating techniques.",
        "Establish a basis for electronically steered tracking and mesh rerouting.",
    ],
    unc=[
        ("How pole sway dynamics relate to beamwidth and outage probability.",
         "Sway depends on pole type, height and wind; no data set existed for UK street furniture."),
        ("Whether wider beams or steerable arrays could hold alignment without losing too much gain.",
         "The trade-off between beamwidth, gain and hop length on moving mounts was unknown."),
        ("How multiple hops interfere when sharing channels in dense meshes.",
         "Interference geometry of street-level V-band meshes had not been measured."),
    ],
    chron=[
        ("May 2015", "Discover gate", "Test design"),
        ("July 2015", "30 lamp posts instrumented with accelerometers and links in Wexholt", "Data collection begins"),
        ("September 2015", "Sway analysis", "Sway up to 2.4 degrees in 50 km/h gusts; outages when misalignment exceeds 1.2 degrees"),
        ("November 2015", "Wider 3-degree beams trialled", "Gain loss limits hops to 90 m"),
        ("January 2016", "Steerable-array prototype (plus or minus 10 degrees) from a UK start-up", "Holds alignment in moderate wind"),
        ("March 2016", "4-hop chain test", "Availability 99.7% against 99.95% target"),
    ],
    outcome=[
        "Sway characterised and outage mechanism quantified.",
        "Availability of 99.7% on four hops; target not met.",
        "Beam tracking and mesh rerouting carry into FY2017.",
    ],
)

AIF["PEL-2016-006"] = dict(
    field="Wireless communications engineering: link adaptation - phase-noise-aware 256QAM and four-branch uplink receive diversity on legacy LTE radios",
    dates="Discover gate April 2015; Prove phase to March 2016; closes in FY2017 (August 2016).",
    people=[P("PRH", FY), P("NSL", FY)],
    baseline=[
        "3GPP Release 12 added 256QAM downlink; vendor link-adaptation thresholds were set from lab measurements on new hardware.",
        "On Pellucid's legacy remote radio units, 256QAM was usable 9% of the time against 22% expected from measured SINR distributions.",
        "Phase noise and feeder losses on older hardware generations raise error-vector magnitude, but no per-generation model existed.",
        "Four-branch uplink receive diversity delivered 2 dB less than expected because of feeder imbalance.",
        "Standard outer-loop link adaptation assumes stationary errors, not hardware-dependent EVM floors.",
    ],
    advance=[
        "A phase-noise-aware outer loop that raises 256QAM use to at least 18% at 10% BLER.",
        "Recovery of the expected uplink diversity gain by feeder-imbalance compensation.",
        "A hardware-generation EVM model usable across the network.",
    ],
    unc=[
        ("How phase-noise-induced EVM varies across six hardware generations.",
         "Vendor data sheets did not cover ageing equipment; measurement was the only route."),
        ("Whether an outer loop could stay stable with bursty traffic when hardware floors are included.",
         "Stability of modified link adaptation under real traffic could not be predicted analytically."),
        ("Whether feeder imbalance could be compensated in baseband.",
         "It was unknown whether the imbalance was stable enough to calibrate."),
    ],
    chron=[
        ("April 2015", "Discover gate", "Gap quantified"),
        ("June 2015", "EVM measurement on six RRU generations", "Phase-noise floor caps effective SINR at 31 dB on oldest units"),
        ("October 2015", "Hardware-aware CQI offset tables", "256QAM use 14%"),
        ("December 2015", "Uplink feeder calibration", "1.4 dB of the 2 dB recovered"),
        ("February 2016", "Adaptive outer loop prototype", "256QAM use 17% but BLER overshoot to 16% with bursty traffic"),
        ("March 2016", "Analysis of burst behaviour", "Fix designed for FY2017"),
    ],
    outcome=[
        "256QAM use raised from 9% to 17% in the lab; burst stability open.",
        "1.4 dB uplink gain recovered.",
        "Carried into FY2017; network parameter roll-out excluded.",
    ],
)

AIF["PEL-2016-010"] = dict(
    field="Optical communications engineering: multi-layer software-defined networking for IP/MPLS over DWDM mobile backhaul",
    dates="Discover gate June 2015; Prove phase continuing at March 2016.",
    people=[P("EVP", FY), P("MLG", FY)],
    baseline=[
        "SDN controllers in 2015 (OpenFlow-based and vendor) controlled a single layer: IP/MPLS or optical, not both.",
        "IETF work on abstraction and control of traffic-engineered networks (ACTN) and path computation elements was at draft stage.",
        "Restoration within 50 ms was achieved by dedicated protection in both layers (1+1 optical and MPLS fast reroute), doubling capacity needs.",
        "IP path computation had no visibility of optical impairments such as OSNR, so paths it computed could be optically infeasible.",
        "Pellucid's backhaul ring carries 4G traffic for 18,000 sites.",
    ],
    advance=[
        "A multi-layer abstraction that lets IP path computation account for optical feasibility.",
        "Shared-protection restoration within 50 ms, cutting protection capacity from 100% to 40%.",
        "A controller design that is consistent under device and controller failures.",
    ],
    unc=[
        ("How to represent optical impairments compactly enough for IP-layer path computation.",
         "OSNR depends on route and channel loading; no published abstraction was validated."),
        ("Whether centralised restoration could approach 50 ms.",
         "Controller-to-device latencies and computation time were unknown at this scale."),
        ("How to keep controller state consistent under failures.",
         "Multi-layer consistency had no established method."),
    ],
    chron=[
        ("June 2015", "Discover gate", "Requirements"),
        ("August 2015", "Lab with 6 ROADMs and 8 routers", "Built"),
        ("October 2015", "Abstraction model v1", "Working"),
        ("December 2015", "Joint path computation test", "18% of paths optically infeasible"),
        ("February 2016", "OSNR-aware model", "Infeasible paths 2%"),
        ("March 2016", "Restoration measurement", "340 ms"),
    ],
    outcome=[
        "Abstraction model validated (2% infeasible paths).",
        "Restoration time far above target; carried into FY2017.",
        "No production use in the period.",
    ],
)

AIF["PEL-2016-012"] = dict(
    field="Computer science: network security - real-time anomaly detection for SS7 and Diameter interconnect signalling",
    dates="Discover gate June 2015; Prove phase continuing at March 2016; closes FY2017 (November 2016).",
    people=[P("LPO", FY), P("TK", FY)],
    baseline=[
        "SS7 location-tracking and interception attacks were publicly demonstrated in 2014.",
        "GSMA FS.11 (2015) defines filtering categories; category 1 and 2 rules block single messages that should never arrive from interconnect.",
        "Category 3 attacks need correlation across messages and location plausibility; rule-based products of the time missed multi-message sequences.",
        "Diameter equivalents were less mature.",
        "Legitimate roaming partners often send non-conforming messages, causing false positives.",
    ],
    advance=[
        "Detect multi-message attack sequences with false positives below 0.5% at 30,000 messages per second.",
        "A roaming-partner behaviour baseline that separates benign non-conformance from attacks.",
        "Location-velocity checks using sparse network location.",
    ],
    unc=[
        ("Whether attack sequences can be separated from legitimate partner behaviour that violates specifications.",
         "Partner behaviour was undocumented and variable."),
        ("Whether velocity checks work with sparse location data.",
         "Location updates are infrequent; plausibility thresholds were unknown."),
        ("Whether the model could run in real time at interconnect rates.",
         "Sequence models at 30,000 messages per second had not been demonstrated."),
    ],
    chron=[
        ("June 2015", "Discover gate", "Scope"),
        ("August 2015", "Capture of 14 days of interconnect traffic", "About 9 billion messages"),
        ("October 2015", "Sequence model with partner baselines", "92% detection of red-team attacks, 3% false positives"),
        ("December 2015", "Velocity check added", "False positives 1.8% in lab"),
        ("February 2016", "Streaming implementation", "34,000 messages per second"),
        ("March 2016", "Shadow-mode run on live traffic", "False positives 3% on live partners"),
    ],
    outcome=[
        "Detection capability demonstrated.",
        "False positives too high for blocking; carried into FY2017.",
        "Procurement and operational rules excluded.",
    ],
)

AIF["PEL-2016-009"] = dict(
    field="Wireless communications engineering: narrowband IoT - coexistence and coverage of pre-standard NB-IoT within LTE carriers",
    dates="Discover gate September 2015 (after the 3GPP work item); Prove phase continuing at March 2016.",
    people=[P("TK", FY), P("PRH", FY)],
    baseline=[
        "3GPP approved the NB-IoT work item in September 2015; Release 13 specifications were not frozen until mid-2016.",
        "Published claims of 164 dB maximum coupling loss came from link-level simulation.",
        "Three deployment modes (in-band, guard-band, standalone) were defined, but interference to LTE was not measured.",
        "Existing core networks assumed always-reachable devices.",
        "Pellucid's smart-meter customers need deep-indoor coverage.",
    ],
    advance=[
        "Quantify in-band and guard-band interference to LTE and choose the deployment mode.",
        "Measure real coverage against 164 dB.",
        "Prepare for power-saving core handling in FY2017.",
    ],
    unc=[
        ("How much in-band NB-IoT degrades adjacent LTE resource blocks.",
         "Pre-standard; no field data."),
        ("Real indoor coverage achievable.",
         "Repetition gains unverified."),
        ("Behaviour of power saving with existing core.",
         "Core designs assumed reachability."),
    ],
    chron=[
        ("September 2015", "Discover gate", "Scope"),
        ("November 2015", "Pre-standard test equipment in lab", "Set up"),
        ("January 2016", "In-band tests", "0.8 dB degradation"),
        ("February 2016", "Guard-band tests", "0.2 dB"),
        ("March 2016", "Field coverage", "158 dB"),
    ],
    outcome=[
        "Interference quantified.",
        "Coverage short of claim.",
        "Core work in FY2017.",
    ],
)
