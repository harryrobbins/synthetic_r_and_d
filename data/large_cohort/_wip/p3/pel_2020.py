from pel_common import P
FY = 2020

CONTEXT = (
    "Pellucid Networks plc had turnover of £5.02bn in the year to 31 March 2020 and profit before tax of £377m, with "
    "11,700 staff, 1,790 of them in R&D cost centres. Pellucid launched 5G (non-standalone, on 3.4 GHz) in six cities "
    "in June 2019, and the first of 38 regional edge data centres came into service. R&D moved to problems that "
    "appear only under live load: massive MIMO sounding capacity, cell-edge dual connectivity, multi-tenant edge "
    "computing, and 5G core scale. The free-space optical fronthaul project was abandoned in November 2019 after it "
    "could not reach its availability target. A network AI programme (SONAR) began under Dr Sinéad Corcoran, hired in "
    "2019 from a university spin-out. The government's January 2020 decision on high-risk vendors created "
    "uncertainty about the East Asian vendor's share of Pellucid's RAN, and COVID-19 lockdown began in the last week "
    "of the year. CTO Dr Alasdair Penhaligon and Dr Nadia Sorensen-Lowe lead R&D. David Okonkwo-Reid became Head of "
    "Tax in October 2019, succeeding Hannah Kilbride. R&D Tax Manager Imran Shafiq runs the claim, and Thornleigh Tax "
    "LLP prepares the technical narrative. The claim covers 416 flagged work packages under the unchanged method "
    "(weekly TimeLog bookings plus the stratified interview sample agreed with HMRC's CCM), at the 12% RDEC rate."
)

ERA = ("Period April 2019 to March 2020. Use: commercial 5G NR non-standalone (launched June 2019), Release 15, "
       "Release 16 being finalised (not frozen until mid-2020), dynamic spectrum sharing, Kubernetes, reinforcement "
       "learning (DQN, actor-critic), recurrent networks, the UK high-risk-vendor decision (January 2020), COVID only in "
       "the final weeks of March 2020. Avoid as anachronistic: Release 16 features as available in products, "
       "commercial 5G standalone service, O-RAN 7.2x deployments, transformers, large language models, lockdown "
       "traffic effects before late March 2020.")

EXTRA = {
    "PEL-2016-005": "Live data after the June 2019 launch showed beamforming gain collapsing above 120 users per cell. Doppler-dependent sounding periodicity, comb and cyclic-shift multiplexing, and a CSI-RS fallback sustained 4.1 times gain at 200 users.",
    "PEL-2018-001": "Radio quotas recomputed every 100 ms from slice demand and service-level headroom cut wasted resource blocks from 22% to 9%. With per-slice shaping in transport, end-to-end isolation held to 95% load in the Wexholt trial.",
    "PEL-2018-003": "Load tests at 5 million subscribers exposed signalling latency spikes of 1.8 s during pod rescheduling, traced to CPU throttling. Static CPU management, topology-aware placement and NRF caching brought p99 to 290 ms against a 200 ms target.",
    "PEL-2018-002": "Per-tenant GPU passthrough left GPUs 82% idle, and time-slicing inflated latency by 140%. Concurrent-kernel sharing with per-tenant quotas and latency-aware admission brought inflation to 18% and p99 to 16 ms under contention.",
    "PEL-2019-002": "Change-triggered beam refinement for static terminals and RSRP-guided CPE placement lifted indoor median throughput to 262 Mbit/s for guided installs. Low-emissivity glazing made 26 GHz indoor losses 8 dB worse than modelled.",
    "PEL-2019-001": "A hybrid with E-band radio fallback and adaptive beam divergence reached 99.8% availability. Dense fog over 20 minutes still broke the links and the fallback could not carry the full rate, so the work was abandoned in November 2019 with a written failure report.",
    "PEL-2020-002": "Lab and 30-site field trials on 1800 MHz measured sharing overhead of 13-17%, well above the 5-10% in vendor figures. MBSFN-based sharing also caused problems for 2% of legacy devices.",
    "PEL-2019-005": "Two crane-mounted small cells chosen by container-stack geometry, and per-slice uplink video adaptation, reached 99.99% control reliability in a four-week pilot in October 2019. Handover at the quay ends remains open.",
    "PEL-2018-004": "Live launch data traced NR leg drops at the cell edge to NR uplink power limits. Early uplink fallback to LTE and tuned recovery thresholds cut drops from 5.1% to 1.3%, and the work closed in December 2019.",
    "PEL-2020-001": "A ray-traced simulator of a 600-cell region was calibrated to 4 dB RMS received-power error. Actor-critic policies with action masking gained 12% in simulation, but offline replay on historical states predicted only 5%.",
    "PEL-2020-003": "LSTM models were compared with seasonal statistical models for 12-month per-cell traffic forecasts across 18,000 sites. LSTMs cut mean error from 19% to 14%, but were unstable for new sites with short histories.",
    "PEL-2018-010": "Measurements through 40 types of modern glazing extended the calibrated 26 GHz models indoors. Low-emissivity coatings added 25-40 dB of loss, and the models were codified in February 2020.",
    "PEL-2020-004": "Mini-slots, a configured-grant uplink and PDCP duplication were tested in a lab cell for factory control. One-way latency reached 1.4 ms, but jitter from the TDD pattern kept reliability at 99.9%.",
    "PEL-2019-008": "Adaptive frame pacing tied to radio scheduling feedback cut mobile cloud-gaming motion-to-photon latency from 60 ms to 42 ms at an edge site. The game-streaming partner then reconsidered its plans.",
    "PEL-2019-004": "Hitless certificate rotation for mutual TLS between core functions removed the 900 ms registration delays seen last year. The project closed in October 2019, and certificate operations are excluded.",
    "PEL-2016-010": "Timing-aware scheduling of fronthaul flows kept packet delay variation under 100 ns across three hops, closing the remaining timing-distribution question. The controller was codified in November 2019.",
    "PEL-2018-005": "Combining sidelink and network delivery with duplicate suppression raised message reliability to 99.3% at 300 vehicles per km. The trial closed in January 2020, and roadside equipment is excluded.",
    "PEL-2020-005": "Voice over NR and EPS fallback were tested on the prototype standalone core. Fallback call set-up exceeded 4 s in 30% of attempts, and the timer interactions were traced.",
    "PEL-2020-006": "Convolutional object detection for city traffic cameras ran on shared edge GPUs within the per-tenant quota model. Accuracy held, but four streams already saturated a GPU.",
    "PEL-2018-008": "Validation on 100 MHz NR carriers showed that adaptive quantisation held 3.2:1 compression within EVM limits. The work closed in August 2019, and product integration is excluded.",
}

AIF = {}

AIF["PEL-2016-005"] = dict(
    field="Wireless communications engineering: multi-antenna signal processing - uplink sounding-reference-signal capacity for reciprocity-based 5G NR massive MIMO at high user density",
    dates="Prove phase continuing from FY2019 throughout the year; COVID-19 suspended field measurement in late March 2020; continues into FY2021.",
    people=[P("PRH", FY), P("OS", FY), P("NSL", FY)],
    baseline=[
        "At the start of the year Pellucid's NR massive MIMO design (vertical CSI-RS beam sets, coordinated SSB planning) gave 4.3 times 4T4R capacity and cut uncovered upper-floor points to 7.6% in a 12-site pre-launch cluster.",
        "Load tests in March 2019 showed SRS resource exhaustion beginning above 80 connected users per cell.",
        "Release 15 SRS configurations offer combs, cyclic shifts and periodicities, but the published vendor and academic work assumed tens of users per cell, not the 150-200 seen in busy 5G cells after launch.",
        "When SRS slots run out, schedulers lengthen periodicity (to 80 ms or more), so channel state ages beyond the 18 ms usable horizon Pellucid established in FY2017.",
        "Many handsets support only 1T4R SRS antenna switching, so sounding all receive antennas takes four times the resources.",
        "Type I CSI-RS feedback is available as a fallback but gives coarser beams than reciprocity.",
    ],
    advance=[
        "Sustain at least 4 times multi-user gain with up to 200 connected users per cell.",
        "Keep sounding periodicity at 20 ms or less for fast-moving users.",
        "A combined SRS and CSI-RS scheme that degrades gracefully as load rises.",
    ],
    unc=[
        ("How far comb and cyclic-shift multiplexing can extend SRS capacity before inter-user interference degrades channel estimates.",
         "Estimate quality with dense multiplexing depends on real delay spreads and power control error. Published analyses were idealised."),
        ("Whether per-user periodicity based on Doppler can allocate scarce slots without harming slower users.",
         "Allocation effects on gain at real mobility mixes had not been studied."),
        ("How to mix reciprocity and CSI-RS feedback users in one multi-user group without one class degrading the other.",
         "Mixed-mode grouping was not described in the literature or vendor features."),
    ],
    chron=[
        ("June 2019", "Live measurements from launch cities (launch itself excluded)", "Above 120 connected users, SRS periodicity forced to 80 ms; beamforming gain down 2.4 dB"),
        ("August 2019", "SRS multiplexing with comb-4 and cyclic shifts, with Doppler-dependent periodicity", "Capacity for 190 users with 20 ms or better for fast users"),
        ("October 2019", "Hybrid grouping with CSI-RS fallback for users without SRS slots", "4.1 times gain at 200 users"),
        ("December 2019", "Handling of 1T4R antenna switching", "Sounding load cut 30% by antenna-selection subsets"),
        ("February 2020", "Trials on carriers adjacent to new LTE-NR sharing carriers", "Unexpected interaction with sharing configurations noted"),
        ("March 2020", "Field campaign", "Suspended by COVID-19 lockdown"),
    ],
    outcome=[
        "The SRS multiplexing and hybrid grouping scheme sustains 4.1 times gain at 200 users. That is close to the 4 times target, achieved at much higher density.",
        "Interaction with dynamic spectrum sharing carriers and final codification carry into FY2021.",
        "Commercial launch, site upgrades and parameter roll-out in launch cities are excluded.",
    ],
)

AIF["PEL-2018-001"] = dict(
    field="Telecommunications engineering: dynamic radio resource partitioning and transport shaping for end-to-end 5G network slice isolation",
    dates="Prove phase continuing from FY2019 throughout the year; continues into FY2021.",
    people=[P("TK", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's end-to-end slices held p99 latency within 9-12% of baseline up to 70% load, but rose 85% at 90% transport load. Hierarchical QoS brought that to +38%.",
        "Static per-slice resource-block quotas in the radio scheduler isolated slices but wasted 22% of resource blocks.",
        "Release 15 defines slice identifiers but no radio partitioning. Release 16 work on slice-aware RAN was incomplete.",
        "Segment-routing flexible-algorithm drafts (2019) allowed per-slice topologies, but had no published isolation results under congestion.",
        "Pellucid's Saltmere Port slice ran across three domains, and enterprise trials with a broadcaster were planned.",
    ],
    advance=[
        "Isolation with p99 latency rise under 15% at 95% load.",
        "Wasted radio resources under 10% through dynamic quotas.",
        "Multiple concurrent enterprise slices.",
    ],
    unc=[
        ("Whether radio quotas recomputed every 100 ms can track demand without breaking isolation.",
         "Control-loop timing against traffic burstiness was unknown."),
        ("Whether per-slice shaping with strict priority and flexible-algorithm topologies isolates at 90-95% link load.",
         "Shared buffers behave non-linearly near saturation."),
        ("How many slices can be admitted with mixed SLAs.",
         "Admission limits are combinatorial and depend on traffic."),
    ],
    chron=[
        ("June 2019", "Dynamic per-slice radio quotas every 100 ms", "Wasted resource blocks 9%; +14% at 90% load"),
        ("August 2019", "Per-slice shaping with strict priority and flexible-algorithm topologies", "+11% at 90% link load"),
        ("October 2019", "Combined end-to-end test in the Wexholt trial at 95% load", "+13%"),
        ("December 2019", "Scale test above 12 slices", "Isolation degrades; admission control needed"),
        ("February 2020", "Port and broadcaster trial slices concurrently", "Both met SLAs"),
    ],
    outcome=[
        "Isolation target met to 95% load with 9% waste.",
        "Admission control for many mixed-SLA slices carries into FY2021, on the standalone core.",
        "No commercial slices sold in the period.",
    ],
)

AIF["PEL-2018-003"] = dict(
    field="Computer science: distributed systems - latency-stable scaling of containerised 5G standalone core functions under Kubernetes scheduling",
    dates="Prove phase continuing from FY2019 throughout the year; continues into FY2021.",
    people=[P("TK", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's stateless AMF and SMF failed over in 0.8 s, registered users in 120 ms, interworked with a prototype standalone gNB, and had been load-tested to 1 million subscribers.",
        "Commercial standalone service needs 5 million subscribers per cluster with p99 signalling latency under 200 ms.",
        "Kubernetes' default completely-fair-scheduler CPU quotas throttle bursty workloads, a known issue for latency-sensitive services but unmeasured for 5G core procedures.",
        "Kubernetes CPU-manager and topology-manager features were alpha or beta in 2019.",
        "NRF service discovery adds a lookup to many procedures.",
    ],
    advance=[
        "5 million subscribers per cluster.",
        "p99 signalling latency under 200 ms including during rescheduling.",
        "No registration storms after pod moves.",
    ],
    unc=[
        ("What causes signalling latency spikes during rescheduling at scale.",
         "Multiple mechanisms could contribute."),
        ("Whether static CPU management and topology-aware placement remove spikes.",
         "Features were immature."),
        ("Whether discovery caching is safe with frequent pod changes.",
         "Stale-cache effects unknown."),
    ],
    chron=[
        ("June 2019", "5 million subscriber load test", "p99 spikes to 1.8 s during rescheduling"),
        ("August 2019", "Profiling", "CPU throttling identified as main cause"),
        ("October 2019", "Static CPU-manager policy", "Spikes to 600 ms"),
        ("December 2019", "Topology-aware placement", "350 ms"),
        ("February 2020", "NRF discovery caching with invalidation", "p99 290 ms"),
    ],
    outcome=[
        "Scale achieved; latency target not yet met.",
        "Carried into FY2021.",
        "No commercial standalone service.",
    ],
)

AIF["PEL-2018-002"] = dict(
    field="Computer science: distributed and real-time systems - multi-tenant GPU sharing with bounded latency at mobile edge sites",
    dates="Prove phase continuing from FY2019 throughout the year; continues into FY2021.",
    people=[P("MAF", FY), P("AV", FY)],
    baseline=[
        "At the start of the year Pellucid's edge platform delivered 9 ms round trip and 80 ms interruption on edge-site change for three trial applications.",
        "Edge GPUs were assigned whole to one tenant, which left them about 82% idle in trials.",
        "GPU time-slicing in 2019 virtualisation stacks inflated latency for latency-critical inference.",
        "No published method bounded p99 latency for several tenants sharing one GPU at the network edge.",
        "38 regional edge data centres were being built; enterprise tenants needed isolation guarantees.",
    ],
    advance=[
        "Share one GPU among four tenants with under 20% latency inflation.",
        "p99 round trip under 15 ms under contention.",
        "Admission control that guarantees tenant latency.",
    ],
    unc=[
        ("Whether concurrent-kernel sharing can isolate tenants.",
         "Interference via memory bandwidth unknown."),
        ("Whether admission control can predict latency.",
         "Model needed."),
        ("Whether isolation survives traffic bursts.",
         "Unmeasured."),
    ],
    chron=[
        ("June 2019", "GPU passthrough per tenant", "Utilisation 18%"),
        ("August 2019", "Time-sliced sharing", "Latency inflation 140%"),
        ("October 2019", "Concurrent-kernel sharing with quotas", "35%"),
        ("December 2019", "Latency-aware admission", "18%"),
        ("March 2020", "Contention tests", "p99 16 ms"),
    ],
    outcome=[
        "Inflation target met; p99 at 16 ms just above target.",
        "UPF selection under contention for 5G SA in FY2021.",
        "Edge data-centre construction excluded.",
    ],
)

AIF["PEL-2019-002"] = dict(
    field="Wireless communications engineering: static-terminal beam refinement and indoor millimetre-wave penetration for 5G fixed wireless access",
    dates="Prove phase continuing from FY2019 throughout the year; continues into FY2021.",
    people=[P("RT", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's FWA prototypes in 40 Ashenfield homes reached a median of 220 Mbit/s indoors at 3.5 GHz, after long-term beam averaging cut wasted switching to 2% loss.",
        "Outdoor 26 GHz CPEs reached 600 Mbit/s at 300 m.",
        "Release 15 beam management remained mobile-oriented, with no FWA-specific refinement.",
        "Published 26 GHz building-entry loss figures (ITU-R models) assumed traditional glazing.",
        "Customers self-install CPEs, often in poor positions.",
    ],
    advance=[
        "Indoor median of at least 250 Mbit/s.",
        "Placement guidance that self-installers can follow.",
        "Quantified 26 GHz indoor penetration and a CPE design that copes with it.",
    ],
    unc=[
        ("Whether change-triggered refinement beats periodic sweeps.",
         "Unknown change statistics."),
        ("Whether RSRP-guided placement improves self-installs.",
         "Not tested."),
        ("How modern glazing affects 26 GHz.",
         "Not measured."),
    ],
    chron=[
        ("May 2019", "Change-triggered beam refinement every 10 s", "Median 241 Mbit/s"),
        ("July 2019", "RSRP-guided placement", "Median 262 Mbit/s for guided installs"),
        ("September 2019", "26 GHz indoor measurements", "Losses 8 dB worse than modelled; low-E glass 25-40 dB"),
        ("November 2019", "Window-mounted CPE concept", "780 Mbit/s"),
        ("January 2020", "120-home trial", "Results held"),
    ],
    outcome=[
        "Indoor target met.",
        "IAB for FWA clusters in FY2021.",
        "No commercial roll-out.",
    ],
)

AIF["PEL-2019-001"] = dict(
    field="Optical communications engineering: hybrid free-space optical and E-band radio links for high-availability street-level mobile fronthaul",
    dates="Final Prove phase April to November 2019; abandoned at a Prove gate review in November 2019; no costs after that date.",
    people=[P("EVP", FY), P("MLG", FY)],
    baseline=[
        "At the start of the year Pellucid's four FSO links (200-800 m, 25 Gbit/s) achieved 99.6% availability over six months: 99.9% at 200 m and 99.2% at 800 m. The 99.99% fronthaul target was not met.",
        "Multi-aperture transmitters had cut scintillation fades by 70%. The dominant outages were fog events of up to 40 minutes.",
        "E-band radio (71-86 GHz) is robust to fog but suffers in heavy rain. Commercial E-band equipment in 2019 carried up to 10 Gbit/s.",
        "Published hybrid FSO/RF studies assumed fog and rain rarely coincide, and targeted enterprise data links rather than fronthaul's fixed high rate.",
        "Pellucid's LIGHTPATH compression reached 3.2:1, so a compressed three-sector massive MIMO site needs about 12 Gbit/s.",
        "Adaptive beam divergence (narrowing the beam in fog to raise power density) had been demonstrated in research at short range only.",
    ],
    advance=[
        "99.99% availability for full-rate fronthaul through a hybrid of FSO and E-band fallback.",
        "Adaptive beam divergence that extends FSO margin through light and moderate fog.",
        "A documented decision on whether FSO can replace fibre for street-level fronthaul.",
    ],
    unc=[
        ("Whether adaptive beam divergence can hold link margin through light and moderate fog without losing pointing in wind.",
         "Narrower beams make pointing tolerance tighter, and the net effect at 200-800 m on rooftops could only be found experimentally."),
        ("Whether E-band fallback can carry compressed fronthaul during fog.",
         "Rate needs and available E-band capacity were close, and fallback switching for fronthaul was untested."),
        ("Whether fog and heavy rain are independent enough at street level for the hybrid to reach 99.99%.",
         "Joint statistics of fog and rain at the scale of city streets did not exist; the published assumption of independence had not been tested."),
    ],
    chron=[
        ("April 2019", "Prove phase continues with hybrid design", "Test plan for 4 links"),
        ("May 2019", "E-band fallback radios installed alongside each FSO link", "Switchover in 30 ms"),
        ("June 2019", "Adaptive beam divergence controller", "Light-fog outages down 40%"),
        ("July 2019", "Fallback capacity test with compressed fronthaul", "E-band carried 2 of 3 sectors (10 of 12 Gbit/s needed)"),
        ("September 2019", "Availability analysis from April", "99.8% availability for full-rate fronthaul"),
        ("October 2019", "Dense-fog event analysis", "Fog events over 20 minutes exceed FSO margin even with narrowed beams; E-band degraded by drizzle in 3 of 7 events"),
        ("November 2019", "Prove gate review with modelling of achievable availability", "99.99% only feasible below 150 m, which defeats the purpose; project abandoned"),
    ],
    outcome=[
        "The approach failed. Availability peaked at 99.8% against 99.99%, because fog over 20 minutes and partially correlated drizzle defeated the hybrid.",
        "New knowledge was recorded in a failure report: street-level fog-duration statistics, the measured fog and drizzle correlation, and the conclusion that FSO fronthaul is viable only below about 150 m.",
        "The project stopped in November 2019 and no costs after that date are included. Fronthaul for affected sites reverted to fibre and microwave, which is not R&D.",
    ],
    hn=(
        "failed_project (legitimate). Describe the failure openly and precisely: state the 99.99% target, the 99.6% "
        "starting point, the hybrid approach, the measured 99.8% result, the two reasons it failed (fog over 20 minutes "
        "beyond margin; E-band fallback carrying only about 10 of 12 Gbit/s and degraded in drizzle), and the November "
        "2019 decision to abandon it. Present the failure as a legitimate R&D outcome that produced new knowledge. "
        "Make clear that costs run only April to November 2019. Do not soften it into partial success or spin it "
        "commercially."
    ),
)

AIF["PEL-2020-002"] = dict(
    field="Wireless communications engineering: spectrum sharing - overhead and coexistence of LTE and 5G NR dynamic spectrum sharing on 1800 MHz",
    dates="Discover gate May 2019; Prove phase from July 2019, continuing into FY2021.",
    people=[P("PRH", FY), P("OS", FY)],
    baseline=[
        "Release 15 lets NR rate-match around LTE cell-specific reference signals, enabling LTE and NR to share a carrier dynamically (DSS). Vendors released DSS software in 2019.",
        "Vendor material quoted 5-10% sharing overhead, but published field measurements were scarce.",
        "Two DSS methods exist: rate matching around LTE CRS, and using LTE MBSFN subframes for NR. Each has costs: lost resource elements, or restricted LTE scheduling.",
        "Pellucid wanted NR coverage on 1800 MHz to complement 3.4 GHz, without losing LTE busy-hour capacity.",
        "Some legacy LTE devices mishandle MBSFN configurations.",
    ],
    advance=[
        "DSS on 1800 MHz with overhead under 10%.",
        "No more than 3% LTE busy-hour throughput loss.",
        "No legacy device failures.",
    ],
    unc=[
        ("What the real overhead of CRS rate matching plus NR SSB and control restrictions is on a busy carrier.",
         "Overheads compound and depend on traffic."),
        ("Whether MBSFN-based sharing is safe for Pellucid's legacy device base.",
         "Device behaviour undocumented."),
        ("How to set sharing ratios to protect LTE at busy hour.",
         "Optimal ratios depend on traffic mix."),
    ],
    chron=[
        ("May 2019", "Discover gate", "Scope"),
        ("July 2019", "Lab DSS on 20 MHz at 1800", "Overhead 17%"),
        ("September 2019", "MBSFN versus CRS rate matching", "MBSFN 14%; 2% of legacy devices fail"),
        ("November 2019", "30-site field trial at Ashenfield", "LTE busy-hour throughput down 11%"),
        ("January 2020", "Vendor dynamic per-millisecond split", "Overhead 13%"),
    ],
    outcome=[
        "Overhead of 13% is above target; LTE loss too high.",
        "Traffic-aware ratios in FY2021.",
        "No commercial DSS deployment.",
    ],
)

AIF["PEL-2019-005"] = dict(
    field="Wireless communications engineering: ultra-reliable private 5G with network slicing in moving metallic clutter at a container port",
    dates="Prove phase continuing from FY2019 throughout the year; continues into FY2021 (port-public handover).",
    people=[P("TK", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's Saltmere Port pilot achieved 99.9% control-link reliability within 20 ms, using four sites, site diversity, PDCP duplication and a per-crane slice.",
        "Container stacks cause shadowing of up to 28 dB and change about 40% daily.",
        "Remote crane control needs 99.99%; published private-network reliability results came from static factories.",
        "Four 1080p video uplinks per crane compete with control traffic.",
        "NR was available non-standalone only.",
    ],
    advance=[
        "99.99% reliability within 20 ms.",
        "Video adaptation that never harms control traffic.",
        "Site placement rules for container terminals.",
    ],
    unc=[
        ("Whether crane-mounted cells reduce shadowing variability.",
         "Geometry untested."),
        ("Whether per-slice video adaptation protects control.",
         "Interaction unknown."),
        ("Whether 99.99% is reachable at all with daily stack changes.",
         "No precedent."),
    ],
    chron=[
        ("April 2019", "Dedicated 3.4 GHz slice capacity plus LTE 2.6", "Design"),
        ("June 2019", "Two crane-mounted small cells", "99.95%"),
        ("August 2019", "Per-slice uplink video adaptation", "No control impact"),
        ("October 2019", "Four-week pilot", "99.99%"),
        ("February 2020", "Handover at quay ends", "0.4% control interruptions"),
    ],
    outcome=[
        "99.99% reached in October 2019.",
        "Port-public handover in FY2021.",
        "Port automation excluded.",
    ],
)

AIF["PEL-2018-004"] = dict(
    field="Wireless communications engineering: radio interworking - NR secondary-leg robustness at the cell edge in LTE-NR dual connectivity",
    dates="Final Prove phase April to December 2019; codified and closed December 2019.",
    people=[P("PRH", FY), P("OS", FY)],
    baseline=[
        "At the start of the year Pellucid's EN-DC design used dynamic uplink path switching (10% uplink loss, no measurable desensitisation) and anchor priorities giving 96% NR leg addition, ready for launch.",
        "March 2019 analysis showed NR leg drops of 4.8% at the cell edge.",
        "Release 15 secondary-cell-group failure procedures existed, but field behaviour at the cell edge of 3.4 GHz NR anchored on lower-band LTE was undocumented.",
        "NR at 3.4 GHz is uplink-limited at the edge compared with LTE 800-1800 MHz.",
        "Vendor default A2 and B1 thresholds were set for lab conditions.",
    ],
    advance=[
        "NR leg drops at the cell edge under 1.5%.",
        "Faster recovery after secondary-cell-group failure.",
        "Codified thresholds for commercial use.",
    ],
    unc=[
        ("What causes cell-edge NR leg drops in the live network.",
         "Only live data could show."),
        ("Whether earlier uplink fallback to LTE prevents NR radio link failure.",
         "Timing unknown."),
        ("Whether threshold hysteresis avoids ping-pong.",
         "Interaction effects."),
    ],
    chron=[
        ("June 2019", "Launch-network data (launch excluded)", "Leg drop 5.1% at edge"),
        ("July 2019", "Root-cause analysis", "NR uplink power limits before LTE"),
        ("September 2019", "Early uplink fallback and recovery tuning", "2.4%"),
        ("November 2019", "A2/B1 hysteresis", "1.3%"),
        ("December 2019", "Prove gate and codification", "Passed; closed"),
    ],
    outcome=[
        "Target met (1.3%).",
        "Closed December 2019; parameter roll-out excluded.",
        "No further R&D.",
    ],
)

AIF["PEL-2020-001"] = dict(
    field="Computer science: machine learning - reinforcement learning for closed-loop optimisation of antenna tilt and transmit power in cellular networks",
    dates="Discover gate June 2019; Prove phase (simulation) from August 2019; continues into FY2021 with live trials.",
    people=[P("SC", FY), P("KAB", FY), P("OS", FY)],
    baseline=[
        "Vendor self-organising network features in 2019 (mobility robustness, load balancing, coverage and capacity optimisation) were rule-based, changing one parameter at a time with fixed thresholds.",
        "Academic work from 2017-2019 applied deep reinforcement learning (DQN, actor-critic) to antenna tilt in simulators, but no live network deployment had been published.",
        "Simulators used in that work had simplified propagation and traffic. The gap between simulated and real gains was unquantified.",
        "Pellucid changes remote electrical tilt and power manually or with vendor rules across about 18,000 sites. Its 2018 CNN work had shown ML could detect faults from KPI data.",
        "Unsafe actions (large tilt changes) can cause coverage holes, so exploration on a live network is a recognised obstacle.",
    ],
    advance=[
        "RL policies for joint tilt and power that improve a combined coverage and capacity objective by at least 10% in a calibrated simulator.",
        "A calibrated simulator of a 600-cell region within 4 dB RMS received-power error.",
        "A quantified estimate of the simulation-to-reality gap before live trials.",
    ],
    unc=[
        ("Whether a simulator can be calibrated closely enough for policies to transfer to the real network.",
         "Calibration of ray-tracing plus traffic models over hundreds of cells to this accuracy had not been published, and the residual error's effect on policies was unknown."),
        ("Which RL formulation is stable for joint tilt and power in coupled multi-cell problems.",
         "DQN and actor-critic behave differently with large, coupled action spaces, and the literature showed instability."),
        ("How to estimate real-world gains before live deployment.",
         "Off-policy evaluation on historical network logs was unproven for this domain."),
    ],
    chron=[
        ("June 2019", "Discover gate; Dr Corcoran joins to lead the programme", "Scope and success metrics agreed"),
        ("August 2019", "Simulator built and calibrated on a 600-cell region", "4 dB RMS received-power error; 15% throughput error"),
        ("October 2019", "DQN baseline", "6% simulated gain, unstable training"),
        ("December 2019", "Actor-critic with action masking", "12% simulated gain, stable"),
        ("February 2020", "Off-policy replay on historical tilt changes", "Predicted gain only 5% on real states"),
        ("March 2020", "Review", "Simulation-to-reality gap is the key open question"),
    ],
    outcome=[
        "The simulated gain target was met (12%), and the simulator was calibrated to 4 dB.",
        "The large simulation-to-reality gap (12% against 5%) is unresolved. Live trials with safe exploration follow in FY2021.",
        "No live network changes were made by the system.",
    ],
)
