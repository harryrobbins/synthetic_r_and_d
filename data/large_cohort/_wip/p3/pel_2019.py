from pel_common import P
FY = 2019

CONTEXT = (
    "Pellucid Networks plc had turnover of £4.93bn in the year to 31 March 2019. Profit before tax fell to £401m as "
    "the 3.4 GHz spectrum won in the April 2018 auction began to amortise. There were 11,500 staff, 1,760 of them in "
    "R&D cost centres. The year was spent preparing for a commercial 5G launch planned for mid-2019. 3GPP Release 15 "
    "was completed with the standalone specifications in June 2018. The VCORE virtualised-core programme was folded "
    "into SLICE in September 2018 as the 5G core moved to a cloud-native, service-based design. The board approved "
    "38 regional edge data centres on the strength of the EDGE programme and forecast enterprise demand. New work "
    "began on 5G fixed wireless access (HOMEWAVE, led by Rhys Tregunna), a private 5G network at Saltmere Port, and "
    "free-space optical fronthaul. Gareth Ilsley, formerly head of small cells, left in March 2019. CTO Dr Alasdair "
    "Penhaligon and Dr Nadia Sorensen-Lowe lead R&D. Head of Tax Hannah Kilbride owns the claim, R&D Tax Manager "
    "Imran Shafiq runs it, and Thornleigh Tax LLP prepares the technical narrative after interviews with programme "
    "leads. The claim covers 388 flagged work packages. The cost method (weekly TimeLog bookings plus the stratified "
    "interview sample agreed with HMRC's CCM) is unchanged, and the whole period is at the 12% RDEC rate."
)

ERA = ("Period April 2018 to March 2019. Use: 3GPP Release 15 complete (standalone frozen June 2018), 5G NR "
       "non-standalone and standalone, 3.4 GHz auction (April 2018), Type I/II CSI codebooks, ETSI MEC, containers "
       "and Kubernetes, segment routing, GDPR in force, LTE-V2X (Release 14), PDCP duplication, gradient boosting and "
       "recurrent networks. Avoid as anachronistic: 5G commercial launch as already done (it was June 2019), Release 16 "
       "as complete, dynamic spectrum sharing in the live network, O-RAN 7.2x deployments, the UK high-risk-vendor "
       "decision (2020), COVID, transformers.")

EXTRA = {
    "PEL-2016-005": "After the April 2018 auction, vertical CSI-RS beam sets and coordinated SSB index planning cut uncovered upper-floor test points from 19% to 7.6% in a 12-site Wexholt pre-launch cluster. Multi-user gain reached 4.3 times.",
    "PEL-2018-002": "Container hosting, predictive state migration triggered by handover measurements and incremental state synchronisation brought interruption on edge change from 2.8 s to 80 ms. Round trip reached 9 ms for three trial applications.",
    "PEL-2018-001": "Segment-routing transport policies with per-slice queues and static per-slice radio quotas extended isolation beyond the core. It held to 70% load but failed at 90%, so dynamic radio quotas are planned.",
    "PEL-2018-004": "Dynamic switching between single and dual uplink was built with the RAN vendor on commercial NR software and tuned for each handset chipset class. Leg addition reached 96%, ready for the June 2019 launch.",
    "PEL-2018-003": "The prototype was aligned with the frozen Release 15 standalone specifications. Pre-warmed standby pods with on-demand context re-fetch cut failover from 2.3 s to 0.8 s, and the core worked with the first standalone gNB prototype at Kestlemoor.",
    "PEL-2019-001": "Four links of 200-800 m at Wexholt and Kestlemoor used multi-aperture transmitters to reduce scintillation. The first fog season gave 99.6% availability over six months, short of the 99.99% fronthaul needs.",
    "PEL-2019-002": "Prototype CPEs in 40 Ashenfield homes showed that standard mobile beam management re-selected beams needlessly for static users, costing 6% throughput. 26 GHz outdoor CPEs reached 600 Mbit/s at 300 m.",
    "PEL-2017-001": "Cross-link interference between unsynchronised TDD operators was measured, and candidate common frame structures were tested and offered to an industry coordination group. The testbed's Prove gate closed in December 2018.",
    "PEL-2019-005": "A three-day survey found container stacks change shadowing by up to 28 dB from day to day. Site diversity, PDCP duplication and a per-crane slice raised control-link reliability from 99.2% to 99.9%.",
    "PEL-2018-005": "Moving the hazard-warning server to the Castlebrook edge site cut end-to-end latency from 85 ms to 45 ms. Message reliability at 300 vehicles per km was 96% with ETSI congestion control.",
    "PEL-2018-010": "Ray-tracing calibrated with the 900-point 26 GHz data set reached 6 dB RMS error against 15 dB disagreement between published models. Indoor penetration through modern glazing is the next step.",
    "PEL-2016-010": "The SDN controller was extended to eCPRI fronthaul, where packet delay variation must stay below 100 ns. Timing-aware scheduling reached 140 ns, and further work continues next year.",
    "PEL-2016-007": "Active-active geo-redundancy across two data centres was resolved with bounded replication lag. The work stream was absorbed into SLICE in September 2018, and later core operation is excluded.",
    "PEL-2019-007": "Recurrent networks on encrypted-flow statistics estimated video stalls and resolution with 88% accuracy across 1,200 labelled sessions, enough to steer radio optimisation in trials. Accuracy fell on new streaming-service versions, which is a known limit.",
    "PEL-2018-007": "Adaptive budget allocation by time of day brought ward-level error below 8% at a daily epsilon of 1. The project closed in November 2018 and the footfall product launch was excluded.",
    "PEL-2019-006": "Digital indoor systems in multi-storey offices showed uplink noise aggregating across many remote units. Selective combining of remote-unit uplinks, switching off units with no active users, cut the noise rise by 4 dB in a 14-storey trial building.",
    "PEL-2019-004": "Concealment of subscriber identity (SUCI) and mutual TLS between service-based core functions were tested at scale. Key-management latency during certificate rotation caused registration delays of up to 900 ms, and hitless rotation is planned for next year.",
    "PEL-2017-007": "The placement heuristic was extended from virtual machines to container network functions, with anti-affinity rules for resilience. Placement for 400 functions completed in 90 seconds. The project closed in October 2018 and use of the tool in operations is excluded.",
    "PEL-2019-003": "Gradient-boosted models predicted rectifier and battery failures from alarm history 14 days ahead with 61% recall. Sparse failure labels limited further gains, and the study closed.",
    "PEL-2018-008": "Adaptive quantisation driven by signal statistics raised CPRI fronthaul compression from 2:1 to 3.2:1 within EVM limits. Validation on 100 MHz NR carriers follows.",
}

AIF = {}

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - vertical beam codebooks and inter-cell beam coordination for 5G NR massive MIMO at 3.4 GHz",
    dates="Prove phase continuing from FY2018 throughout the year; pre-launch cluster validation February 2019; continues into FY2020.",
    people=[P("PRH", FY), P("OS", FY), P("NSL", FY)],
    baseline=[
        "At the start of the year Pellucid had wideband reciprocity calibration on 100 MHz NR carriers (0.7 degrees error) and a mixed SSB sweep of 6 horizontal and 2 upper-tilt beams.",
        "That sweep still left 19% of upper-floor test points (above the 8th floor) without adequate coverage, against 34% with a horizontal-only sweep.",
        "Multi-user gain on pre-standard NR was 3.9 times a 4T4R NR baseline.",
        "3GPP Release 15 was completed in June 2018. Its Type I CSI codebooks give limited vertical resolution, and Type II gives more at much higher feedback overhead; early commercial NR units supported Type I only.",
        "Pellucid won 3.4 GHz spectrum in the April 2018 auction. Commercial launch on that spectrum was planned for mid-2019.",
        "SSB beams from neighbouring cells collide at cell borders when indices are planned independently, which degrades beam acquisition. No published planning method covered massive MIMO grids at Pellucid's site density.",
    ],
    advance=[
        "Vertical CSI-RS beam sets that cut uncovered upper-floor points by at least 50% (to under 10%) within Type I constraints.",
        "Coordinated SSB index planning that halves beam-acquisition failures at cell borders.",
        "Multi-user gain of at least 4 times on commercial-grade NR in a multi-site cluster.",
    ],
    unc=[
        ("Whether custom vertical CSI-RS beam sets can deliver high-rise coverage within Type I codebook limits.",
         "The codebook structure constrains which beams can be reported. Whether a custom beam set could work inside it on real handsets was unknown."),
        ("How to plan SSB indices across a dense grid of massive MIMO cells to avoid border collisions.",
         "The interaction of beam patterns across neighbouring cells depends on site geometry and was unpublished."),
        ("Whether multi-user gains survive the move from pre-standard to commercial software with full mobility.",
         "Commercial scheduler behaviour differs from the testbed and could only be validated in the field."),
    ],
    chron=[
        ("April 2018", "Auction results; sub-phase planning on 3.4 GHz", "Test plan for vertical beams and coordination"),
        ("June 2018", "Type I codebook behaviour on early commercial NR units", "Vertical resolution too coarse: upper-floor gap unchanged at 19%"),
        ("August 2018", "Custom vertical CSI-RS beam set (4 vertical by 8 horizontal)", "Upper-floor gap down to 12%"),
        ("October 2018", "Coordinated SSB index planning across 12 sites", "Border beam-acquisition failures down 45%"),
        ("December 2018", "Multi-user tests with ageing-aware grouping", "4.3 times 4T4R NR"),
        ("February 2019", "12-site Wexholt pre-launch cluster validation", "Upper-floor gap 7.6% (60% reduction)"),
        ("March 2019", "Load tests above 80 connected users per cell", "SRS resource exhaustion begins to limit reciprocity beamforming"),
    ],
    outcome=[
        "The high-rise coverage target was met (19% to 7.6%), and multi-user gain reached 4.3 times.",
        "Border beam-acquisition failures fell by 45%, just short of the halving target.",
        "SRS resource exhaustion at high user counts emerged as the new uncertainty and is carried into FY2020. Commercial launch and site configuration from June 2019 are excluded.",
    ],
)

AIF["PEL-2018-002"] = dict(
    field="Computer science: distributed and real-time systems - application state migration and traffic steering between mobile edge computing sites",
    dates="Prove phase continuing from FY2018 throughout the year; continues into FY2020.",
    people=[P("MAF", FY), P("TK", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's two edge sites (Wexholt and Castlebrook) gave 14 ms application round trip using local breakout, with charging and lawful-intercept records mirrored centrally.",
        "When a user moved between edge sites, sessions reset. Anycast discovery with application reconnection gave 2.8 s interruption.",
        "ETSI MEC phase 2 work (2018) addressed application mobility as a requirement but gave no mechanism with measured performance.",
        "Container checkpoint and restore tools existed for IT workloads, but migrating latency-sensitive application state between sites over a mobile backhaul had not been measured.",
        "Target applications (vehicle warnings, cloud gaming, video analytics) need under 10 ms round trip and under 100 ms interruption.",
    ],
    advance=[
        "Application interruption under 100 ms when a user moves between edge sites.",
        "Round trip of 10 ms or less.",
        "Migration triggered predictively from radio measurements, not after the move.",
    ],
    unc=[
        ("Whether container checkpoint and restore can move application state between sites within 100 ms.",
         "State size and dirty-page rates vary by application, so migration time could not be predicted."),
        ("Whether handover measurement reports can predict edge-site changes early enough.",
         "Prediction accuracy from radio events had not been studied for this purpose."),
        ("How to steer traffic to the new instance without packet loss during migration.",
         "Steering changes in the transport network interact with migration timing."),
    ],
    chron=[
        ("June 2018", "Container hosting with full checkpoint and restore", "Interruption 1.1 s"),
        ("August 2018", "Traffic steering at the aggregation router with segment-routing policies", "Round trip 11 ms"),
        ("October 2018", "Predictive migration triggered from handover measurement reports", "Interruption 240 ms; 8% unnecessary migrations"),
        ("December 2018", "Incremental state synchronisation for three trial applications", "Interruption 80 ms"),
        ("February 2019", "Hardware offload of packet processing at edge hosts", "Round trip 9 ms"),
        ("March 2019", "Review", "Targets met for three applications; multi-tenancy open"),
    ],
    outcome=[
        "Interruption (80 ms) and round-trip (9 ms) targets were met for three trial applications.",
        "Multi-tenant isolation and GPU sharing at edge sites are the FY2020 questions.",
        "Construction of the 38 regional edge data centres approved this year is capital roll-out and excluded.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Telecommunications engineering and distributed systems: transport and radio-domain isolation for end-to-end 5G network slices",
    dates="Prove phase continuing from FY2018 throughout the year; continues into FY2020.",
    people=[P("TK", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's slice orchestrator provisioned slices in 45 minutes, with core-domain isolation (12% p99 latency rise at 80% neighbour load).",
        "Transport and radio isolation were untested. Release 15 (June 2018) defined slice identifiers and selection, but no radio resource partitioning.",
        "Transport slicing options were VPNs with QoS classes, and segment-routing traffic engineering; neither gave guaranteed isolation under congestion.",
        "Radio schedulers allocate by QoS class across all users, with no notion of per-slice quota.",
        "The Saltmere Port private-network pilot needed an isolated slice on public infrastructure.",
    ],
    advance=[
        "End-to-end isolation across core, transport and radio: p99 latency rise under 15% at 90% neighbour load.",
        "Radio partitioning with less than 10% wasted resource.",
        "A tested slice for an enterprise pilot.",
    ],
    unc=[
        ("Whether segment-routing policies with per-slice queues isolate slices under heavy congestion.",
         "Behaviour of shared buffers at high utilisation could not be predicted."),
        ("How to partition radio resources per slice without wasting capacity.",
         "Static quotas waste resources; the efficiency-isolation trade-off was unknown."),
        ("Whether end-to-end isolation composes from per-domain isolation.",
         "Cross-domain interactions were unmeasured."),
    ],
    chron=[
        ("May 2018", "Segment-routing traffic-engineering policies with per-slice queues", "Policies in lab"),
        ("July 2018", "Transport isolation under load", "+9% at 70% link load; +85% at 90% because of shared buffers"),
        ("September 2018", "Static per-slice resource-block quotas in the radio scheduler", "Isolation good; 22% of resource blocks wasted"),
        ("November 2018", "End-to-end test with the Saltmere Port slice", "Slice provisioned across three domains"),
        ("January 2019", "Hierarchical QoS in transport at 90% load", "+38%"),
        ("March 2019", "Review", "Dynamic radio quotas chosen for FY2020"),
    ],
    outcome=[
        "End-to-end isolation holds to 70% load but fails at 90%.",
        "Static radio quotas waste 22%. Dynamic quotas are the FY2020 work.",
        "No commercial slices yet.",
    ],
)

AIF["PEL-2018-004"] = dict(
    field="Wireless communications engineering: radio interworking - dynamic uplink path switching and anchor management for LTE-NR dual connectivity",
    dates="Prove phase continuing from FY2018 to launch readiness; continues into FY2020 (cell-edge leg drops).",
    people=[P("PRH", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid had measured up to 14 dB handset desensitisation from LTE 1800 plus NR 3.5 GHz dual uplink. Static single-uplink operation removed it at a 35% uplink throughput cost.",
        "A power-headroom-based switching design had been simulated with a 9% predicted loss but not built.",
        "NR leg addition reached 93% within 200 ms in the Wexholt pre-commercial cluster against a 95% target.",
        "First commercial NR handset chipsets arrived in mid-2018, with different front-end linearity from the prototypes.",
        "Release 15 allowed single-uplink operation but left switching policy to implementations.",
    ],
    advance=[
        "Dynamic uplink path switching with no more than 12% uplink loss and no desensitisation.",
        "NR leg addition of at least 95%.",
        "Launch-ready configuration for six cities.",
    ],
    unc=[
        ("Whether dynamic switching can react fast enough to power-headroom changes without oscillating.",
         "Switching dynamics on real traffic had not been tested."),
        ("How thresholds should differ by chipset class.",
         "Chipset behaviour varied and was undocumented."),
        ("Which anchor priorities across 800/1800/2600 MHz maximise NR availability.",
         "Coverage footprints differ by site."),
    ],
    chron=[
        ("May 2018", "Dynamic switching built with the RAN vendor", "Uplink loss 11%"),
        ("July 2018", "First commercial-chipset handsets", "Desensitisation 9 dB at worst"),
        ("September 2018", "Per-chipset-class thresholds", "No measurable desensitisation; loss 10%"),
        ("November 2018", "Anchor-layer priorities", "Leg addition 96%"),
        ("January 2019", "Six launch-city clusters", "96% held"),
        ("March 2019", "Cell-edge analysis", "NR leg drop 4.8% at edge"),
    ],
    outcome=[
        "Targets met; ready for launch.",
        "Cell-edge leg drops are carried into FY2020.",
        "Launch configuration roll-out is excluded.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - sub-second failover of stateless 5G standalone core functions on Kubernetes",
    dates="Prove phase continuing from FY2018 throughout the year; continues into FY2020 (scale).",
    people=[P("TK", FY), P("LPO", FY)],
    baseline=[
        "At the start of the year Pellucid's containerised AMF and SMF prototypes, built from draft specifications, used externalised state with write-behind caching: registration 160 ms, failover 2.3 s.",
        "The containerised UPF reached 18 Gbit/s per server with SR-IOV.",
        "Release 15 standalone specifications were frozen in June 2018, changing several interfaces from the drafts.",
        "Kubernetes rescheduling and liveness probes operated on second-scale timers. No published telco function achieved sub-second failover on Kubernetes.",
        "No commercial standalone gNB was available; a prototype was expected at Kestlemoor late in 2018.",
    ],
    advance=[
        "Failover under 1 s for AMF and SMF.",
        "Full Release 15 standalone alignment, proven with a real gNB.",
        "Registration under 150 ms.",
    ],
    unc=[
        ("How to achieve sub-second failover given Kubernetes timing.",
         "It needed mechanisms outside the standard Kubernetes control loop, with unknown side effects."),
        ("Whether on-demand context re-fetch avoids registration storms after failover.",
         "Load spikes after failover were not characterised."),
        ("Whether the prototype interworks with a real standalone gNB.",
         "First implementations of frozen specifications often diverge."),
    ],
    chron=[
        ("June 2018", "Alignment with frozen Release 15", "Interfaces updated"),
        ("August 2018", "Session affinity with external store", "Failover 1.4 s"),
        ("October 2018", "Pre-warmed standby pods and on-demand context re-fetch", "Failover 0.8 s"),
        ("December 2018", "Interop with prototype standalone gNB at Kestlemoor", "Registration 120 ms"),
        ("February 2019", "Load test", "1 million subscribers"),
    ],
    outcome=[
        "Failover and registration targets met.",
        "Scale to 5 million subscribers is FY2020 work.",
        "No commercial standalone service yet.",
    ],
)

AIF["PEL-2019-001"] = dict(
    field="Optical communications engineering: free-space optical links - availability of high-capacity street-level fronthaul in UK weather",
    dates="Discover gate May 2018; Prove phase from July 2018, continuing into FY2020.",
    people=[P("EVP", FY), P("MLG", FY)],
    baseline=[
        "Commercial free-space optical (FSO) links in 2018 carried 1-10 Gbit/s for building-to-building enterprise links, with availability typically quoted at 99.9% for short paths.",
        "Fog attenuation can exceed 100 dB/km in dense fog, and published UK availability studies covered fixed links rather than city street geometry.",
        "Fronthaul for massive MIMO radios needs 10-25 Gbit/s with very high availability; Pellucid's target was 99.99%.",
        "Atmospheric scintillation causes fast fades on hot days; multi-aperture transmitters were known to help, but not quantified for fronthaul error rates.",
        "Pellucid's FY2018 CPRI compression work reached 2:1, lowering the rate needed. Fibre digs in city centres take months and need permits.",
    ],
    advance=[
        "25 Gbit/s fronthaul over 200-800 m free-space optical links.",
        "99.99% availability across a full UK year.",
        "A street-level fog and scintillation data set for design.",
    ],
    unc=[
        ("Whether street-level fog statistics allow 99.99% at 200-800 m.",
         "No published street-level fog duration data for UK cities existed."),
        ("Whether multi-aperture transmitters suppress scintillation enough for fronthaul error rates.",
         "Scintillation at rooftop level is site-specific."),
        ("Whether pointing stays stable on building rooftops through thermal cycles.",
         "Building movement was unknown."),
    ],
    chron=[
        ("May 2018", "Discover gate", "Target set at 99.99%"),
        ("July 2018", "Four links of 200, 400, 600 and 800 m installed", "Live at 25 Gbit/s"),
        ("September 2018", "Multi-aperture (4-beam) transmitters", "Scintillation fades down 70%"),
        ("November 2018", "First fog season", "Outages up to 40 minutes"),
        ("January 2019", "Six-month availability analysis", "99.6% overall: 99.9% at 200 m, 99.2% at 800 m"),
        ("March 2019", "Hybrid with E-band radio fallback designed", "Trial for FY2020"),
    ],
    outcome=[
        "Availability of 99.6% is far short of 99.99%.",
        "The FY2020 hybrid with E-band fallback will test whether the gap can be closed.",
        "No live fronthaul traffic was carried.",
    ],
)

AIF["PEL-2019-002"] = dict(
    field="Wireless communications engineering: beam management for static fixed-wireless 5G terminals at 3.5 GHz and 26 GHz",
    dates="Discover gate June 2018; Prove phase from August 2018, continuing into FY2020.",
    people=[P("RT", FY), P("OS", FY), P("PRH", FY)],
    baseline=[
        "Release 15 beam management (P1, P2 and P3 procedures) was designed for mobile handsets that move and rotate.",
        "Fixed-wireless terminals are static, but their environment changes (vehicles, foliage, people). No published FWA-specific beam management existed.",
        "Pellucid's 26 GHz propagation work (FY2018-19) showed published models differing by up to 15 dB, with ray-tracing calibrated to 6 dB RMS.",
        "The 26 GHz band was identified for 5G but not yet licensed in the UK; trials ran under test licences.",
        "Pellucid's Corvane fixed-wireless base used legacy 3.5 GHz equipment at about 30 Mbit/s.",
    ],
    advance=[
        "Median 250 Mbit/s to indoor CPEs at 3.5 GHz.",
        "1 Gbit/s to outdoor 26 GHz CPEs at 300 m.",
        "Beam management tailored to static terminals.",
    ],
    unc=[
        ("Whether standard mobile beam-management procedures waste capacity on static terminals, and by how much.",
         "Release 15 left the procedures' periodicity and triggers to implementations. Their behaviour with static terminals in changing surroundings had not been measured."),
        ("How to adapt beams to slow environmental change (vehicles, foliage, people) without frequent full sweeps.",
         "No published FWA-specific method existed. The right averaging timescale depends on real blockage statistics, which only field data could give."),
        ("Whether 26 GHz outdoor links are reliable enough for home broadband, given transient blockage by vehicles and foliage.",
         "Pellucid's own measurements had only calibrated path loss; blockage durations at residential streets were unknown."),
    ],
    chron=[
        ("June 2018", "Discover gate", "Scope"),
        ("August 2018", "Four CPE prototypes in 40 Ashenfield homes", "Median 190 Mbit/s indoor"),
        ("October 2018", "Analysis of beam switching", "Unnecessary switches every 2 minutes; 6% throughput loss"),
        ("December 2018", "Long-term beam averaging", "Loss 2%; median 220 Mbit/s"),
        ("February 2019", "26 GHz outdoor CPE trials", "600 Mbit/s at 300 m"),
    ],
    outcome=[
        "Indoor median rose from 190 to 220 Mbit/s, still short of 250 Mbit/s. At 26 GHz, outdoor CPEs reached 600 Mbit/s at 300 m against a 1 Gbit/s target.",
        "Static-user beam refinement and CPE placement guidance continue in FY2020, together with 26 GHz indoor penetration.",
        "No commercial FWA service was offered; CPE procurement work is excluded.",
    ],
)

AIF["PEL-2017-001"] = dict(
    field="Wireless communications engineering: TDD synchronisation and cross-link interference between 5G NR operators at 3.4-3.8 GHz",
    dates="Final Prove phase April to December 2018; Prove gate December 2018; testbed work closed.",
    people=[P("NSL", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's Kestlemoor testbed had shown that NR self-contained slots at 30 kHz spacing need three guard symbols at 5 km, not the two assumed in simulation.",
        "Mixed numerologies needed a 4-resource-block guard on 100 MHz, and mini-slot latency was 1.1 ms one-way. The testbed ran Release 15-aligned links at 1.6 Gbit/s.",
        "After the April 2018 auction several operators hold adjacent blocks in 3.4-3.8 GHz. Unsynchronised TDD between them causes base station to base station interference.",
        "Release 15 allows many TDD patterns; operators had not agreed one, and cross-link interference levels between real NR equipment were unmeasured.",
        "Pellucid's LTE TDD layer at 2.6 GHz uses a different frame configuration.",
    ],
    advance=[
        "Measured cross-link interference between unsynchronised NR TDD networks.",
        "A common frame structure balancing throughput and latency, offered to industry.",
        "Mini-slot latency under 1 ms on Release 15 software.",
    ],
    unc=[
        ("How strong base station to base station cross-link interference is between unsynchronised NR operators in adjacent 3.4-3.8 GHz blocks, at realistic site separations.",
         "It depends on real transmitter and receiver filter performance and site geometry. Release 15 requirements gave only conformance limits, and no field measurement existed."),
        ("Which common TDD frame structure best trades latency against downlink throughput for all operators.",
         "The trade-off depends on traffic asymmetry and guard needs; Pellucid's own guard-period findings changed the calculation, so it needed field comparison."),
        ("Whether mini-slot user-plane latency under 1 ms is achievable on Release 15 software rather than the research stack.",
         "Commercial-grade processing pipelines add latency that varies by implementation and could only be measured."),
    ],
    chron=[
        ("April 2018", "Auction defines adjacent operators", "Test plan"),
        ("June 2018", "Cross-link interference measurements", "22 dB desensitisation at 50 m separation"),
        ("August 2018", "Frame structures DDDSU and DDDDDDDSUU compared", "Latency 1.9 ms versus 3.4 ms; throughput 8% higher for the longer pattern"),
        ("October 2018", "Mini-slot latency on updated software", "0.9 ms"),
        ("November 2018", "Proposal to industry coordination group", "Accepted as a basis"),
        ("December 2018", "Prove gate", "Passed; testbed closed"),
    ],
    outcome=[
        "Cross-link interference was quantified (22 dB at 50 m), a common frame structure was proposed and accepted as a basis, and mini-slot latency reached 0.9 ms.",
        "The Prove gate was passed in December 2018 and the testbed work stream closed. Its results feed the NR design rules used for launch.",
        "Industry coordination meetings and standards participation are not claimed, and neither is network configuration for launch.",
    ],
)

AIF["PEL-2019-005"] = dict(
    field="Wireless communications engineering: reliable low-latency private 5G in dynamic metallic environments for remote crane control",
    dates="Discover gate July 2018; Prove phase from September 2018, continuing into FY2020.",
    people=[P("TK", FY), P("OS", FY)],
    baseline=[
        "Private LTE networks for industry existed, but published reliability results came from static factory floors.",
        "Container terminals present moving metal clutter: stacks change daily and cranes move.",
        "Remote crane control needs under 20 ms latency at 99.99% reliability, plus four 1080p uplink video streams per crane.",
        "Release 15 PDCP duplication was specified but not field-proven.",
        "Pellucid's FY2018 slicing work achieved core isolation.",
    ],
    advance=[
        "99.99% reliability under 20 ms for crane control on public-network infrastructure with a dedicated slice.",
        "Uplink video for four cameras per crane.",
        "A propagation model for container terminals.",
    ],
    unc=[
        ("How day-to-day changes in container stack height and position affect shadowing and multipath on the quay.",
         "No measurement of radio propagation in a working container terminal was published, and the environment changes daily in ways no static model captures."),
        ("Whether site diversity combined with Release 15 PDCP duplication can reach 99.99% reliability under 20 ms.",
         "PDCP duplication was newly specified and not field-proven. Its gain depends on how independent the fades of the two paths are, which is site-specific."),
        ("Whether a slice with radio priority protects crane traffic from public users sharing the same sites.",
         "Pellucid's slicing had only been proven in the core and transport; radio-level protection was new."),
    ],
    chron=[
        ("July 2018", "Discover gate with the Saltmere port operator (jointly funded; Pellucid owns the design)", "Scope"),
        ("September 2018", "Three-day propagation survey", "Shadowing up to 28 dB; stacks change 40% daily"),
        ("November 2018", "Four LTE/NR sites", "Reliability 99.2%"),
        ("January 2019", "Site diversity and PDCP duplication", "99.7%"),
        ("March 2019", "Per-crane slice with radio priority", "99.9%"),
    ],
    outcome=[
        "Reliability rose from 99.2% to 99.9% against a 99.99% target. Latency was within 20 ms for all delivered packets.",
        "The slice and spectrum design for moving metal clutter continues in FY2020.",
        "The port operator's crane automation, and site build and installation, are excluded.",
    ],
)

AIF["PEL-2018-005"] = dict(
    field="Telecommunications engineering: low-latency vehicle-to-everything hazard messaging using LTE-V2X and mobile edge computing",
    dates="Prove phase continuing from FY2018 throughout the year; continues into FY2020.",
    people=[P("MAF", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's trial on 12 km of dual carriageway near Castlebrook delivered network-assisted hazard warnings with 85 ms end-to-end latency through the central core.",
        "Release 14 LTE-V2X sidelink (PC5) was available on early chipsets. ETSI ITS congestion control (DCC) was specified for 802.11p, not tested on LTE-V2X at density.",
        "Hazard warnings need under 50 ms latency and high message reliability at congested traffic densities.",
        "Pellucid's edge platform reached 9-14 ms round trip at two sites.",
        "Published V2X reliability results were simulations.",
    ],
    advance=[
        "End-to-end latency under 50 ms using the edge.",
        "Message reliability of at least 99% at 300 vehicles per km.",
        "Combined sidelink and network delivery.",
    ],
    unc=[
        ("Whether edge hosting achieves under 50 ms end to end at vehicle speeds with handovers between cells.",
         "End-to-end latency includes radio scheduling, handover and edge processing, whose combined distribution at motorway speeds had not been measured."),
        ("Whether congestion control adapted from ETSI ITS keeps message reliability above 99% at 300 vehicles per km on LTE-V2X sidelink.",
         "The DCC mechanism was designed for 802.11p. Its interaction with LTE-V2X sensing-based resource selection at high density was unpublished."),
        ("How to combine sidelink and network delivery so each message arrives at least once without duplication storms.",
         "No published design combined the two paths, and their failure modes are correlated in unknown ways."),
    ],
    chron=[
        ("May 2018", "Hazard server moved to the Castlebrook edge site", "45 ms"),
        ("August 2018", "60 test vehicles on sidelink", "Reliability 98% at low density"),
        ("November 2018", "Density emulation to 300 vehicles per km", "96%"),
        ("January 2019", "ETSI congestion control adapted", "96.4%"),
        ("March 2019", "Combined-path design", "Planned for FY2020"),
    ],
    outcome=[
        "Latency fell from 85 ms to 45 ms, meeting the 50 ms target.",
        "Message reliability at density is 96.4% against 99%. It remains open, together with combined-path delivery, in FY2020.",
        "Roadside equipment installation is excluded.",
    ],
)
