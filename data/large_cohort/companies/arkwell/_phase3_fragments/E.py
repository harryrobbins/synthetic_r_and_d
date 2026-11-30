from h import ov, aif, save

P6 = "High-temperature materials and aerothermal research (ARK-P06): materials and measurement methods for sustained high-speed flight and reusable high-speed vehicles"
P7 = "Sustainable aviation fuel compatibility (ARK-P07): whether aircraft fuel systems can run on high-blend and 100% synthetic aviation fuels"
PE = "Dr Alistair Penhaligon, High-Temperature Materials and Aerothermal Programme Lead; PhD Aerothermodynamics and high-enthalpy flows, CEng MRAeS (competent professional)"
CA = "Dr Ingrid Calloway, Chief Engineer, Materials and Processes; PhD Ceramic Materials, CEng FIMMM (competent professional)"
OO = "Prof. Daniel Oosterhuis, Chief Technology Officer and technical reviewer; PhD Aerothermodynamics, CEng FRAeS (competent professional)"
KI = "Dr Saoirse Kinsella, Fuels and Fuel Systems Technology Lead; PhD Fuel Chemistry, CChem MRSC (competent professional)"
DE = "Dr Nikhil Desai, Head of Data Science and Machine Learning; PhD Machine Learning (competent professional)"

# ================= ARK-2021-001 CMC leading edges =================
P = "ARK-2021-001"
ov(P, 2021, "This new project, the first major workstream of the High-Temperature Materials and Aerothermal programme formed in 2021, seeks a ceramic matrix composite (CMC) leading edge that survives 1,800 °C for 300 seconds with oxidation recession below 0.1 mm. Sharp leading edges on reusable high-speed vehicles reach temperatures beyond any metal. Arkwell's 2017 arc-jet tests had ruled out monolithic ultra-high-temperature ceramics because of oxidation, and published silicon carbide fibre CMCs (SiC/SiC) are limited to about 1,500 °C. In 2021 the team at Saltfleet Ness and Brackenford made SiC/SiC coupons with conventional pyrolytic carbon interphases and tested them in the new arc-jet heater. At 1,650 °C the fibre-matrix interphase oxidised, recession reached 0.3 mm in 300 seconds and strength fell sharply. A more oxidation-resistant interphase became the 2022 focus.")
ov(P, 2022, "In 2022 the CMC leading-edge project developed a new interphase, the thin layer between fibre and matrix that lets a CMC resist cracking. In 2021 conventional pyrolytic carbon interphases oxidised at 1,650 °C, giving 0.3 mm recession in 300 seconds. The team tested boron nitride and multilayer boron nitride and silicon carbide interphases, combined with a sealing outer coat. Single-layer boron nitride improved oxidation resistance but formed glassy oxides that embrittled the composite. The multilayer interphase with the seal coat survived 1,800 °C for 300 seconds on coupons with 0.07 mm recession and kept 82% of its room-temperature strength. The open question for 2023 was whether this would hold on curved leading-edge shapes rather than flat coupons.")
aif(P, 2022, P6,
    "Materials science: ceramic matrix composites - oxidation-resistant fibre-matrix interphases for SiC/SiC composites above 1,700 °C",
    "Continuing project; 2022 phase January-December 2022 (interphase development on coupons).",
    [PE, CA, OO],
    ["Published SiC/SiC CMCs with pyrolytic carbon (PyC) or boron nitride (BN) interphases were qualified for long-term use up to about 1,300-1,500 °C, mainly in gas-turbine components.",
     "Arkwell's 2017 arc-jet tests showed monolithic zirconium and hafnium diboride ceramics recessing 0.5 mm in 120 s, ruling them out.",
     "In 2021 Arkwell's SiC/SiC coupons with PyC interphases oxidised at the interphase at 1,650 °C; recession reached 0.3 mm in 300 s and residual strength fell to 40% of room-temperature value.",
     "Literature on multilayer interphases (alternating BN and SiC) reported better oxidation resistance at 1,400-1,500 °C, but no data above 1,600 °C in high-enthalpy flow.",
     "Boria-forming interphases can heal cracks but the glass volatilises in fast flow; the balance at 1,800 °C was unknown.",
     "Arc-jet testing at Saltfleet Ness reproduced 1,800 °C surface temperature at representative enthalpy for 300 s exposures."],
    ["Coupons surviving 1,800 °C for 300 s with recession below 0.1 mm.",
     "Residual strength after exposure of at least 75% of room-temperature value.",
     "An interphase and seal-coat design that can be applied to curved parts.",
     "This would extend SiC/SiC capability about 300 °C above published limits in high-enthalpy flow."],
    [("Which interphase architecture resists oxidation at 1,800 °C without embrittling the composite.", "Oxidation products of BN and SiC interact differently above 1,600 °C; behaviour in fast, high-enthalpy flow had not been measured."),
     ("Whether a seal coat can stay attached through heating and cooling.", "Thermal-expansion mismatch between coat and composite could cause spalling; the outcome depended on coat chemistry and thickness."),
     ("Whether coupon results are representative of thicker sections.", "Through-thickness oxygen diffusion and temperature gradients differ with thickness.")],
    [("January 2022", "Made coupons with three interphases: single BN, two-layer BN/SiC, four-layer BN/SiC.", "36 coupons ready."),
     ("March 2022", "Arc-jet tests at 1,800 °C for 300 s without seal coat.", "Single BN: 0.18 mm recession, embrittled; four-layer: 0.12 mm, strength 71%."),
     ("May 2022", "Developed a silicon-carbide-based seal coat with a hafnium-containing outer layer.", "Coat adhered through 5 furnace cycles to 1,800 °C."),
     ("July 2022", "Arc-jet tests of four-layer interphase with seal coat.", "Recession 0.07 mm; strength 82%."),
     ("September 2022", "Tested 6 mm thick coupons.", "Recession 0.08 mm; strength 78%."),
     ("November 2022", "Microscopy of exposed coupons.", "Oxidation confined to outer 0.3 mm; interphase intact below.")],
    ["Coupon targets met: 0.07 mm recession at 1,800 °C for 300 s and 82% residual strength.",
     "Open for 2023: whether the design works on curved sub-scale leading edges with small nose radii.",
     "R&D boundary: test coupons made solely for R&D; no production.",
     "Interphase and coat process documented."],
    "2022: use 'SiC/SiC', 'interphase', 'arc-jet', 'recession', 'seal coat'. Describe applications as reusable high-speed vehicles or high-speed flight research. Avoid 'GenAI'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2023, "The CMC leading-edge project became Arkwell's largest R&D project in 2023. The 2022 multilayer interphase and seal coat had met targets on flat coupons: 0.07 mm recession at 1,800 °C for 300 seconds with 82% retained strength. In 2023 the team made sub-scale leading edges with a 5 mm nose radius, where fibres must bend tightly and the coat must cover a curved surface. In 300-second arc-jet tests at 1,800 °C, recession was 0.09 mm, inside the 0.1 mm target. However, two of six articles cracked at the nose during rapid cool-down after testing, a thermal-shock problem that flat coupons had not shown. Preventing thermal-shock cracking became the focus for 2024.")
aif(P, 2023, P6,
    "Materials science: ceramic matrix composites - scaling oxidation-resistant SiC/SiC from coupons to small-radius leading edges in high-enthalpy flow",
    "Continuing project; 2023 phase January-December 2023 (sub-scale leading edges).",
    [PE, CA, OO],
    ["By December 2022 Arkwell's four-layer BN/SiC interphase with a hafnium-containing seal coat gave 0.07 mm recession at 1,800 °C for 300 s on flat coupons.",
     "Residual strength was 82% (78% for 6 mm coupons); oxidation was confined to the outer 0.3 mm.",
     "Published CMC leading-edge work above 1,600 °C used thick, blunt shapes; sharp leading edges with 5 mm nose radius had not been reported with SiC/SiC.",
     "Weaving fibres around a tight radius can kink them and leave matrix-rich zones that behave differently from flat laminates.",
     "Heat flux at a 5 mm nose radius is several times that on a flat plate at the same flow conditions.",
     "Arkwell's arc-jet at Saltfleet Ness could test sub-scale articles up to 120 mm span."],
    ["Sub-scale leading edges with 5 mm nose radius surviving 1,800 °C for 300 s with recession below 0.1 mm.",
     "No cracking through a heat-up and cool-down cycle.",
     "Fibre architecture and process that keep the coupon properties at small radii.",
     "Achieving this would be beyond published sharp-edge CMC capability."],
    [("Whether fibres can be formed around a 5 mm radius without damage that weakens the edge.", "Fibre damage at tight radii depends on tow size and preform method; the limit was unknown."),
     ("Whether the seal coat can cover the curved nose uniformly.", "Coating thickness tends to vary on tight curves."),
     ("Whether the leading edge survives the thermal transients of a full test cycle.", "Steep gradients at the nose during heating and cooling had not been tested on this material.")],
    [("January 2023", "Trialled three preform methods for 5 mm radius.", "Braided preform gave least fibre kinking (4% fibre breaks against 15% for laid-up fabric)."),
     ("March 2023", "Made 6 sub-scale leading edges with braided preform.", "Coat thickness at nose within ±20% of target."),
     ("May 2023", "Arc-jet tests at 1,800 °C for 300 s.", "Recession 0.09 mm at the nose."),
     ("July 2023", "Inspected after cool-down.", "2 of 6 articles cracked at the nose."),
     ("September 2023", "Thermal-stress analysis of cool-down.", "Peak tensile stress at nose 1.6 times material strength during fast cooling."),
     ("November 2023", "Proposed graded fibre architecture through the thickness.", "Predicted 40% reduction in peak stress.")],
    ["Recession target met on sub-scale leading edges (0.09 mm).",
     "Thermal-shock cracking in 2 of 6 articles is unresolved; graded architecture is the 2024 work.",
     "R&D boundary: test articles only.",
     "Preform and coating data documented."],
    "2023: use 'braided preform', 'thermal shock', 'sub-scale leading edge'. Avoid 'GenAI', 'LLM'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2024, "In 2024 the CMC leading-edge project tackled the thermal-shock cracking found in 2023, when two of six sub-scale leading edges cracked at the nose during rapid cool-down. Analysis had shown the peak stress during cooling exceeded material strength by 60%. The team designed a graded fibre architecture that changes fibre orientation and density through the thickness to reduce thermal stress, and tested it in repeated arc-jet cycles. Five of six graded articles survived ten heating and cooling cycles without cracking, with recession of 0.09 mm per cycle and 85% retained strength. One article cracked where the preform had a defect. The project ended the year ready for full-scale ground tests in 2025.")
aif(P, 2024, P6,
    "Materials science: ceramic matrix composites - graded fibre architectures for thermal-shock resistance of SiC/SiC leading edges",
    "Continuing project; 2024 phase January-December 2024 (graded architecture and cyclic arc-jet tests).",
    [PE, CA, OO],
    ["By December 2023 sub-scale SiC/SiC leading edges with 5 mm nose radius met 0.09 mm recession at 1,800 °C for 300 s.",
     "2 of 6 articles cracked at the nose during cool-down.",
     "Thermal-stress analysis showed peak tensile stress at the nose of 1.6 times material strength during fast cooling.",
     "Published thermal-shock studies of CMCs used flat specimens and quench tests, not small-radius parts in high-enthalpy cycles.",
     "Functionally graded architectures had been proposed for thermal protection, but no data existed for graded SiC/SiC leading edges.",
     "Reusable vehicles need many cycles, so single-exposure survival is not enough."],
    ["No cracking through 10 arc-jet cycles at 1,800 °C for 300 s.",
     "Recession at or below 0.1 mm per cycle.",
     "Residual strength at least 80% after 10 cycles.",
     "Multi-cycle survival of sharp CMC leading edges at this temperature would be new."],
    [("Whether grading can reduce stress enough without weakening the edge.", "Changing fibre architecture changes stiffness and strength together; the net effect was unknown."),
     ("Whether a graded preform can be made consistently.", "Braiding with varying density through thickness was not an established process."),
     ("Whether damage accumulates over many cycles.", "Cyclic oxidation and microcracking interact in ways single tests cannot reveal.")],
    [("January 2024", "Designed graded architecture using thermal-stress models.", "Predicted peak stress 0.95 times strength."),
     ("March 2024", "Built graded preforms.", "2 of 8 preforms rejected for fibre misalignment."),
     ("May 2024", "First arc-jet cycles on 6 graded articles.", "No cracking after 3 cycles."),
     ("August 2024", "Completed 10 cycles.", "5 of 6 uncracked; 1 cracked at a preform defect."),
     ("October 2024", "Residual strength tests.", "85% retained strength; recession 0.09 mm per cycle."),
     ("December 2024", "Planned full-scale ground test articles.", "Design for 600 mm span leading edge complete.")],
    ["Graded architecture removed thermal-shock cracking in 5 of 6 articles over 10 cycles.",
     "Open for 2025: full-scale performance and preform defect control.",
     "R&D boundary: test articles only; no production.",
     "Graded design documented."],
    "2024: use 'graded architecture', 'cyclic arc-jet testing', 'reusable'. Avoid 'agentic', 'LLM'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2025, "In 2025 the CMC leading-edge project moved to full scale, testing 600 mm-span leading edges built with the graded fibre architecture that removed thermal-shock cracking in 2024. Full-scale ground tests ran at a UK arc-jet facility able to heat a full-size part, since Arkwell's own heater is limited to sub-scale articles. Articles survived five cycles at 1,800 °C for 300 seconds with recession of 0.08 mm per cycle. Improved preform inspection removed the defects that caused the one failure in 2024. One article showed delamination near its metal attachment, where the CMC meets the airframe structure. That problem is being addressed in a new project on hot-structure joints (ARK-2025-002). The project continues into 2026.")
aif(P, 2025, P6,
    "Materials science: ceramic matrix composites - full-scale validation of graded SiC/SiC leading edges under cyclic high-enthalpy heating",
    "Continuing project; 2025 phase January-December 2025 (full-scale ground tests).",
    [PE, CA, OO],
    ["By December 2024 graded SiC/SiC sub-scale leading edges survived 10 arc-jet cycles at 1,800 °C for 300 s without cracking in 5 of 6 articles.",
     "Recession was 0.09 mm per cycle and residual strength 85%.",
     "The one failure came from a preform defect.",
     "Full-scale (600 mm span) articles had not been tested; larger parts have greater thermal gradients along the span.",
     "Arkwell's own arc-jet heater is limited to articles of about 120 mm span; full-scale tests require a larger UK facility.",
     "Published CMC leading edges for high-speed flight had not shown multi-cycle full-scale survival at 1,800 °C."],
    ["Full-scale leading edges surviving at least 5 cycles at 1,800 °C for 300 s.",
     "Recession at or below 0.1 mm per cycle.",
     "Preform inspection that detects defects before testing.",
     "This would demonstrate full-scale multi-cycle capability beyond published work."],
    [("Whether span-wise gradients in full-size articles cause new failure modes.", "Gradients along 600 mm could not be reproduced at sub-scale."),
     ("Whether preform inspection can find defects that caused cracking.", "Defect sizes that matter were not known."),
     ("Whether attachment to metal structure introduces stress that the CMC cannot tolerate.", "Mismatch at attachments had not been tested at temperature.")],
    [("January 2025", "Introduced CT inspection of preforms.", "Detected misalignments above 3°; 1 of 6 preforms rejected."),
     ("March 2025", "Made 4 full-scale articles.", "Coating thickness within ±15%."),
     ("May 2025", "First full-scale test campaign at a UK arc-jet facility.", "2 articles passed 3 cycles each."),
     ("July 2025", "Continued cycling.", "3 articles passed 5 cycles; recession 0.08 mm per cycle."),
     ("September 2025", "Inspected 4th article.", "Delamination near the metal attachment after 4 cycles."),
     ("November 2025", "Analysis of attachment stresses.", "Mismatch stress identified; handed to ARK-2025-002.")],
    ["Full-scale leading edges met cyclic targets in 3 of 4 articles.",
     "Attachment delamination remains open and is addressed with ARK-2025-002; work continues into 2026.",
     "All tests were run in the UK; no overseas costs are included.",
     "R&D boundary: test articles only; no production."],
    "2025: use 'full-scale ground test', 'CT inspection', 'reusable high-speed vehicle'. Avoid 'agentic', unsupported 'AI' claims; keep to the research context of reusable high-speed vehicles.")

# ================= ARK-2021-002 shock-tunnel measurement methods =================
P = "ARK-2021-002"
ov(P, 2021, "This new project develops measurement methods for short-duration high-speed wind tunnels. Shock tunnels can reproduce the high temperatures and speeds of high-speed flight, but each test lasts only a few milliseconds, too short for many measurement techniques. Heat flux and skin friction are key data for designing thermal protection, yet thin-film heat-flux gauges and oil-flow methods give errors above 20% in such short tests. In 2021 the team commissioned the shock tunnel at Saltfleet Ness and compared gauge types on calibration models in 3 ms tests. Thin-film gauges showed 24% scatter against reference calculations, mainly from substrate property uncertainty and slow response. Fast-response sensors and temperature-sensitive paint were selected for development in 2022.")
ov(P, 2022, "In 2022 the shock-tunnel measurement project developed two faster methods. In 2021 conventional thin-film heat-flux gauges had shown 24% scatter in 3 ms tests. The team built coaxial thermocouples with response times around a microsecond and calibrated temperature-sensitive paint, which images surface heating across a whole model, for millisecond exposures. On calibration models, coaxial thermocouples reduced heat-flux uncertainty to 12% and the paint to 15%. Both methods were limited by how short the steady part of each test was, since the first part of the flow is disturbed. Extending usable test time was the 2023 focus.")
aif(P, 2022, P6,
    "Engineering and technology: experimental aerothermodynamics - fast-response heat-flux measurement in short-duration shock tunnels",
    "Continuing project; 2022 phase January-December 2022 (fast gauges and temperature-sensitive paint).",
    [PE, OO, "Saltfleet Ness aerothermal laboratory team"],
    ["Shock tunnels give test times of a few milliseconds; Arkwell's tunnel at Saltfleet Ness gave about 3 ms of usable flow in 2021.",
     "In 2021 thin-film gauges showed 24% scatter against reference calculations on calibration models.",
     "Published shock-tunnel heat-flux measurements typically quoted uncertainties of 15-25%.",
     "Coaxial thermocouples were known to be robust and fast, but calibration methods for millisecond tests were inconsistent in the literature.",
     "Temperature-sensitive paint was established in longer-duration tunnels; its response and calibration at millisecond timescales were uncertain.",
     "Accurate heating data are needed to design and validate thermal protection such as ARK-2021-001."],
    ["Point heat-flux uncertainty at or below 12% in 3 ms tests.",
     "Full-surface heat-flux maps with uncertainty at or below 15%.",
     "Calibration procedures traceable to known heating sources.",
     "Reducing uncertainty to these levels would improve on typical published shock-tunnel data."],
    [("Whether coaxial thermocouples can be calibrated accurately for millisecond tests.", "Their effective thermal properties vary with junction formation and could not be taken from handbooks."),
     ("Whether temperature-sensitive paint responds fast enough.", "Paint layer thermal lag and luminescence response at ms timescales were not well characterised."),
     ("Whether flow start-up disturbances limit accuracy more than the sensors do.", "The disturbed portion of the test varies with tunnel conditions.")],
    [("January 2022", "Built 40 coaxial thermocouples.", "Response time about 1 µs."),
     ("March 2022", "Calibrated thermocouples with laser pulse heating.", "Calibration repeatability ±5%."),
     ("May 2022", "Shock-tunnel tests on a calibration cone.", "Heat-flux uncertainty 12%."),
     ("July 2022", "Calibrated temperature-sensitive paint with pulsed heating.", "Response time 0.2 ms; calibration ±8%."),
     ("September 2022", "Paint tests on the calibration cone.", "Map uncertainty 15%."),
     ("November 2022", "Analysed time histories.", "Only 2.2 ms of each 3 ms test was steady enough for analysis.")],
    ["Uncertainty cut to 12% (thermocouples) and 15% (paint).",
     "Usable steady test time (2.2 ms) limits further gains; extending test time is the 2023 work.",
     "R&D boundary: measurement method development only.",
     "Calibration procedures documented."],
    "2022: use 'shock tunnel', 'coaxial thermocouple', 'temperature-sensitive paint'. Describe the context as high-speed flight research. Avoid 'GenAI'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2023, "In 2023 the shock-tunnel measurement project worked on extending usable test time, which had limited 2022 measurements to about 2.2 milliseconds of steady flow per run. The team investigated tailored-interface operation, in which the driver gas mixture is chosen so that reflected shock waves do not disturb the test flow early. Tests across driver gas mixtures showed that one mixture contaminated the flow early and was dropped. The best mixture extended steady test time from about 3 ms to 7 ms, with pressure steady within ±5% over a 5.5 ms window. The longer test time reduced heat-flux uncertainty to 9% with coaxial thermocouples. Combining the longer tests with temperature-sensitive paint mapping was planned for 2024.")
aif(P, 2023, P6,
    "Engineering and technology: experimental aerothermodynamics - tailored-interface operation for extended test time in reflected shock tunnels",
    "Continuing project; 2023 phase January-December 2023 (test-time extension).",
    [PE, OO, "Saltfleet Ness aerothermal laboratory team"],
    ["By December 2022 coaxial thermocouples gave 12% heat-flux uncertainty and temperature-sensitive paint 15% on calibration models.",
     "Only 2.2 ms of each 3 ms test was steady enough for analysis.",
     "Tailored-interface operation is described in the literature, but the right driver gas mixture depends on each tunnel's geometry and operating conditions.",
     "Published tailored operation in comparable tunnels extended test times by factors of 1.5-2.5.",
     "Driver gas contamination of the test flow can arrive early and invalidate data; arrival times are hard to predict."],
    ["Steady test time of at least 5 ms (pressure within ±5%).",
     "Point heat-flux uncertainty at or below 10%.",
     "Contamination arrival after the usable test window.",
     "This would make longer, more accurate shock-tunnel measurements available for high-speed materials work."],
    [("Which driver gas mixture gives tailored conditions in this tunnel.", "The tailoring condition depends on real-gas effects and tunnel geometry; it had to be found experimentally."),
     ("Whether driver gas contamination will arrive within the extended window.", "Contamination timing depends on mixing at the interface and cannot be predicted reliably."),
     ("Whether longer tests reduce heat-flux uncertainty as expected.", "Other errors might dominate once test time increases.")],
    [("January 2023", "Calculated tailoring conditions for helium-argon and helium-nitrogen mixtures.", "Four candidate mixtures identified."),
     ("March 2023", "Tested first two mixtures.", "Steady time 4.1 ms and 5.0 ms."),
     ("May 2023", "Tested third mixture.", "Contamination arrived at 2.5 ms; mixture dropped."),
     ("July 2023", "Tested fourth mixture.", "Steady time 7 ms; pressure within ±5% over 5.5 ms."),
     ("September 2023", "Measured contamination arrival with a fast gas sampler.", "Contamination after 7.4 ms."),
     ("November 2023", "Heat-flux tests with extended test time.", "Uncertainty 9%.")],
    ["Steady test time extended to 7 ms; heat-flux uncertainty 9%.",
     "Open for 2024: full-surface heating maps on complex models with temperature-sensitive paint.",
     "R&D boundary: method development only.",
     "Tailoring condition documented."],
    "2023: use 'tailored interface', 'driver gas', 'test time'. Avoid 'GenAI', 'LLM'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2024, "In 2024 the shock-tunnel measurement project combined the extended 7 ms test time achieved in 2023 with temperature-sensitive paint to map heating across complex models. Complex shapes, such as compression ramps and fins, create local hot spots that point gauges miss. With longer tests, paint calibration at short exposures was the main uncertainty. The team developed an in-situ calibration using embedded coaxial thermocouples as reference points. Heating maps on a compression ramp and a fin model were within 9% of reference gauges and computations, meeting the 10% target. The maps revealed peak heating locations shifted by up to 12 mm from predictions. Measuring boundary-layer transition on rough, hot test articles was the next step for 2025.")
aif(P, 2024, P6,
    "Engineering and technology: experimental aerothermodynamics - in-situ calibrated temperature-sensitive paint for heat-flux mapping on complex models in shock tunnels",
    "Continuing project; 2024 phase January-December 2024 (full-surface heating maps).",
    [PE, OO, DE],
    ["By December 2023 tailored operation gave 7 ms of steady test time and point heat-flux uncertainty of 9%.",
     "Temperature-sensitive paint had 15% uncertainty in 2022, mainly from calibration at short exposures.",
     "Published paint measurements in shock tunnels reported uncertainties of 15-20% on complex shapes.",
     "Point gauges miss local peaks on compression ramps and fins.",
     "Peak heating data are needed to design thermal protection such as ARK-2021-001."],
    ["Heating maps within 10% of reference values on complex models.",
     "Spatial resolution of about 1 mm.",
     "Calibration that works without separate test runs.",
     "This would improve on published shock-tunnel mapping accuracy."],
    [("Whether embedded thermocouples can calibrate the paint in situ.", "Thermocouples and paint respond differently; matching them was unproven."),
     ("Whether paint accuracy holds at sharp features with steep gradients.", "Lateral heat conduction in the paint blurs gradients."),
     ("Whether measured peaks match predictions.", "Peak locations on complex models were uncertain in computations.")],
    [("January 2024", "Built compression ramp and fin models with embedded thermocouples.", "16 reference points per model."),
     ("March 2024", "In-situ calibration tests.", "Paint calibration ±6%."),
     ("May 2024", "Ramp heating maps.", "Within 9% of references."),
     ("July 2024", "Fin heating maps.", "Within 10%; blurring at the fin root."),
     ("September 2024", "Lateral-conduction correction.", "Fin root error to 8%."),
     ("November 2024", "Compared peaks with computation.", "Peaks shifted up to 12 mm from predictions.")],
    ["Heating maps met the 10% target on complex models.",
     "Open for 2025: transition and heating on rough, hot CMC articles.",
     "R&D boundary: method development only.",
     "Data shared with ARK-2023-004 for model training."],
    "2024: use 'temperature-sensitive paint', 'in-situ calibration', 'compression ramp'. Avoid 'agentic', 'LLM'; keep to the research context of reusable high-speed vehicles.")

ov(P, 2025, "The shock-tunnel measurement methods project was Arkwell's largest R&D project in 2025. Building on the 2024 heating maps, which were within 9% of reference values on complex models, the team extended the methods to measure where the boundary layer becomes turbulent, and the resulting heating, on CMC test articles from the leading-edge project (ARK-2021-001). These surfaces are rough and pre-heated, which changes transition and makes paint calibration harder. Transition locations were measured within ±8 mm, and heating within 11% of references. The results were compared with predictions from the physics-informed model (ARK-2023-004). A test campaign at an overseas high-enthalpy wind tunnel was excluded from the claim. The work continues into 2026.")
aif(P, 2025, P6,
    "Engineering and technology: experimental aerothermodynamics - boundary-layer transition and heating measurement on rough, heated CMC surfaces in shock tunnels",
    "Continuing project; 2025 phase January-December 2025 (transition measurement on CMC articles).",
    [PE, CA, OO],
    ["By December 2024 in-situ calibrated temperature-sensitive paint gave heating maps within 9% of references on complex models with 7 ms test times.",
     "Measured peak heating locations were up to 12 mm from predictions.",
     "CMC test articles from ARK-2021-001 have surface roughness of about 20 µm Ra and are pre-heated to simulate flight conditions.",
     "Published transition data for rough, hot ceramic surfaces in high-enthalpy flow are scarce; correlations disagree by up to a factor of two.",
     "Paint does not adhere reliably to hot ceramic surfaces."],
    ["Transition location measured within ±10 mm on CMC articles.",
     "Heating within 12% of references on rough, hot surfaces.",
     "A paint or alternative method that works on pre-heated ceramics.",
     "This would provide transition data for rough, hot surfaces not available publicly."],
    [("Whether paint can be applied and calibrated on pre-heated ceramics.", "Adhesion and luminescence change at temperature."),
     ("Whether transition can be detected reliably on rough surfaces.", "Roughness creates disturbed heating that can mask transition."),
     ("Whether measured transition agrees with physics-informed predictions.", "Model accuracy for rough surfaces was untested.")],
    [("January 2025", "Tested a high-temperature paint binder on CMC coupons.", "Adhesion to 250 °C pre-heat."),
     ("March 2025", "Built pre-heated CMC test articles with embedded thermocouples.", "4 articles ready."),
     ("May 2025", "Shock-tunnel tests.", "Transition detected; location within ±8 mm."),
     ("July 2025", "Heating comparison.", "Within 11% of references."),
     ("September 2025", "Compared with ARK-2023-004 predictions.", "Transition predicted within 15 mm in 3 of 4 cases."),
     ("November 2025", "Tests at higher roughness.", "Paint delamination on 1 article.")],
    ["Transition and heating measured on rough, hot CMC surfaces within targets.",
     "Paint durability at higher roughness and temperature remains open into 2026.",
     "A test campaign at an overseas high-enthalpy wind tunnel took place in 2025 but its costs are excluded from the claim because no qualifying exception applied.",
     "R&D boundary: method development only."],
    "2025: use 'boundary-layer transition', 'roughness', 'temperature-sensitive paint'. Avoid 'agentic'; keep to the research context of reusable high-speed vehicles.")

# ================= ARK-2022-001 seals =================
P = "ARK-2022-001"
ov(P, 2022, "This new project, part of the Sustainable Aviation Fuel compatibility programme, studies how fuel-system seals behave when aircraft switch to sustainable aviation fuels (SAF). Conventional jet fuel contains about 18% aromatic compounds, which make nitrile and fluorosilicone seals swell slightly and stay tight. Many synthetic fuels contain almost no aromatics, so seals can shrink and leak, especially if they swelled in conventional fuel first. Industry rules cover blends up to 50% SAF, which keep a minimum aromatic content, but not 100% SAF. In 2022 the team measured swell and shrinkage of 12 seal compounds in 8 fuels from 0% to 18% aromatics. Nitrile seals shrank 3.5% by volume when switched from conventional fuel to fuel with less than 1% aromatics.")
ov(P, 2023, "In 2023 the seal compatibility project built a predictive model. The 2022 tests had measured swell of 12 seal compounds in 8 fuels and found nitrile seals shrank 3.5% when switched to near-zero-aromatic fuel. The team fitted the data to a solubility-parameter model, which predicts swell from how chemically similar fuel and seal material are. For steady soaking the model predicted swell well. But when seals were switched back and forth between conventional fuel and SAF, the model failed, because plasticisers leach out of the seal over repeated cycles. Capturing this switching behaviour, which matters for airlines refuelling with different fuels, was the focus for 2024.")
aif(P, 2023, P7,
    "Chemistry: polymer and fuel chemistry - solubility-parameter prediction of elastomer seal swell in low- and zero-aromatic sustainable aviation fuels",
    "Continuing project; 2023 phase January-December 2023 (seal swell model).",
    [KI, CA, OO],
    ["In 2022 Arkwell measured volume swell of 12 elastomer seal compounds (nitrile, fluorosilicone, fluorocarbon) in 8 fuels from 0% to 18% aromatics.",
     "Nitrile seals shrank 3.5% by volume when switched from 18% aromatic conventional fuel to fuel with less than 1% aromatics; fluorosilicone shrank 1.2%.",
     "Industry specifications allowed SAF blends up to 50% with at least 8% aromatics; behaviour below that was largely empirical.",
     "Published studies showed aromatics drive nitrile swell, but no validated model predicted swell for arbitrary fuel compositions.",
     "Hansen solubility parameters had been applied to polymers in solvents but not validated for seal compounds in complex aviation fuels.",
     "Leakage risk depends on both shrinkage and loss of compression set."],
    ["Predict steady-state seal swell for any fuel composition within ±1% volume.",
     "Identify which fuel components drive swell beyond aromatics.",
     "A model usable for seal selection in fuel systems running on 100% SAF.",
     "A validated predictive model would advance published, largely empirical guidance."],
    [("Whether solubility parameters can represent complex fuel mixtures.", "Fuels contain hundreds of compounds; averaging may lose key effects."),
     ("Whether seal compound additives change the response.", "Plasticisers and fillers vary between seal suppliers."),
     ("Whether steady-state predictions extend to transient conditions.", "Swell kinetics may differ from equilibrium behaviour.")],
    [("January 2023", "Measured solubility parameters of 8 fuels by composition analysis.", "Parameters calculated from GC×GC composition data."),
     ("March 2023", "Fitted swell data to a Hansen-type model.", "R² 0.91 for steady soak."),
     ("May 2023", "Tested model on 4 new fuels.", "Prediction within ±0.8% volume."),
     ("July 2023", "Switching tests between conventional fuel and SAF.", "Prediction error up to 2.6% after 5 cycles."),
     ("September 2023", "Measured plasticiser loss after cycles.", "Up to 40% plasticiser extracted from nitrile."),
     ("November 2023", "Proposed extraction-kinetics extension.", "Model framework for 2024.")],
    ["Steady-state model met the ±1% target.",
     "The model fails for fuel-switching cycles because of plasticiser extraction; this is the 2024 work.",
     "R&D boundary: laboratory work only.",
     "Data and model documented."],
    "2023: use 'SAF', 'HEFA', 'aromatics', 'Hansen solubility parameters', 'net zero' context in moderation. Avoid 'GenAI' and 'LLM'.")

ov(P, 2024, "In 2024 the seal compatibility project solved the problem found in 2023, when the solubility-parameter model predicted steady swell well but failed when seals were switched repeatedly between conventional fuel and SAF. Measurements showed up to 40% of plasticiser was extracted from nitrile seals during switching, so they shrank more with each cycle. The team added plasticiser extraction kinetics to the model and measured swell-shrink hysteresis over repeated cycles. The extended model predicted volume change within ±0.6% over ten switching cycles. Rig tests on seals in fuel-system components linked predicted shrinkage to the onset of leakage. Validation and codifying the model for seal selection were planned for 2025.")
aif(P, 2024, P7,
    "Chemistry: polymer and fuel chemistry - plasticiser extraction kinetics and swell hysteresis in elastomer seals under alternating conventional and sustainable aviation fuels",
    "Continuing project; 2024 phase January-December 2024 (fuel-switching model).",
    [KI, CA, OO],
    ["By December 2023 Arkwell's solubility-parameter model predicted steady-state seal swell within ±0.8% (R² 0.91).",
     "Under fuel switching between conventional fuel and SAF, prediction errors reached 2.6% after 5 cycles.",
     "Up to 40% of the plasticiser in nitrile seals was extracted during switching.",
     "Published studies reported switching shrinkage qualitatively but gave no predictive model.",
     "Airlines will refuel with varying fuels for years during the transition to SAF, so switching behaviour matters."],
    ["Predict volume change within ±1% over 10 switching cycles.",
     "Link predicted shrinkage to leakage onset in seal components.",
     "Cover nitrile and fluorosilicone seals.",
     "A predictive model of switching behaviour would be new."],
    [("Whether extraction kinetics can be modelled simply enough for engineering use.", "Extraction depends on temperature, fuel and seal compound."),
     ("Whether volume change predicts leakage.", "Leakage also depends on compression set and gland design."),
     ("Whether the model generalises across seal suppliers.", "Compound formulations differ.")],
    [("January 2024", "Cycling tests on 6 compounds over 10 cycles.", "Hysteresis measured; nitrile shrinkage grew to 4.8%."),
     ("March 2024", "Measured extraction rates at 3 temperatures.", "Rates doubled per 15 °C."),
     ("May 2024", "Added extraction kinetics to model.", "Prediction within ±0.6% over 10 cycles."),
     ("July 2024", "Rig leakage tests on seal components.", "Leakage onset above 4% shrinkage."),
     ("September 2024", "Tested two other suppliers' compounds.", "Model within ±0.9%."),
     ("November 2024", "Planned validation on full components.", "3 components selected.")],
    ["Extended model met ±0.6% over 10 cycles and linked shrinkage to leakage.",
     "Open for 2025: validation on full fuel-system components and codifying for seal selection.",
     "R&D boundary: laboratory and rig work only.",
     "Model documented."],
    "2024: use 'SAF', 'plasticiser extraction', 'swell hysteresis'. Avoid 'agentic' and 'LLM'.")

ov(P, 2025, "2025 was the final year of the seal compatibility project. In 2024 the team extended its solubility-parameter model with plasticiser extraction kinetics, predicting seal volume change within ±0.6% over ten fuel-switching cycles and linking shrinkage above 4% to leakage. In 2025 the model was validated on three full fuel-system components, a pump, a valve and a coupling, run on alternating conventional fuel and 100% SAF. Predicted shrinkage matched measurements within ±0.7%, and the model correctly predicted which seal in the valve would leak first. R&D ended in September 2025 when the model was codified in the group's seal selection guidance. Qualification of seal materials for specific products is excluded from the claim.")
aif(P, 2025, P7,
    "Chemistry: polymer and fuel chemistry - validation of predictive elastomer seal models in fuel-system components on 100% sustainable aviation fuel",
    "Continuing project; final phase January-September 2025. R&D ended September 2025.",
    [KI, CA, OO],
    ["By December 2024 Arkwell's model predicted seal volume change within ±0.6% over 10 switching cycles.",
     "Rig tests linked shrinkage above 4% to leakage onset.",
     "Generalisation to other suppliers' compounds was within ±0.9%.",
     "The model had not been validated in full components where gland design, pressure and temperature vary.",
     "Industry guidance for 100% SAF in fuel systems remained under development in 2025."],
    ["Prediction within ±1% in full components.",
     "Correct prediction of which seals leak first.",
     "Codified model for seal selection.",
     "Validated component-level prediction would be new."],
    [("Whether component conditions change seal behaviour beyond the model.", "Pressure and temperature cycles in components were not in coupon tests."),
     ("Whether the model can rank leakage risk between seals in one component.", "Gland geometry affects leakage."),
     ("Whether 100% SAF behaves like near-zero-aromatic test fuels.", "Real SAFs contain different trace compounds.")],
    [("January 2025", "Set up rigs for pump, valve and coupling.", "Rigs running."),
     ("March 2025", "Alternating fuel tests (10 cycles).", "Prediction within ±0.7%."),
     ("May 2025", "Leakage ranking test on the valve.", "First leak occurred at the predicted seal."),
     ("July 2025", "Tests with two commercial 100% SAFs.", "Within ±0.8%."),
     ("September 2025", "Technical-close gate review.", "Targets met; model codified.")],
    ["All targets met; prediction within ±0.7% in components.",
     "R&D ended in September 2025; seal qualification for specific products is excluded.",
     "Model codified in group seal-selection guidance.",
     "No open uncertainties remain."],
    "2025: use 'SAF', '100% SAF', 'technical close'. Avoid 'agentic' and 'LLM'.")

# ================= ARK-2022-002 thermal stability =================
P = "ARK-2022-002"
ov(P, 2022, "This project studies deposit formation when sustainable aviation fuels are used to cool aircraft systems. In high-heat-load fuel systems, fuel absorbs heat from engine oil and electronics before burning, and wall temperatures can exceed 200 °C. Hot fuel oxidises and forms deposits that clog heat exchangers and nozzles. Thermal-stability data exist mainly for conventional fuel, and synthetic fuels were generally expected to be more stable. In 2022 the team ran hot-surface tests at wall temperatures from 200 to 340 °C on conventional fuel and three SAFs. Some HEFA fuel batches, made from hydroprocessed fats and oils, formed more deposit than conventional fuel above 260 °C, contrary to expectation. Understanding why was the focus for 2023.")
ov(P, 2023, "In 2023 the SAF thermal-stability project investigated why some HEFA fuel batches formed more deposit than conventional fuel above 260 °C in 2022 tests. Surface analysis of deposits, combined with fuel composition measurements, pointed to an oxidation pathway driven by dissolved oxygen and trace copper, which conventional fuel resists because its aromatic and sulphur compounds act as natural antioxidants. HEFA fuels lack these compounds. Batches with higher trace copper formed up to three times more deposit. The team ran tests varying dissolved oxygen, metal content and wall temperature to separate their effects. Building a predictive model of deposition rate was planned for 2024.")
ov(P, 2024, "In 2024 the SAF thermal-stability project built a predictive model of deposit formation. The 2023 work had identified an oxidation pathway in HEFA fuels driven by dissolved oxygen and trace copper. The team combined bench test data on composition, dissolved oxygen and wall temperature into a model predicting deposition rate. On bench data the model achieved R² of 0.84. It predicted that deoxygenating fuel or limiting copper exposure would cut deposits by more than half, which bench tests confirmed. The open question was whether bench predictions would hold in a full-scale fuel system, with real flow, heat exchangers and longer residence times. Validation on a full-scale rig was planned for 2025.")
ov(P, 2025, "In 2025 the SAF thermal-stability project validated its 2024 deposition model on a full-scale fuel-system rig. The rig recirculates fuel through a fuel-cooled oil heat exchanger at representative flows and wall temperatures. Three fuels were tested for 200 hours each: conventional fuel, a HEFA SAF and a synthetic fuel from another production route. Predicted deposit rates were within 25% of measurements for two fuels, but the model overpredicted deposits in the third by 45%. Analysis suggested that a trace compound in that fuel slows oxidation. The model was extended with an inhibitor term, and further validation continues into 2026.")
aif(P, 2025, P7,
    "Chemistry: fuel chemistry and thermal engineering - validation of oxidative deposition models for sustainable aviation fuels in high-heat-load fuel systems",
    "Continuing project; 2025 phase January-December 2025 (full-scale rig validation).",
    [KI, OO, "Brackenford fuel-systems rig team"],
    ["In 2022 some HEFA fuel batches formed more deposit than conventional fuel above 260 °C wall temperature.",
     "In 2023 deposits were linked to an oxidation pathway driven by dissolved oxygen and trace copper, without the natural antioxidants in conventional fuel.",
     "In 2024 Arkwell's bench model predicted deposition rate with R² of 0.84 and showed deoxygenation cuts deposits by more than half.",
     "Bench tests use small heated tubes; full fuel systems have longer residence times, recirculation and heat exchangers.",
     "Published thermal-stability models were mainly developed for conventional fuels and standard test methods."],
    ["Predicted deposition within 30% of rig measurements for three fuels.",
     "Identification of fuel properties that the model misses.",
     "A model suitable for designing fuel-cooled heat exchangers for SAF.",
     "Validated full-scale prediction for SAF would be new."],
    [("Whether bench-derived kinetics apply to full-scale systems.", "Flow, residence time and surface differences can change deposition."),
     ("Whether different SAF production routes behave alike.", "Trace compounds differ between routes."),
     ("Whether recirculation changes fuel chemistry over time.", "Repeated heating may deplete or create reactive species.")],
    [("January 2025", "Commissioned full-scale fuel-system rig.", "200 h test schedule set."),
     ("March 2025", "Conventional fuel test.", "Prediction within 18%."),
     ("May 2025", "HEFA SAF test.", "Prediction within 24%."),
     ("August 2025", "Second SAF test.", "Model overpredicted deposits by 45%."),
     ("October 2025", "Composition analysis of second SAF.", "Trace phenolic compound identified."),
     ("December 2025", "Added inhibitor term.", "Prediction within 20% for all three fuels (retrospective).")],
    ["Model validated for two fuels; third required an inhibitor term.",
     "Prospective validation of the extended model continues into 2026.",
     "R&D boundary: rig testing only; no production.",
     "Rig data documented."],
    "2025: use 'SAF', 'HEFA', 'thermal stability', 'deposition'. Avoid 'agentic' and 'LLM'.")

# ================= ARK-2022-003 gauging =================
P = "ARK-2022-003"
ov(P, 2023, "This project addresses fuel quantity gauging for sustainable aviation fuels. Aircraft measure fuel with capacitance probes, which depend on the fuel's dielectric constant. Gauges are calibrated for conventional fuel, but SAF blends have different dielectric properties and density, so gauges can misread by up to 3%. In 2022 the team measured dielectric properties of SAF blends and confirmed errors of 2-3%. In 2023 they developed in-situ dielectric compensation, using an in-tank reference cell that continuously measures the fuel's permittivity and corrects the reading. Tests across blends showed errors falling to about 1.4%. The remaining error came from temperature effects on the reference cell, which were addressed in 2024.")
ov(P, 2024, "2024 was the final year of the SAF fuel gauging project. In 2023 an in-tank reference cell measuring fuel permittivity had reduced gauging errors for SAF blends from up to 3% to about 1.4%. The remaining error came from temperature effects on the reference cell. The team added temperature compensation using a second sensor and a correction model fitted across the full operating temperature range. Tests across five fuel blends from conventional fuel to 100% SAF, and from -40 to +50 °C, showed gauging within 1% accuracy. R&D ended in May 2024 when the target was met. Product integration of the compensated gauge is excluded from the claim.")

# ================= ARK-2022-005 SBLI =================
P = "ARK-2022-005"
ov(P, 2022, "This project measures and models heating where shock waves meet the boundary layer on control surfaces of high-speed vehicles, for example at a flap hinge or fin root. These shock-boundary-layer interactions produce intense local heating that thermal protection must withstand. Published correlations for peak heating disagree by up to 50%, so designers add large margins. In 2022 the team at Saltfleet Ness ran shock-tunnel tests on compression ramp models at several angles, using the coaxial thermocouples developed in ARK-2021-002. Peak heating at the reattachment point was measured with 12% uncertainty. Results fell between existing correlations. Separating the effects of wall temperature and boundary-layer transition on peak heating was planned for 2023.")
ov(P, 2023, "In 2023 the shock-boundary-layer interaction project separated the effects of wall temperature and boundary-layer transition on peak heating. In 2022 measured peak heating on compression ramps fell between published correlations, which disagree by up to 50%. The team used heated models, raising wall temperature in the shock tunnel, and tripped the boundary layer to control transition. Raising the wall temperature reduced peak heating by about 15% at fixed conditions. Transition upstream of the interaction raised peak heating by up to 40%. The extended 7 ms test times from ARK-2021-002 reduced measurement uncertainty to 9%. These separated effects formed the basis for a heating model built in 2024.")
ov(P, 2024, "In 2024 the shock-boundary-layer interaction project built a model of peak heating using the 2023 data, which had separated the effects of wall temperature and boundary-layer transition. The model combines a correlation for the interaction's strength with terms for wall temperature and transition state. Compared with the 2022 and 2023 test data, it predicted peak heating within 12%, against 50% scatter between published correlations. New heating maps from temperature-sensitive paint, developed in ARK-2021-002, confirmed peak locations within 5 mm. The model had only been tested on smooth metal models, so validation on rough, hot CMC test articles was planned for 2025.")
aif(P, 2025, P6,
    "Engineering and technology: aerothermodynamics - peak heating in shock-boundary-layer interactions on rough, heated ceramic matrix composite surfaces",
    "Continuing project; 2025 phase January-December 2025 (validation on CMC test articles).",
    [PE, CA, OO],
    ["Published correlations for peak heating in shock-boundary-layer interactions disagree by up to 50%.",
     "Arkwell's 2023 tests showed raising wall temperature reduced peak heating by about 15%, and upstream transition raised it by up to 40%.",
     "In 2024 Arkwell's model predicted peak heating within 12% on smooth metal models.",
     "CMC surfaces (about 20 µm Ra roughness) and pre-heated walls had not been tested.",
     "Roughness can trigger transition and change interaction size."],
    ["Peak heating predicted within 15% on rough, hot CMC articles.",
     "Peak location within 5 mm.",
     "Understanding of roughness effects on the interaction.",
     "Validated heating prediction for rough, hot surfaces would be new."],
    [("Whether the model holds on rough surfaces.", "Roughness effects on interaction size were not in the model."),
     ("Whether pre-heated ceramic walls behave like heated metal walls.", "Thermal response differs."),
     ("Whether measurement methods work on CMC surfaces.", "Gauges and paint behave differently on ceramics.")],
    [("January 2025", "Made CMC compression ramps with embedded thermocouples.", "3 ramp angles."),
     ("March 2025", "Shock-tunnel tests at 250 °C pre-heat.", "Peak heating within 18% of model."),
     ("May 2025", "Added roughness-dependent transition term.", "Within 13%."),
     ("July 2025", "Paint mapping on CMC ramps.", "Peak location within 4 mm."),
     ("September 2025", "Higher-angle ramps.", "Within 16% at the steepest angle."),
     ("November 2025", "Analysis of steep-angle discrepancy.", "Separation size underpredicted.")],
    ["Model met 15% target at two of three ramp angles.",
     "Steep-angle separation remains open into 2026.",
     "R&D boundary: test articles and analysis only.",
     "All tests run in the UK."],
    "2025: use 'shock-boundary-layer interaction', 'peak heating', 'roughness'. Avoid 'agentic'; keep to the research context of reusable high-speed vehicles.")
ov(P, 2025, "In 2025 the shock-boundary-layer interaction project tested its 2024 peak-heating model on rough, pre-heated ceramic matrix composite compression ramps rather than smooth metal models. Initially the model predicted peak heating within 18%, outside the 15% target, because surface roughness triggered earlier transition. Adding a roughness-dependent transition term brought predictions within 13% at two of three ramp angles. Temperature-sensitive paint maps located peak heating within 4 mm. At the steepest ramp angle the error was 16%, because the model underestimated the size of the separated flow region. Improving prediction of separation size at steep angles continues into 2026. The work supports thermal-protection design for reusable high-speed vehicles.")

# ================= ARK-2022-008 RF-transparent windows =================
P = "ARK-2022-008"
ov(P, 2023, "This project develops ceramic windows that remain transparent to radio frequencies at 1,200 °C, so antennas and sensors on high-speed vehicles can operate through hot surfaces. Fused silica, the standard material, softens and its dielectric properties drift at these temperatures, distorting signals. In 2022 the team screened candidate ceramics and selected silicon nitride composites. In 2023 they measured dielectric constant and loss from room temperature to 1,200 °C using a resonant cavity in a furnace. One silicon nitride composite kept its dielectric constant within 4% of room-temperature value and showed low loss, while two others had loss rising sharply above 900 °C. Making sub-scale windows from the best composite was planned for 2024.")
ov(P, 2024, "In 2024 the RF-transparent ceramic window project made sub-scale windows from the silicon nitride composite selected in 2023, which kept its dielectric constant within 4% up to 1,200 °C. The team used a pressureless sintering route, which avoids expensive hot pressing but tends to leave porosity. First windows had 6% porosity, which reduced strength. Adjusting sintering additives and temperature reduced porosity to 2%. Windows 150 mm across were made with flatness suitable for antenna use. Thermal-shock tests showed no cracking when heated rapidly to 1,200 °C. The final step, arc-jet testing with RF transmission measured while the window is hot, was planned for 2025.")
ov(P, 2025, "In 2025 the RF-transparent ceramic window project tested its 2024 sub-scale silicon nitride windows in the arc-jet at Saltfleet Ness, measuring RF transmission while the window was held at 1,200 °C. This required a new set-up with antennas either side of the window and cooled cabling. Transmission loss was 0.6 dB at 1,200 °C, compared with 0.3 dB at room temperature, within the 1 dB target. One window showed surface erosion at the leading edge after three cycles. Attachment of the windows to metal structure was linked with the hot-structure joints project (ARK-2025-002). Erosion resistance and attachment are open questions continuing into 2026.")

# ================= ARK-2023-004 PINN =================
P = "ARK-2023-004"
ov(P, 2024, "This project, part of the digital twin and model-based engineering programme, develops physics-informed neural networks that predict surface heating on high-speed vehicles within 10% of full computational fluid dynamics, but in milliseconds rather than hours. Such fast models would let designers explore many shapes quickly. In 2023 the team found standard physics-informed networks failed near shock waves, where flow properties change abruptly. In 2024 they tested domain decomposition, which splits the flow into regions with separate networks, and adaptive sampling, which concentrates training points near shocks. Errors near shock interactions fell from about 35% to 12%. Data from the shock-tunnel measurements (ARK-2021-002) were used for validation. Extending the model to boundary-layer transition was planned for 2025.")
ov(P, 2025, "In 2025 the physics-informed heating prediction project extended its 2024 model, which predicted heating within 12% near shock interactions using domain decomposition and adaptive sampling. The new aim was to include boundary-layer transition, which can double local heating. The team added a transition indicator learned from shock-tunnel data in ARK-2021-002 and constrained it with stability-theory relations. On test cases, heating errors were within 11% overall, and transition location was predicted within 15 mm in three of four cases compared with shock-tunnel measurements on CMC articles. The model runs in about 50 milliseconds per case. Transition on rough surfaces remains the main open question, continuing into 2026.")

# ================= ARK-2024-002 heat exchanger =================
P = "ARK-2024-002"
ov(P, 2024, "This new project develops an additively manufactured nickel-alloy heat exchanger with sub-millimetre channels for cooling very hot air in high-speed propulsion research. Conventional brazed tube heat exchangers are too heavy, and very small additively manufactured channels have not been shown to stay open or resist thermal fatigue. In 2024 the team at Brackenford built coupons with channels from 0.4 to 0.8 mm using laser powder bed fusion. Powder removal was the first problem: 30% of 0.4 mm channels were blocked. Thermal-cycling tests from room temperature to 800 °C caused cracks at channel junctions after 400 cycles in some designs. Channel clearance and junction design were the focus for 2025.")
ov(P, 2025, "In 2025 the additively manufactured heat exchanger project addressed the problems found in 2024, when 30% of the smallest channels were blocked by powder and junction cracks appeared after 400 thermal cycles. The team changed build orientation and used vibration-assisted powder removal, reducing blocked channels to 3%. Junctions were redesigned with smoother transitions. A sub-scale heat exchanger core passed 1,500 thermal cycles to 800 °C without cracking. Heat transfer matched predictions within 8%, though pressure drop was 15% higher than predicted because of surface roughness. Reducing pressure drop and longer endurance testing continue into 2026. The project draws on Arkwell's earlier additive manufacturing programme.")

# ================= ARK-2025-002 hot-structure joints =================
P = "ARK-2025-002"
ov(P, 2025, "This new project develops joints between ceramic matrix composite leading edges and the metal structure behind them that survive a large mismatch in thermal expansion at 1,200 °C. Metal expands several times more than CMC when heated, so bolted and brazed joints crack or loosen within a few thermal cycles. The problem appeared in 2025 full-scale tests of CMC leading edges (ARK-2021-001), where one article delaminated near its attachment. The team compared compliant interlayer joints, which use a flexible material to absorb mismatch, with sliding joints that let parts move. In thermal-cycling tests, a sliding joint with a ceramic-coated pin survived 50 cycles without loosening, while compliant interlayers degraded after 20. Arc-jet testing continues into 2026.")

save("E")
