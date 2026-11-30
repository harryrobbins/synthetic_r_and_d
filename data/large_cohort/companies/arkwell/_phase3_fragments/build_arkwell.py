"""Build data/large_cohort/companies/arkwell/bible.json for Arkwell Aerospace & Defence plc (rescoped v2)."""
import json
from pathlib import Path

OUT = Path("/var/web/r_and_d/data/large_cohort/companies/arkwell/bible.json")

financials = {
    "2016": (5_210_000_000, 31_500, 3_900, 412_000_000),
    "2017": (5_360_000_000, 31_800, 4_000, 446_000_000),
    "2018": (5_490_000_000, 32_200, 4_050, 371_000_000),
    "2019": (3_860_000_000, 23_400, 3_050, 298_000_000),
    "2020": (3_940_000_000, 23_100, 3_300, 307_000_000),
    "2021": (4_050_000_000, 23_600, 3_450, 336_000_000),
    "2022": (4_310_000_000, 24_500, 3_600, 362_000_000),
    "2023": (4_920_000_000, 26_800, 4_150, 457_000_000),
    "2024": (5_230_000_000, 27_900, 4_000, 503_000_000),
    "2025": (5_580_000_000, 28_600, 3_950, 541_000_000),
}

people = [
    ("P01", "Richard Haverstock", "Group Chief Executive", "BEng Mechanical Engineering, MBA, CEng FRAeS", 2016, 2020, False),
    ("P02", "Catherine Mallory", "Managing Director, Avionics & Radar division; Group Chief Executive from July 2020", "MEng Aeronautical Engineering, CEng FRAeS", 2016, 2025, False),
    ("P03", "Dr Eleanor Whitcombe", "Chief Technology Officer", "PhD Aeronautical Engineering, CEng FREng FRAeS", 2016, 2021, True),
    ("P04", "Prof. Daniel Achterberg", "Chief Technology Officer (from Sept 2021)", "PhD Aerothermodynamics, CEng FRAeS; visiting professor of high-speed aerodynamics", 2021, 2025, True),
    ("P05", "Dr Priya Ramanathan", "Head of Composites Technology (civil aerostructures); left with the demerger", "PhD Polymer Composites, CEng FIMMM", 2016, 2018, True),
    ("P06", "Dr Tomasz Wierzbicki", "Additive Manufacturing Lead, later Head of Advanced Manufacturing", "PhD Physical Metallurgy, CEng MIMMM", 2016, 2025, True),
    ("P07", "Dr Fiona Gallacher", "Digital Twin and Model-Based Engineering Programme Lead", "PhD Computational Mechanics, CEng MIMechE", 2018, 2025, True),
    ("P08", "Dr Marcus Oyelaran", "Chief Engineer, Gas-Turbine and Auxiliary Propulsion", "PhD Combustion Engineering, CEng FIMechE", 2016, 2025, True),
    ("P09", "Dr Helen Strachan", "Head of Radar and RF (retired June 2023)", "PhD Microwave Engineering, CEng FIET", 2016, 2023, True),
    ("P10", "Dr Kofi Mensah-Boateng", "Principal RF Engineer, then Head of Radar and RF (from July 2023)", "PhD Electronic Engineering (GaN MMIC design), CEng MIET", 2016, 2025, True),
    ("P11", "Dr Alistair Penhaligon", "High-Temperature Materials and Aerothermal Programme Lead", "PhD Aerothermodynamics and high-enthalpy flows, CEng MRAeS", 2021, 2025, True),
    ("P12", "Dr Saoirse Kinsella", "Fuels and Fuel Systems Technology Lead (SAF compatibility)", "PhD Fuel Chemistry, CChem MRSC", 2022, 2025, True),
    ("P13", "Dr Rohan Batra", "Autonomy Assurance Programme Lead", "PhD Robotics and Control, CEng MIET", 2021, 2025, True),
    ("P14", "Dr Gareth Llewellyn", "Power and Thermal Management Programme Lead", "PhD Electrical Machines and Power Electronics, CEng MIET", 2018, 2024, True),
    ("P15", "Dr Annika Solberg", "Head of Avionics and Secure Data Links", "PhD Computer Science (dependable distributed systems), CEng FIET", 2016, 2025, True),
    ("P16", "Dr Ingrid Calloway", "Chief Engineer, Materials and Processes (high-temperature materials, CMCs)", "PhD Ceramic Materials, CEng FIMMM", 2016, 2025, True),
    ("P17", "Dr Luca Ferrante", "Principal Structures Engineer (fatigue and damage tolerance; structural twin lead)", "PhD Fatigue of Aerospace Structures, CEng MRAeS", 2016, 2025, True),
    ("P18", "Dr Hamish Duncanson", "Principal Combustion Engineer (pressure-gain combustion lead)", "PhD Combustion Physics", 2020, 2023, True),
    ("P19", "Dr Nikhil Desai", "Head of Data Science and Machine Learning", "PhD Machine Learning (probabilistic models)", 2019, 2025, True),
    ("P20", "Dr Siân Pritchard", "Autonomy Assurance and Safety Lead", "PhD Formal Methods for Safety-Critical Systems, CEng MIET", 2022, 2025, True),
    ("P21", "Martin Kershaw", "Group Finance Director", "BSc Economics, FCA", 2016, 2022, False),
    ("P22", "Olivia Brandreth", "Group Chief Financial Officer (from April 2022)", "BA Mathematics, ACA", 2022, 2025, False),
    ("P23", "James Thornycroft", "Group Head of Tax", "LLB, CTA, ACA", 2016, 2025, False),
    ("P24", "Rachel Ingham", "R&D Tax Manager (moved to Group Treasury, 2020)", "BSc Accounting, CTA", 2016, 2020, False),
    ("P25", "Nadia Farouk", "R&D Tax Manager (from 2020)", "BSc Physics, ACA, CTA", 2020, 2025, False),
    ("P26", "Grace Adeyemi", "R&D Programme Office Manager (time-booking and project gating)", "BSc Engineering Management, APM PMQ", 2017, 2025, False),
]

programmes = [
    ("ARK-P01", "Thermoplastic and advanced composite aerostructures",
     "Out-of-autoclave thermoplastic composites, automated fibre placement, fusion joining and embedded sensing for civil wing and fuselage structures",
     "Materials science and engineering (polymer composites)", 2016, 2018, "P05",
     "Civil aerostructures programme to replace autoclave-cured thermoset structures with welded thermoplastic structures at narrow-body build rates. Transferred in full to the civil division's hive-down subsidiary on 1 January 2019 and left the group on the demerger."),
    ("ARK-P02", "Additive manufacturing for flight hardware",
     "Laser powder bed fusion and wire-arc directed energy deposition of titanium and nickel superalloys; in-process monitoring",
     "Materials science and engineering (metallurgy and manufacturing processes)", 2016, 2021, "P06",
     "Established the metallurgical, monitoring and qualification knowledge needed to fly additively manufactured parts in airframes and engines. Ended in 2021 once that knowledge was codified in the group AM design and qualification standard; later part introductions are production engineering."),
    ("ARK-P03", "Digital twins and model-based engineering",
     "Physics-based and data-driven digital twins of airframes and composite structures, reduced-order models, formal verification of system models",
     "Engineering and technology (computational mechanics) and computer science", 2018, 2025, "P07",
     "Builds individual-aircraft twins that predict fatigue life, flight loads and material ageing with quantified uncertainty, so physical test and inspection can be reduced. Peak 2020-22; from 2023 focuses on composite ageing and physics-informed learning."),
    ("ARK-P04", "Gas-turbine and auxiliary propulsion",
     "Low-emission and hydrogen-capable combustors for small gas turbines and auxiliary power units (APUs), altitude relight, recuperated and hybrid-electric APUs, pressure-gain combustion",
     "Mechanical engineering (combustion and thermofluids)", 2016, 2025, "P08",
     "Combustion and thermodynamic research for small gas turbines and APUs: lower NOx, altitude relight, hydrogen capability and hybrid-electric operation. Includes the abandoned rotating detonation (pressure-gain) combustor, 2020-22."),
    ("ARK-P05", "Radar for air-traffic management, weather and collision avoidance",
     "Solid-state GaN surveillance radar, wind-turbine clutter mitigation, avian hazard radar, airborne weather and collision-avoidance radar",
     "Electronic engineering (RF, microwave and radar signal processing)", 2016, 2025, "P09",
     "Moves from a first GaN ground surveillance radar for air-traffic management to a multifunction airborne aperture combining weather detection with non-cooperative traffic detection, plus low-cost collision-avoidance radar for small uncrewed aircraft. Led by Dr Strachan to mid-2023, then Dr Mensah-Boateng."),
    ("ARK-P06", "High-temperature materials and aerothermal research",
     "Ceramic matrix composite thermal protection, RF-transparent high-temperature ceramics, high-temperature heat exchangers, short-duration high-speed wind-tunnel measurement methods",
     "Materials science (ceramics and CMCs) and engineering (aerothermodynamics)", 2021, 2025, "P11",
     "Research into materials and measurement methods for sustained high-speed flight (hypersonic aerothermal research), aimed at reusable high-speed vehicles and research test articles. Seed studies 2016-2019; programme formed in 2021 under the new CTO and the largest R&D spend from 2023."),
    ("ARK-P07", "Sustainable aviation fuel compatibility",
     "Compatibility of aircraft fuel systems with low- and zero-aromatic SAF: seals, thermal stability, gauging and qualification test methods",
     "Chemistry (fuel and polymer chemistry) and mechanical engineering (fuel systems)", 2022, 2025, "P12",
     "Determines whether existing and new aircraft fuel systems can run on high-blend and 100% synthetic aviation fuels without seal leakage, deposit formation or gauging error, and develops the test methods to show it."),
    ("ARK-P08", "Autonomy assurance for uncrewed aircraft in shared airspace",
     "Detect-and-avoid, run-time assurance of learned flight control, perception for landing in degraded visibility, deterministic ML inference on avionics processors, certification evidence for learned components",
     "Computer science (autonomous systems, machine learning, formal methods) and control engineering", 2021, 2025, "P13",
     "Makes uncrewed aircraft safe to fly alongside crewed traffic: detecting and avoiding other aircraft, bounding learned components with verified monitors, and producing assurance evidence regulators can accept for learned software."),
    ("ARK-P09", "Power and thermal management for more-electric aircraft",
     "MW-class embedded generation, high-voltage DC distribution and two-phase thermal management for power electronics and avionics",
     "Electrical and electronic engineering; thermal engineering", 2018, 2023, "P14",
     "Delivers the electrical power and heat-rejection architecture that hybrid-electric and more-electric aircraft need. Ends in 2023 with the generator and thermal demonstrators complete and the knowledge handed to a national more-electric aircraft technology programme."),
    ("ARK-P10", "Cyber-resilient and safety-critical avionics and secure data links",
     "Deterministic multicore avionics, anomaly and intrusion detection on avionics networks, authenticated air-ground data links, post-quantum authentication, GNSS interference detection",
     "Computer science (dependable and secure systems) and electronic engineering", 2016, 2025, "P15",
     "Makes avionics platforms and air-ground data links both certifiably safe and resilient to cyber attack and interference, within the timing, bandwidth and certification limits of aircraft systems."),
]

W = {}
def ws(pid, name, prog, years, ends_2025=False, hn=None):
    W[pid] = dict(name=name, prog=prog, years=years, ends_2025=ends_2025, hn=hn or {})

# ================= 2016 starts =================
ws("ARK-2016-001", "Out-of-autoclave thermoplastic wing skin", "ARK-P01", {
    2016: (9.0, "Develops in-situ consolidation of carbon/PAEK-family thermoplastic tape by laser-assisted fibre placement for a 12 m wing skin. Baseline: in-situ consolidated laminates reach ~4% voids against the 1% autoclave benchmark. Target is under 1.5% voids at 40 kg/h lay-up."),
    2017: (8.5, "Builds on 2016 coupon results (2.1% voids at 25 kg/h) to tackle through-thickness crystallinity gradients in 18 mm laminates. Laser power profiles and heated tooling are trialled to keep crystallinity within 5% through the thickness."),
    2018: (7.0, "Final year: scales the 2017 process window (1.4% voids, crystallinity within 6%) to a 6 m skin demonstrator with ply drops and pad-ups. The open question is residual stress and warpage on tapered sections. The programme transfers to the hive-down subsidiary on 1 January 2019."),
})
ws("ARK-2016-002", "Automated fibre placement for thermoset fuselage barrels", "ARK-P01", {
    2016: (7.0, "Seeks steered-tow placement of toughened epoxy prepreg on a doubly curved fuselage barrel without tow wrinkling at steering radii below 1,000 mm. Baseline: commercial AFP heads wrinkle tows below ~1,800 mm. Head compaction and tow-width combinations are tested at Thornmere."),
    2017: (6.5, "Final year: from 2016's 1,300 mm wrinkle-free radius, tests a continuous tow-shearing head to reach 600 mm. R&D ends in October 2017 with the method codified; production programming is excluded."),
})
ws("ARK-2016-003", "Induction welding of thermoplastic stiffeners", "ARK-P01", {
    2016: (5.0, "Investigates induction welding of thermoplastic stringers to skins using the carbon fibre itself as susceptor. Baseline: published trials show edge overheating and weld-line temperature scatter above ±25 °C. Coil geometries are compared on coupons."),
    2017: (6.0, "Builds on 2016 coil designs by adding a heat-sink tool and flux concentrators. The aim is ±10 °C weld-line uniformity and lap-shear strength within 10% of co-consolidated joints."),
    2018: (6.5, "Final year: extends the 2017 static-coil method to continuous welding along 3 m stringers. Fatigue and crack-arrest behaviour of the weld line is the open question. Work transfers with the civil division."),
})
ws("ARK-2016-004", "LPBF titanium flight-critical airframe brackets", "ARK-P02", {
    2016: (6.5, "Seeks fatigue performance from laser powder bed fusion Ti-6Al-4V thin-wall airframe brackets equal to forged parts. Baseline: as-built LPBF titanium shows 40-60% lower high-cycle fatigue strength because of lack-of-fusion porosity and surface roughness. Porosity and roughness are separated as causes in coupon tests."),
    2017: (6.5, "Final year: tests whether hot isostatic pressing plus selective surface machining restores fatigue strength in 1.2 mm walls. The uncertainty was resolved in June 2017 when the route met the forged S-N curve, and the R&D boundary closed at that date. Later production qualification, first-article inspection and rate ramp-up are excluded from the claim."),
}, hn={2017: "properly_stopped"})
ws("ARK-2016-005", "LPBF nickel superalloy combustor liners", "ARK-P02", {
    2016: (4.0, "Explores LPBF of Inconel 718 and a crack-prone gamma-prime superalloy for APU combustor liners with integral cooling channels. Baseline: gamma-prime alloys crack during LPBF solidification. Crack density is mapped against scan parameters."),
    2017: (5.0, "Builds on 2016 crack-density maps to trial modified scan strategies and a heated build plate that suppress solidification cracking in the gamma-prime alloy."),
    2018: (6.0, "Moves from 2017's crack-free 10 mm cubes to thin-wall liners with 0.6 mm cooling channels. The uncertainty is channel closure and powder removal against heat-treatment distortion."),
    2019: (6.5, "Develops post-build heat treatment and channel-flow inspection for liners. The aim is creep life within 15% of the cast alloy at 950 °C; 2018 results were 35% short."),
    2020: (5.5, "Final year: closes the remaining creep-life gap from 2019 through grain-structure control. R&D ends when a liner passes combustor rig testing in September 2020."),
})
ws("ARK-2016-006", "Lean-burn low-NOx combustor for small gas turbines", "ARK-P04", {
    2016: (8.0, "Seeks a lean-premixed combustor for a 500 kW-class APU that cuts NOx by 50% while staying stable across the load range. Baseline: rich-quench-lean combustors at this size; lean premixing in small combustors suffers flashback and thermoacoustic instability."),
    2017: (8.0, "Builds on 2016 single-sector tests to address thermoacoustic oscillations that exceeded 3% of mean pressure at part load. Fuel staging and acoustic damper designs are compared."),
    2018: (7.5, "From 2017's staged design (oscillations below 1%), tackles lean blow-out margin during rapid load steps typical of APU electrical demand."),
    2019: (7.0, "Moves the 2018 design from sector rig to full annular combustor. The uncertainty is circumferential mode coupling that sector rigs cannot show."),
    2020: (6.0, "Final year: full-engine tests of the 2019 annular combustor confirm a 52% NOx reduction with stable operation. R&D ends in September 2020; certification testing is excluded."),
})
ws("ARK-2016-007", "GaN solid-state surveillance radar for air-traffic management", "ARK-P05", {
    2016: (8.5, "Develops a gallium nitride solid-state transmitter and receiver chain for a primary surveillance radar used in air-traffic control. Baseline: magnetron and klystron radars, or GaAs/LDMOS solid-state designs with limited power and pulse-compression sidelobes that mask small aircraft near large ones."),
    2017: (9.0, "From 2016's 16-module prototype, whose junction temperatures ran 30 °C over limit at full duty cycle, develops module-level cooling and pulse shaping to reach full power within thermal limits."),
    2018: (8.5, "Moves from module to full transmitter. The uncertainty is phase and amplitude drift across 64 modules with temperature, which degrades pulse-compression sidelobes."),
    2019: (8.0, "Builds on 2018 calibration models to hold range sidelobes below -60 dB across a -30 to +55 °C site range."),
    2020: (7.0, "Final year: site trials of the full radar. R&D ends in November 2020 when detection and sidelobe targets are met; production engineering and the later multifunction airborne aperture (ARK-2019-001) are separate."),
})
ws("ARK-2016-008", "Deterministic multicore avionics platform", "ARK-P10", {
    2016: (6.0, "Seeks to bound worst-case execution time for safety-critical software sharing a multicore processor. Baseline: shared caches and memory controllers create interference that makes timing analysis unsafe, so certified avionics disable all but one core."),
    2017: (6.0, "Builds on 2016 interference measurements to test cache partitioning and memory-bandwidth regulation. The uncertainty is whether residual interference can be bounded tightly enough to be useful."),
    2018: (5.5, "Final year: from 2017's regulation scheme (bounded overhead of 18%), demonstrates certifiable timing on a quad-core platform. R&D ends in August 2018."),
})
ws("ARK-2016-009", "Multi-sensor surveillance fusion for terminal airspace", "ARK-P05", {
    2016: (5.5, "Fuses primary radar, Mode S, ADS-B and multilateration tracks in dense terminal airspace. Baseline: rule-based association produces split and swapped tracks with closely spaced arrivals and helicopter traffic. A multiple-hypothesis tracking prototype is built on recorded data."),
    2017: (5.0, "From 2016's tracker, which became intractable with more than 300 contacts, develops track-oriented hypothesis pruning. The uncertainty is whether pruning can bound computation without dropping true associations when tracks cross."),
    2018: (4.5, "Final year: runs the 2017 tracker in real time with 600 contacts on operational hardware. R&D ends in June 2018; integration into customers' systems is excluded."),
})
ws("ARK-2016-010", "Wind-turbine clutter mitigation for surveillance radar", "ARK-P05", {
    2016: (7.0, "Seeks to suppress false targets and blanking caused by wind farms in air-traffic surveillance radar. Baseline: Doppler filtering fails because rotating blades produce aircraft-like Doppler. Blade-flash signatures are characterised at two trial sites."),
    2017: (7.0, "From 2016's signature library, tests whether time-frequency features can distinguish turbine returns from aircraft returns in the same range cell."),
    2018: (6.5, "Develops a track-before-detect method so aircraft are held over wind farms. The uncertainty is the false-track rate when turbines yaw."),
    2019: (6.0, "Tests the 2018 method at an offshore wind farm with 120 turbines. Detection of small aircraft over the farm was below target."),
    2020: (5.5, "Builds on 2019 data, adding an adaptive clutter map updated from turbine yaw and rotor speed telemetry."),
    2021: (5.0, "Final year: validates the 2020 adaptive method at three sites. R&D ends in May 2021 when probability of detection over farms meets requirements."),
})
ws("ARK-2016-011", "Composite containment casing for auxiliary power units", "ARK-P04", {
    2016: (5.0, "Seeks a filament-wound carbon composite containment casing for APU turbine rotors at 40% less mass than steel. Baseline: composite casings contain blade-off fragments poorly at APU temperatures. Ballistic coupon tests compare fibre architectures."),
    2017: (5.5, "From 2016 coupon results, develops a hybrid aramid/carbon winding with a high-temperature liner. Uncertainty is fragment containment once resin softens above 200 °C."),
    2018: (5.0, "Final year: full-scale rotor burst tests of the 2017 design. R&D ends in October 2018 when containment is achieved."),
})
ws("ARK-2016-012", "Natural laminar flow wing leading edge", "ARK-P01", {
    2016: (6.0, "Seeks a leading edge whose waviness and step tolerances preserve natural laminar flow to 50% chord. Baseline: assembled leading edges exceed step limits at the skin joint. A co-cured, joint-free design is proposed."),
    2017: (5.5, "Final year: from 2016's co-cured design, demonstrates tolerances on a wind-tunnel article that holds laminar flow to 48% chord. R&D ends in September 2017; industrial tooling is excluded."),
})
ws("ARK-2016-013", "Embedded structural health monitoring in composites", "ARK-P01", {
    2016: (4.5, "Embeds fibre Bragg grating sensors in thermoplastic laminates. Baseline: sensors survive thermoset cure but not 380 °C thermoplastic processing; only 30% survived first trials."),
    2017: (4.5, "Trials polyimide-coated gratings and new edge ingress/egress designs. The uncertainty is sensor survival and strain-transfer accuracy after melt processing."),
    2018: (4.0, "Final year: demonstrates impact detection and location on 2017's instrumented panels (85% sensor survival). R&D ends in September 2018."),
})
ws("ARK-2016-014", "Laser shock peening of fan-blade roots", None, {
    2016: (3.5, "One-off study of laser shock peening to raise the fretting-fatigue life of titanium blade roots. The uncertainty was relaxation of residual stress under fretting. Ended in December 2016 with a 2.1x life improvement on coupons."),
})
ws("ARK-2016-015", "Distributed analytics on fleet maintenance records", None, {
    2016: (3.0, "One-off pilot using a Hadoop/Spark cluster to mine 20 years of unstructured maintenance records for corrosion precursors. The uncertainty was reliable entity extraction from free-text records; the analytics platform itself is excluded."),
})
ws("ARK-2016-016", "Rain-erosion-resistant coatings for composite leading edges", None, {
    2016: (3.5, "One-off: investigates why polyurethane erosion coatings on composite leading edges fail early, and whether a new elastomeric binder survives 50 h of rain-rig exposure. Two binders failed; the third met the target in November 2016."),
})
ws("ARK-2016-017", "Cold spray repair of magnesium gearbox housings", None, {
    2016: (3.0, "One-off: aluminium cold-spray deposits for repairing corroded magnesium gearbox housings. The uncertainty was bond strength and galvanic behaviour in salt fog. It ended when a sealed deposit passed 1,000 h of salt-fog testing."),
})
ws("ARK-2016-018", "Bonded repair of thermoplastic panels", "ARK-P01", {
    2016: (3.0, "One-off: surface treatments for bonding repair patches to thermoplastic skins, which resist conventional adhesives. Ended in October 2016 when atmospheric plasma treatment met lap-shear targets."),
})
ws("ARK-2016-019", "Active vibration suppression for rotorcraft avionics racks", None, {
    2016: (3.5, "One-off: whether piezoelectric actuators with an adaptive feed-forward controller can cut blade-pass vibration on helicopter avionics racks by 20 dB. Achieved 17 dB in rig tests; the limit was traced to actuator authority."),
})
ws("ARK-2016-020", "Ultra-high-temperature ceramics feasibility", None, {
    2016: (2.5, "Feasibility study (qualifying indirect activity) on zirconium and hafnium diboride ceramics for sharp leading edges above 2,000 °C. It informed later high-temperature materials work; no hardware was built."),
})
ws("ARK-2016-021", "MEMS attitude and heading reference for light aircraft", None, {
    2016: (4.0, "Seeks a MEMS attitude and heading reference with gyro bias stability below 1 deg/h for light and uncrewed aircraft. Baseline: 10 deg/h MEMS parts, with bias shifts under engine vibration."),
    2017: (4.0, "From 2016's vibration-isolated mount, investigates bias shifts of up to 6 deg/h after thermal cycling and tests stress-isolating die attach."),
    2018: (3.5, "Final year: a temperature-history compensation model built on 2017's die-attach results reaches 0.9 deg/h in flight trials. R&D ends in July 2018."),
})
ws("ARK-2016-022", "Model-based systems engineering pilot", None, {
    2016: (2.5, "One-off pilot on whether SysML architecture models can be checked automatically for interface consistency. Feasible for small models; it exposed state-space limits and led to ARK-P03."),
})
ws("ARK-2016-023", "Wire-arc additive manufacture of large titanium structures", "ARK-P02", {
    2016: (4.5, "Seeks wire-arc directed energy deposition of 2 m titanium airframe frames with oxygen pick-up and residual stress controlled. Baseline: distortion above 3 mm and coarse columnar grains."),
    2017: (5.0, "From 2016's local shielding, which controlled oxygen pick-up, adds inter-pass cold rolling to refine grains and reduce distortion. The uncertainty is how rolling load interacts with deposition heat input."),
    2018: (5.0, "Tests 2017's rolled deposits (distortion 1.4 mm, refined grains) for fatigue anisotropy between build directions, which had not been characterised for rolled wire-arc titanium."),
    2019: (4.5, "Final year: demonstrates a 2 m airframe frame within 0.8 mm distortion and isotropic fatigue within 10%. R&D ends in November 2019; production introduction is excluded."),
})

# ================= 2017 starts =================
ws("ARK-2017-001", "Thermoplastic fuselage panel demonstrator", "ARK-P01", {
    2017: (5.0, "Builds a 3 x 2 m welded thermoplastic fuselage panel combining in-situ consolidation (ARK-2016-001) and induction welding (ARK-2016-003). The uncertainty is joint quality where the two thermal processes interact."),
    2018: (6.5, "Final year: from 2017's first panel, where welding re-melted the consolidated skin and caused two disbonds, resolves the interaction with a modified skin lay-up and weld heat sinking. Transfers with the civil division on 1 January 2019."),
})
ws("ARK-2017-002", "In-process melt-pool monitoring for LPBF", "ARK-P02", {
    2017: (4.5, "Seeks to detect lack-of-fusion defects during LPBF from photodiode and coaxial camera signals. Baseline: commercial monitors flag anomalies but cannot reliably locate defects above 100 µm. Signals are correlated with CT scans of 40 builds."),
    2018: (5.5, "From 2017's signal-to-CT correlations, develops a classifier giving a defect probability per layer. The uncertainty is separating real defects from spatter and plume artefacts."),
    2019: (6.0, "Builds on 2018's classifier (78% detection, high false-call rate) by adding thermal-history features, aiming for 95% detection of defects above 150 µm."),
    2020: (5.0, "Final year: validates 2019's monitor (94% detection) as a basis for reducing inspection of flight parts. R&D ends in October 2020; roll-out to production machines is excluded."),
})
ws("ARK-2017-003", "Anomaly detection on avionics data buses", "ARK-P10", {
    2017: (3.5, "Investigates whether neural networks trained on normal traffic can detect anomalous or injected messages on avionics data buses. Baseline: signature-based checks miss novel faults and attacks; generic IT intrusion detection assumes traffic far less regular than avionics."),
    2018: (4.5, "From 2017's lab results (low false alarms on simulated traffic), addresses a ten-fold rise in false alarms on recorded flight data caused by mode changes."),
    2019: (5.5, "Develops flight-phase-aware models and open-set handling so legitimate but rare messages are not flagged, building on 2018's analysis."),
    2020: (6.0, "Implements 2019's detector on certifiable avionics hardware within a fixed time and memory budget. The uncertainty is the loss of accuracy from fixed-point quantisation."),
    2021: (5.0, "Final year: flight trials of the 2020 embedded detector. R&D ends in September 2021 when detection and false-alarm targets are met in flight."),
})
ws("ARK-2017-004", "Distributed ledger for parts provenance", None, {
    2017: (2.5, "One-off: whether a permissioned distributed ledger could record AM part build data tamper-evidently across a supply chain at acceptable latency. It concluded a ledger added no capability over signed records and was abandoned in December 2017."),
})
ws("ARK-2017-005", "UHTC arc-jet oxidation study", None, {
    2017: (3.0, "One-off arc-jet coupon tests of the 2016 UHTC candidates. Oxidation recession reached 0.5 mm in 120 s, ruling out monolithic UHTCs and pointing to ceramic matrix composites."),
})
ws("ARK-2017-006", "Augmented reality for harness assembly", None, {
    2017: (2.5, "One-off: whether head-mounted AR could register wiring paths to within 5 mm on a moving harness board. Registration was not achieved and the work stopped."),
})
ws("ARK-2017-007", "APU combustor relight at altitude", "ARK-P04", {
    2017: (4.0, "Seeks reliable APU relight at 41,000 ft and -50 °C. Baseline: small combustors fail to relight above ~35,000 ft because of poor fuel atomisation and low air density. Cold-flow and altitude-cell tests compare igniter and injector positions."),
    2018: (4.5, "Final year: from 2017's results, a prefilming airblast injector with a high-energy igniter achieves relight at 41,000 ft. R&D ends in December 2018."),
})
ws("ARK-2017-008", "Resin-infused composite airframe for survey UAV", None, {
    2017: (3.0, "One-off: out-of-autoclave resin infusion for a civil survey UAV airframe with integral fuel tanks. The uncertainty was fuel permeability of infused laminates; it was resolved with a thermoplastic interleaf in November 2017."),
})

# ================= 2018 starts =================
ws("ARK-2018-001", "Airframe structural digital twin for fatigue life", "ARK-P03", {
    2018: (6.0, "Seeks individual-aircraft fatigue life prediction from flight data, with uncertainty bounds, for the transport and trainer fleets the group supports. Baseline: fleet-average usage spectra with conservative scatter factors of 3-5."),
    2019: (7.5, "From 2018's models estimating strain from flight parameters (errors ~15%), develops load reconstruction at 40 fatigue hot spots from a few strain gauges."),
    2020: (8.5, "Builds on 2019's load reconstruction (8% error), coupling crack-growth models with Bayesian updating from inspection findings."),
    2021: (8.5, "From 2020's coupled model, addresses model-form uncertainty in multi-site damage. The aim is a validated reduction of the scatter factor to 2.0."),
    2022: (7.5, "Validates the 2021 framework against a full-scale fatigue test. The uncertainty is extrapolation to aircraft without instrumentation."),
    2023: (6.0, "Final year: R&D ends in August 2023 when the twin's predictions fall within bounds on the full-scale test. Fleet roll-out and hosting are excluded."),
})
ws("ARK-2018-002", "Automated verification of avionics architecture models", "ARK-P03", {
    2018: (4.5, "Seeks automatic proof that SysML architecture models of flight-control and avionics systems satisfy safety interlock requirements. Baseline: manual review; model checkers do not scale beyond ~10^6 states."),
    2019: (5.0, "From 2018's translation to a model checker, which stalled at 10^7 states, develops compositional assume-guarantee reasoning for 10^9-state models."),
    2020: (5.5, "Final year: validates 2019's compositional method on a fuel-management system architecture, finding two latent interlock errors. R&D ends in October 2020."),
})
ws("ARK-2018-003", "MW-class embedded generator for more-electric aircraft", "ARK-P09", {
    2018: (5.5, "Seeks a 1 MW-class starter-generator embedded in an engine spool with power density above 10 kW/kg for hybrid-electric and more-electric aircraft. Baseline: fielded aircraft generators at ~3 kW/kg."),
    2019: (6.5, "From 2018's topology studies, develops rotor containment and cooling for 20,000 rpm operation."),
    2020: (7.5, "Builds the 2019 design as a sub-scale machine. The uncertainty is rotor losses and magnet demagnetisation at temperature."),
    2021: (7.0, "Builds a full-scale 1 MW-class demonstrator in a 12-month phase co-funded by a UK government aerospace technology grant with two universities. Addresses fault-tolerant power electronics; the grant-funded costs are claimed under RDEC."),
    2022: (6.0, "Integrates the 2021 machine with high-voltage DC distribution. The uncertainty is fault-current behaviour and arc suppression at altitude."),
    2023: (5.0, "Final year: R&D ends in June 2023 when the demonstrator test campaign is complete. The knowledge passes to a national more-electric aircraft programme."),
}, hn={2021: "grant_funded_rdec"})
ws("ARK-2018-004", "Deep-learning hydrometeor classification for weather radar", "ARK-P05", {
    2018: (4.0, "Applies convolutional networks to dual-polarisation airborne weather radar returns to classify hail, ice crystals and rain. Baseline: fuzzy-logic classifiers tuned for ground radar. The open question is whether networks trained on limited airborne data generalise across climates."),
    2019: (5.0, "From 2018's finding that accuracy fell 30 points in tropical convection, develops physics-based synthetic radar returns to cover missing conditions."),
    2020: (5.5, "Final year: shows that 2019's synthetic-to-real training meets classification targets on unseen climates. R&D ends in December 2020."),
})
ws("ARK-2018-005", "Two-phase thermal management for power electronics and avionics", "ARK-P09", {
    2018: (4.0, "Seeks pumped two-phase cooling of power electronics and avionics at heat fluxes above 500 W/cm2. Baseline: single-phase liquid cooling limited to ~150 W/cm2. Flow-boiling tests run at Brackenford."),
    2019: (5.0, "From 2018's flow-boiling results (dry-out at 320 W/cm2), addresses flow instability and dry-out under aircraft manoeuvre loads on a centrifuge rig."),
    2020: (5.5, "Develops a microchannel evaporator for the generator's power converters using 2019's stability maps. The uncertainty is maldistribution across parallel channels."),
    2021: (6.0, "Integrates the 2020 evaporator loop on the power-system demonstrator. The uncertainty is the loop's response to fast transient heat loads."),
    2022: (5.5, "Final year: R&D ends in September 2022 when a predictive accumulator control holds evaporator temperature within 3 °C through transients."),
})
ws("ARK-2018-006", "Reduced-order surrogate models for CFD and FE", "ARK-P03", {
    2018: (4.0, "Seeks reduced-order models of aircraft aerodynamics and structural stress that run 1,000x faster than full CFD/FE within 5% error, for use inside the twins."),
    2019: (4.5, "From 2018's proper orthogonal decomposition models, which failed in transonic shock regions (errors up to 20%), tests local and adaptive bases."),
    2020: (5.0, "Develops 2019's local-basis approach (6% error) into a validated library for the structural and flight-loads twins."),
    2021: (5.5, "Final year: validates the ROM library against flight data. R&D ends in July 2021."),
})
ws("ARK-2018-007", "Edge prognostics for legacy fleets", None, {
    2018: (3.0, "One-off: whether vibration-based bearing prognostics could run on legacy flight data units with 64 kB of memory. The algorithm was compressed and validated in November 2018."),
})

# ================= 2019 starts =================
ws("ARK-2019-001", "Multifunction GaN airborne weather and traffic radar aperture", "ARK-P05", {
    2019: (5.0, "Follow-on to ARK-2016-007: one airborne GaN aperture that detects weather and non-cooperative traffic at the same time. Baseline: separate weather radar and traffic systems; existing apertures time-share modes and lose update rate."),
    2020: (6.5, "From 2019's architecture studies, addresses isolation between simultaneously transmitting and receiving sub-arrays (target above 90 dB)."),
    2021: (7.5, "Builds on 2020's 70 dB analogue isolation with digital self-interference cancellation."),
    2022: (8.0, "With 2021's 88 dB isolation, develops element-level digital beamforming within the aperture's thermal budget."),
    2023: (8.5, "From 2022's prototype, addresses wideband calibration, where calibration drift limited beam accuracy."),
    2024: (7.5, "Flight trials of 2023's calibrated aperture. The uncertainty is co-site interference with the aircraft's other transmitters."),
    2025: (6.5, "Resolves 2024's co-site problems with adaptive spatial nulling; the work is nearing the end of R&D."),
})
ws("ARK-2019-002", "Flight-loads digital twin for certification by analysis", "ARK-P03", {
    2019: (4.0, "Seeks a flight-loads twin validated well enough to replace some flight-test points in certification. Baseline: loads models without quantified uncertainty, not accepted as certification evidence."),
    2020: (5.5, "From 2019's model, propagates aerodynamic and mass uncertainty using the ROMs from ARK-2018-006. The uncertainty is the sampling cost for rare load cases."),
    2021: (6.0, "Couples 2020's probabilistic model with structural ROMs to capture aeroelastic effects that caused prediction errors at high dynamic pressure."),
    2022: (6.5, "Validates the 2021 coupled twin against 2022 flight tests. The open question is predicting extreme gust loads with credible confidence."),
    2023: (6.0, "Final year: R&D ends in November 2023 when the twin's predictions are accepted in place of planned flight-test points. Routine use on later variants is excluded."),
})
ws("ARK-2019-003", "Additively manufactured fuel injectors for lean-burn combustors", "ARK-P04", {
    2019: (4.0, "Seeks additively manufactured injectors with internal swirl and cooling passages that cannot be machined, to widen the lean-burn operating window. Baseline: brazed multi-part injectors with limited internal geometry."),
    2020: (5.0, "From 2019's prototypes, addresses coking in fine internal passages that changed the spray pattern after 200 h."),
    2021: (6.0, "Addresses surface roughness in 2020's injectors, which caused spray asymmetry and hot streaks."),
    2022: (5.0, "Final year: R&D ends in June 2022 when injectors with polished internal passages meet spray and durability targets."),
})
ws("ARK-2019-004", "Recuperated high-efficiency auxiliary power unit", "ARK-P04", {
    2019: (5.5, "Seeks a recuperated APU cycle that cuts fuel burn by 25% within the weight limits of an aircraft tail cone. Baseline: simple-cycle APUs; recuperators at this size are too heavy or fail by thermal fatigue."),
    2020: (6.0, "From 2019's recuperator designs, addresses thermal fatigue cracking at the hot-end header."),
    2021: (6.5, "Develops 2020's additively manufactured header and tests it under start-stop cycling."),
    2022: (6.0, "Final year: R&D ends in October 2022 when the recuperated APU passes cyclic endurance tests; production qualification is excluded."),
})
ws("ARK-2019-005", "Authenticated air-ground data link", "ARK-P10", {
    2019: (4.0, "Seeks message authentication for an air-ground data link that fits within its small message size and latency limits. Baseline: standard cryptographic authentication adds overhead the link cannot carry."),
    2020: (4.5, "From 2019's truncated-tag scheme, addresses key management and recovery after lost messages."),
    2021: (4.5, "Final year: R&D ends in April 2021 when the scheme holds authenticated links in flight trials. Integration into production radios is excluded."),
})
ws("ARK-2019-006", "Hybrid LPBF and machining of large airframe structures", "ARK-P02", {
    2019: (4.5, "Seeks to build parts larger than LPBF build chambers by building segments and joining them. The uncertainty is fatigue performance at joins."),
    2020: (5.0, "From 2019's segment joins, addresses fatigue at the interface by redesigning the join and adding local heat treatment."),
    2021: (5.5, "Final year: the method is codified into the group AM design and qualification standard, and ARK-P02 closes."),
})
ws("ARK-2019-007", "Spinel sensor windows for airborne cameras", None, {
    2019: (3.5, "One-off: whether hot-pressed spinel windows give the required optical transmission and rain-erosion resistance for airborne camera pods."),
})
ws("ARK-2019-008", "NLP on maintenance logs", None, {
    2019: (3.0, "One-off: recurrent-network extraction of fault codes from free-text maintenance logs, extending the 2016 Hadoop pilot."),
})
ws("ARK-2019-009", "Avian hazard radar for airports", "ARK-P05", {
    2019: (3.5, "Seeks to detect and track birds near airports in ground clutter to reduce bird-strike risk. Baseline: marine radars adapted for bird detection, with high false-track rates near runways."),
    2020: (4.5, "From 2019's detections, uses wingbeat micro-Doppler signatures to classify birds by size."),
    2021: (5.0, "Adds height-finding so flocks can be placed relative to approach paths."),
    2022: (5.5, "Fuses 2021's tracks with air-traffic surveillance data to give controllers hazard alerts on specific approaches."),
    2023: (6.5, "From 2022's system, tackles tracking of dense flocks, where track association broke down."),
    2024: (6.0, "Addresses 2023's failure to tell small drones from birds near runways using rotor and wingbeat micro-Doppler."),
    2025: (5.0, "Final year: R&D ends in March 2025 when the radar meets flock-tracking and drone/bird discrimination targets in trials. Product roll-out is excluded."),
}, ends_2025=True)
ws("ARK-2019-010", "High-speed boundary-layer transition prediction", None, {
    2019: (3.0, "One-off study comparing boundary-layer transition prediction methods with shock-tunnel data for high-speed flows. It seeded ARK-P06."),
})

# ================= 2020 starts =================
ws("ARK-2020-001", "Remote flight-test telemetry under COVID restrictions", None, {
    2020: (3.0, "One-off: how to run flight trials with dispersed engineering teams using secure, low-latency telemetry relays."),
})
ws("ARK-2020-002", "Rotating detonation pressure-gain combustor for gas turbines", "ARK-P04", {
    2020: (3.5, "Seeks a rotating detonation (pressure-gain) combustor that could raise small gas-turbine cycle efficiency. Baseline: laboratory rotating detonation combustors run on gaseous hydrogen or ethylene; liquid aviation fuels are unproven."),
    2021: (5.0, "From 2020's stable gaseous-ethylene detonation, transitions to liquid kerosene-type fuel. The uncertainty is droplet evaporation time relative to detonation cell size."),
    2022: (6.8, "Final year: abandoned in November 2022 after pre-vaporisation and fuel-blend approaches failed to sustain detonation with liquid fuel within wall thermal limits. The failure is documented; costs are claimed up to abandonment only."),
}, hn={2022: "failed_project"})
ws("ARK-2020-003", "Cloud-native digital twin data architecture", "ARK-P03", {
    2020: (4.0, "Seeks a data architecture that streams flight data into the twins with provable lineage and uncertainty tags at fleet scale. Baseline: batch extracts without lineage. Standard cloud services are used; only the uncertainty propagation that preserves lineage is claimed."),
    2021: (5.0, "From 2020's prototype, addresses how sensor-calibration uncertainty propagates through pipeline transforms into twin predictions."),
    2022: (5.5, "Final year: R&D ends in March 2022 with the uncertainty-tagging method codified. Build-out of the production platform is excluded."),
})
ws("ARK-2020-004", "Hydrogen-capable combustor for auxiliary power units", "ARK-P04", {
    2020: (4.5, "Seeks an APU combustor that runs on any blend from kerosene to 100% hydrogen with low NOx. Baseline: hydrogen's high flame speed causes flashback in lean-premixed combustors such as ARK-2016-006."),
    2021: (5.5, "From 2020's tests, develops a micromix injector array to prevent flashback at high hydrogen fractions."),
    2022: (6.0, "Scales 2021's micromix design to a full annular combustor. The uncertainty is flame interaction between neighbouring injectors."),
    2023: (7.0, "Addresses NOx above target at high-hydrogen full power found in 2022's annular tests."),
    2024: (6.5, "Final year: R&D ends in August 2024 when the combustor meets NOx and stability targets across the blend range."),
})

# ================= 2021 starts =================
ws("ARK-2021-001", "CMC thermal protection for high-speed leading edges", "ARK-P06", {
    2021: (5.0, "Seeks a ceramic matrix composite leading edge surviving 1,800 °C for 300 s with oxidation recession below 0.1 mm. Baseline: monolithic UHTCs failed in 2017 arc-jet tests; published SiC/SiC CMCs are limited to ~1,500 °C."),
    2022: (7.0, "From 2021's coupon tests, which showed fibre-interphase oxidation at 1,650 °C, develops a multilayer oxidation-resistant interphase."),
    2023: (8.5, "Scales 2022's interphase from coupons to sub-scale leading edges in arc-jet tests at 1,800 °C."),
    2024: (9.0, "Addresses thermal-shock cracking at the nose radius found in 2023's arc-jet tests."),
    2025: (8.5, "Validates 2024's graded-architecture leading edge in full-scale ground tests."),
})
ws("ARK-2021-002", "Measurement methods for short-duration high-speed wind tunnels", "ARK-P06", {
    2021: (4.5, "Seeks heat-flux and skin-friction measurements in shock tunnels whose test times last only milliseconds. Baseline: thin-film gauges and oil-flow methods have errors above 20% in these test times."),
    2022: (6.5, "From 2021's gauge comparison, develops fast-response coaxial thermocouples and temperature-sensitive paint calibrated for millisecond flows."),
    2023: (8.0, "Addresses test-time extension using 2022's methods: whether tailored-interface operation gives longer, steadier test flows."),
    2024: (8.5, "Combines 2023's extended test times with temperature-sensitive paint to map heating on complex models within 10%."),
    2025: (9.0, "Extends 2024's methods to measure boundary-layer transition location and heating on CMC test articles from ARK-2021-001."),
})
ws("ARK-2021-003", "Run-time assurance for learned flight control in uncrewed aircraft", "ARK-P08", {
    2021: (4.0, "Seeks run-time monitors that keep an uncrewed aircraft with an adaptive or learned flight controller inside a verified safe envelope, switching to a certified fallback when needed. Baseline: such architectures shown only on small ground robots and simple aircraft models."),
    2022: (6.0, "From 2021's monitor design, addresses unsafe transients when control switches between the learned controller and the fallback."),
    2023: (7.0, "Extends 2022's monitors to flight-path and airspace constraints such as geofences and separation minima."),
    2024: (7.5, "Flight trials of 2023's monitors in segregated airspace. The uncertainty is monitor conservatism in turbulence."),
    2025: (8.0, "Develops the assurance case and certification evidence for the monitors under industry standards for run-time assurance."),
})
ws("ARK-2021-004", "Detect-and-avoid for uncrewed aircraft in shared airspace", "ARK-P08", {
    2021: (3.5, "Seeks a detect-and-avoid system that keeps uncrewed aircraft well clear of crewed traffic. Baseline: cooperative systems (ADS-B, transponders) only; non-cooperative light aircraft are not detected early enough."),
    2022: (5.0, "From 2021's sensor studies, fuses onboard radar (from ARK-P05) with cameras to detect non-cooperative intruders. The uncertainty is detection range against small, low-contrast aircraft."),
    2023: (6.0, "Develops 2022's alerting logic to keep nuisance alerts low while meeting collision-risk targets."),
    2024: (6.5, "Flight encounters with crewed aircraft test 2023's system."),
    2025: (7.0, "Addresses performance in multi-intruder encounters found difficult in 2024's trials."),
})
ws("ARK-2021-005", "Cold-atom inertial sensing feasibility", None, {
    2021: (3.5, "One-off quantum-technology feasibility study: whether a cold-atom accelerometer can operate under airborne vibration. It concluded vibration isolation was the limiting factor."),
})
ws("ARK-2021-006", "Hydrogen fuel-cell UAV propulsion feasibility", None, {
    2021: (3.0, "One-off: thermal management of a PEM fuel-cell stack at altitude for a medium civil UAV. The uncertainty was waste-heat rejection in thin air."),
})
ws("ARK-2021-007", "Synthetic imagery for vision-based landing", None, {
    2021: (3.5, "One-off: whether procedurally generated runway imagery closes the gap between simulation and flight for vision-based landing aids."),
})

# ================= 2022 starts =================
ws("ARK-2022-001", "Elastomer seal behaviour with low-aromatic SAF", "ARK-P07", {
    2022: (5.0, "Seeks to predict nitrile and fluorosilicone seal shrinkage when fuel aromatic content drops from ~18% to below 1%. Baseline: empirical rules valid only for blends up to 50%."),
    2023: (6.0, "From 2022's swell data, develops a solubility-parameter model of seal response."),
    2024: (6.5, "Addresses 2023's model failure when seals cycle between conventional fuel and SAF."),
    2025: (6.0, "Final year: R&D ends in September 2025; seal qualification is excluded."),
}, ends_2025=True)
ws("ARK-2022-002", "SAF thermal stability in high-heat-load fuel systems", "ARK-P07", {
    2022: (4.5, "Seeks to understand deposit formation when synthetic fuels are used as a heat sink at wall temperatures above 200 °C. Baseline: thermal stability data exist mainly for conventional fuel."),
    2023: (5.5, "From 2022's tests, investigates unexpected deposit chemistry in HEFA fuels."),
    2024: (6.0, "Develops a predictive deposition model from 2023's data."),
    2025: (6.5, "Validates 2024's model on a full-scale fuel-system rig."),
})
ws("ARK-2022-003", "Capacitance fuel gauging for SAF blends", "ARK-P07", {
    2022: (3.5, "Seeks capacitance fuel gauging accurate to within 1% for fuels whose dielectric constant varies with blend. Baseline: gauges calibrated for conventional fuel misread SAF by up to 3%."),
    2023: (4.5, "Develops 2022's in-situ dielectric compensation."),
    2024: (5.0, "Final year: R&D ends in May 2024 when compensated gauging meets 1% accuracy across blends."),
})
ws("ARK-2022-004", "Learned intrusion detection for avionics Ethernet networks", "ARK-P10", {
    2022: (4.0, "Follows ARK-2017-003 onto switched avionics Ethernet: whether transformer-based sequence models detect anomalous traffic better than 2021's per-message detector. Baseline: per-message detectors miss multi-step anomalies."),
    2023: (5.0, "From 2022's models, addresses latency and memory limits on certifiable network hardware."),
    2024: (5.5, "Addresses robustness to legitimate configuration changes, which caused false alarms in 2023."),
    2025: (5.5, "Final year: R&D ends in July 2025 when the detector meets latency and false-alarm targets. Integration is excluded."),
}, ends_2025=True)
ws("ARK-2022-005", "Shock–boundary-layer interaction heating experiments", "ARK-P06", {
    2022: (4.0, "Seeks experimental data and models for peak heating where shocks meet boundary layers on control surfaces. Baseline: correlations disagree by up to 50%."),
    2023: (5.0, "From 2022's tests, separates the effects of wall temperature and transition."),
    2024: (6.0, "Develops a heating model from 2023's data."),
    2025: (6.5, "Validates 2024's model on CMC test articles."),
})
ws("ARK-2022-006", "Perception for uncrewed landing in degraded visibility", "ARK-P08", {
    2022: (4.0, "Seeks runway perception for uncrewed aircraft landing in fog, rain and low light. Baseline: camera-based methods fail in poor visibility."),
    2023: (5.0, "From 2022's camera and infrared fusion, addresses uncertainty estimation so the system knows when not to trust its perception."),
    2024: (5.5, "Develops 2023's model to add radar returns."),
    2025: (6.0, "Validates 2024's model in flight in poor visibility."),
})
ws("ARK-2022-007", "High-temperature heat-flux gauges", "ARK-P06", {
    2022: (3.5, "One-off: heat-flux gauges that survive 1,500 °C surface temperatures in arc-jet tests. Baseline: gauges fail above 1,000 °C."),
})
ws("ARK-2022-008", "High-temperature RF-transparent ceramic windows", "ARK-P06", {
    2022: (3.5, "Seeks ceramic windows that stay transparent to radio frequencies at 1,200 °C. Baseline: fused silica softens and its dielectric properties drift."),
    2023: (4.5, "From 2022's screening, tests silicon nitride composites."),
    2024: (5.0, "Develops 2023's selected material into sub-scale windows."),
    2025: (5.5, "Validates 2024's windows in arc-jet tests, with RF transmission measured hot."),
})

# ================= 2023 starts =================
ws("ARK-2023-001", "Hybrid-electric auxiliary power unit", "ARK-P04", {
    2023: (6.5, "Seeks an APU whose small turbogenerator is assisted by a battery and electric machine for fast load changes. Baseline: APUs follow load mechanically and lose combustor stability margin in fast transients."),
    2024: (7.0, "From 2023's results, addresses control of combustor stability during electrically assisted spool acceleration."),
    2025: (6.0, "Final year: R&D ends in June 2025 when the hybrid APU meets transient and stability targets. The production programme that followed is excluded."),
}, ends_2025=True)
ws("ARK-2023-002", "Post-quantum authentication for air-ground data links", "ARK-P10", {
    2023: (5.0, "Seeks post-quantum authentication for air-ground data links following the new public standards. Baseline: post-quantum signatures are far larger than links built for ARK-2019-005 can carry."),
    2024: (6.0, "From 2023, develops aggregated and fragmented signature schemes."),
    2025: (6.5, "Validates 2024's schemes in flight, including recovery after lost fragments."),
})
ws("ARK-2023-003", "Composite structure ageing digital twin", "ARK-P03", {
    2023: (5.5, "Seeks per-aircraft prediction of moisture and thermal ageing in composite structures. Baseline: conservative fleet-wide knock-down factors."),
    2024: (6.5, "From 2023's ageing models, couples recorded temperature and humidity histories with a damage model."),
    2025: (6.0, "Validates 2024's model against coupons from retired aircraft. Hosting of the in-service twin is excluded."),
})
ws("ARK-2023-004", "Physics-informed ML for high-speed aerothermal prediction", "ARK-P03", {
    2023: (4.5, "Seeks physics-informed neural networks that predict high-speed surface heating within 10% of CFD in milliseconds. Baseline: such networks fail near shocks."),
    2024: (5.5, "From 2023's failures at shock interactions, tests domain decomposition and adaptive sampling."),
    2025: (5.5, "Develops 2024's model to cover transition, validated against shock-tunnel data from ARK-2021-002."),
})
ws("ARK-2023-005", "Low-cost collision-avoidance radar for small uncrewed aircraft", "ARK-P05", {
    2023: (4.5, "Seeks a low-cost, low-mass radar that detects other aircraft for small uncrewed aircraft. Baseline: automotive radar chips have the wrong range and update rate for airborne use."),
    2024: (5.5, "From 2023's results, develops in-flight self-calibration to compensate drift in low-cost components."),
    2025: (6.0, "Validates 2024's self-calibration in flight trials."),
})
ws("ARK-2023-006", "GNSS interference detection for civil avionics", "ARK-P10", {
    2023: (4.0, "Seeks onboard detection of GNSS jamming and spoofing with a fallback to navigation by other sensors. Baseline: receivers report loss of signal but not spoofing."),
    2024: (4.5, "Final year: R&D ends in October 2024 when 2023's detector meets detection and false-alarm targets in flight."),
})

# ================= 2024 starts =================
ws("ARK-2024-001", "Deterministic ML inference on certifiable avionics processors", "ARK-P08", {
    2024: (4.5, "Seeks neural-network inference with bounded, repeatable timing on certifiable avionics processors. Baseline: embedded GPU inference timing varies with memory contention, so it cannot be used in certified software. Static scheduling and quantised kernels are tested against the multicore timing methods of ARK-2016-008."),
    2025: (5.5, "From 2024's static schedules (worst case within 15% of average), validates timing bounds for the perception networks of ARK-2022-006. The uncertainty is accuracy lost by the quantisation needed to meet the bound."),
})
ws("ARK-2024-002", "Additively manufactured high-temperature compact heat exchanger", "ARK-P06", {
    2024: (5.0, "Seeks an additively manufactured nickel-alloy heat exchanger with sub-millimetre channels for high-temperature air in high-speed propulsion research. Baseline: brazed tube heat exchangers are too heavy, and AM channels this small have not been shown to stay open or resist thermal fatigue."),
    2025: (6.0, "From 2024's coupons, which showed powder blockage and cracking at channel junctions, addresses channel clearance and thermal fatigue. A sub-scale core is tested under thermal cycling."),
})
ws("ARK-2024-003", "Test methodology for 100% SAF qualification", "ARK-P07", {
    2024: (4.0, "Seeks a reduced set of laboratory tests that predicts how a fuel system will behave on 100% SAF. Baseline: only full-scale rig qualification is accepted, because no validated link exists between small-scale tests and system behaviour. Correlations are built from ARK-2022-001 and ARK-2022-002 data."),
    2025: (5.0, "From 2024's correlations, validates the reduced tests against full-scale rig results for two fuel systems. The uncertainty is whether the correlations hold for seal materials outside the original data set."),
})

# ================= 2025 starts =================
ws("ARK-2025-001", "Strategic deconfliction for uncrewed traffic management", "ARK-P08", {
    2025: (5.0, "Seeks pre-flight strategic deconfliction of many uncrewed aircraft from different operators in shared low-level airspace. Baseline: published methods assume precise 4D flight plans and break down when wind and operator timing make plans uncertain. Probabilistic conflict volumes are tested in simulation and live trials."),
})
ws("ARK-2025-002", "CMC-to-metal hot-structure joints", "ARK-P06", {
    2025: (5.5, "Seeks joints between CMC leading edges (ARK-2021-001) and metallic substructure that survive the thermal-expansion mismatch at 1,200 °C. Baseline: bolted and brazed joints crack or loosen within a few thermal cycles. Compliant interlayer and sliding-joint concepts are compared in arc-jet and thermal-cycling tests."),
})
ws("ARK-2025-003", "Assurance methods for learned autonomy components", "ARK-P08", {
    2025: (4.5, "Seeks verification and assurance methods for learned (machine-learning) components in uncrewed aircraft that a regulator can accept. Baseline: regulatory guidance for learned components exists only in draft and no accepted method bounds performance on inputs outside the training data. Coverage measures and out-of-distribution monitors are evaluated on the ARK-2022-006 perception networks."),
})

if __name__ == "__main__":
    exec(open(__file__.replace("build_arkwell.py","arkwell_add.py")).read())
    for (pid, fy), extra in A.items():
        w, s0 = W[pid]["years"][fy]
        W[pid]["years"][fy] = (w, s0 + " " + extra)
    projects_by_year = {}
    for pid, d in W.items():
        ys = sorted(d["years"])
        for fy in ys:
            w, s = d["years"][fy]
            if fy == ys[0]:
                status = "new"
            elif fy == ys[-1] and (fy < 2025 or d["ends_2025"]):
                status = "final"
            else:
                status = "continuing"
            projects_by_year.setdefault(str(fy), []).append(dict(
                project_id=pid, name=d["name"], programme_id=d["prog"], weight=w, status=status,
                summary=s, plant=None, hard_negative=d["hn"].get(fy)))
    for fy in projects_by_year:
        projects_by_year[fy].sort(key=lambda p: -p["weight"])
    bible = dict(
        slug="arkwell",
        hq="Hallambridge, ZZ54 9RP",
        financials={fy: dict(turnover_gbp=t, headcount=h, rd_headcount=r, profit_before_tax_gbp=p)
                    for fy, (t, h, r, p) in financials.items()},
        people=[dict(id=i, name=n, role=r, qualifications=q, from_fy=a, to_fy=b, competent_professional=c)
                for i, n, r, q, a, b, c in people],
        programmes=[dict(id=i, name=n, technology=t, field=f, start_fy=a, end_fy=b, lead_person=l, summary=s)
                    for i, n, t, f, a, b, l, s in programmes],
        projects_by_year=dict(sorted(projects_by_year.items())),
    )
    OUT.write_text(json.dumps(bible, indent=1, ensure_ascii=False) + "\n")
    for fy, ps in sorted(projects_by_year.items()):
        print(fy, len(ps), [(p["project_id"], p["weight"], p["hard_negative"]) for p in ps if p["hard_negative"]],
              "top10 cut", ps[9]["weight"])
