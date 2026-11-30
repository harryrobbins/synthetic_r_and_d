"""Build data/large_cohort/companies/ostmark/bible.json (organiser scratch script)."""
import json
import sys

OUT = "/var/web/r_and_d/data/large_cohort/companies/ostmark/bible.json"

financials = {
    "2016": (3_920_000_000, 15_400, 2_350, 168_000_000),
    "2017": (4_110_000_000, 15_800, 2_420, 181_000_000),
    "2018": (4_280_000_000, 16_100, 2_480, 142_000_000),
    "2019": (4_150_000_000, 15_900, 2_520, 96_000_000),
    "2020": (3_870_000_000, 15_100, 2_560, 41_000_000),
    "2021": (2_690_000_000, 13_200, 2_180, -212_000_000),
    "2022": (3_640_000_000, 14_300, 2_790, 88_000_000),
    "2023": (4_410_000_000, 14_900, 2_830, 156_000_000),
    "2024": (4_880_000_000, 15_300, 2_960, 211_000_000),
    "2025": (5_060_000_000, 15_600, 3_010, 174_000_000),
}

people = [
    ("P01", "Gareth Pellow", "Chief Executive Officer", "BEng Mechanical Engineering; MBA", 2016, 2019, False),
    ("P02", "Annelise Varga", "Chief Operating Officer (to FY2019), Chief Executive Officer (from FY2020)", "MEng Manufacturing Engineering, CEng MIMechE", 2016, 2025, False),
    ("P03", "Dr Catherine Ellery", "Chief Technology Officer", "PhD Combustion and Fluid Mechanics; FREng, CEng FIMechE", 2016, 2022, True),
    ("P04", "Dr Tobias Wenlock", "Director of Electrification (FY2018-FY2022), Chief Technology Officer (from FY2023)", "PhD Power Electronics; CEng MIET", 2018, 2025, True),
    ("P05", "Dr Priya Ramanathan", "Head of Lightweight Structures (LITHE lead), later STRATA programme lead", "PhD Materials Science (aluminium alloys and composites); CEng FIMMM", 2016, 2025, True),
    ("P06", "Neil Fairbairn", "Chief Engineer, Combustion Powertrain (ECLIPSE lead)", "MEng Mechanical Engineering; CEng MIMechE", 2016, 2020, True),
    ("P07", "Dr Owen Gathercole", "Principal Engineer, Thermoelectrics and Waste-Heat Recovery", "PhD Solid-State Physics (thermoelectric materials)", 2016, 2020, True),
    ("P08", "Dr Marcus Adeyemi", "ARCLIGHT programme lead, Electric Machines", "PhD Electrical Machines and Drives; CEng MIET", 2017, 2025, True),
    ("P09", "Dr Li Wen Harcourt", "KESTREL programme lead, Power Electronics", "PhD Wide-Bandgap Power Semiconductors; SMIEEE", 2018, 2025, True),
    ("P10", "Dr Fiona McAlister", "STRATA programme lead, Battery Systems (to FY2023)", "PhD Electrochemical Engineering", 2018, 2023, True),
    ("P11", "Dr Jonas Pietersen", "CANTOR programme lead, Battery Management and Estimation", "PhD Control Engineering (state estimation)", 2019, 2025, True),
    ("P12", "Dr Imogen Haltby", "Head of Cell Chemistry (HELIX programme lead), transferred from Voltaine Energy Storage", "PhD Materials Chemistry (layered oxide cathodes); FRSC", 2022, 2025, True),
    ("P13", "Dr Rafael Okonjo", "Principal Electrochemist (HELIX anode and electrolyte lead), transferred from Voltaine Energy Storage", "PhD Electrochemistry (silicon anodes)", 2022, 2025, True),
    ("P14", "Sunniva Brekke", "Cell Prototyping Lead (HELIX), transferred from Voltaine Energy Storage", "MEng Chemical Engineering", 2022, 2025, True),
    ("P15", "Dr Sanjay Mehrotra", "SENTINEL programme lead, ADAS Perception", "PhD Computer Vision (multi-sensor fusion)", 2020, 2025, True),
    ("P16", "Eleanor Quaile", "Chief Software Architect (MERIDIAN programme lead)", "MSc Computer Science (real-time and embedded systems); CEng MBCS", 2021, 2025, True),
    ("P17", "Dr Katarzyna Nowicka", "SENTINEL deputy lead (FY2023-FY2024), Director of the Wroclaw Engineering Centre (FY2025)", "PhD Robotics and Machine Learning", 2023, 2025, True),
    ("P18", "Rhodri Penhaligon", "FROSTLINE programme lead, Vehicle Thermal Systems", "MEng Mechanical Engineering (thermofluids); CEng MIMechE", 2019, 2025, True),
    ("P19", "Dr Arjun Bhaskar", "Head of Verification and the Kelbridge Proving Ground", "PhD Vehicle Dynamics; CEng MIMechE", 2016, 2025, True),
    ("P20", "Julian Ashdown", "Chief Financial Officer", "ACA", 2016, 2021, False),
    ("P21", "Moira Kettering", "Chief Financial Officer", "FCCA", 2022, 2025, False),
    ("P22", "David Lusk", "Group Head of Tax", "CTA, ACA", 2016, 2023, False),
    ("P23", "Harriet Sowden", "Group Head of Tax (formerly a Kingsmere R&D tax director)", "CTA, ACA", 2024, 2025, False),
    ("P24", "Clive Underhay", "R&D Tax and Grants Manager (in-house), owns the claim workbook", "CTA (Associate), BSc Physics", 2016, 2025, False),
    ("P25", "Alastair Fenwick", "Lead R&D tax partner, Kingsmere Partners LLP (external adviser)", "CTA, ACA", 2016, 2025, False),
    ("P26", "Bridget Talwar", "HMRC Customer Compliance Manager for the Ostmark group (external)", "HMRC", 2016, 2025, False),
]

programmes = [
    ("OAS-P01", "LITHE", "Thin-wall high-pressure die-cast aluminium structures, heat-treatment-free alloys and hybrid CFRP-aluminium joining for vehicle lightweighting",
     "Materials engineering / metallurgy and structural engineering", 2016, 2020, "P05",
     "Lightweighting of chassis and body-in-white structures for ICE and early EV platforms: vacuum HPDC castings below 2.5 mm wall, heat-treatment-free secondary alloys and adhesive-bonded CFRP-aluminium hybrids; ends FY2020 when castings and enclosures are industrialised and the team moves to battery structures."),
    ("OAS-P02", "ECLIPSE", "Combustion-engine efficiency and emissions: 48V electric boosting, RDE aftertreatment, gasoline VGT, friction reduction, thermoelectric waste-heat recovery",
     "Mechanical engineering / thermodynamics and combustion", 2016, 2019, "P06",
     "Meets Euro 6c/6d RDE and fleet CO2 targets on downsized engines; winds down FY2019 as OEM demand collapses after the diesel crisis; the thermoelectric generator work stream fails and is abandoned in November 2018."),
    ("OAS-P03", "ARCLIGHT", "Electric machines and integrated e-axles: high-speed hairpin IPM motors, rare-earth-reduced and rare-earth-free machines, axial flux",
     "Electrical engineering / electric machines", 2018, 2025, "P08",
     "From an 800V 3-in-1 e-axle (FY2018) through 30,000 rpm carbon-sleeved rotors, wound-field rare-earth-free machines and an axial-flux machine (FY2024-25)."),
    ("OAS-P04", "KESTREL", "Silicon-carbide traction inverters: power modules, gate drive and EMI, double-sided cooling, integrated charging, multilevel topologies",
     "Electrical engineering / power electronics", 2018, 2025, "P09",
     "800V SiC traction inverters from a first discrete-module prototype (FY2018) to double-sided cooled modules, integrated on-board charging and 1200V commercial-vehicle variants."),
    ("OAS-P05", "STRATA", "Battery pack systems: thermal-runaway propagation, fast-charge cooling, cell-to-pack and cell-to-chassis structural packs, LFP packs",
     "Electrochemical and structural engineering / battery systems", 2018, 2025, "P10",
     "Pack-level engineering from modular prismatic packs to no-propagation cell-to-pack and cell-to-chassis structures; led by Dr McAlister to FY2023, then Dr Ramanathan."),
    ("OAS-P06", "CANTOR", "Battery management: reduced-order electrochemical models for SoH/SoP on automotive MCUs, wireless BMS, lithium-plating-aware fast charge, fleet battery digital twin",
     "Control engineering / electrochemical modelling", 2019, 2025, "P11",
     "Moves BMS state estimation from equivalent-circuit Kalman filters to embedded physics-based models and then to fleet-calibrated hybrid models."),
    ("OAS-P07", "FROSTLINE", "EV thermal management: R744 and R290 heat pumps, integrated thermal modules, predictive thermal control",
     "Mechanical engineering / thermofluids and refrigeration", 2020, 2025, "P18",
     "Raises winter EV range by recovering powertrain and battery heat through low-GWP natural-refrigerant heat pumps."),
    ("OAS-P08", "SENTINEL", "ADAS perception: camera-radar fusion CNNs, SOTIF scenario validation, BEV transformer perception, occupancy networks, runtime ML monitoring",
     "Computer science / computer vision and machine learning", 2020, 2025, "P15",
     "From a radar-camera feasibility study (FY2020) to embedded BEV-transformer and occupancy perception for L2+ highway and urban assist; Wroclaw centre joins in FY2025."),
    ("OAS-P09", "MERIDIAN", "Software-defined vehicle: zonal E/E architecture with TSN Ethernet, central compute with mixed-criticality hypervisor, OTA for safety ECUs, service-oriented middleware",
     "Computer science / real-time embedded and distributed systems", 2021, 2025, "P16",
     "Builds Ostmark's zonal architecture and central compute platform that OEMs license as a supplier SDV stack."),
    ("OAS-HELIX", "HELIX", "High-nickel single-crystal cathode and silicon-anode cell chemistry for EV cells; cell prototyping; dry electrode coating",
     "Chemistry / electrochemistry and materials chemistry", 2022, 2025, "P12",
     "Acquired from Voltaine Energy Storage on 1 October 2021 (Voltaine id VES-HELIX). Ostmark runs it as OAS-HELIX from completion: Ni>=90% single-crystal cathodes, Si-C and then silicon-dominant anodes, 46 mm tabless cylindrical prototypes and dry-process electrodes."),
]

# Work streams: id -> (name, programme, {fy: (weight, summary, plant, hard_negative)})
W = {}


def ws(pid, name, prog, years):
    W[pid] = (name, prog, years)


def y(w, s, plant=None, hn=None):
    return (w, s, plant, hn)


# ---------------- LITHE ----------------
ws("OAS-2016-001", "Thin-wall vacuum HPDC structural castings", "OAS-P01", {
    2016: y(9.2, "Develop vacuum high-pressure die-cast shock towers and longitudinal nodes at 2.0-2.5 mm walls; baseline industry practice was 3.0-3.5 mm with T7 heat treatment. Work centres on die thermal management and gas porosity control so walls fill before premature solidification."),
    2017: y(8.6, "Building on 2.5 mm walls achieved in FY2016, push to 2.0 mm with in-die squeeze pins and conformal cooling; target elongation >10% as-cast. Porosity at flow-front confluence remained the open problem."),
    2018: y(7.1, "With 2.0 mm walls demonstrated on the rear node, the remaining uncertainty is dimensional distortion of large (1.2 m) castings without heat treatment; distortion compensation by simulation-led die correction trialled."),
    2019: y(5.4, "Final year: distortion held within 0.8 mm on the 1.2 m node after two die-correction iterations; R&D ended July 2018 at validated prototype and industrialisation at Harrowfield excluded."),
})
ws("OAS-2016-002", "Adhesive-bonded CFRP-aluminium hybrid subframe", "OAS-P01", {
    2016: y(7.4, "Join pultruded CFRP rails to cast aluminium nodes with structural adhesive while preventing galvanic corrosion and bond degradation under salt-spray and thermal cycling; published data stopped at coupon level."),
    2017: y(6.9, "Coupon-level corrosion isolation achieved in FY2016 using a glass-scrim interlayer; now validating fatigue of the full subframe joint, where peel stresses at the node exceed coupon assumptions."),
    2018: y(4.6, "Final year: a modified joint geometry passed 1.5 million fatigue cycles in March 2018; project closed at prototype."),
})
ws("OAS-2016-003", "Topology-optimised cast suspension knuckle", "OAS-P01", {
    2016: y(4.3, "Apply topology optimisation with casting-process constraints to a front knuckle; standard tools produced unfeasible thin ribs for casting."),
    2017: y(3.1, "Final year: manufacturing-constraint filters developed in FY2016 delivered a castable 22% lighter knuckle; closed at validated prototype."),
})
ws("OAS-2017-001", "Heat-treatment-free secondary aluminium alloy", "OAS-P01", {
    2017: y(6.2, "Develop a high-recycled-content (>50% secondary) Al-Si-Mg-Mn alloy meeting structural ductility as-cast; iron impurities in secondary feedstock form brittle beta-phase plates."),
    2018: y(5.8, "Manganese/iron ratio control from FY2017 suppressed beta-phase in lab melts; scaling to 2 tonne melts showed sludge formation, requiring a new melt-temperature window."),
    2019: y(4.2, "Final year: alloy OAS-A7 reached 9% as-cast elongation at 55% secondary content in production-scale melts; R&D closed November 2018."),
})
ws("OAS-2018-008", "CFRP-aluminium crash-resistant battery enclosure", "OAS-P01", {
    2018: y(6.3, "Design a lightweight PHEV/BEV battery enclosure combining an aluminium extrusion frame with a CFRP lid and floor plate resisting pole-side impact and underbody stone strike."),
    2019: y(5.9, "With pole-impact intrusion met in FY2018 simulation, the uncertainty is CFRP floor plate response to bollard strike and fire exposure (UN ECE R100 external fire)."),
    2020: y(3.8, "Final year: an intumescent-coated CFRP floor passed external-fire tests; R&D ended at prototype and the team moved to STRATA."),
})
ws("OAS-2019-003", "Lost-core cast motor housing with integrated cooling jackets", "OAS-P01", {
    2019: y(4.4, "Cast motor housings with helical cooling channels using salt cores in HPDC; salt cores fractured under injection pressure."),
    2020: y(3.2, "Final year: a binder-modified salt core survived HPDC injection; housing validated for ARCLIGHT gen1."),
})

# ---------------- ECLIPSE ----------------
ws("OAS-2016-004", "48V electric supercharger (e-booster)", "OAS-P02", {
    2016: y(8.8, "Develop a 48V electrically driven compressor reaching 70,000 rpm in under 300 ms to remove turbo lag on downsized gasoline engines; bearing life and motor thermal limits at that speed on 48V were open."),
    2017: y(7.9, "Spin-up of 280 ms achieved in FY2016; work now on air-foil bearing durability across 300,000 start-stop cycles and on 48V supply sag interaction with the vehicle network."),
    2018: y(4.8, "Final year: bearing coating change passed durability in October 2017; programme closed and handed to production engineering."),
})
ws("OAS-2016-005", "DLC coatings and friction reduction for piston ring pack", "OAS-P02", {
    2016: y(5.6, "Reduce ring-pack friction with hydrogen-free diamond-like carbon coatings compatible with low-viscosity 0W-16 oils; coating delamination under high-temperature scuffing was unresolved."),
    2017: y(3.6, "Final year: interlayer chemistry from FY2016 eliminated delamination; 4.1% friction reduction measured on motored engine."),
})
ws("OAS-2016-006", "SCR-on-filter aftertreatment for Euro 6d RDE", "OAS-P02", {
    2016: y(8.4, "After the 2015 diesel emissions crisis, develop a close-coupled SCR-coated particulate filter that achieves NOx conversion from cold start under RDE cycles; baseline underfloor SCR reached light-off too late."),
    2017: y(7.6, "Close-coupled packaging achieved light-off at 180 C in FY2016; balancing ammonia storage against soot regeneration temperatures is the open trade-off."),
    2018: y(5.0, "Final year: model-based urea dosing strategy met Euro 6d-TEMP RDE conformity factor in validation; closed January 2018."),
})
ws("OAS-2016-007", "Variable-geometry turbocharger for gasoline exhaust temperatures", "OAS-P02", {
    2016: y(6.5, "Variable vane mechanisms are standard on diesel but jam and creep at gasoline exhaust temperatures of 950-1,000 C; develop vane materials and clearances that survive."),
    2017: y(6.0, "Nickel-alloy vanes from FY2016 survived 950 C but stuck after thermal cycling; investigating unison-ring clearance and oxidation."),
    2018: y(3.9, "Final year: cobalt-free superalloy vanes passed 1,000-hour hot-cycling; closed at prototype."),
})
ws("OAS-2016-008", "Dynamic cylinder deactivation actuation", "OAS-P02", {
    2016: y(5.1, "Develop cycle-by-cycle cylinder deactivation with switchable roller finger followers; NVH at irregular firing patterns was unresolved."),
    2017: y(3.3, "Final year: firing-pattern selection algorithm constrained torsional excitation; closed at demonstrator."),
})
ws("OAS-2016-011", "Exhaust thermoelectric generator (TEG) for 48V vehicles", "OAS-P02", {
    2016: y(3.4, "Feasibility of skutterudite thermoelectric modules recovering 500 W+ from gasoline exhaust; published automotive TEGs reached about 200 W."),
    2017: y(4.1, "Feasibility showed 420 W on rig; detailed design of hot-side heat exchanger and module clamping to survive thermal cycling."),
    2018: y(5.6, "Full TEG prototype built; 510 W peak achieved on engine dyno but module output degraded 18% after 400 thermal cycles."),
    2019: y(6.8, "Final year: diffusion barrier and compliant clamping trials failed to stop degradation (still -14% after 400 cycles) and an OEM customer withdrew; abandoned November 2018. Costs to abandonment claimed.",
            hn="failed_project"),
})
ws("OAS-2016-012", "Electro-hydraulic brake booster for brake-by-wire", "OAS-P02", {
    2016: y(6.1, "Develop an electromechanical brake booster with a pedal simulator for decoupled braking; pedal feel and fail-safe hydraulic fallback were open."),
    2017: y(5.5, "Pedal simulator from FY2016 met feel targets; work on fallback timing within 150 ms."),
    2018: y(3.7, "Final year: fallback validated; handed to production."),
})
ws("OAS-2016-014", "P2 hybrid module integrated in transmission bell housing", "OAS-P02", {
    2016: y(7.0, "Package a 60 kW permanent-magnet motor and wet clutch inside a standard bell housing envelope for PHEVs; oil-shear losses and rotor cooling in a confined wet space were open."),
    2017: y(6.6, "Rotor cooling achieved in FY2016; clutch engagement smoothness during engine start under electric drive is the remaining uncertainty."),
    2018: y(5.2, "Final year: engine-start shuffle within target via clutch slip control; closed at B-sample."),
})
ws("OAS-2016-016", "Smart coolant valve for split engine thermal management", "OAS-P02", {
    2016: y(3.9, "Rotary smart valve to split block and head coolant flows for faster warm-up."),
    2017: y(2.4, "Final year: valve and control validated; closed."),
})
ws("OAS-2016-017", "Gasoline particulate filter coating for Euro 6c", "OAS-P02", {
    2016: y(4.8, "Develop a catalysed GPF achieving >90% particle number filtration without backpressure penalty."),
    2017: y(3.5, "Final year: graded washcoat achieved 92% filtration; closed."),
})
ws("OAS-2016-020", "Port water injection for knock mitigation", "OAS-P02", {
    2016: y(4.0, "Port water injection to suppress knock at high load in downsized engines; freeze protection and oil dilution were open."),
    2017: y(2.9, "Final year: oil dilution within limits; programme paused by OEM; closed."),
})
ws("OAS-2016-019", "In-cylinder pressure sensing for closed-loop combustion", "OAS-P02", {
    2016: y(3.6, "Low-cost piezoresistive glow-plug-integrated pressure sensor drift compensation; one-off project closed March 2016."),
})
ws("OAS-2016-013", "Active noise cancellation for three-cylinder engines", "OAS-P02", {
    2016: y(3.0, "Adaptive feed-forward cabin noise cancellation of firing-order harmonics; closed at demonstrator."),
})
ws("OAS-2016-022", "Brushless 12V electric water pump", "OAS-P02", {
    2016: y(2.6, "Sensorless BLDC pump control robust to cavitation; closed."),
})
ws("OAS-2017-004", "Predictive powertrain control using electronic horizon", "OAS-P02", {
    2017: y(5.3, "Use map-based road gradient and curvature preview to pre-plan gear, boost and coasting; prediction error at 2 km horizon was the uncertainty."),
    2018: y(4.1, "Final year: 3.8% fuel saving in real-world loop; closed."),
})
ws("OAS-2018-009", "48V belt-starter-generator torque assist", "OAS-P02", {
    2018: y(4.5, "Torque-assist control of a 48V BSG through belt drive without belt slip at 12 kW."),
    2019: y(3.0, "Final year: tensioner design and slip-detection algorithm validated; ECLIPSE programme ends."),
})
ws("OAS-2017-005", "Laser-welded tailor-rolled blank door ring", "OAS-P01", {
    2017: y(3.8, "Laser-weld tailor-rolled press-hardened steel blanks; hydrogen embrittlement at weld was open."),
    2018: y(2.8, "Final year: closed."),
})
ws("OAS-2016-009", "Fault-tolerant electric power steering for ASIL D", "OAS-P02", {
    2016: y(5.4, "Dual-wound motor and redundant torque sensor EPS that keeps 50% assist after any single fault."),
    2017: y(3.9, "Final year: fail-operational switch-over within 20 ms; closed."),
})
ws("OAS-2016-010", "Wet dual-clutch judder suppression", "OAS-P02", {
    2016: y(4.6, "Suppress clutch judder through friction-material and slip-control co-design."),
})
ws("OAS-2016-015", "Magnesium instrument-panel crossbeam", "OAS-P01", {
    2016: y(3.3, "Thin-wall magnesium HPDC crossbeam with galvanic isolation; closed at prototype."),
})
ws("OAS-2016-018", "Aluminium extruded PHEV battery tray", "OAS-P01", {
    2016: y(3.7, "Multi-hollow extrusion tray resisting side pole impact for PHEV packs."),
    2017: y(2.7, "Final year: closed at prototype."),
})
ws("OAS-2016-021", "Virtual fatigue validation methods for cast structures", "OAS-P01", {
    2016: y(3.2, "Couple casting-porosity simulation with fatigue prediction to replace part of physical durability testing."),
    2017: y(2.5, "Final year: method correlated within 15% of rig life; closed."),
})
ws("OAS-2016-023", "Transverse GFRP composite leaf spring", "OAS-P01", {
    2016: y(3.1, "GFRP transverse leaf spring with integrated anti-roll function."),
    2017: y(2.3, "Final year: closed."),
})
ws("OAS-2017-002", "Electric drive unit feasibility study", "OAS-P03", {
    2017: y(4.9, "Feasibility study (QIA under para 31(g)) of a 3-in-1 e-axle architecture at 800V, informing the ARCLIGHT and KESTREL programmes launched in FY2018."),
})
ws("OAS-2017-003", "Radar-transparent painted bumper fascia", "OAS-P01", {
    2017: y(3.0, "Metallic-effect paint systems attenuating 77 GHz radar; develop a radome-compatible layer stack."),
})
ws("OAS-2018-010", "Regenerative brake blending", "OAS-P02", {
    2018: y(4.4, "Blend regenerative and friction braking through the electro-hydraulic booster without pedal feel change."),
    2019: y(3.1, "Final year: closed."),
})
ws("OAS-2018-012", "Additively manufactured compact oil cooler", "OAS-P02", {
    2018: y(3.0, "Laser powder-bed fusion gyroid heat exchanger; closed at prototype."),
})

# ---------------- ARCLIGHT ----------------
ws("OAS-2018-001", "High-speed hairpin IPM traction motor", "OAS-P03", {
    2018: y(9.0, "Develop a 20,000 rpm interior permanent magnet motor with hairpin windings for an 800V e-axle; AC copper losses in hairpins above 1 kHz and rotor bridge stress at speed were unresolved in published designs."),
    2019: y(8.7, "FY2018 rotor design survived 22,000 rpm overspeed; AC loss in hairpins remained 40% above target, now addressed by transposed and segmented conductors."),
    2020: y(8.0, "Segmented hairpins cut AC loss by 31%; open issue is partial discharge in hairpin end-windings at 800V with SiC switching edges."),
    2021: y(6.4, "Despite reduced activity during the pandemic, insulation system with corona-resistant enamel and a modified end-winding shape passed partial-discharge inception tests at 1,700 V peak."),
    2022: y(4.7, "Final year: motor met 97% peak efficiency on dyno; R&D closed September 2021, SOP preparation excluded."),
})
ws("OAS-2018-002", "Integrated 3-in-1 e-axle with oil cooling", "OAS-P03", {
    2018: y(7.6, "Integrate motor, inverter and single-speed reduction gearbox in one housing with a shared oil circuit; gearbox oil churning and inverter heat rejection were in conflict."),
    2019: y(7.2, "Dry-sump concept from FY2018 cut churning loss; open question is oil aeration at high lateral acceleration."),
    2020: y(6.1, "Baffle and scavenge redesign resolved aeration; remaining work is shared cooling under 10-minute peak power."),
    2021: y(4.6, "Final year: shared oil circuit sustained 10-minute peak; closed."),
})
ws("OAS-2018-011", "Ferrite-assisted synchronous reluctance motor", "OAS-P03", {
    2018: y(5.0, "Rare-earth-reduced motor using ferrite magnets; demagnetisation at low temperature was the key risk."),
    2019: y(4.7, "Flux-barrier shapes from FY2018 cut demagnetisation risk at -40 C; torque ripple is now open."),
    2020: y(3.5, "Final year: rotor skew reduced ripple to 6%; parked in favour of wound-field approach."),
})
ws("OAS-2019-004", "Shaft-voltage and bearing EDM mitigation for 800V drives", "OAS-P03", {
    2019: y(4.9, "High dV/dt from SiC inverters causes electrical discharge machining of motor bearings; investigate ceramic hybrids and shaft grounding."),
    2020: y(4.3, "Ceramic-ball bearings stopped EDM but failed lubrication tests; investigating conductive greases."),
    2021: y(3.0, "Final year: combined shaft grounding ring and ceramic hybrid bearings passed 3,000 h; closed."),
})
ws("OAS-2019-007", "E-axle gear whine NVH", "OAS-P03", {
    2019: y(4.0, "Gear whine unmasked by silent electric drive; micro-geometry optimisation at high speed."),
    2020: y(2.8, "Final year: closed."),
})
ws("OAS-2020-006", "Spray cooling of hairpin end-windings", "OAS-P03", {
    2020: y(5.3, "Direct oil spray on end-windings to raise continuous power density; nozzle placement under rotor windage is uncertain."),
    2021: y(3.6, "Final year: continuous power raised 24%; closed."),
})
ws("OAS-2021-004", "Rare-earth-free wound-field synchronous motor", "OAS-P03", {
    2021: y(5.9, "Wound-field rotor excited through a contactless rotary transformer, avoiding brushes and rare earths; power transfer efficiency at speed is uncertain."),
    2022: y(6.6, "Rotary transformer from FY2021 transferred 8 kW at 94%; rotor winding retention at 18,000 rpm now the problem."),
    2023: y(5.2, "Final year: potted rotor winding passed overspeed; demonstrator handed to an OEM for evaluation; R&D closed."),
})
ws("OAS-2022-004", "Ultra-high-speed motor with carbon-fibre-sleeved rotor", "OAS-P03", {
    2022: y(7.0, "Raise e-axle motor speed to 30,000 rpm using a carbon-fibre retaining sleeve over surface magnets; sleeve eddy-loss heating and magnet temperature were open."),
    2023: y(7.4, "Sleeve pre-stress achieved at 30,000 rpm in FY2022; magnet temperature still 25 C above limit, addressed by segmented magnets and rotor bore cooling."),
    2024: y(5.1, "Final year: magnet temperature within limit; R&D closed September 2023."),
})
ws("OAS-2024-005", "Axial-flux traction motor", "OAS-P03", {
    2024: y(6.9, "Yokeless axial-flux motor for in-wheel or compact e-axle; air-gap control under rotor deflection and stator cooling are open."),
    2025: y(6.7, "FY2024 rotor achieved 1.1 mm air gap under 1 g lateral load; now addressing soft-magnetic composite stator losses."),
})
ws("OAS-2025-005", "Recycled rare-earth magnet performance qualification", "OAS-P03", {
    2025: y(4.4, "Characterise grain-boundary-diffused recycled NdFeB magnets for traction duty; coercivity scatter is the uncertainty."),
})

# ---------------- KESTREL ----------------
ws("OAS-2018-003", "800V SiC MOSFET traction inverter power module", "OAS-P04", {
    2018: y(8.5, "Develop an 800V traction inverter using SiC MOSFET dies in a custom module; die-attach fatigue and parasitic inductance below 5 nH were beyond available module designs."),
    2019: y(8.9, "FY2018 module reached 7 nH; laminated busbar and die layout changes to reach 5 nH; sintered silver die attach under thermal cycling."),
    2020: y(8.2, "5 nH achieved; power cycling showed bond-wire lift-off at 30,000 cycles, addressed with copper clip bonding."),
    2021: y(6.9, "Copper clip module passed 100,000 power cycles; work on inverter-level efficiency maps at 800V."),
    2022: y(5.5, "Final year: inverter reached 99.2% peak efficiency; R&D closed July 2021."),
})
ws("OAS-2018-004", "Gate driver and EMI for high dV/dt SiC switching", "OAS-P04", {
    2018: y(5.7, "SiC switching edges above 50 V/ns cause EMI and gate ringing; develop active gate driving."),
    2019: y(5.5, "Two-stage active gate driver cut ringing; CISPR 25 class 3 not yet met."),
    2020: y(3.6, "Final year: met CISPR 25 class 3; closed."),
})
ws("OAS-2019-009", "Pressure-sintered silver die attach", "OAS-P04", {
    2019: y(4.5, "Pressure-sintered silver die attach for SiC modules; void fraction control."),
    2020: y(3.0, "Final year: closed."),
})
ws("OAS-2018-007", "11 kW bidirectional GaN on-board charger", "OAS-P04", {
    2018: y(5.4, "Bidirectional on-board charger using GaN HEMTs at 500 kHz; magnetics losses at high frequency were open."),
    2019: y(5.1, "Planar magnetics cut losses; thermal management of GaN devices in sealed housing open."),
    2020: y(3.4, "Final year: closed at B-sample."),
})
ws("OAS-2019-006", "800V-to-48V isolated DC-DC converter", "OAS-P04", {
    2019: y(4.2, "High-ratio isolated converter at 800V input."),
    2020: y(2.9, "Final year: closed."),
})
ws("OAS-2020-005", "Double-sided cooled SiC power module", "OAS-P04", {
    2020: y(6.3, "Cool SiC dies from both faces to raise current density 40%; thermo-mechanical stress in the stack is uncertain."),
    2021: y(5.9, "Spacer material change cut stress; coolant manifold flow distribution now open."),
    2022: y(4.4, "Final year: 38% current density gain achieved; closed."),
})
ws("OAS-2021-007", "Fast short-circuit protection for SiC MOSFETs", "OAS-P04", {
    2021: y(4.1, "SiC short-circuit withstand time is under 3 us; develop desaturation detection within 1.5 us."),
    2022: y(3.4, "Final year: closed."),
})
ws("OAS-2022-003", "Integrated inverter-charger reusing the traction inverter", "OAS-P04", {
    2022: y(7.3, "Reuse the traction inverter and motor windings as an 800V charger from 400V DC chargers, eliminating a separate boost converter; torque ripple and rotor movement during charging were open."),
    2023: y(7.0, "Zero-sequence current injection from FY2022 removed rotor torque; winding thermal limits at 150 kW charging now open."),
    2024: y(4.9, "Final year: 150 kW boost charging achieved without overheating; R&D closed August 2023."),
})
ws("OAS-2024-003", "Multilevel SiC inverter with model predictive control", "OAS-P04", {
    2024: y(6.4, "Three-level ANPC SiC inverter with finite-set model predictive control to improve part-load efficiency; real-time MPC on automotive MCU was uncertain."),
    2025: y(6.1, "FY2024 MPC ran at 20 kHz on MCU; now addressing neutral-point balancing at low speed."),
})
ws("OAS-2025-006", "1200V SiC inverter for commercial vehicles", "OAS-P04", {
    2025: y(5.8, "Scale KESTREL to 1200V for heavy commercial vehicle e-axles; cosmic-ray-induced failures and partial discharge at altitude are open."),
})

# ---------------- STRATA ----------------
ws("OAS-2018-005", "Thermal-runaway propagation prevention in modular packs", "OAS-P05", {
    2018: y(7.8, "Stop propagation of thermal runaway between prismatic cells in a modular pack without adding more than 3% mass; existing mica barriers delayed but did not stop propagation."),
    2019: y(8.0, "Aerogel and phase-change barriers delayed propagation to 18 min; full stop not achieved; investigating venting paths."),
    2020: y(7.5, "Directed venting from FY2019 with aerogel barriers stopped propagation in 3 of 5 tests; failures traced to hot particle ejecta."),
    2021: y(5.8, "Ejecta deflector stopped propagation in all 6 tests; final 5-minute warning compliance confirmed."),
    2022: y(4.1, "Final year: closed at validated pack; superseded by cell-to-pack."),
})
ws("OAS-2018-006", "Fast-charge pack cooling at 350 kW", "OAS-P05", {
    2018: y(6.6, "Cool packs during 350 kW charging; cold-plate temperature spread across cells above 8 C."),
    2019: y(6.1, "Counter-flow cold plate cut spread to 5 C; target 3 C."),
    2020: y(3.9, "Final year: closed."),
})
ws("OAS-2020-004", "Cell-to-pack structural battery architecture", "OAS-P05", {
    2020: y(6.8, "Eliminate modules by bonding cells directly into a load-bearing pack; adhesive creep and cell swelling loads on structure were uncertain."),
    2021: y(6.5, "Swelling loads measured; compliant adhesive layer selected; crash load paths through cells uncertain."),
    2022: y(7.2, "Crash simulation correlated to sled tests; propagation behaviour without module walls now open."),
    2023: y(6.3, "Final year: no-propagation demonstrated in cell-to-pack; closed December 2022 at validated prototype."),
})
ws("OAS-2021-006", "Pack venting gas management", "OAS-P05", {
    2021: y(4.4, "Manage flammable vent gas to avoid ignition outside the pack."),
    2022: y(3.6, "Final year: closed."),
})
ws("OAS-2023-002", "LFP cell-to-pack for value segment", "OAS-P05", {
    2023: y(7.1, "Cell-to-pack using large LFP prismatic cells; LFP's flat voltage curve and low-temperature charging limits break existing pack controls and thermal design."),
    2024: y(6.8, "Pack-level preheating cut -10 C charge time 35%; structural use of long blade cells under torsion open."),
    2025: y(5.6, "Torsion stiffness achieved; abuse testing of pack under side pole impact continues."),
})
ws("OAS-2023-004", "Immersion-cooled module for 6C fast charge", "OAS-P05", {
    2023: y(5.6, "Dielectric fluid immersion cooling for 6C charging; fluid compatibility with cell materials uncertain."),
    2024: y(4.6, "Final year: fluid ageing acceptable over 2,000 h; closed."),
})
ws("OAS-2024-006", "Cell-to-chassis structural pack", "OAS-P05", {
    2024: y(7.0, "Make the pack lid the vehicle floor; torsional stiffness and serviceability conflict."),
    2025: y(7.4, "FY2024 lid met stiffness target; now designing for cell replacement without loss of structural bonding."),
})
ws("OAS-2025-007", "State-of-health certification method for battery passports", "OAS-P06", {
    2025: y(4.0, "Rapid pulse-test method to certify SoH within 2% in under 15 minutes."),
})

# ---------------- CANTOR ----------------
ws("OAS-2019-001", "Embedded electrochemical model SoH/SoP estimation", "OAS-P06", {
    2019: y(6.7, "Run a reduced-order single-particle model with electrolyte dynamics on an automotive MCU; published models needed 50x the available compute."),
    2020: y(6.9, "Model reduction from FY2019 fitted the MCU; parameter drift with ageing now open."),
    2021: y(5.9, "Online parameter adaptation implemented; SoH error 3% on lab data."),
    2022: y(6.0, "SoH error 2.1% on fleet data; low-temperature accuracy open."),
    2023: y(4.9, "Final year: closed at validated software release."),
})
ws("OAS-2019-002", "Wireless BMS in metal enclosures", "OAS-P06", {
    2019: y(5.5, "Wireless 2.4 GHz cell monitoring inside a sealed metal pack; multipath fading caused packet loss."),
    2020: y(5.0, "Channel hopping cut loss to 0.1%; latency deterministic open."),
    2021: y(3.5, "Final year: closed."),
})
ws("OAS-2019-005", "Lithium-plating-aware fast-charge control", "OAS-P06", {
    2019: y(5.8, "Detect lithium plating onset during fast charge from voltage relaxation and adapt current."),
    2020: y(5.4, "Detection achieved at 25 C; low temperature open."),
    2021: y(3.8, "Final year: closed."),
})
ws("OAS-2023-006", "Fleet battery digital twin for SoH prediction", "OAS-P06", {
    2023: y(6.0, "Hybrid physics/ML model calibrated on fleet telemetry for remaining-useful-life prediction; transferability across chemistries uncertain."),
    2024: y(6.2, "Transfer to LFP achieved; quantile forecasts open; R&D training compute separated from production hosting."),
    2025: y(5.2, "Uncertainty calibration achieved on 2 of 3 chemistries; continues."),
})

# ---------------- FROSTLINE ----------------
ws("OAS-2020-001", "R744 (CO2) heat pump integrated thermal module", "OAS-P07", {
    2020: y(7.2, "CO2 heat pump integrated with battery and powertrain loops; transcritical operation at high ambient degraded efficiency."),
    2021: y(6.6, "Ejector expansion improved hot-ambient COP; packaging of high-pressure lines open."),
    2022: y(6.2, "Integrated module reached COP 2.1 at -10 C; control stability during mode switching open."),
    2023: y(4.8, "Final year: closed at B-sample."),
})
ws("OAS-2020-002", "Predictive thermal management control", "OAS-P07", {
    2020: y(5.6, "Use route and charge-stop prediction to pre-condition battery."),
    2021: y(4.8, "Model predictive control cut charging time 12%."),
    2022: y(3.6, "Final year: closed."),
})
ws("OAS-2023-005", "Propane (R290) secondary-loop heat pump", "OAS-P07", {
    2023: y(6.5, "Low-GWP propane heat pump with refrigerant confined to a sealed front-end module; charge minimisation below 150 g at full capacity uncertain."),
    2024: y(6.4, "Microchannel condenser cut charge to 180 g; target 150 g remains."),
    2025: y(5.9, "Charge reached 145 g; secondary-loop losses now open."),
})
ws("OAS-2025-004", "Thermal management for megawatt charging of LCVs", "OAS-P07", {
    2025: y(4.2, "Thermal design for 1 MW charging of light commercial vehicles."),
})

# ---------------- SENTINEL ----------------
ws("OAS-2020-003", "77 GHz radar and camera fusion feasibility", "OAS-P08", {
    2020: y(4.7, "Feasibility study for camera-radar fusion perception on an automotive SoC; informs SENTINEL launch."),
})
ws("OAS-2021-001", "Camera-radar early-fusion CNN perception for highway assist", "OAS-P08", {
    2021: y(6.0, "Fuse radar point clouds with camera features in a single CNN on a 30 TOPS automotive SoC; published fusion networks needed workstation GPUs."),
    2022: y(8.1, "FY2021 network ran at 15 fps; pruning and INT8 quantisation without losing small-object recall now open."),
    2023: y(7.6, "INT8 model reached 30 fps at 2% recall loss; long-range vehicle detection beyond 150 m open."),
    2024: y(4.6, "Final year: superseded by BEV perception; closed."),
})
ws("OAS-2021-002", "SOTIF scenario-based safety validation", "OAS-P08", {
    2021: y(5.0, "Generate edge-case scenarios for perception validation in simulation."),
    2022: y(5.8, "Scenario search found failure cases; sim-to-real gap open."),
    2023: y(4.7, "Final year: closed."),
})
ws("OAS-2021-008", "Infrared driver monitoring camera", "OAS-P08", {
    2021: y(3.9, "Eye-gaze tracking through sunglasses using IR."),
    2022: y(3.2, "Final year: closed."),
})
ws("OAS-2023-001", "BEV transformer multi-camera perception on embedded SoC", "OAS-P08", {
    2023: y(7.8, "Bird's-eye-view transformer fusing 8 cameras and radar on a 100 TOPS SoC; published BEV transformers ran on data-centre GPUs."),
    2024: y(9.3, "FY2023 model ran at 10 fps; attention approximations and sparse queries to reach 20 fps."),
    2025: y(9.4, "20 fps reached in FY2024; temporal fusion and long-range accuracy improved, with the new Wroclaw centre's perception team carrying the temporal-fusion and training work stream through a recharge from the Polish subsidiary.",
            plant="overseas_costs_post_2024"),
})
ws("OAS-2024-001", "Occupancy-network perception and automated labelling", "OAS-P08", {
    2024: y(7.2, "Predict 3D occupancy grids for unclassified obstacles and use offline models to auto-label training data."),
    2025: y(7.8, "Occupancy at 0.2 m resolution achieved; auto-label precision for rare objects open."),
})
ws("OAS-2025-001", "Vision-language model for fleet scenario mining", "OAS-P08", {
    2025: y(5.0, "Retrieve rare driving scenarios from fleet video using vision-language embeddings."),
})

# ---------------- MERIDIAN ----------------
ws("OAS-2021-003", "Zonal E/E architecture with TSN Ethernet", "OAS-P09", {
    2021: y(5.2, "Replace domain ECUs with zone controllers linked by time-sensitive networking; deterministic latency for chassis control uncertain."),
    2022: y(6.9, "TSN schedule met 1 ms latency in bench; fault-tolerant redundant paths open."),
    2023: y(6.7, "Redundancy achieved; integration of legacy CAN gateways open."),
    2024: y(5.0, "Final year: closed."),
})
ws("OAS-2022-001", "Central vehicle compute with mixed-criticality hypervisor", "OAS-P09", {
    2022: y(6.8, "Run ASIL-B and QM workloads on one SoC under a hypervisor; interference on shared caches threatened deadlines."),
    2023: y(7.3, "Cache partitioning bounded interference; memory bandwidth regulation open."),
    2024: y(7.1, "Bandwidth regulation achieved; GPU sharing between perception and infotainment open."),
    2025: y(6.6, "GPU temporal partitioning achieved; continues."),
})
ws("OAS-2022-002", "OTA updates for safety-relevant ECUs", "OAS-P09", {
    2022: y(5.0, "Delta updates with A/B partitions for ECUs with small flash."),
    2023: y(4.3, "Final year: closed."),
})
ws("OAS-2023-007", "Service-oriented middleware with deterministic scheduling", "OAS-P09", {
    2023: y(5.8, "SOME/IP service middleware with end-to-end timing guarantees."),
    2024: y(6.5, "Timing analysis achieved; dynamic service discovery overhead open."),
    2025: y(6.9, "Discovery overhead cut; middleware ported to the central compute, with Wroclaw software engineers performing timing-analysis work through the subsidiary recharge.",
            plant="overseas_costs_post_2024"),
})
ws("OAS-2024-004", "Runtime monitoring of perception neural networks", "OAS-P09", {
    2024: y(6.0, "Out-of-distribution detection for perception networks at runtime for safety arguments."),
    2025: y(6.3, "OOD detector at 1 ms overhead; false alarm rate open."),
})
ws("OAS-2025-002", "Post-quantum secure boot within ECU boot-time budget", "OAS-P09", {
    2025: y(4.6, "Hash-based post-quantum signature verification within 100 ms boot budget."),
})

# ---------------- HELIX ----------------
ws("OAS-HELIX-2022-001", "HELIX: high-nickel single-crystal cathode coating and doping", "OAS-HELIX", {
    2022: y(9.5, "Continuation of Voltaine's VES-HELIX cathode work stream from 1 October 2021: single-crystal NMC with Ni>=90% loses capacity through surface reconstruction and oxygen release; dual Al/Zr doping and a lithium borate coating trialled for cycle life.",
            plant="acquisition_double_count"),
    2023: y(9.6, "Coating from FY2022 reached 80% capacity at 1,000 cycles at 25 C; 45 C cycling still failing at 650 cycles."),
    2024: y(8.9, "Gradient doping raised 45 C cycling to 900 cycles; gas generation in pouch cells open."),
    2025: y(8.6, "Gas generation reduced 60%; cobalt-free variant now under test."),
})
ws("OAS-HELIX-2022-002", "HELIX: silicon-carbon composite anode with pre-lithiation", "OAS-HELIX", {
    2022: y(8.3, "Continuation of Voltaine's anode work stream from 1 October 2021: raise Si content to 15% in a Si-C composite while controlling volume expansion and first-cycle loss via pre-lithiation.",
            plant="acquisition_double_count"),
    2023: y(8.7, "15% Si reached 88% first-cycle efficiency; calendar life loss at high SoC open."),
    2024: y(7.6, "Electrolyte additive cut calendar loss; scaling pre-lithiation to roll-to-roll open; R&D-only pilot line."),
    2025: y(6.5, "Final year: roll-to-roll pre-lithiation demonstrated; R&D closed December 2024, transfer to Si-dominant work stream."),
})
ws("OAS-HELIX-2022-003", "HELIX: 46 mm tabless cylindrical cell prototyping", "OAS-HELIX", {
    2022: y(6.5, "Build 46 mm diameter tabless cylindrical prototypes with HELIX electrodes; current collector folding and laser welding open."),
    2023: y(7.0, "Folding achieved; internal temperature gradients at fast charge open."),
    2024: y(5.4, "Final year: closed at prototype cell meeting 6C."),
})
ws("OAS-2023-003", "HELIX: dry-process electrode coating for high-nickel cathodes", "OAS-HELIX", {
    2023: y(6.8, "Solvent-free PTFE-fibrillation electrode for high-Ni cathodes; binder fibrillation without moisture pickup uncertain."),
    2024: y(7.5, "Dry-room fibrillation achieved; electrode thickness uniformity at 100 um open."),
    2025: y(7.3, "Uniformity +/-2% achieved; calendering of thick electrodes open."),
})
ws("OAS-2024-002", "HELIX: silicon-dominant anode with polymer binder", "OAS-HELIX", {
    2024: y(7.7, "Anode >40% Si with self-healing polymer binder; particle cracking and SEI growth open."),
    2025: y(8.2, "Binder cut cracking; cycle life 600 cycles; targeting 1,000."),
})
ws("OAS-2025-003", "HELIX: high-voltage electrolyte additives for Ni-rich cells", "OAS-HELIX", {
    2025: y(5.5, "Additives enabling 4.4 V operation of Ni-rich cells."),
})
ws("OAS-2025-008", "HELIX: cathode precursor from recycled black mass", "OAS-HELIX", {
    2025: y(5.1, "Co-precipitate high-Ni precursor from recycled black mass; impurity tolerance open."),
})

# ---------------- other one-offs / misc ----------------
ws("OAS-2018-012b", "placeholder", None, {})
del W["OAS-2018-012b"]
ws("OAS-2019-008", "Second-life pack disassembly feasibility", "OAS-P05", {
    2019: y(3.3, "Feasibility of automated disassembly of bonded packs."),
})
ws("OAS-2021-005", "Distributed HIL rig for remote e-powertrain testing", "OAS-P04", {
    2021: y(4.5, "Hardware-in-the-loop coupling across sites with latency compensation during COVID restrictions."),
})
ws("OAS-2021-009", "Cabin filtration for sub-micron aerosols", None, {
    2021: y(3.1, "HVAC filtration for sub-micron aerosols within fan power limits."),
})
ws("OAS-2021-010", "Digital twin for e-axle end-of-line virtual calibration", "OAS-P03", {
    2021: y(4.2, "Model-based calibration of e-axle at end-of-line test."),
    2022: y(3.3, "Final year: closed."),
})
ws("OAS-2023-008", "Rare-earth magnet recovery by hydrogen decrepitation", "OAS-P03", {
    2023: y(4.1, "Recover NdFeB from scrapped motors by hydrogen decrepitation."),
})
ws("OAS-2023-009", "Neural surrogate models for crash and thermal simulation", "OAS-P05", {
    2023: y(4.6, "Graph neural network surrogates of FE crash simulations."),
    2024: y(4.0, "Final year: closed."),
})
ws("OAS-2024-007", "Inductive charging pad alignment", "OAS-P04", {
    2024: y(3.9, "11 kW inductive charging with misalignment tolerance."),
})


def build():
    pby = {}
    for fy in range(2016, 2026):
        rows = []
        for pid, (name, prog, yrs) in W.items():
            if fy not in yrs:
                continue
            w, s, plant, hn = yrs[fy]
            first, last = min(yrs), max(yrs)
            if first == last:
                status = "new"
            elif fy == first:
                status = "new"
            elif fy == last and (fy < 2025 or s.startswith("Final year")):
                status = "final"
            else:
                status = "continuing"
            rows.append({"project_id": pid, "name": name, "programme_id": prog, "weight": w,
                         "status": status, "summary": s, "plant": plant, "hard_negative": hn})
        rows.sort(key=lambda r: -r["weight"])
        pby[str(fy)] = rows
    return pby


pby = build()
doc = {
    "slug": "ostmark",
    "name": "Ostmark Automotive Systems Ltd",
    "prefix": "OAS",
    "hq": "Wexley Cross, ZZ53 4GB",
    "financials": {k: {"turnover_gbp": v[0], "headcount": v[1], "rd_headcount": v[2], "profit_before_tax_gbp": v[3]}
                   for k, v in financials.items()},
    "people": [{"id": a, "name": b, "role": c, "qualifications": d, "from_fy": e, "to_fy": f,
                "competent_professional": g} for a, b, c, d, e, f, g in people],
    "programmes": [{"id": a, "name": b, "technology": c, "field": d, "start_fy": e, "end_fy": f,
                    "lead_person": g, "summary": h} for a, b, c, d, e, f, g, h in programmes],
    "projects_by_year": pby,
}

# validate
sk = json.load(open("/var/web/r_and_d/data/large_cohort/skeleton.json"))
comp = next(c for c in sk["companies"] if c["slug"] == "ostmark")
ok = True
progids = {p["id"] for p in doc["programmes"]}
pids_people = {p["id"] for p in doc["people"]}
for p in doc["programmes"]:
    assert p["lead_person"] in pids_people
for yr in comp["years"]:
    rows = pby[str(yr["fy"])]
    n = len(rows)
    top10 = {r["project_id"] for r in rows[:10]}
    print(yr["fy"], n, "top weight", rows[0]["weight"], rows[0]["project_id"])
    if not 22 <= n <= 25:
        print("  BAD COUNT"); ok = False
    for r in rows:
        assert r["programme_id"] is None or r["programme_id"] in progids, r
    for key, field in [(k, "plant") for k in yr["issues"]] + [(k, "hard_negative") for k in yr["hard_negatives"]]:
        hits = [r for r in rows if r[field] == key]
        if not hits:
            print("  MISSING", key); ok = False
        for r in hits:
            if r["weight"] < 6 or r["project_id"] not in top10:
                print("  NOT TOP10", key, r["project_id"], r["weight"]); ok = False
    for r in rows:
        if r["plant"] and r["plant"] not in yr["issues"]:
            print("  stray plant", r); ok = False
        if r["hard_negative"] and r["hard_negative"] not in yr["hard_negatives"]:
            print("  stray hn", r); ok = False
print("OK" if ok else "FAILED")
if ok or "--force" in sys.argv:
    json.dump(doc, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("written", OUT)
