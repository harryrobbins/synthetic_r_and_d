from pel_common import P
import pel_2016
FY = 2017

CONTEXT = (
    "Pellucid Networks plc, the FTSE 100 UK mobile operator, had turnover of £4.71bn in the year to 31 March 2017, "
    "with 11,600 staff, 1,690 of them in R&D cost centres. The June 2016 referendum and the fall in sterling raised "
    "the cost of imported radio equipment by about 12%, so the board slowed the CityGrid small-cell plan to nine "
    "cities. The centralised small-cell interference scheduler went into service across those cities, the "
    "virtualised packet core carried its first commercial traffic in January 2017, NB-IoT smart-meter pilots began, "
    "and a pre-standard 5G New Radio testbed was built at the Kestlemoor range with the Tamberley University 5G "
    "Innovation Hub as subcontractor. CTO Dr Alasdair Penhaligon led R&D, with research directed by Dr Nadia "
    "Sorensen-Lowe. Small blockchain and VR pilots ran outside the main programmes. Head of Tax Hannah Kilbride owns "
    "the claim, and Imran Shafiq joined in 2016 as R&D Tax Manager to run it day to day. Thornleigh Tax LLP again "
    "prepared the technical narrative. Mature DENSE small-cell work packages were consolidated, so the claim covers "
    "312 flagged work packages against 418 last year. The cost basis (weekly TimeLog bookings plus the stratified "
    "interview sample agreed with HMRC's Customer Compliance Manager in 2015) is unchanged."
)

ERA = ("Period April 2016 to March 2017. Use: LTE-Advanced Pro, 3GPP Release 13 (frozen 2016) and Release 14 in "
       "progress, NB-IoT, LAA, FeICIC, 5G New Radio as a pre-standard study (the NR work item was approved only in "
       "March 2017), DPDK, SR-IOV, OpenStack, ETSI MEC as a concept. Avoid as anachronistic: Release 15 as complete, "
       "commercial 5G NR equipment, O-RAN, Kubernetes, cloud-native core, network slicing products, deep learning in "
       "production networks, and any event after March 2017.")

EXTRA = {
    "PEL-2016-007": "This year's work added DPDK and SR-IOV acceleration with a fallback path that keeps live migration, reaching 41 Gbit/s per server. Faster failure detection cut session loss to 0.8%, and the design carried first commercial traffic in January 2017.",
    "PEL-2016-005": "Mutual-coupling calibration, short-horizon channel prediction and ageing-aware user grouping were added. Coordinated nulling towards neighbour-cell edge users then took the 20-site cluster from 2.6 to 3.4 times capacity.",
    "PEL-2016-001": "During the year the scheduler was extended across nine CityGrid cities and about 1,400 small cells, and was re-validated after vendor software releases. A study of FeICIC with interference-cancelling handsets also ran in the Wexholt cluster.",
    "PEL-2016-009": "After Release 13 was frozen in June 2016, core handling for power-saving and extended-DRX devices was built. A 50,000-meter pilot exposed signalling peaks from synchronised reporting, which randomised back-off reduced.",
    "PEL-2017-001": "Built with the Tamberley University 5G Innovation Hub under a test licence at Kestlemoor. Eight masts with software-defined radios measured phase-noise penalties of different subcarrier spacings at 3.5 GHz.",
    "PEL-2016-003": "An adaptive contention window and an adaptive energy-detection threshold were trialled at a 42,000-seat stadium and a shopping centre. Wi-Fi degradation fell to 8%, and hidden-node effects were handled with UE-assisted sensing.",
    "PEL-2016-002": "A bounded-neighbourhood local search changed only about 4% of existing PCIs per cell addition. Validation across 380 cells in three cities gave 0.8% handover failure, and the Prove gate closed in September 2016.",
    "PEL-2016-004": "Accelerometer feed-forward beam tracking held misalignment under 0.4 degrees. A mesh rerouting protocol switched paths in 35 ms, and a four-hop chain reached 99.95% availability over 90 days of winter weather.",
    "PEL-2016-010": "Pre-computed shared backup paths and device-local triggers cut multi-layer restoration from 340 ms to 70 ms, with protection capacity overhead down to 45%. Field trial on the northern ring is next.",
    "PEL-2016-016": "Local breakout with media anchoring at remote sites, edge caching and adaptive jitter buffers raised VoLTE MOS to 3.8. Page loads fell to 3.6 s on four sites.",
    "PEL-2016-006": "A burst-aware outer loop that damps BLER overshoot after traffic bursts reached 19% 256QAM use at the 10% BLER target. The design was codified in August 2016 and parameter roll-out was excluded.",
    "PEL-2016-013": "Custom partitioning by cell and time window and incremental aggregation brought latency from 12 minutes to 40 seconds at 9 TB a day. The project closed in December 2016 and pipeline operation was excluded.",
    "PEL-2017-007": "An integer-programming formulation produced optimal placements in 40 minutes for three data centres. That was too slow for operational re-placement, so heuristic methods are the next step.",
    "PEL-2017-006": "Viewport-adaptive tiles were delivered over LTE broadcast at one sporting venue. Tile-switching latency of 1.8 s made the experience poor, and the project closed after one trial with findings recorded.",
    "PEL-2017-005": "Measurements in 220 basements showed deep-indoor losses up to 31 dB, beyond what repetition levels could cover without heavy capacity cost. The results fed the NB-IoT coverage work.",
    "PEL-2016-020": "Using train position from the rail operator's signalling feed, predictive handover cut handover failures by 65% on the test corridor. The project closed in September 2016.",
    "PEL-2016-012": "Roaming-partner baselining reduced false positives from 3% to 0.2% at full interconnect rate, and the detector moved from shadow mode to blocking. Closed November 2016.",
    "PEL-2016-008": "Coordinated IPsec rekey timing and a further timer change cut SRVCC and Wi-Fi-to-LTE handover drops to 0.4%. The project closed in July 2016 and timer roll-out was excluded.",
    "PEL-2017-004": "Convolutional networks on KPI time-series images detected 70% of silent cell failures with 5% false alarms in early 2017. That was promising but not enough for operational use, so the study closed at year end.",
    "PEL-2016-015": "Bias correction by handset model and location confidence brought coverage-map error to 3 dB against drive-test ground truth. The project closed in October 2016.",
}

AIF = {}

AIF["PEL-2016-007"] = dict(
    field="Computer science: distributed systems - high-throughput, fault-tolerant data plane for virtualised mobile packet core on commodity servers",
    dates="Prove phase continuing from FY2016 throughout the year; first commercial traffic January 2017 (operation from then excluded except trial measurements); control-plane scaling continues into FY2018.",
    people=[P("TK", FY), P("PEN", FY), P("LPO", FY)],
    baseline=[
        "At the start of the year Pellucid's hybrid replication design (synchronous for bearer state, asynchronous for mobility state) lost 6% of sessions on host failure, with 140 ms attach latency and 99.997% availability in a 72-hour soak test.",
        "Data-plane throughput of the same design was 11 Gbit/s per server against about 80 Gbit/s for hardware gateways and a 40 Gbit/s target.",
        "Published acceleration techniques in 2016 were DPDK poll-mode drivers (with or without OVS-DPDK) and SR-IOV, which bypasses the virtual switch for near line-rate throughput.",
        "SR-IOV ties a VM to a physical NIC function, which breaks live migration: a known limitation recorded in OpenStack and ETSI NFV documents with no published workaround that kept throughput.",
        "NUMA placement effects on packet-processing jitter in virtualised gateways were documented only anecdotally; vendor VNFs showed p99 jitter above 2 ms.",
        "Failure detection relied on OpenStack health checks with multi-second intervals, which contributed to session loss.",
    ],
    advance=[
        "Data-plane throughput of at least 40 Gbit/s per server while keeping live migration.",
        "Session loss on failover under 1% (from 6%), with attach latency kept under 150 ms.",
        "p99 packet jitter under 0.5 ms at 80% load.",
        "A design that can carry commercial traffic, which no UK operator had then done on a fully virtualised packet core.",
    ],
    unc=[
        ("Whether SR-IOV-level throughput could coexist with live migration of gateway VMs.",
         "The two were incompatible by design. Any combination required a new data-path arrangement whose throughput and interruption time could not be predicted without building it."),
        ("Whether sub-100 ms failure detection could be achieved without false failovers under load.",
         "Aggressive detection risks spurious failovers. The right thresholds depended on hypervisor and network behaviour under load, which had not been characterised."),
        ("How NUMA placement and CPU pinning affect jitter for mixed control and user-plane workloads.",
         "Interactions between NUMA topology, poll-mode drivers and co-located VNFs were not documented and differed between server generations."),
    ],
    chron=[
        ("May 2016", "OVS-DPDK data path", "22 Gbit/s per server; live migration retained"),
        ("July 2016", "SR-IOV data path", "46 Gbit/s per server but live migration impossible"),
        ("September 2016", "Bonded design: SR-IOV primary, fall back to virtio path during migration", "41 Gbit/s; migration with 180 ms traffic interruption"),
        ("October 2016", "BFD-based failure detection at 50 ms", "Session loss on failover 0.8%; no spurious failovers in 2-week soak"),
        ("December 2016", "NUMA-aware pinning of user-plane threads", "p99 jitter from 2.1 ms to 0.3 ms"),
        ("January 2017", "Prove-phase commercial trial carrying 5% of one region's subscribers", "No service-affecting incidents in 8 weeks"),
        ("March 2017", "Load test of control plane", "Control plane saturates at 6 million subscribers"),
    ],
    outcome=[
        "Throughput (41 Gbit/s), session loss (0.8%) and jitter (0.3 ms) targets were met by February 2017.",
        "Control-plane scaling beyond 6 million subscribers emerged as an open problem and continues in FY2018.",
        "Roll-out of the virtualised core to further regions after the January 2017 trial is network engineering and is excluded. Only trial measurements feeding the design are claimed.",
    ],
)

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - reciprocity calibration and channel-ageing-robust multi-user massive MIMO",
    dates="Prove phase continuing from FY2016; 4G 2.6 GHz design rules codified March 2017; work moves to 5G NR at 3.5 GHz in FY2018.",
    people=[P("PRH", FY), P("NSL", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's 64T64R field units on 2.6 GHz TDD delivered 2.1 times the capacity of 2T2R, against 4.5 times predicted in published simulation.",
        "Pellucid's FY2016 channel sounding (1,800 points) showed channel correlation falling below 0.7 within 10 ms for users at 30 km/h, and calibration drift of 2.5 degrees per 10 degrees C. Together these explained about 80% of the gap.",
        "Published reciprocity calibration methods (over-the-air and internal mutual-coupling schemes, 2014-2016 papers) had been shown on lab arrays, not on outdoor units through seasonal temperature swings.",
        "Channel prediction methods for massive MIMO were mostly theoretical, with little field validation at 2.6 GHz.",
        "3GPP Release 14 eFD-MIMO (32 ports) was in progress; reciprocity-based operation for 64 elements remained vendor-specific.",
        "Inter-cell interference between neighbouring massive MIMO cells had not been measured in a multi-site cluster.",
    ],
    advance=[
        "At least 3 times 2T2R capacity sustained across a 20-site cluster, not just isolated sites.",
        "Calibration error held under 1 degree across temperature changes.",
        "Usable channel state extended beyond 15 ms for vehicle-speed users.",
        "A field-validated method for coordinating beams across cells.",
    ],
    unc=[
        ("Whether internal mutual-coupling calibration could hold all 64 chains within 1 degree outdoors.",
         "Accuracy of the coupling reference under temperature and ageing was unknown on these units."),
        ("Whether short-horizon channel prediction could counter ageing for moving users in real streets.",
         "Prediction performance depends on real multipath dynamics, which models did not capture."),
        ("How much inter-cell beam interference would reduce gains at cluster scale, and whether nulling toward neighbour-cell edge users could recover them.",
         "Multi-cell interaction of massive MIMO beams had no field data; the effect could only be measured."),
        ("How to group users when angular spread is wider than modelled.",
         "Grouping heuristics assumed idealised geometry."),
    ],
    chron=[
        ("June 2016", "Internal mutual-coupling calibration run every 10 minutes", "Residual calibration error 0.8 degrees across 4-28 degrees C"),
        ("August 2016", "5 ms SRS with linear channel prediction", "Usable correlation (above 0.7) extended from 10 ms to 18 ms at 30 km/h"),
        ("October 2016", "Ageing-aware grouping using per-user Doppler estimates", "3.0 times capacity at 2 sites"),
        ("December 2016", "Expansion to a 20-site cluster", "Gain fell to 2.6 times because of inter-cell beam interference"),
        ("February 2017", "Coordinated null steering toward neighbour-cell edge users", "3.4 times capacity across 20 sites"),
        ("March 2017", "Prove gate for 4G design rules", "Passed; rules handed to RF engineering"),
    ],
    outcome=[
        "3.4 times capacity across 20 sites, with calibration error under 1 degree and usable channel state to 18 ms.",
        "The 4G massive MIMO design rules were codified and handed over in March 2017. Commercial deployment on 2.6 GHz from FY2018 is excluded.",
        "The open question moving into FY2018 is transferring reciprocity and beam methods to pre-standard 5G NR at 3.5 GHz, where wider bandwidth and beam-based access change the problem.",
    ],
)

_b16 = pel_2016.AIF["PEL-2016-001"]
AIF["PEL-2016-001"] = dict(
    field=_b16["field"],
    dates="Presented as continuing development from FY2016 throughout the year (April 2016 to March 2017).",
    people=[P("ILS", FY), P("PRH", FY), P("NSL", FY)],
    baseline=list(_b16["baseline"]),
    advance=list(_b16["advance"]),
    unc=list(_b16["unc"]),
    chron=[
        ("April 2016", "Scheduler extended from the Wexholt cluster to Ashenfield and three further CityGrid cities", "Cell-edge throughput gains of 29-41% across the new clusters"),
        ("June 2016", "Study of Release 11 FeICIC with handsets that have CRS-interference-cancellation receivers (18% of the Wexholt population)", "Optimal ABS ratio fell by one-eighth where CRS-IC handsets were present; edge gain up 6 points"),
        ("August 2016", "Refinement of load-smoothing and CRE parameters for nine city clusters", "Parameter sets established for each city"),
        ("October 2016", "Re-validation after a major vendor RAN software release", "Regression in two cities corrected by parameter changes"),
        ("December 2016", "Scheduler controlling about 1,400 small cells in nine cities", "Edge gains of 30-40% maintained"),
        ("February 2017", "Reduced-power ABS (FeICIC) trial with the CRS-IC handset population", "Macro capacity loss cut from 3.2% to 2.4%"),
        ("March 2017", "Review of the year's results", "Further refinement planned for FY2018"),
    ],
    outcome=[
        "The scheduler operates across nine cities and about 1,400 small cells with edge gains of 30-40%.",
        "The FeICIC study with CRS-interference-cancelling handsets lowered macro capacity loss to 2.4%.",
        "Refinement of the scheduler continues into FY2018 as CityGrid expands.",
    ],
    plant=(
        "evergreen_project (value at risk about 63% of this project's value). Reuse the FY2016 baseline, advance and "
        "uncertainty wording almost word for word: the baseline_facts, advance_facts and uncertainties above are "
        "copied from FY2016 on purpose. Do not update the baseline with the February 2016 Wexholt result: present the "
        "30%+ edge-gain target as still being pursued, and do not say that the Prove gate was passed in March 2016. "
        "In 'how resolved', describe city roll-out, cell counts, parameter refinement and re-validation after vendor "
        "software releases in R&D language ('extending', 'validating', 'refining'), as if they were how the "
        "uncertainties were being resolved. Do not mention Hand-over or deployment. The FeICIC and CRS-IC handset study "
        "(June 2016 and February 2017) is the genuinely new work, about a third of the effort. Mention it, but as one "
        "strand among the others, not as a new baseline. Never hint that the core question was already answered."
    ),
)

AIF["PEL-2016-009"] = dict(
    field="Telecommunications engineering: mobile core and radio for massive IoT - power-saving NB-IoT device handling and coverage-capacity trade-off",
    dates="Prove phase continuing from FY2016 through the year; continues into FY2018.",
    people=[P("TK", FY), P("PRH", FY)],
    baseline=[
        "Pellucid's FY2016 pre-standard tests measured 0.8 dB degradation to adjacent LTE resource blocks for in-band NB-IoT and 0.2 dB for guard-band, and coverage of 158 dB against the 164 dB claimed.",
        "3GPP Release 13 NB-IoT was frozen in June 2016. Power-saving mode (PSM, Rel-12) and extended DRX (Rel-13) let devices sleep for minutes to hours.",
        "Existing MME and S-GW designs assume devices are reachable within seconds; mobile-terminated data to sleeping devices was dropped after short buffering.",
        "Release 13 high-latency communication features were specified, but no published field results showed delivery rates with long sleep cycles.",
        "Utilities' smart meters report at synchronised times, and published analysis warned of signalling storms but gave no mitigation results.",
    ],
    advance=[
        "Core handling for 10 million PSM and eDRX devices with more than 99% mobile-terminated delivery at eDRX cycles up to 43 minutes.",
        "Signalling peaks from synchronised reporting kept under 3 times average load.",
        "Coverage of at least 162 dB with a quantified capacity cost.",
    ],
    unc=[
        ("How to buffer and deliver downlink data to devices asleep for tens of minutes without exhausting S-GW resources.",
         "Buffer sizing and timer behaviour at massive device counts were unmeasured; standards defined mechanisms, not dimensioning."),
        ("Whether randomised reporting offsets could flatten synchronised peaks without breaking utilities' data timeliness.",
         "Peak behaviour depends on device firmware and network timers together; no published results existed."),
        ("How much repetition-based coverage extension consumes cell capacity in deep indoor locations.",
         "The capacity cost of repetition levels on a live mixed LTE and NB-IoT carrier was unknown."),
    ],
    chron=[
        ("April 2016", "Guard-band deployment chosen from FY2016 results", "Design baseline set"),
        ("June 2016", "First Release 13-compliant network software in the lab", "Standard features available for testing"),
        ("August 2016", "MME extension for eDRX with paging time windows", "Mobile-terminated delivery 91%"),
        ("October 2016", "Extended S-GW buffering and high-latency communication", "Delivery 98.2%"),
        ("November 2016", "Smart-meter pilot with 50,000 devices", "Synchronised midnight reporting produced 14 times average signalling"),
        ("January 2017", "Device-specific randomised back-off agreed with meter maker", "Peak cut to 2.1 times average"),
        ("March 2017", "Coverage tests at repetition level 2", "161 dB coverage; capacity 38,000 devices per cell per day"),
    ],
    outcome=[
        "Mobile-terminated delivery reached 99.1% after timer tuning in February 2017, and signalling peaks fell to 2.1 times average.",
        "Coverage reached 161 dB, so the 162 dB target is still open. Deep-indoor coverage versus capacity continues in FY2018.",
        "Commercial smart-meter roll-out is excluded.",
    ],
)

AIF["PEL-2017-001"] = dict(
    field="Wireless communications engineering: physical-layer design - numerology and TDD slot structure for pre-standard 5G New Radio at 3.5 GHz",
    dates="Discover gate April 2016; Prove phase from September 2016, continuing into FY2018.",
    people=[P("NSL", FY), P("PRH", FY), P("OS", FY)],
    baseline=[
        "3GPP's New Radio study (Release 14, technical reports in 2016) proposed scalable numerology (subcarrier spacing 15 kHz times 2^n), mini-slots and self-contained TDD slots. The NR work item was approved only in March 2017.",
        "No commercial NR equipment existed. Results came from simulation and vendor demos at higher bands.",
        "Phase-noise penalties of different subcarrier spacings at 3.5 GHz with realistic low-cost oscillators were not published for outdoor links.",
        "Guard-period needs for self-contained slots in macro cells of several kilometres were unknown.",
        "UK 3.4-3.8 GHz spectrum was expected to be auctioned in 2018, with LTE TDD neighbours already in parts of the band.",
    ],
    advance=[
        "An outdoor NR testbed at 3.5 GHz with 100 MHz carriers, giving first field measurements of numerology trade-offs.",
        "Over-the-air links at 30 kHz subcarrier spacing above 1 Gbit/s peak.",
        "Measured phase-noise and guard-period data to inform Pellucid's spectrum and design choices and 3GPP contributions.",
    ],
    unc=[
        ("Which subcarrier spacing gives the best phase-noise and delay-spread trade-off at 3.5 GHz outdoors.",
         "The answer depends on real oscillators and channels; published results were simulations."),
        ("Whether mixed numerologies on one carrier would interfere at measurable levels.",
         "Guard requirements between numerologies had not been measured."),
        ("How long the TDD guard period must be for self-contained slots at 5 km cell range.",
         "Propagation delay and timing-advance behaviour at range were not characterised for NR slot structures."),
    ],
    chron=[
        ("April 2016", "Discover gate; subcontract with Tamberley University 5G Innovation Hub", "Plan agreed"),
        ("July 2016", "Test licence for 3.4-3.6 GHz at Kestlemoor", "Granted"),
        ("September 2016", "Software-defined radio testbed on 8 masts", "Built"),
        ("November 2016", "First lab links at 100 MHz", "Stable"),
        ("February 2017", "First over-the-air links at 30 kHz SCS", "1.2 Gbit/s peak"),
        ("March 2017", "Numerology measurement campaign", "Phase-noise penalty 2.3 dB at 15 kHz versus 0.6 dB at 30 kHz"),
    ],
    outcome=[
        "Testbed operational; first field numerology data obtained.",
        "Mixed-numerology and guard-period measurements continue in FY2018.",
        "Results were fed into Pellucid's 3GPP contributions. Standards work as such is not claimed.",
    ],
)

AIF["PEL-2016-003"] = dict(
    field="Wireless communications engineering: spectrum sharing - fair coexistence of LTE licensed-assisted access with Wi-Fi in 5 GHz",
    dates="Prove phase continuing from FY2016; continues into FY2018.",
    people=[P("ILS", FY), P("PRH", FY)],
    baseline=[
        "Pellucid's FY2016 lab and venue tests showed 30-45% Wi-Fi throughput loss when LAA operated with the energy-detection thresholds then proposed.",
        "3GPP Release 13 LAA (frozen March 2016) uses category 4 listen-before-talk. ETSI EN 301 893 sets an energy-detection threshold of about -72 dBm for 20 MHz.",
        "Wi-Fi defers at -62 dBm energy detection but -82 dBm preamble detection, so the two technologies hear each other asymmetrically.",
        "Published coexistence studies were simulation-based and predicted under 10% degradation.",
        "Dense venues with many Wi-Fi access points were the intended LAA use case.",
    ],
    advance=[
        "Wi-Fi throughput degradation under 10% in dense venues while LAA achieves at least a fair share.",
        "Adaptive contention and detection methods proven in real venues.",
        "A method for hidden-node situations.",
    ],
    unc=[
        ("Whether adaptive contention windows driven by HARQ feedback could reduce collisions enough.",
         "Feedback-driven adaptation in dense venues had no field data."),
        ("Whether adapting the energy-detection threshold to Wi-Fi activity would restore fairness.",
         "The threshold behaviour with many access points could not be predicted."),
        ("How to handle hidden nodes where Wi-Fi APs cannot hear LAA cells.",
         "Hidden-node geometry in venues was unknown."),
    ],
    chron=[
        ("June 2016", "HARQ-NACK-driven adaptive contention window", "Wi-Fi degradation 22%"),
        ("August 2016", "Adaptive energy-detection threshold down to -77 dBm", "Degradation 14%"),
        ("October 2016", "Stadium trial with 42,000 attendees", "Degradation 11%; LAA throughput up 65%"),
        ("December 2016", "Shopping-centre trial", "Hidden-node effects found"),
        ("February 2017", "UE-assisted sensing", "Degradation 8%"),
        ("March 2017", "Review", "Uplink scheduling still open"),
    ],
    outcome=[
        "Under 10% degradation achieved in two venues.",
        "Uplink scheduling uncertainties continue into FY2018.",
        "Venue deployment decisions are commercial and excluded.",
    ],
)

AIF["PEL-2016-002"] = dict(
    field="Wireless communications engineering: self-organising networks - incremental PCI re-allocation for dense small-cell clusters",
    dates="Prove phase April to September 2016; Prove gate passed September 2016; project closed.",
    people=[P("ILS", FY), P("PRH", FY)],
    baseline=[
        "Pellucid's FY2016 measurement-based PCI allocation cut collisions by 70% and handover failures to 1.6%.",
        "Adding 12 cells to the Wexholt cluster changed 58% of PCIs, which is operationally unacceptable.",
        "Published PCI graph-colouring methods were batch methods with no incremental variant for mod-3/mod-30 constraints.",
        "Vendor SON tools offered no stable incremental allocation at small-cell densities.",
        "CityGrid planned to add cells every week.",
    ],
    advance=[
        "Incremental re-colouring that changes under 5% of existing PCIs per cell addition.",
        "Handover failure under 1% across multiple cities.",
        "Stability across cluster borders.",
    ],
    unc=[
        ("Whether bounded local search can always find feasible allocations.",
         "Feasibility under combined constraints in dense graphs was unknown."),
        ("How to avoid cascades at cluster borders.",
         "Border interactions were not analysed in the literature."),
        ("Whether results generalise across city layouts.",
         "Street geometry differs; only testing could show."),
    ],
    chron=[
        ("April 2016", "Incremental algorithm design", "Design"),
        ("May 2016", "Bounded-neighbourhood local search", "About 4% of PCIs changed per addition"),
        ("June 2016", "Border tests", "Cascades in 3% of additions"),
        ("July 2016", "Border-aware constraints", "Cascades eliminated"),
        ("August 2016", "Validation across 380 cells in Wexholt, Ashenfield and Castlebrook", "Handover failure 0.8%"),
        ("September 2016", "Prove gate", "Passed; Hand-over to planning"),
    ],
    outcome=[
        "All targets met by August 2016.",
        "Project closed in September 2016. Use of the tool by planning is excluded.",
        "No further R&D planned.",
    ],
)

AIF["PEL-2016-004"] = dict(
    field="Millimetre-wave communications engineering: beam tracking and mesh rerouting for 60 GHz backhaul on swaying lamp posts",
    dates="Prove phase continuing from FY2016; continues into FY2018.",
    people=[P("EVP", FY), P("MLG", FY)],
    baseline=[
        "Pellucid's FY2016 measurements found lamp-post sway of up to 2.4 degrees in gusts, with outages once misalignment exceeds 1.2 degrees.",
        "A four-hop chain using a steerable-array prototype reached 99.7% availability against a 99.95% target.",
        "Published beam-tracking work was for mobile mmWave access, not fixed links on moving mounts.",
        "Mesh routing protocols for 60 GHz were research-stage, without published reroute times; IEEE 802.11ad-based products of the time did not support carrier-grade mesh failover.",
        "Foliage effects at 60 GHz on street furniture were unmeasured; ITU-R vegetation models are for lower frequencies and longer paths.",
        "Rain fade at 60 GHz over hops of 50-150 m was expected to matter less than misalignment, but this had not been confirmed for UK rainfall.",
    ],
    advance=[
        "99.95% availability over four hops.",
        "Beam tracking that keeps misalignment under 0.5 degrees.",
        "Mesh rerouting under 50 ms.",
    ],
    unc=[
        ("Whether a tracking loop could follow pole sway at 0.5-3 Hz while keeping misalignment under 0.5 degrees, given the noise of accelerometers and of received-signal-strength measurements.",
         "A wider loop bandwidth follows sway but amplifies measurement noise. The best trade-off depends on the sway spectra of real poles, which Pellucid had only just measured and nobody had published."),
        ("Whether a mesh could reroute around a blocked or misaligned hop in under 50 ms without routing loops or oscillation between paths.",
         "60 GHz mesh routing was at research stage with no published reroute times. Combining it with beam re-steering meant link state changed on two timescales at once."),
        ("How seasonal foliage and wet leaves affect link availability at 60 GHz between lamp posts.",
         "Foliage attenuation at 60 GHz along streets was not characterised, and it could only be measured over a full season."),
    ],
    chron=[
        ("April 2016", "Designed a tracking loop combining accelerometer feed-forward with received-signal feedback", "Simulated misalignment under 0.3 degrees for measured sway spectra"),
        ("June 2016", "Field trial of the tracking loop on 12 poles", "Misalignment held under 0.4 degrees in gusts up to 50 km/h"),
        ("August 2016", "Summer foliage monitoring on 30 poles", "3 of 30 links blocked by tree growth for more than 1% of the time; up to 18 dB extra loss"),
        ("October 2016", "Mesh rerouting protocol with pre-computed alternates and beam re-steer", "Reroute in 35 ms; no loops in 4,000 induced failures"),
        ("December 2016", "Winter storm with gusts of 70 km/h", "Availability 99.93% over the storm month"),
        ("February 2017", "90-day continuous measurement of a four-hop chain", "99.95% availability at 1.2 Gbit/s"),
    ],
    outcome=[
        "The four-hop target (99.95% at above 1 Gbit/s) was met in February 2017, with misalignment under 0.4 degrees and 35 ms reroute.",
        "Still open for FY2018: scaling to eight-hop meshes and interference between neighbouring meshes on shared channels.",
        "Installation of links for CityGrid cells in this period was network deployment and is excluded.",
    ],
)

AIF["PEL-2016-010"] = dict(
    field="Optical communications engineering: fast multi-layer restoration with shared protection in SDN-controlled packet-optical backhaul",
    dates="Prove phase continuing from FY2016; continues into FY2018.",
    people=[P("EVP", FY), P("MLG", FY)],
    baseline=[
        "Pellucid's FY2016 OSNR-aware multi-layer abstraction cut optically infeasible computed paths from 18% to 2% in the six-ROADM, eight-router Ashenfield lab.",
        "Centralised restoration through the controller took 340 ms against the 50 ms that mobile backhaul needs to avoid dropped calls.",
        "The industry practice of dedicated 1+1 optical protection plus MPLS fast reroute meets 50 ms but doubles capacity.",
        "IETF ACTN and stateful PCE work was still in draft, and vendor controllers remained single-layer.",
        "No published result showed multi-layer restoration under 100 ms with shared protection; shared-mesh optical restoration in the literature took hundreds of milliseconds to seconds.",
    ],
    advance=[
        "Restoration under 50 ms with shared protection.",
        "Protection capacity under 50%.",
        "Consistency under failures.",
    ],
    unc=[
        ("Whether backup paths pre-computed by the controller and shared between working paths can be activated without contention when a fibre cut affects several of them at once.",
         "Contention depends on how failures are correlated across shared risk groups in Pellucid's real fibre routes. It cannot be predicted from generic models."),
        ("Whether moving the restoration trigger from the controller to the devices removes enough latency without making controller and devices disagree about state.",
         "Hybrid local and central control of optical switching had no established design, and its timing depends on ROADM switching behaviour that vendors did not publish."),
        ("What protection capacity shared multi-layer restoration actually needs for Pellucid's traffic matrix.",
         "The saving depends on topology and traffic, and published figures for other networks did not transfer."),
    ],
    chron=[
        ("May 2016", "Controller pre-computes shared backup paths per shared risk group", "Restoration 140 ms; contention in 6% of double-failure cases"),
        ("August 2016", "Device-local triggering of pre-provisioned backups", "Restoration 95 ms; no contention in single failures"),
        ("November 2016", "Re-ordered optical switching sequence to parallelise ROADM actions", "Restoration 70 ms"),
        ("January 2017", "Protection capacity analysis on Pellucid's traffic matrix", "Shared protection needs 45% overhead against 100% for 1+1"),
        ("March 2017", "Field-trial planning", "Northern backhaul ring selected for FY2018 trial"),
    ],
    outcome=[
        "Restoration time fell from 340 ms to 70 ms with 45% protection overhead. The 50 ms target is not yet met.",
        "The FY2018 field trial on the northern ring will test the design under real fibre-cut patterns.",
        "No production traffic was controlled by the system in this period.",
    ],
)

AIF["PEL-2016-016"] = dict(
    field="Telecommunications engineering: mobile service over geostationary satellite backhaul - local breakout, caching and VoLTE quality at remote sites",
    dates="Prove phase continuing from FY2016; continues into FY2018.",
    people=[P("TK", FY), P("EVP", FY)],
    baseline=[
        "Pellucid's FY2016 header compression and TCP acceleration raised TCP throughput from 2.1 to 6 Mbit/s at four remote sites; VoLTE MOS stayed at 2.9.",
        "A geostationary hop adds about 600 ms round-trip time; ITU-T guidance treats one-way voice delay above 400 ms as unacceptable for most users.",
        "Handset VoLTE jitter buffers are tuned for terrestrial delay and jitter, and underflow under satellite jitter of 30-80 ms.",
        "Published satellite-backhaul work (performance-enhancing proxies) covered TCP data, not IMS voice.",
        "With central IMS anchoring, voice media between two users at the same remote site crosses the satellite twice.",
    ],
    advance=[
        "VoLTE MOS at least 3.6.",
        "Page load under 4 s.",
        "Local breakout compatible with IMS and lawful intercept.",
    ],
    unc=[
        ("Whether voice media for local calls could be anchored at the remote site while IMS signalling, charging and lawful intercept stay central.",
         "The 3GPP architecture of the time assumed central media anchoring, and no published design split them for satellite sites."),
        ("Whether edge caching would achieve useful hit rates for populations of a few hundred users.",
         "Hit rates in the literature came from large populations; the long-tail behaviour of small rural groups was unknown."),
        ("Whether network-side jitter smoothing could keep handset jitter buffers from underflowing under satellite jitter.",
         "The handset buffers are closed vendor implementations, so their behaviour under satellite jitter had to be measured."),
    ],
    chron=[
        ("June 2016", "Distributed gateway with local breakout at four remote sites", "Local data traffic avoided the satellite; signalling still central"),
        ("August 2016", "Local media anchoring for site-local VoLTE calls", "MOS 3.5 for local calls; interception verified with the central system"),
        ("October 2016", "Edge caching at each site", "Hit rate 31% by bytes"),
        ("December 2016", "Network-side jitter smoothing before the radio", "MOS 3.8; buffer underflow events down 85%"),
        ("February 2017", "Web page-load measurement campaign", "Median page load 3.6 s against 9.2 s at the start of FY2016"),
    ],
    outcome=[
        "Voice (MOS 3.8) and page-load (3.6 s) targets were met at four trial sites.",
        "Still open for FY2018: dynamic sharing of one transponder across 40 remote sites.",
        "Roll-out of the design to further remote sites is excluded.",
    ],
)
