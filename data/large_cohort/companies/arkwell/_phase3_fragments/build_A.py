import json
from pathlib import Path

OUT = Path(__file__).with_name("A.json")
D = {}

def C(date, activity, result):
    return {"date": date, "activity": activity, "result": result}

def U(u, w):
    return {"uncertainty": u, "why_not_readily_deducible": w}

RAG = "Dr Meenakshi Raghavan, Head of Composites Technology, PhD Polymer Composites, CEng FIMMM (competent professional)"
FER = "Dr Luca Ferrante, Principal Structures Engineer (fatigue and damage tolerance), PhD Fatigue of Aerospace Structures, CEng MRAeS (competent professional)"
WHI = "Dr Eleanor Whitcombe, Chief Technology Officer, PhD Aeronautical Engineering, CEng FREng FRAeS (competent professional; gate reviewer)"
SOB = "Dr Jakub Sobczak, Additive Manufacturing Lead, PhD Physical Metallurgy, CEng MIMMM (competent professional)"
SOB2 = "Dr Jakub Sobczak, Head of Advanced Manufacturing, PhD Physical Metallurgy, CEng MIMMM (competent professional)"
CAL = "Dr Ingrid Calloway, Chief Engineer, Materials and Processes, PhD Ceramic Materials, CEng FIMMM (competent professional; technical reviewer)"
OYE = "Dr Marcus Oyelaran, Chief Engineer, Gas-Turbine and Auxiliary Propulsion, PhD Combustion Engineering, CEng FIMechE (competent professional)"
DES = "Dr Nikhil Desai, Head of Data Science and Machine Learning, PhD Machine Learning (competent professional)"

P01 = "ARK-P01 Thermoplastic and advanced composite aerostructures: the civil aerostructures programme at Thornmere replacing autoclave-cured thermoset structure with welded thermoplastic structure at narrow-body build rates"
P02 = "ARK-P02 Additive manufacturing for flight hardware: the group programme at the Brackenford Advanced Manufacturing Centre establishing the metallurgy, monitoring and qualification knowledge to fly additively manufactured parts"

ERA_1617 = ("Use 2016-17 terms: laser-assisted tape placement (LATP), in-situ consolidation, PEEK/LM-PAEK, automated fibre placement (AFP), "
            "out-of-autoclave, ultrasonic C-scan, X-ray CT, hot isostatic pressing (HIP), laser powder bed fusion (LPBF), selective laser melting. "
            "Avoid anachronisms: no 'digital twin', 'machine learning'/'AI', 'Industry 4.0 platform', 'cloud', 'generative design' claims, and no mention of the 2019 demerger.")
ERA_18 = ("Use 2018 terms: LPBF, in-situ process monitoring, melt-pool photodiode, coaxial high-speed camera, X-ray CT, supervised classifiers (random forest, support vector machine), "
          "thermoplastic welding, C-scan, compression-after-impact. Avoid: deep learning hype, transformers, 'AI-powered', 'digital thread platform', cloud services. "
          "The demerger was announced in March 2018 but had not happened; refer only to the planned transfer of the civil programme.")
ERA_1921 = ("Use 2019-21 terms: LPBF, gamma-prime superalloys, HIP, grain-structure control, creep rupture testing, combustor rig, X-ray CT, process monitoring, "
            "design and qualification standard. Avoid: 'digital twin' as a buzzword, transformers, large language models, generative AI, 'agentic'.")

# ------------------------------------------------------------------ ARK-2016-001
D["ARK-2016-001|2016"] = {
 "overview": ("Arkwell's largest composites workstream in 2016 sets out to make a 12 m narrow-body wing skin from carbon fibre reinforced thermoplastic tape "
  "without an autoclave. The approach is laser-assisted tape placement with in-situ consolidation: the tape is melted by a diode laser at the nip point and "
  "consolidated under the compaction roller as it is laid. Published in-situ results leave around 4% voids against the 1% benchmark for autoclave-cured "
  "laminates, and lay-up rates fall well short of production needs. The target is under 1.5% voids at 40 kg/h. During 2016 the Thornmere team ran a "
  "design-of-experiments programme on laser power, nip-point temperature, compaction force and lay-up speed on flat coupons. By December they had reached "
  "2.1% voids at 25 kg/h on 4 mm coupons, but voids rose to 3.6% at 40 kg/h. Thick 18 mm laminates showed a 14-point variation in crystallinity through "
  "the thickness. That gradient became the focus for 2017."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - in-situ consolidation of carbon fibre reinforced thermoplastic (PAEK-family) tape by laser-assisted tape placement",
  "dates": "Project started January 2016; this period January-December 2016 (coupon-scale process development phase). Continues in 2017.",
  "people": [RAG, FER, WHI],
  "baseline_facts": [
   "Primary wing skins on narrow-body aircraft are made from toughened epoxy prepreg cured in autoclaves at about 180 °C and 7 bar; this is the accepted route for laminates with void content at or below 1%.",
   "Thermoplastic composites (PEEK and the lower-melt PAEK grades) offer weldability, toughness and no cure cycle, but must be melted at about 340-400 °C and consolidated under pressure.",
   "Laser-assisted tape placement with in-situ consolidation was published at research scale (university and research-centre papers 2012-2015), with void contents typically 2-5% and interlaminar shear strength 70-85% of autoclave-consolidated laminates.",
   "Published in-situ lay-up rates were around 10-15 kg/h; narrow-body build rates require about 40 kg/h per head to make thermoplastic skins competitive.",
   "The relationship between laser power, nip-point temperature, compaction force, speed and residual voids was not described by any published process model at speeds above 15 kg/h; heat transfer at the nip point is dominated by contact time, which shortens with speed.",
   "Crystallinity of PAEK-family polymers depends on cooling rate; with no autoclave cool-down, thick laminates were expected to show crystallinity gradients, but no data existed for 18 mm sections laid in situ.",
   "Arkwell had no previous thermoplastic in-situ experience; the starting point for the project was the published literature and supplier data for the tape."
  ],
  "advance_facts": [
   "Consolidate PAEK-family tape in situ to under 1.5% void content at 40 kg/h, about three times the best published in-situ rates at comparable quality.",
   "Achieve interlaminar shear strength of at least 95% of autoclave-consolidated reference laminates without any post-consolidation step.",
   "Establish a validated process window (laser power, nip temperature, compaction force, speed) that holds quality across tape batches and laminate thicknesses up to 18 mm.",
   "If achieved, this removes the autoclave from primary-structure manufacture, a capability not publicly demonstrated for wing-skin thicknesses at any rate."
  ],
  "uncertainties": [
   U("Whether sufficient intimate contact and polymer healing can occur in the shortened contact time at 40 kg/h to close voids to below 1.5%.",
     "Published healing and intimate-contact models were validated only at low speeds; extrapolating them to three times the rate gave predictions that disagreed by a factor of two, so the outcome could only be found by experiment."),
   U("Whether a single laser power and nip-temperature setting can avoid both under-melting (voids) and polymer degradation (above about 450 °C) across the whole laydown speed range.",
     "The nip-point temperature field depends on laser incidence angle, tape surface reflectivity and roller shadowing, which interact in ways not captured by available thermal models."),
   U("How crystallinity develops through the thickness of laminates up to 18 mm when each ply is reheated by subsequent passes rather than cooled once in an autoclave.",
     "Repeated reheating can both raise and destroy crystallinity in underlying plies; no published study had measured this for thick in-situ laminates."),
   U("Whether consolidation quality can be held across tape batches whose resin content and surface flatness vary within the supplier specification.",
     "Tape variability effects on in-situ consolidation had not been published; small thickness variations change local compaction pressure under a rigid roller.")
  ],
  "work_chronology": [
   C("January 2016", "Literature and supplier data review; definition of quality metrics (void content by CT and acid digestion, ILSS, crystallinity by DSC).",
     "Target set: under 1.5% voids at 40 kg/h; baseline coupons from a research-scale head gave 4.2% voids at 12 kg/h."),
   C("March 2016", "Commissioning of a 6 kW diode laser head on the Thornmere robotic cell; thermal camera at the nip point.",
     "Nip-point temperature scatter measured at ±22 °C at 25 kg/h owing to roller shadowing."),
   C("April-June 2016", "Design of experiments: 54 flat 4 mm coupons varying laser power, incidence angle, compaction force and speed.",
     "Best setting 2.6% voids at 25 kg/h; laser incidence angle identified as the dominant factor after speed."),
   C("July 2016", "Conformable silicone-faced roller trial to raise intimate contact.",
     "Voids fell to 2.1% at 25 kg/h; roller face degraded after 40 m of lay-up, so a cooled roller design was started."),
   C("September 2016", "Speed ramp trials 25 to 40 kg/h with laser power compensation.",
     "At 40 kg/h voids rose to 3.6% and ILSS fell to 78% of autoclave reference; degradation marks seen above 460 °C."),
   C("October-November 2016", "Thick laminate trials: three 18 mm laminates laid at 25 kg/h; DSC sectioning through thickness.",
     "Crystallinity varied from 18% near the tool to 32% at mid-thickness: a 14-point gradient against a target of 5 points."),
   C("December 2016", "Gate review of results with Dr Whitcombe.",
     "Process window at 25 kg/h confirmed (2.1% voids, ILSS 85%); rate and crystallinity gradient carried forward as the 2017 questions.")
  ],
  "outcome_and_boundary": [
   "Achieved 2.1% voids and 85% ILSS at 25 kg/h on 4 mm coupons: better than the published baseline but short of the 1.5% at 40 kg/h target.",
   "Found that at 40 kg/h voids rise to 3.6%, and that 18 mm laminates show a 14-point crystallinity gradient through the thickness; both remain open for 2017.",
   "All work was laboratory coupon development on the Thornmere robotic cell; no production tooling or parts for sale were made.",
   "Supplier tape qualification and procurement activity are excluded from the project."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-001|2017"] = {
 "overview": ("In its second year the thermoplastic wing-skin workstream builds on 2016's coupon results (2.1% voids at 25 kg/h, but 3.6% at 40 kg/h and a "
  "14-point crystallinity gradient in 18 mm laminates). The 2017 question is how to keep crystallinity uniform through thick laminates while raising "
  "lay-up rate. The team trialled laser power profiles that vary along and across the tape, a tape pre-heater, and a tool heated to 200 °C so that "
  "previously laid plies cool more slowly. It also completed a cooled conformable roller. By December voids were 1.4% at 34 kg/h and 1.9% at 40 kg/h. "
  "Crystallinity through 18 mm was held within 6 points, just short of the 5-point target, and ILSS reached 93% of the autoclave reference. This is "
  "the largest project in the 2017 claim. Remaining work on tapered sections and a full demonstrator was planned for 2018."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - crystallinity control and void reduction in thick in-situ consolidated thermoplastic laminates",
  "dates": "Project started January 2016; this period January-December 2017 (thick-laminate and rate phase). Continues in 2018.",
  "people": [RAG, FER, WHI],
  "baseline_facts": [
   "At the end of 2016 Arkwell's laser-assisted tape placement achieved 2.1% void content and 85% of autoclave interlaminar shear strength (ILSS) at 25 kg/h on 4 mm coupons.",
   "At 40 kg/h the 2016 process gave 3.6% voids and 78% ILSS, with polymer degradation marks where nip temperature exceeded 460 °C.",
   "18 mm laminates laid in 2016 showed crystallinity from 18% near the tool to 32% at mid-thickness, a 14-point gradient; the target is no more than 5 points.",
   "Published in-situ consolidation work (to early 2017) reported void contents of 2-5% and did not address thick laminates or crystallinity gradients from repeated reheating.",
   "Heated tooling is used in thermoplastic stamp forming, but its effect on crystallinity in multi-pass in-situ lay-up had not been reported.",
   "The 2016 silicone-faced roller improved contact but degraded after about 40 m of lay-up."
  ],
  "advance_facts": [
   "Hold through-thickness crystallinity within 5 points in 18 mm in-situ laminates, which had not been shown publicly for any thickness above about 6 mm.",
   "Reduce void content to 1.5% or below while raising lay-up rate from 25 kg/h towards 40 kg/h.",
   "Reach at least 95% of autoclave ILSS without post-consolidation.",
   "Produce a process window that can be applied to tapered skins in 2018."
  ],
  "uncertainties": [
   U("Whether heated tooling and slower cooling can raise crystallinity in tool-side plies without over-crystallising or degrading plies that are reheated many times.",
     "Each ply sees 20-120 reheat cycles in an 18 mm laminate; the combined effect on crystal growth and melting is non-linear and had not been measured."),
   U("Whether laser power profiling can deliver enough heat at 40 kg/h without exceeding the 450 °C degradation threshold at the tape surface.",
     "Faster speeds need more energy in less time, steepening surface temperature gradients; the trade-off could only be found by trial."),
   U("Whether a cooled conformable roller can maintain compaction pressure distribution over long runs at 400 °C contact temperatures.",
     "No commercially available roller material combined the needed conformability with temperature resistance; durability was unknown."),
   U("Whether void reduction and crystallinity control conflict, since slower cooling that aids crystallinity may allow void growth from trapped volatiles.",
     "The interaction between void closure kinetics and crystallisation kinetics in PAEK-family polymers under in-situ conditions was not described in the literature.")
  ],
  "work_chronology": [
   C("February 2017", "Heated tool trials at 150, 200 and 250 °C with 18 mm laminates laid at 25 kg/h.",
     "200 °C tool reduced gradient from 14 to 9 points; 250 °C caused tool-side ply distortion and was rejected."),
   C("March-April 2017", "Laser power profiling across the tape width and along the lay-up path.",
     "Peak surface temperature held below 445 °C at 34 kg/h; voids 1.7%."),
   C("May 2017", "Cooled conformable roller (metal-elastomer laminate) built and run for 300 m of lay-up.",
     "Compaction pressure scatter fell from ±30% to ±12%; no degradation after 300 m."),
   C("June-July 2017", "Tape pre-heater added to raise incoming tape temperature to 250 °C.",
     "Voids 1.4% at 34 kg/h; ILSS 93% of autoclave reference."),
   C("August 2017", "Speed trials to 40 kg/h with full combination of measures.",
     "1.9% voids and 90% ILSS at 40 kg/h: still above the 1.5% target."),
   C("September-October 2017", "Thick laminate trials with combined measures and in-process interlayer heating.",
     "Through-thickness crystallinity range reduced to 6 points (27-33%), just short of the 5-point target."),
   C("December 2017", "Gate review.",
     "Process window confirmed at 34 kg/h; 40 kg/h and tapered sections carried forward to 2018.")
  ],
  "outcome_and_boundary": [
   "Reached 1.4% voids at 34 kg/h and 93% ILSS; 40 kg/h gives 1.9% voids.",
   "Reduced through-thickness crystallinity gradient from 14 to 6 points in 18 mm laminates.",
   "Open for 2018: behaviour at ply drops and pad-ups on tapered sections, residual stress and warpage at demonstrator scale.",
   "Work remained in development; no production or customer parts were made. Tooling procurement is excluded."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-001|2018"] = {
 "overview": ("The final year of the thermoplastic wing-skin workstream at Arkwell scales the 2017 process window (1.4% voids at 34 kg/h, crystallinity within "
  "6 points through 18 mm) to a 6 m skin demonstrator with representative ply drops and pad-ups. The open question was residual stress and warpage on "
  "tapered sections, where thickness changes alter local cooling and crystallinity. The first demonstrator, laid in April 2018, warped by 4.2 mm over 6 m "
  "against a 1.5 mm tolerance, and showed 1.8% voids at ply drops. The team introduced local compaction at ply drops, re-sequenced the lay-up to balance "
  "residual stress, and added zoned tool heating. The third demonstrator, in October, warped 1.2 mm with 1.3% average voids at 38 kg/h. In March 2018 "
  "Arkwell announced it would demerge the civil aerostructures business, and the programme passed to the hive-down subsidiary on 1 January 2019."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - residual stress and warpage control in large tapered in-situ consolidated thermoplastic skins",
  "dates": "Project started January 2016; this period January-December 2018 (demonstrator phase). Final year at Arkwell: programme transferred to the hive-down subsidiary on 1 January 2019.",
  "people": [RAG, FER, WHI],
  "baseline_facts": [
   "At the end of 2017 Arkwell's laser-assisted tape placement reached 1.4% voids and 93% of autoclave ILSS at 34 kg/h on flat laminates, and 1.9% voids at 40 kg/h.",
   "Through-thickness crystallinity in 18 mm flat laminates was held within 6 points (27-33%) using a 200 °C heated tool, power profiling and tape pre-heating.",
   "All 2016-17 results came from flat, uniform-thickness laminates no larger than 1.2 x 0.8 m.",
   "Wing skins taper from about 18 mm at the root to 4 mm at the tip with ply drops and local pad-ups; thickness changes alter cooling rate and therefore crystallinity and residual stress.",
   "Published work on thermoplastic in-situ laminates (to 2018) reported warpage on flat panels up to 1 m; no data existed for tapered skins at multi-metre scale.",
   "Autoclave-cured thermoset skins of this size are routinely held within 1.5 mm flatness over 6 m; this is the tolerance a thermoplastic skin must meet to assemble without shimming."
  ],
  "advance_facts": [
   "Demonstrate a 6 m tapered thermoplastic skin, consolidated in situ, within 1.5 mm warpage tolerance.",
   "Keep void content at or below 1.5% at ply drops and pad-ups, not only on uniform laminate.",
   "Raise lay-up rate to at least 38 kg/h on the demonstrator while holding quality.",
   "Establish design rules linking lay-up sequence, local heating and warpage that can be used for full 12 m skins."
  ],
  "uncertainties": [
   U("Whether warpage of a tapered in-situ skin can be predicted and controlled to 1.5 mm over 6 m.",
     "Residual stress in in-situ laminates builds ply by ply with varying crystallinity; available thermo-mechanical models assumed uniform cooling and over-predicted flatness."),
   U("Whether voids at ply drops can be held at the flat-laminate level, given the roller bridges the step and loses contact.",
     "Compaction at a ply drop depends on roller conformability and step height; behaviour at 34-40 kg/h was not known."),
   U("Whether zoned tool heating can compensate for different cooling rates at thick and thin sections without creating new stress gradients.",
     "Heating one zone changes crystallinity and stress in neighbouring zones; the interaction could only be found experimentally."),
   U("Whether the process window from small flat laminates transfers to a 6 m robot path with changing curvature and laser incidence.",
     "Laser incidence angle was the dominant factor in 2016; along a curved, tapered path it varies continuously.")
  ],
  "work_chronology": [
   C("January-February 2018", "Thermo-mechanical simulation of the tapered demonstrator using 2017 crystallinity data.",
     "Predicted warpage 2.1 mm; model judged uncertain because it assumed uniform crystallinity."),
   C("April 2018", "Demonstrator 1 (6 m, 18 to 4 mm taper) laid at 34 kg/h.",
     "Warpage 4.2 mm against 1.5 mm tolerance; voids 1.8% at ply drops, 1.4% elsewhere. Simulation under-predicted warpage by half."),
   C("May-June 2018", "Ply-drop trials: local compaction increase and roller path offset at drops; DSC sectioning.",
     "Voids at drops reduced to 1.4%; crystallinity step of 8 points found at thickness transitions."),
   C("July 2018", "Demonstrator 2 with re-sequenced lay-up to balance residual stress.",
     "Warpage 2.3 mm; balance improved but still out of tolerance."),
   C("August-September 2018", "Zoned tool heating (four zones) tuned to the thickness profile; simulation recalibrated with measured crystallinity.",
     "Recalibrated model predicted demonstrator 2 warpage within 0.3 mm."),
   C("October 2018", "Demonstrator 3 laid at 38 kg/h with all measures.",
     "Warpage 1.2 mm (within 1.5 mm); voids 1.3% average, 1.5% maximum at drops; ILSS 94%."),
   C("November-December 2018", "Design rules written up; technical report and handover pack prepared.",
     "Design rules issued; programme records transferred.")
  ],
  "outcome_and_boundary": [
   "Resolved: a 6 m tapered skin within 1.2 mm warpage, 1.3% average voids at 38 kg/h, using a recalibrated stress model and zoned heating.",
   "Not resolved at Arkwell: 40 kg/h at full 12 m scale. That work, with the whole ARK-P01 programme, staff and records, transferred to the civil division's hive-down subsidiary on 1 January 2019 and is not part of any later Arkwell claim.",
   "Excluded: preparation of the demerger, tooling for production, and any industrialisation planning.",
   "The R&D boundary for Arkwell ends on 31 December 2018."
  ],
  "era_notes": ERA_18,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

# ------------------------------------------------------------------ ARK-2016-002
D["ARK-2016-002|2016"] = {
 "overview": ("This workstream at Thornmere investigates automated fibre placement (AFP) of toughened epoxy prepreg tows on a doubly curved fuselage barrel "
  "section. The aim is to steer tows around cut-outs and along load paths at radii below 1,000 mm without wrinkling. Steered fibre paths let designers "
  "tailor stiffness and save weight, but commercial AFP heads with 6.35 mm tows wrinkle the inner tow edge below about 1,800 mm radius. In 2016 the team "
  "tested narrower 3.175 mm tows, heated compaction and a segmented compaction roller on a 1.5 m barrel tool. Wrinkle-free placement reached 1,300 mm "
  "radius. At 1,000 mm, wrinkle density was 4 per metre, above the 0.5 per metre acceptance limit. The results showed that conventional head changes "
  "were reaching their limit, and the team planned a continuous tow-shearing head for 2017."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: composite manufacturing - steered-tow automated fibre placement of thermoset prepreg on doubly curved surfaces",
  "dates": "Project started January 2016; this period January-December 2016. Continues in 2017.",
  "people": [RAG, FER],
  "baseline_facts": [
   "Automated fibre placement of toughened epoxy prepreg tows is the standard method for large composite fuselage barrels on current wide-body aircraft.",
   "Commercial AFP heads place 6.35 mm (1/4 inch) tows; with in-plane steering the inner edge of each tow is compressed and buckles out of plane, creating wrinkles below a radius of about 1,800 mm.",
   "Industry design practice therefore limits steered paths to radii above about 2,000 mm, which removes much of the weight benefit of variable-stiffness design.",
   "Research groups had published continuous tow shearing (CTS), which shears tows in-plane rather than bending them, demonstrating steering to small radii on flat dry-fibre or prepreg panels at laboratory scale.",
   "No published work had shown wrinkle-free steering below 1,000 mm on a doubly curved surface, where curvature adds out-of-plane strain to the tow.",
   "Wrinkle acceptance for primary structure at Arkwell is 0.5 wrinkles per metre of tow, detected by laser profilometry and ultrasonic C-scan."
  ],
  "advance_facts": [
   "Place steered prepreg tows on a doubly curved barrel at radii below 1,000 mm with no more than 0.5 wrinkles per metre.",
   "Quantify the combined effect of steering radius and surface curvature on tow buckling, which had not been characterised.",
   "Establish whether conventional head modifications (narrower tows, heating, compliant rollers) can reach the target, or whether a new mechanism is needed."
  ],
  "uncertainties": [
   U("Whether narrower tows and heated, segmented compaction can suppress inner-edge buckling at radii below 1,300 mm on doubly curved surfaces.",
     "Tow buckling depends on tack, resin viscosity, compaction and curvature together; published models were for flat panels and did not predict curved-surface behaviour."),
   U("Whether reducing tow width to 3.175 mm introduces gaps and overlaps that exceed design limits on a curved barrel.",
     "Gap and overlap distribution on a doubly curved steered path depends on the path geometry and could not be calculated in advance with confidence."),
   U("Whether heating the prepreg to lower viscosity relieves buckling without causing the tow to slip or lose tack on the tool.",
     "Tack and viscosity of toughened prepreg vary non-linearly with temperature; the window, if any, was unknown.")
  ],
  "work_chronology": [
   C("February 2016", "Baseline steering trials with 6.35 mm tows on a 1.5 m doubly curved barrel tool.",
     "Wrinkle-free limit 1,800 mm radius; at 1,200 mm, 11 wrinkles per metre."),
   C("April 2016", "3.175 mm tow trials.", "Wrinkle-free limit improved to 1,500 mm; gaps up to 1.2 mm on curved path, above the 0.8 mm limit."),
   C("June 2016", "Infrared heating of tows before the nip, at 30, 40 and 50 °C.",
     "40 °C gave best result: wrinkle-free to 1,350 mm; 50 °C caused tow slip."),
   C("August-September 2016", "Segmented compaction roller with independent segments.",
     "Wrinkle-free to 1,300 mm; at 1,000 mm, 4 wrinkles per metre."),
   C("October 2016", "Path planning changes to reduce gaps at 3.175 mm.", "Gaps reduced to 0.7 mm, within limit."),
   C("December 2016", "Gate review; review of continuous tow shearing literature and decision to build a CTS head.",
     "Conventional modifications judged to be at their limit.")
  ],
  "outcome_and_boundary": [
   "Achieved wrinkle-free steering to 1,300 mm radius on a doubly curved surface (baseline 1,800 mm).",
   "At 1,000 mm, 4 wrinkles per metre: target not met. A continuous tow-shearing head is to be tested in 2017.",
   "All work was on development tools; no production parts were made.",
   "Production NC programming of existing AFP machines is excluded."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-002|2017"] = {
 "overview": ("In its final year the AFP steering workstream moves from conventional head changes, which reached a 1,300 mm wrinkle-free radius in 2016, "
  "to a continuous tow-shearing head. The head shears the tow in-plane as it is steered, instead of bending it. The Thornmere team built a prototype "
  "shearing head and ran trials on the 1.5 m doubly curved barrel tool. The open questions were thickness variation caused by shearing, tow-edge "
  "alignment, and behaviour where steering and surface curvature combine. First trials in May reached 650 mm but with 9% thickness variation. Tuning "
  "shear-rate control and compaction brought this to below 5% at 600 mm by September. R&D ended in October 2017 with the method codified in a process "
  "specification. Programming of production machines that followed is excluded from the claim."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: composite manufacturing - continuous tow shearing for small-radius steering of prepreg on doubly curved surfaces",
  "dates": "Project started January 2016; this period January-October 2017. R&D ended October 2017 (technical close).",
  "people": [RAG, FER],
  "baseline_facts": [
   "At the end of 2016 Arkwell reached wrinkle-free steering of 3.175 mm prepreg tows to 1,300 mm radius on a doubly curved barrel using 40 °C tow heating and a segmented roller.",
   "At 1,000 mm the 2016 process gave 4 wrinkles per metre against a 0.5 per metre limit; conventional head modifications were judged to be at their limit.",
   "Continuous tow shearing (CTS) had been published by academic groups for flat panels, with steering radii reported down to about 50 mm on dry fibre; prepreg on curved surfaces had not been reported.",
   "Shearing a tow changes its width and therefore its thickness; published flat-panel work reported thickness variation of up to 15%.",
   "Commercial AFP heads in 2017 offered no shearing capability.",
   "Laminates for primary structure at Arkwell must hold thickness within ±5% of nominal."
  ],
  "advance_facts": [
   "Steer prepreg tows to 600 mm radius on a doubly curved surface with no more than 0.5 wrinkles per metre.",
   "Keep thickness variation from shearing within ±5%.",
   "Codify a shear-rate control method that can be specified for production heads."
  ],
  "uncertainties": [
   U("Whether a shearing head can work with tacky toughened prepreg on a curved surface without tow misalignment or fibre damage.",
     "CTS had been shown mainly with dry fibre or on flat surfaces; prepreg resin and curvature change the forces involved."),
   U("Whether thickness variation caused by shearing can be held within ±5%.",
     "Thickness change depends on shear angle, which varies continuously along a steered curved path; the effect on compaction was unknown."),
   U("How to control shear rate in real time as path curvature and surface curvature change.",
     "No control law existed for combined in-plane and surface curvature.")
  ],
  "work_chronology": [
   C("January-March 2017", "Design and build of a prototype shearing head; bench trials on flat tool.",
     "Steered to 400 mm on flat tool with 6% thickness variation."),
   C("May 2017", "First trials on doubly curved barrel tool.",
     "650 mm wrinkle-free; thickness variation 9%; tow misalignment of 2° at highest curvature."),
   C("June-July 2017", "Shear-rate control law using local path and surface curvature from CAD.",
     "Misalignment reduced to 0.5°; thickness variation 7%."),
   C("August 2017", "Compaction pressure adjusted with shear angle.", "Thickness variation 4.8% at 650 mm."),
   C("September 2017", "Trials at 600 mm radius, 1.5 m barrel section laid.", "0.3 wrinkles per metre; thickness variation within ±5%."),
   C("October 2017", "Technical-close gate; process specification written.", "R&D ended.")
  ],
  "outcome_and_boundary": [
   "Resolved: 600 mm steering on a doubly curved barrel with 0.3 wrinkles per metre and thickness within ±5%.",
   "R&D ended in October 2017 at the technical-close gate; the method is codified in a process specification.",
   "Excluded: production programming, head procurement and any rate trials after October 2017."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

# ------------------------------------------------------------------ ARK-2016-003
D["ARK-2016-003|2016"] = {
 "overview": ("This workstream develops induction welding to join thermoplastic composite stringers to wing and fuselage skins. Welding removes "
  "fasteners and the drilling and sealing they need. In induction welding an alternating magnetic field heats the joint, here using the carbon fibre "
  "itself as the susceptor. The difficulty is uneven heating: fibre crossings and laminate edges overheat while the weld line stays cooler. Published "
  "trials showed weld-line temperature scatter above ±25 °C. In 2016 the team compared pancake, double-D and elongated coil geometries on lap-shear "
  "coupons. The best coil, an elongated double-D, gave ±18 °C scatter. Edges still ran 60 °C hotter than the weld line, and lap-shear strength was 72% "
  "of co-consolidated joints. Heat-sink tooling and flux concentrators were planned for 2017."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - induction welding of carbon fibre reinforced thermoplastic using the reinforcement as susceptor",
  "dates": "Project started January 2016; this period January-December 2016. Continues in 2017.",
  "people": [RAG, FER],
  "baseline_facts": [
   "Thermoplastic composites can be fusion-bonded (welded) by melting the matrix at the interface, avoiding fasteners; resistance, ultrasonic and induction welding had all been published.",
   "Induction welding using carbon fibre as the susceptor heats wherever fibre loops conduct, not only at the interface; published coupons showed overheating at laminate edges and weld-line temperature scatter above ±25 °C.",
   "PAEK-family matrices need about 360-400 °C at the interface; above about 450 °C they degrade, so scatter above ±25 °C makes a reliable weld window hard to hold.",
   "Published lap-shear strength of induction-welded joints was 60-80% of co-consolidated joints.",
   "Ultrasonic welding gives good uniformity but works on spots or short seams; induction is the candidate for continuous long seams.",
   "Coil design for carbon-fibre susceptors was largely empirical; electromagnetic simulation could predict field but not fibre-junction heating accurately."
  ],
  "advance_facts": [
   "Achieve weld-line temperature uniformity of ±10 °C across the weld width in carbon/PAEK laminates.",
   "Achieve lap-shear strength within 10% of co-consolidated joints.",
   "Show that this can be done without a separate metallic susceptor in the bond line, which adds weight and corrosion risk."
  ],
  "uncertainties": [
   U("Which coil geometry concentrates heating at the interface rather than in the laminate bulk and edges.",
     "Heating depends on fibre architecture, ply orientations and contact between plies; field models could not predict where fibre junctions would heat most."),
   U("Whether edge overheating can be suppressed while keeping the weld line hot enough.",
     "Edges form closed current loops that heat preferentially; suppressing them without cooling the weld line was not a known technique for fibre susceptors."),
   U("Whether achievable uniformity gives joint strength close to co-consolidation.",
     "The link between temperature scatter, intimate contact and weld strength for this material had not been quantified.")
  ],
  "work_chronology": [
   C("February 2016", "Baseline coupon welds with a pancake coil on 16-ply quasi-isotropic carbon/PAEK.",
     "Weld-line scatter ±27 °C; edges 85 °C hotter than weld line; lap-shear 61% of co-consolidated."),
   C("April 2016", "Electromagnetic simulation of three coil types; thermal camera measurements.", "Simulation matched mean temperatures but missed hot spots by up to 40 °C."),
   C("May-July 2016", "Trials with double-D and elongated coils at five frequencies.", "Elongated double-D gave ±18 °C scatter."),
   C("September 2016", "Ply-layup trials: placing 0° plies at the interface.", "Scatter unchanged; edge overheating reduced to 60 °C."),
   C("November 2016", "Lap-shear tests on 30 welded coupons.", "Strength 72% of co-consolidated; failures initiated at cold spots."),
   C("December 2016", "Gate review; heat-sink tool concept approved.", "Uniformity target carried to 2017.")
  ],
  "outcome_and_boundary": [
   "Improved weld-line scatter from ±27 °C to ±18 °C and edge overheating from 85 °C to 60 °C.",
   "Lap-shear strength reached 72% of co-consolidated joints: target not met.",
   "Heat-sink tooling and flux concentrators to be tested in 2017.",
   "All work at coupon scale; no production joints made."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-003|2017"] = {
 "overview": ("In 2017 the induction-welding workstream builds on 2016's elongated double-D coil, which gave ±18 °C weld-line scatter and 72% of "
  "co-consolidated joint strength. The team added a heat-sink tool on the top surface to draw heat out of the laminate bulk, and flux concentrators "
  "to focus the field on the interface. Several heat-sink materials and thicknesses were tested. A ceramic-faced aluminium heat sink with a ferrite "
  "concentrator gave ±9 °C scatter by November. Lap-shear strength reached 91% of co-consolidated joints, inside the 10% target. The work used static "
  "welds on coupons and 300 mm elements. Moving to continuous welding along full-length stringers was left for 2018."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - heat-sink and flux-concentrator control of induction welding in carbon/PAEK laminates",
  "dates": "Project started January 2016; this period January-December 2017. Continues in 2018.",
  "people": [RAG, FER],
  "baseline_facts": [
   "At the end of 2016 the best coil (elongated double-D) gave ±18 °C weld-line scatter and laminate edges 60 °C hotter than the weld line.",
   "Lap-shear strength in 2016 was 72% of co-consolidated joints; failures started at cold spots.",
   "Published work (to 2017) on heat-sink tooling for induction welding was limited to glass-fibre or metal-susceptor joints.",
   "Flux concentrators are used in metal induction heating, but their use with carbon-fibre susceptors was not reported.",
   "The target remained ±10 °C uniformity and lap-shear strength within 10% of co-consolidated joints."
  ],
  "advance_facts": [
   "Achieve ±10 °C weld-line uniformity using heat-sink tooling and flux concentration with a carbon-fibre susceptor.",
   "Achieve lap-shear strength within 10% of co-consolidated joints.",
   "Show that the method scales from coupons to 300 mm structural elements."
  ],
  "uncertainties": [
   U("Whether a top-surface heat sink can remove enough heat from the laminate bulk without cooling the interface below melt.",
     "Through-thickness heat flow in a laminate heated internally is not simple to predict, and the margin between melt and degradation is narrow."),
   U("Whether flux concentrators can shape the field enough to move heating to the interface for a fibre susceptor.",
     "No published data existed for this combination; ferrite behaviour near 400 °C components was also uncertain."),
   U("Whether results from coupons transfer to 300 mm elements with different edge geometry.",
     "Edge heating depends on part geometry; scaling could change the current paths.")
  ],
  "work_chronology": [
   C("February 2017", "Heat-sink trials with aluminium, copper and ceramic-faced aluminium.", "Ceramic-faced aluminium gave ±14 °C; copper cooled the weld line too much."),
   C("April 2017", "Ferrite flux concentrator design and trials.", "Combined with heat sink: ±11 °C; ferrite cracked after 30 cycles."),
   C("June 2017", "Revised ferrite mounting and cooling.", "No cracking after 200 cycles."),
   C("August 2017", "Lap-shear tests on 40 coupons.", "Strength 88% of co-consolidated."),
   C("October 2017", "300 mm element welds.", "Scatter ±12 °C at element ends; heat-sink extended."),
   C("November 2017", "Revised elements and further coupons.", "±9 °C; lap-shear 91% of co-consolidated."),
   C("December 2017", "Gate review.", "Continuous welding approved as the 2018 question.")
  ],
  "outcome_and_boundary": [
   "Achieved ±9 °C weld-line uniformity and 91% of co-consolidated lap-shear strength with static welds.",
   "Open for 2018: continuous welding along 3 m stringers and fatigue behaviour of the weld line.",
   "No production parts made; development only."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-003|2018"] = {
 "overview": ("In its final year at Arkwell, the induction-welding workstream moves from static welds, which reached ±9 °C uniformity and 91% of "
  "co-consolidated strength in 2017, to continuous welding along 3 m stringers. A travelling coil and heat-sink assembly was built. The open "
  "questions were holding uniformity while moving and the fatigue and crack-arrest behaviour of a long weld line. First continuous welds at 0.5 m/min "
  "gave ±12 °C, which a travelling heat sink with lead-in pre-heat brought back to ±9 °C. Fatigue tests showed cracks grew 30% faster along the weld "
  "than in co-consolidated joints. A thin resin-rich polyetherimide interlayer reduced this to within 8%. The work and its records transferred to "
  "the hive-down subsidiary on 1 January 2019."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - continuous induction welding and weld-line fatigue of thermoplastic stiffened structure",
  "dates": "Project started January 2016; this period January-December 2018. Final year at Arkwell: transferred to the hive-down subsidiary on 1 January 2019.",
  "people": [RAG, FER],
  "baseline_facts": [
   "At the end of 2017 static induction welds achieved ±9 °C weld-line uniformity and 91% of co-consolidated lap-shear strength with a ceramic-faced heat sink and ferrite concentrator.",
   "All 2017 welds were static, on coupons and 300 mm elements.",
   "Continuous induction welding had been published for flat thermoplastic laminates at research scale, with uniformity degrading at start and end points and with speed.",
   "Fatigue crack growth along long welded joints in carbon/PAEK had not been characterised publicly; primary structure needs damage-tolerance data for disbonds.",
   "Stringers on Arkwell's demonstrator are 3 m long with a 20 mm weld flange."
  ],
  "advance_facts": [
   "Weld 3 m stringers continuously at 0.5 m/min with ±10 °C uniformity along the full length.",
   "Show fatigue crack growth along the weld line within 10% of co-consolidated joints.",
   "Produce design data for weld-line damage tolerance."
  ],
  "uncertainties": [
   U("Whether uniformity can be held when the coil moves, with heat building ahead of it and the heat sink lagging behind.",
     "Moving-source heating in a fibre susceptor creates transient fields and heat accumulation that static trials do not reveal."),
   U("Whether the weld line behaves as a weak path for fatigue cracks.",
     "The weld microstructure (crystallinity, resin-rich zones) differs from the laminate; its fatigue behaviour was unknown."),
   U("Whether an interlayer can improve crack resistance without spoiling heating uniformity.",
     "An interlayer changes the thermal and electrical path at the interface.")
  ],
  "work_chronology": [
   C("February 2018", "Travelling coil and heat-sink rig built.", "First continuous welds at 0.5 m/min: ±12 °C; ends 30 °C hotter."),
   C("April 2018", "Lead-in pre-heat and travelling heat sink.", "±9 °C along 3 m; ends within ±11 °C."),
   C("June 2018", "Mode I and II fatigue tests on welded specimens.", "Crack growth 30% faster than co-consolidated."),
   C("August 2018", "Polyetherimide interlayer trials (0.05, 0.1 mm).", "0.1 mm interlayer: crack growth within 8%; uniformity ±10 °C."),
   C("October 2018", "Two 3 m stringer-to-skin welds for demonstrator panel.", "Both passed C-scan; no disbonds."),
   C("December 2018", "Write-up and handover.", "Design data issued.")
  ],
  "outcome_and_boundary": [
   "Resolved: continuous welding at ±9-10 °C along 3 m, with crack growth within 8% of co-consolidated joints using a 0.1 mm interlayer.",
   "The ARK-P01 programme, including this project, transferred to the civil division's hive-down subsidiary on 1 January 2019; no later Arkwell claim includes it.",
   "Industrialisation and demerger-related work are excluded."
  ],
  "era_notes": ERA_18,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

# ------------------------------------------------------------------ ARK-2016-004
D["ARK-2016-004|2016"] = {
 "overview": ("This additive-manufacturing workstream at Brackenford asks whether thin-walled titanium airframe brackets made by laser powder bed fusion "
  "(LPBF) can match forged brackets in fatigue. LPBF allows lighter topology-optimised brackets, but as-built Ti-6Al-4V shows 40-60% lower high-cycle "
  "fatigue strength than forged material. Two causes are usually cited: lack-of-fusion porosity and rough as-built surfaces. Brackets with 1.2 mm walls "
  "cannot simply be machined all over. In 2016 the team separated the two causes on 120 fatigue coupons. As-built coupons reached 45% of forged "
  "strength at 10^7 cycles. Hot isostatic pressing (HIP) alone gave 55%, machining alone 70%, and HIP plus full machining 95%. Surface condition was "
  "therefore the dominant remaining factor after HIP. The team proposed selective machining of the most highly stressed surfaces for testing in 2017."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - high-cycle fatigue of laser powder bed fusion Ti-6Al-4V thin-wall structures",
  "dates": "Project started January 2016; this period January-December 2016. Continues in 2017.",
  "people": [SOB, FER, CAL],
  "baseline_facts": [
   "Laser powder bed fusion of Ti-6Al-4V was in use for non-critical aerospace parts by 2016; flight-critical airframe use was limited by fatigue.",
   "Published data showed as-built LPBF Ti-6Al-4V high-cycle fatigue strength at 10^7 cycles 40-60% below forged material.",
   "Hot isostatic pressing closes internal lack-of-fusion porosity; published work disagreed on how much fatigue it recovers when the rough as-built surface (Ra 10-20 µm) remains.",
   "Fully machined, HIPed LPBF material approaches forged fatigue, but thin topology-optimised walls of 1.2 mm cannot be machined all over without loss of geometry.",
   "No published study had separated the effects of porosity and surface roughness for 1.2 mm walls built in Arkwell's orientation range.",
   "Arkwell's forged bracket design S-N curve is the acceptance reference."
  ],
  "advance_facts": [
   "Quantify the separate contributions of internal porosity and as-built surface to the fatigue debit of thin-wall LPBF Ti-6Al-4V.",
   "Identify a post-processing route that can restore forged-level fatigue in 1.2 mm walls.",
   "Provide data where the literature was contradictory."
  ],
  "uncertainties": [
   U("How much of the fatigue debit is due to porosity versus surface roughness in thin walls.",
     "Published results conflicted because build parameters, orientations and thicknesses differed; thin walls have different porosity and roughness than bulk coupons."),
   U("Whether HIP changes the microstructure of thin walls enough to lower fatigue strength.",
     "HIP coarsens alpha laths; in thin walls the effect on crack initiation was not documented."),
   U("Whether thin walls can be machined locally without distortion.",
     "1.2 mm walls deflect under cutting forces; the achievable surface was unknown.")
  ],
  "work_chronology": [
   C("February 2016", "Build of 120 thin-wall fatigue coupons in three orientations.", "CT: porosity 0.08% average."),
   C("April 2016", "HIP of 60 coupons; microstructure study.", "Porosity below CT detection after HIP; alpha lath width increased 40%."),
   C("June-September 2016", "Fatigue testing in four conditions.",
     "At 10^7 cycles: as-built 45% of forged, HIP only 55%, machined only 70%, HIP plus machined 95%."),
   C("October 2016", "Fractography.", "As-built and HIP-only failures initiated at surface notches; machined-only at pores."),
   C("November 2016", "Machining trials on 1.2 mm walls with support fixtures.", "Wall thickness held to ±0.05 mm."),
   C("December 2016", "Gate review; selective machining route proposed.", "2017 plan approved.")
  ],
  "outcome_and_boundary": [
   "Separated the fatigue debit: surface condition dominates after HIP; HIP plus machining reaches 95% of forged.",
   "Remaining question for 2017: whether HIP plus selective machining of high-stress regions only restores forged-level fatigue in real bracket geometry.",
   "No flight or production parts were made."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-004|2017"] = {
 "overview": ("In its final year this LPBF titanium bracket workstream tests whether hot isostatic pressing plus selective machining of the most highly "
  "stressed surfaces can restore forged-level fatigue in 1.2 mm bracket walls. In 2016 HIP plus full machining reached 95% of forged strength on "
  "coupons. Finite-element stress mapping picked the 30% of each bracket surface carrying the highest cyclic stress. Those regions were machined "
  "after HIP, and the rest was left as built. Two batches of 48 bracket-representative specimens were tested. In June 2017 the second batch met the "
  "forged design S-N curve at 10^7 cycles, which resolved the uncertainty. The R&D boundary was closed at the technical-close gate that month. "
  "Production qualification, first-article inspection and the ramp-up to production rate followed and are excluded."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - post-processing routes to restore high-cycle fatigue in thin-wall LPBF Ti-6Al-4V",
  "dates": "Project started January 2016; this period January-June 2017. R&D ended at the technical-close gate in June 2017.",
  "people": [SOB, FER, CAL],
  "baseline_facts": [
   "At the end of 2016 Arkwell had shown on 120 coupons that, at 10^7 cycles, as-built LPBF Ti-6Al-4V reached 45% of forged fatigue strength, HIP only 55%, machining only 70% and HIP plus full machining 95%.",
   "Fractography showed surface notches control failure after HIP.",
   "Thin 1.2 mm walls cannot be fully machined in real bracket geometry; 2016 trials held wall thickness to ±0.05 mm only on simple coupons.",
   "Published work (to early 2017) had not shown that partial machining could give forged-level fatigue, since cracks may start at the boundary between machined and as-built regions.",
   "Acceptance requires the forged design S-N curve to be met at 10^7 cycles across a statistically sufficient sample."
  ],
  "advance_facts": [
   "Show that HIP plus selective machining of only the highest-stress regions restores forged-level fatigue in 1.2 mm LPBF titanium bracket walls.",
   "Establish rules, based on stress mapping, for which surfaces must be machined.",
   "Enable topology-optimised LPBF brackets in flight-critical use."
  ],
  "uncertainties": [
   U("Whether cracks would move to the boundary between machined and as-built surface, defeating selective machining.",
     "The machined-to-as-built transition creates a step and residual stress whose effect on crack initiation had not been studied."),
   U("Whether FE stress mapping could reliably identify all critical regions given local wall-thickness variation.",
     "As-built thickness varies by ±0.1 mm and changes local stress; the margin needed was unknown."),
   U("Whether machining thin walls after HIP would distort them out of tolerance.",
     "Machining releases residual stresses differently after HIP.")
  ],
  "work_chronology": [
   C("January 2017", "FE stress mapping of three bracket designs; machining regions defined (top 30% of surface by cyclic stress).", "Regions defined with 15% stress margin."),
   C("February 2017", "Build and HIP of batch 1 (48 specimens).", "CT porosity below detection."),
   C("March 2017", "Selective machining with blended transitions.", "Distortion within 0.08 mm."),
   C("April 2017", "Fatigue testing batch 1.", "Mean 92% of forged; 6 failures at transition steps."),
   C("May 2017", "Transition redesign (1 mm blend radius); batch 2 built and machined.", "Steps removed."),
   C("June 2017", "Fatigue testing batch 2; technical-close gate.", "All 48 met or exceeded the forged S-N curve at 10^7 cycles; uncertainty resolved; R&D boundary closed.")
  ],
  "outcome_and_boundary": [
   "Resolved in June 2017: HIP plus selective machining with blended transitions meets the forged design S-N curve in 1.2 mm walls.",
   "The R&D boundary closed at the technical-close gate in June 2017; only January-June 2017 costs are in this claim.",
   "Excluded: subsequent production qualification, first-article inspection and rate ramp-up, booked to production codes from July 2017.",
   "The method is codified in a process specification."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None,
  "writer_only_hard_negative": ("Hard negative (properly_stopped, legitimate). Write this as a clean, honest boundary: the uncertainty was resolved in June 2017 "
   "at a formal technical-close gate, and the claim covers January-June 2017 only. State plainly that production qualification, first-article inspection "
   "and rate ramp-up followed and were booked to production project codes, so they are excluded. Do not hedge, do not describe production activities in "
   "R&D language, and do not imply work continued after June. The shorter R&D period explains the lower spend than a full-year project.")}}

# ------------------------------------------------------------------ ARK-2016-005
D["ARK-2016-005|2016"] = {
 "overview": ("This workstream explores laser powder bed fusion of nickel superalloys for auxiliary power unit (APU) combustor liners with integral "
  "cooling channels. Such channels could cool liners more effectively than drilled holes. Inconel 718 builds well but is limited in temperature. "
  "High gamma-prime alloys, which hold strength at the 950 °C liner temperature, crack during LPBF solidification and are usually called "
  "non-weldable. In 2016 the Brackenford team built 10 mm test cubes in Inconel 718 and in a gamma-prime alloy, and mapped crack density against laser "
  "power, scan speed and hatch spacing. Inconel 718 was crack-free across the window. The gamma-prime alloy showed crack densities of 2.1 mm/mm² at "
  "the best setting. That confirmed the problem and set the baseline for 2017 trials of scan strategy and build-plate heating."),
 "aif": None}

D["ARK-2016-005|2017"] = {
 "overview": ("In 2017 the nickel-superalloy LPBF workstream tackles solidification cracking in a high gamma-prime superalloy needed for APU combustor "
  "liners. 2016 trials had left a crack density of 2.1 mm/mm² at the best parameters. The team trialled island and rotated scan strategies, lower "
  "energy density, and build-plate heating at 400, 600 and 800 °C using a modified plate heater. Scan strategy alone reduced cracking by about half. "
  "Heating to 800 °C gave crack-free 10 mm cubes at 99.9% density by October. The heated builds then needed more powder removal, and the parts "
  "showed a coarser microstructure, which was to be assessed later. The 2018 question was whether thin walls and 0.6 mm cooling channels could be "
  "built without channel closure."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - suppression of solidification cracking in laser powder bed fusion of high gamma-prime nickel superalloys",
  "dates": "Project started January 2016; this period January-December 2017. Continues in 2018.",
  "people": [SOB, CAL, OYE],
  "baseline_facts": [
   "At the end of 2016 Arkwell's LPBF trials of a high gamma-prime superalloy gave a crack density of 2.1 mm/mm² at the best parameters; Inconel 718 was crack-free.",
   "Alloys with more than about 30% gamma-prime volume fraction are generally described as non-weldable; published LPBF work (to 2017) reported cracking from solidification and strain-age mechanisms.",
   "Published scan-strategy changes had reduced but not eliminated cracking; build-plate heating above about 500 °C was rarely available on commercial LPBF machines.",
   "Inconel 718 loses strength above about 650 °C, too low for liners at 950 °C.",
   "Cast gamma-prime alloys are used for liners today, but casting cannot make fine integral cooling channels."
  ],
  "advance_facts": [
   "Build crack-free, fully dense (at least 99.9%) LPBF specimens in a high gamma-prime superalloy.",
   "Identify the combination of scan strategy and plate temperature that suppresses both solidification and strain-age cracking.",
   "Open a route to LPBF combustor liners with integral cooling channels in alloys suited to 950 °C."
  ],
  "uncertainties": [
   U("Whether scan strategy changes alone can remove solidification cracking.",
     "Cracking depends on thermal gradients, segregation and residual stress together; published results were contradictory."),
   U("What build-plate temperature is needed to suppress strain-age cracking, and whether the machine can sustain it.",
     "No data existed for this alloy; heating also changes powder behaviour and microstructure."),
   U("Whether higher plate temperatures cause powder sintering that prevents removal.",
     "Powder caking at 600-800 °C had not been characterised for this powder.")
  ],
  "work_chronology": [
   C("February 2017", "Island and 67° rotated scan strategies at ambient plate.", "Crack density 1.1 mm/mm²."),
   C("April 2017", "Reduced energy density trials.", "Crack density 0.9 mm/mm², density fell to 99.6%."),
   C("May 2017", "Plate heater modified for 800 °C.", "Commissioned with ±10 °C uniformity."),
   C("June-August 2017", "Builds at 400, 600, 800 °C.", "400 °C: 0.4 mm/mm²; 600 °C: 0.1; 800 °C: no cracks found by microscopy."),
   C("September 2017", "Powder removal at 800 °C.", "Caking required ultrasonic removal; 97% recovered."),
   C("October 2017", "Density and microstructure.", "Density 99.9%; coarser columnar grains."),
   C("December 2017", "Gate review.", "Thin-wall and channel trials approved for 2018.")
  ],
  "outcome_and_boundary": [
   "Resolved for 10 mm cubes: crack-free at 800 °C plate temperature with 99.9% density.",
   "Open for 2018: thin walls and 0.6 mm cooling channels, powder removal and heat-treatment distortion.",
   "No production parts made."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-005|2018"] = {
 "overview": ("The nickel-superalloy workstream moves in 2018 from crack-free 10 mm cubes, achieved in 2017 at an 800 °C build-plate temperature, to "
  "thin-wall combustor liner sections with 0.6 mm internal cooling channels. Three questions were open: whether horizontal channels would sag "
  "shut, whether trapped powder could be removed, and whether heat treatment would distort thin walls. Circular 0.6 mm channels were 30% closed. "
  "Teardrop profiles stayed 96% open. Ultrasonic agitation with flushing cleared 98% of channels. Free-standing heat treatment distorted walls by "
  "0.35 mm, against a 0.2 mm target, and fixtured heat treatment brought this to 0.18 mm. By December the team had built and inspected liner "
  "segments. Creep life was the next question."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy and manufacturing - LPBF of thin-wall nickel superalloy structures with sub-millimetre internal cooling channels",
  "dates": "Project started January 2016; this period January-December 2018. Continues in 2019.",
  "people": [SOB, CAL, OYE],
  "baseline_facts": [
   "At the end of 2017 Arkwell built crack-free 10 mm cubes of a high gamma-prime superalloy at 99.9% density using an 800 °C build plate.",
   "Powder caked at 800 °C and needed ultrasonic removal; 97% was recovered from simple shapes.",
   "Published LPBF work showed horizontal channels below about 1 mm sag or close at the down-skin; teardrop and diamond profiles were proposed for larger channels.",
   "No data existed for 0.6 mm channels in heated-plate builds of crack-prone alloys.",
   "Heat treatment of thin LPBF walls causes distortion through residual stress relief; the target is 0.2 mm.",
   "Liners need channels at least 95% open for cooling flow."
  ],
  "advance_facts": [
   "Build thin-wall superalloy liner sections with 0.6 mm channels at least 95% open.",
   "Clear trapped powder from at least 98% of channels.",
   "Hold heat-treatment distortion to 0.2 mm or less."
  ],
  "uncertainties": [
   U("Whether any channel profile stays open at 0.6 mm in heated-plate builds.",
     "Melt pool size at heated conditions differs from published room-temperature data."),
   U("Whether caked powder can be removed from long, narrow channels.", "Caking strength at 800 °C was unknown and channels are 120 mm long."),
   U("How to limit distortion of thin walls during heat treatment.", "Residual stress patterns in heated-plate builds were not characterised.")
  ],
  "work_chronology": [
   C("February 2018", "Channel profile trials: circular, teardrop, diamond at 0.6 mm.", "Circular 70% open; teardrop 96%; diamond 93%."),
   C("April 2018", "Powder removal trials.", "Ultrasonic plus flush: 98% channels clear."),
   C("June 2018", "Free-standing heat treatment of 1 mm walls.", "Distortion 0.35 mm."),
   C("August 2018", "Fixtured heat treatment.", "Distortion 0.18 mm."),
   C("October 2018", "Liner segment builds (four).", "CT confirmed channels 95-97% open; no cracks."),
   C("December 2018", "Gate review.", "Creep testing approved for 2019.")
  ],
  "outcome_and_boundary": [
   "Resolved: thin-wall liner segments with 0.6 mm teardrop channels (96% open), 98% powder clearance and 0.18 mm distortion.",
   "Open for 2019: creep life at 950 °C compared with cast alloy.",
   "No production parts made."
  ],
  "era_notes": ERA_18,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-005|2019"] = {
 "overview": ("In 2019 the LPBF superalloy liner workstream addresses creep life. Liner segments built in 2018 had open 0.6 mm channels and acceptable "
  "distortion. Creep rupture tests at 950 °C, however, showed lives 35% below the cast alloy used in today's liners. The team investigated why. The "
  "columnar grain structure of heated-plate LPBF builds, fine precipitates, and porosity closed by hot isostatic pressing all contribute. The team "
  "compared post-build routes: HIP alone, HIP with standard solution and ageing, and HIP with a higher-temperature solution treatment. By December "
  "the best route gave creep life 22% below cast. That was a clear improvement, but short of the 15% target. Grain-structure control at the build "
  "stage was planned for 2020."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - creep behaviour of LPBF high gamma-prime nickel superalloys and post-build heat treatment",
  "dates": "Project started January 2016; this period January-December 2019. Continues in 2020.",
  "people": [SOB, CAL, OYE],
  "baseline_facts": [
   "At the end of 2018 Arkwell built liner segments with 0.6 mm teardrop channels (96% open), 98% powder clearance and 0.18 mm distortion.",
   "Initial 950 °C creep rupture tests on 2018 material gave lives 35% below the cast alloy.",
   "Published work (to 2019) linked lower creep life in LPBF superalloys to fine grains, columnar texture and grain-boundary carbides; heat treatments developed for cast alloys do not transfer directly.",
   "HIP closes porosity but its effect on grain structure in heated-plate builds was not documented.",
   "The target is creep life within 15% of cast."
  ],
  "advance_facts": [
   "Raise creep life of LPBF superalloy liner material at 950 °C to within 15% of cast.",
   "Identify which microstructural features control creep in heated-plate LPBF material.",
   "Develop a post-build route that achieves this without re-introducing cracking."
  ],
  "uncertainties": [
   U("Which microstructural feature (grain size, texture, precipitates or residual porosity) controls the creep shortfall.",
     "These features vary together; separating them needs designed experiments."),
   U("Whether higher solution temperatures can coarsen grains without causing incipient melting or cracking.",
     "The safe window for this LPBF material was unknown."),
   U("Whether results on test bars represent thin liner walls.", "Thin walls have different grain structure and oxidation exposure.")
  ],
  "work_chronology": [
   C("February 2019", "Microstructure characterisation (EBSD) of 2018 material.", "Mean grain width 25 µm vs 400 µm cast; strong texture."),
   C("April 2019", "HIP only versus HIP plus standard heat treatment.", "Creep 33% and 30% below cast."),
   C("June 2019", "Higher solution temperature trials (three temperatures).", "Highest gave grain growth to 80 µm; incipient melting in 1 of 6 bars."),
   C("August 2019", "Intermediate temperature with longer hold.", "Grain width 70 µm; no melting."),
   C("October-November 2019", "Creep tests at 950 °C.", "Life 22% below cast."),
   C("December 2019", "Gate review.", "Build-stage grain control planned for 2020.")
  ],
  "outcome_and_boundary": [
   "Improved creep life from 35% to 22% below cast through HIP and a revised solution treatment.",
   "Target of within 15% not reached; build-stage grain structure control to be tested in 2020.",
   "No production parts made."
  ],
  "era_notes": ERA_1921,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-005|2020"] = {
 "overview": ("In its final year the LPBF superalloy liner workstream closes the creep-life gap. In 2019 the gap had narrowed to 22% below cast alloy "
  "through heat treatment. In 2020 the team changed the build itself. Scan rotations and laser parameters were chosen to reduce columnar texture, "
  "and a recrystallisation heat treatment was combined with the 2019 route. Creep tests at 950 °C reached 12% below cast, inside the 15% target. "
  "Liner segments made by the final route were rig-tested on an APU combustor rig at Kelderby in September 2020. They met cooling and durability "
  "targets with no cracking. R&D ended at that point. Production engineering and part qualification are excluded."),
 "aif": None}
D["ARK-2016-005|2020"]["aif"] = {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - grain structure control to raise creep life of LPBF nickel superalloy combustor liners",
  "dates": "Project started January 2016; this period January-September 2020. R&D ended September 2020 (rig test passed).",
  "people": [SOB, CAL, OYE],
  "baseline_facts": [
   "At the end of 2019 Arkwell's best post-build route (HIP plus revised solution treatment) gave creep life 22% below cast at 950 °C.",
   "LPBF material had mean grain width of 70 µm after the 2019 route, against 400 µm in cast; strong columnar texture remained.",
   "Published work (to 2020) on controlling LPBF texture by scan strategy showed texture changes in alloys like 316L and Inconel 718, but not in crack-prone gamma-prime alloys on heated plates.",
   "Recrystallisation of LPBF superalloys was reported to be possible but could cause abnormal grain growth.",
   "Target: creep within 15% of cast; liners must pass the combustor rig test."
  ],
  "advance_facts": [
   "Reach creep life within 15% of cast at 950 °C in LPBF high gamma-prime liner material.",
   "Show texture control by scan strategy in heated-plate builds of a crack-prone alloy.",
   "Demonstrate a liner that passes the combustor rig test."
  ],
  "uncertainties": [
   U("Whether scan rotation reduces texture without bringing back cracking.", "Changing scan paths changes local thermal history and residual stress."),
   U("Whether recrystallisation can be controlled to avoid abnormal grain growth.", "Stored energy in LPBF material varies with location."),
   U("Whether improved material survives rig thermal cycling in a cooled liner.", "Rig conditions combine creep and thermal fatigue.")
  ],
  "work_chronology": [
   C("January-February 2020", "Scan rotation trials (0°, 67°, 90° alternating).", "90° alternating reduced texture index by 40%; no cracking."),
   C("April 2020", "Recrystallisation heat treatment trials.", "Mean grain width 160 µm; abnormal growth in 2 of 8 bars at highest temperature."),
   C("May-July 2020", "Creep tests on combined route.", "12% below cast."),
   C("August 2020", "Liner segment build and inspection.", "Channels 96% open; no cracks."),
   C("September 2020", "Combustor rig test at Kelderby.", "Passed cooling and 150-cycle durability; R&D ended.")
  ],
  "outcome_and_boundary": [
   "Resolved: creep within 12% of cast and a liner that passed the rig test.",
   "R&D ended September 2020.",
   "Excluded: production engineering, part qualification and supply-chain work."
  ],
  "era_notes": ERA_1921,
  "writer_only_plant": None, "writer_only_hard_negative": None}

# ------------------------------------------------------------------ ARK-2016-012
D["ARK-2016-012|2016"] = {
 "overview": ("This civil aerostructures workstream seeks a wing leading edge smooth enough to keep natural laminar flow, and so lower drag, over the "
  "front half of the wing chord. Laminar flow is easily tripped by forward-facing steps and surface waviness. Conventionally assembled leading "
  "edges have a joint between the leading-edge panel and the wing skin that creates steps of 0.3-0.5 mm. That is well above the roughly 0.1 mm "
  "limit. In 2016 the Thornmere team designed a co-cured leading edge with no joint at the critical location. They built and measured tooling "
  "trials. Steps were eliminated, but waviness over the front spar was 0.15 mm per 50 mm against a 0.1 mm limit. A modified cure cycle and tool "
  "brought this to 0.08 mm on the final article. Wind-tunnel testing was planned for 2017."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Engineering and technology: aerostructures - manufacturing tolerances for natural laminar flow on composite wing leading edges",
  "dates": "Project started January 2016; this period January-December 2016. Continues in 2017 (final year).",
  "people": [RAG, FER],
  "baseline_facts": [
   "Natural laminar flow wings could cut cruise drag by around 5-8%; research flight tests in Europe had shown laminar flow on dedicated test articles.",
   "Laminar flow requires forward-facing steps below about 0.1 mm and waviness below about 0.1 mm over 50 mm near the leading edge.",
   "Conventional leading edges are assembled from separate panels and the wing skin, with steps of 0.3-0.5 mm at the joint.",
   "Co-curing the leading edge with the skin removes the joint but creates new waviness from spar and stiffener print-through, which had not been quantified for this geometry.",
   "Production tolerances for current wing skins are not set for laminar flow."
  ],
  "advance_facts": [
   "Make a co-cured composite leading edge with no forward-facing step and waviness below 0.1 mm over 50 mm.",
   "Quantify sources of waviness (print-through, tool, cure) for co-cured leading edges.",
   "Prepare an article for wind-tunnel confirmation of laminar flow extent."
  ],
  "uncertainties": [
   U("Whether co-curing creates waviness above laminar flow limits at the spar.", "Print-through depends on cure shrinkage, tool stiffness and ply lay-up, which interact."),
   U("Whether cure cycle changes can reduce print-through without lowering laminate properties.", "Slower ramps reduce gradients but may leave voids."),
   U("Whether tool design can compensate waviness repeatably.", "Tool compensation for print-through had not been published for this case.")
  ],
  "work_chronology": [
   C("February 2016", "Co-cured leading-edge design and tool.", "Design complete."),
   C("April 2016", "First co-cured article.", "No step; waviness 0.15 mm per 50 mm at front spar."),
   C("June 2016", "Cure-cycle trials (slower ramp, intermediate dwell).", "Waviness 0.12 mm."),
   C("August 2016", "Tool compensation by 0.05 mm surface relief.", "Waviness 0.09 mm."),
   C("October 2016", "Second article with combined measures.", "Waviness 0.08 mm; ILSS unchanged."),
   C("December 2016", "Gate review.", "Wind-tunnel article approved for 2017.")
  ],
  "outcome_and_boundary": [
   "Achieved a co-cured leading edge with no step and 0.08 mm waviness per 50 mm.",
   "Open for 2017: whether laminar flow extends to near 50% chord in wind-tunnel testing.",
   "No production tooling made."
  ],
  "era_notes": ERA_1617,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2016-012|2017"] = {
 "overview": ("In its final year the laminar-flow leading-edge workstream tests the 2016 co-cured design, which had no step and 0.08 mm waviness, in "
  "a wind tunnel. A 1.5 m span article was made and tested at representative Reynolds numbers. Infrared thermography showed how far laminar flow "
  "extended. First runs showed transition at 38% chord because of a local waviness bump at a stiffener run-out. After that region was reworked, "
  "laminar flow reached 48% chord, close to the 50% goal and judged sufficient. R&D ended in September 2017, and the design rules were codified. "
  "Industrial tooling and production introduction by the civil division are excluded from the claim."),
 "aif": None}

# ------------------------------------------------------------------ ARK-2017-001
D["ARK-2017-001|2017"] = {
 "overview": ("This workstream combines the two main ARK-P01 processes, in-situ consolidated skins (ARK-2016-001) and induction welding (ARK-2016-003), "
  "into a 3 x 2 m welded thermoplastic fuselage panel. Each process had been developed separately on coupons and elements. The open question was "
  "how they interact: welding heats the already-consolidated skin, which can re-melt plies and change their crystallinity and consolidation. The "
  "first panel, completed in November 2017, had a skin laid at 34 kg/h and six welded stringers. Ultrasonic C-scan found two weld disbonds, both "
  "where welding heat had locally re-melted and de-consolidated the skin under the weld flange. The interaction was confirmed as a real "
  "system-level problem for 2018."),
 "aif": None}

D["ARK-2017-001|2018"] = {
 "overview": ("In its final year at Arkwell the welded thermoplastic fuselage panel workstream resolves the weld-skin interaction found in 2017. The "
  "first 3 x 2 m panel had two weld disbonds where induction welding re-melted the in-situ consolidated skin under the stringer flanges. The team "
  "changed the skin lay-up under the weld flange, adding a polyetherimide film and modifying the top ply orientation. It also added heat sinking "
  "inside the skin tool. Panel 2, in March, had one disbond. Panel 3, in August, had none on C-scan. It passed compression-after-impact testing at "
  "98% of a co-consolidated reference. The panel design rules, data and staff transferred to the hive-down subsidiary on 1 January 2019."),
 "aif": {
  "programme": P01,
  "field_science_technology": "Materials science and engineering: polymer matrix composites - interaction of in-situ consolidation and induction welding in welded thermoplastic fuselage panels",
  "dates": "Project started January 2017; this period January-December 2018. Final year at Arkwell: transferred to the hive-down subsidiary on 1 January 2019.",
  "people": [RAG, FER],
  "baseline_facts": [
   "In 2017 Arkwell's first 3 x 2 m welded thermoplastic panel had two weld disbonds where induction welding re-melted the in-situ consolidated skin under the weld flange.",
   "The skin process gave 1.4% voids at 34 kg/h (ARK-2016-001); static induction welds reached ±9 °C uniformity and 91% of co-consolidated strength (ARK-2016-003).",
   "Each process had been developed separately; no published work had combined in-situ consolidated skins with induction-welded stiffeners at panel scale.",
   "Skin plies re-melted during welding lose consolidation pressure and can form voids, since the skin is not under the roller any more.",
   "Compression after impact (CAI) is the standard measure of damage tolerance for stiffened panels."
  ],
  "advance_facts": [
   "Weld stringers to in-situ consolidated skins without de-consolidating the skin.",
   "Produce a 3 x 2 m panel free of weld disbonds on C-scan.",
   "Achieve CAI strength within 5% of a co-consolidated reference panel."
  ],
  "uncertainties": [
   U("Whether skin plies can be protected from re-melting during welding while the interface still melts.", "The thermal margin between interface melt and skin re-melt is a few millimetres and tens of degrees."),
   U("Whether a polyetherimide film under the weld flange changes skin or weld properties.", "PEI is miscible with PAEK at the interface; its effect on crystallinity and strength was uncertain."),
   U("Whether in-tool heat sinking during welding causes skin distortion.", "The skin is already consolidated and may relax.")
  ],
  "work_chronology": [
   C("January 2018", "Root-cause analysis of 2017 disbonds by sectioning and DSC.", "Skin plies re-melted to 1.2 mm depth under flanges."),
   C("February 2018", "Coupon trials with PEI film and top-ply orientation change.", "Re-melt depth 0.4 mm."),
   C("March 2018", "Panel 2.", "One disbond; re-melt 0.5 mm at a tool hot spot."),
   C("May-June 2018", "In-tool heat sinking in skin tool.", "Re-melt 0.3 mm uniform."),
   C("August 2018", "Panel 3.", "No disbonds on C-scan."),
   C("October 2018", "CAI test of panel 3 and reference.", "98% of co-consolidated reference."),
   C("December 2018", "Write-up and handover.", "Design rules issued.")
  ],
  "outcome_and_boundary": [
   "Resolved: panel 3 free of disbonds with CAI at 98% of reference.",
   "The ARK-P01 programme, including this project, transferred to the civil division's hive-down subsidiary on 1 January 2019.",
   "Excluded: demerger preparation, production tooling and industrialisation."
  ],
  "era_notes": ERA_18,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

# ------------------------------------------------------------------ ARK-2017-002
D["ARK-2017-002|2017"] = {
 "overview": ("This workstream at Brackenford aims to detect lack-of-fusion defects during laser powder bed fusion builds, so that flight parts could "
  "need less X-ray CT inspection. Commercial melt-pool monitors flag anomalies but cannot reliably locate defects above 100 µm. Arkwell fitted a "
  "photodiode and a coaxial high-speed camera to an LPBF machine and recorded signals for 40 Ti-6Al-4V and Inconel 718 builds. All 40 were also "
  "CT-scanned. By December the team had registered signals to CT voxels and found that lack-of-fusion defects above 150 µm showed a characteristic "
  "drop in melt-pool intensity on the previous layer. Spatter and plume artefacts produced similar signals, so a classifier was needed. That "
  "became the 2018 question."),
 "aif": None}

D["ARK-2017-002|2018"] = {
 "overview": ("In 2018 the LPBF melt-pool monitoring workstream builds a classifier giving a defect probability for each layer region. It uses the "
  "photodiode and camera signals that were registered to CT scans in 2017. The challenge was separating real lack-of-fusion defects from spatter "
  "and plume artefacts. The team extracted 34 features from each signal, such as intensity drop, melt-pool area and spatter count, and trained a "
  "random forest classifier on 28 builds. It was tested on 12 held-out builds. Detection of defects above 150 µm reached 78%, but the false-call "
  "rate was 12% of layer regions, too high to cut inspection. Analysis showed missed defects were concentrated where heat had built up. Thermal-"
  "history features were therefore planned for 2019."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Engineering and technology: manufacturing process monitoring - in-situ detection of lack-of-fusion defects in laser powder bed fusion from melt-pool signals",
  "dates": "Project started January 2017; this period January-December 2018. Continues in 2019.",
  "people": [SOB, CAL],
  "baseline_facts": [
   "In 2017 Arkwell recorded photodiode and coaxial camera signals for 40 LPBF builds and registered them to X-ray CT; defects above 150 µm showed a characteristic intensity drop on the previous layer.",
   "Spatter and plume artefacts produce intensity changes similar to defect signals; simple thresholds gave over 30% false calls.",
   "Commercial monitors (2018) flag anomalies by threshold but do not locate defects reliably above 100 µm or estimate defect probability.",
   "Published research (to 2018) correlated melt-pool signals with porosity on small coupons, mostly single tracks or cubes; correlation on complex parts was weaker.",
   "To reduce CT inspection, detection must be at least 95% for defects above 150 µm with false calls below 5% of layer regions."
  ],
  "advance_facts": [
   "Produce a classifier that estimates defect probability per layer region from melt-pool signals.",
   "Separate defect signals from spatter and plume artefacts.",
   "Move towards 95% detection with false calls below 5%."
  ],
  "uncertainties": [
   U("Whether signal features can separate defects from spatter and plume.", "Both change intensity; it was not known whether any feature distinguishes them."),
   U("Whether a classifier trained on some geometries generalises to others.", "Heat accumulation differs by geometry and changes signals."),
   U("Whether registration error between signals and CT limits accuracy.", "Registration was within about 100 µm, close to the defect size.")
  ],
  "work_chronology": [
   C("January-February 2018", "Feature extraction: 34 features per layer region.", "Spatter count and melt-pool area distinguished most artefacts."),
   C("March-April 2018", "Random forest and SVM classifiers on 28 builds.", "Random forest best on cross-validation."),
   C("May-June 2018", "Testing on 12 held-out builds.", "Detection 78% for >150 µm; false calls 12%."),
   C("August 2018", "Registration improvement with fiducial markers.", "Registration error 60 µm; detection unchanged."),
   C("October 2018", "Analysis of missed defects.", "70% of misses in regions with high heat accumulation."),
   C("December 2018", "Gate review.", "Thermal-history features planned for 2019.")
  ],
  "outcome_and_boundary": [
   "Achieved 78% detection with 12% false calls: below target.",
   "Identified heat accumulation as the main cause of missed defects.",
   "No production deployment; monitor used only on development builds."
  ],
  "era_notes": ERA_18,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2017-002|2019"] = {
 "overview": ("In 2019 the LPBF monitoring workstream adds thermal-history features to the 2018 defect classifier. That classifier detected 78% of "
  "lack-of-fusion defects above 150 µm, but with 12% false calls, and most misses came where heat had built up. The new features describe each "
  "region's history: time since the laser last passed, local energy over recent layers, and distance to the part edge. Extra builds of complex "
  "geometry extended the training set to 60 builds. By November detection on held-out builds reached 95%, with false calls at 4%. That met the "
  "targets on the training geometries. Validation on real flight-part geometries was planned for 2020."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Engineering and technology: manufacturing process monitoring - thermal-history-aware classification of LPBF defects from in-situ signals",
  "dates": "Project started January 2017; this period January-December 2019. Continues in 2020 (final year).",
  "people": [SOB, CAL, DES],
  "baseline_facts": [
   "At the end of 2018 Arkwell's random forest classifier detected 78% of lack-of-fusion defects above 150 µm on held-out builds, with 12% false calls.",
   "70% of missed defects were in regions with heat accumulation, where melt-pool signals change for thermal reasons.",
   "Fiducial markers had brought registration between signals and CT to 60 µm.",
   "Published work (to 2019) reported thermal effects on melt-pool signals but no classifier using thermal history to separate them from defects at part scale.",
   "Targets: 95% detection, false calls below 5%."
  ],
  "advance_facts": [
   "Reach 95% detection of defects above 150 µm with false calls below 5%.",
   "Show that thermal-history features remove most heat-accumulation misses.",
   "Generalise across part geometries."
  ],
  "uncertainties": [
   U("Whether thermal history can be estimated from scan data well enough to correct signals.", "Real heat flow depends on geometry and powder conductivity."),
   U("Whether adding features overfits with limited CT-labelled data.", "Each build needs a CT scan; data is limited."),
   U("Whether results hold across geometries.", "Training builds may not represent flight parts.")
  ],
  "work_chronology": [
   C("February 2019", "Thermal-history features from scan vectors.", "Five features added."),
   C("April 2019", "20 extra builds of complex geometry with CT.", "Training set 60 builds."),
   C("June 2019", "Retraining and cross-validation.", "Detection 90%, false calls 7%."),
   C("August 2019", "Feature selection to reduce overfitting.", "Detection 93%, false calls 5%."),
   C("November 2019", "Testing on 12 held-out builds.", "Detection 95%, false calls 4%."),
   C("December 2019", "Gate review.", "Flight-part validation planned for 2020.")
  ],
  "outcome_and_boundary": [
   "Achieved 95% detection with 4% false calls on held-out development builds.",
   "Open for 2020: validation on flight-part geometries.",
   "No production deployment."
  ],
  "era_notes": ERA_1921,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

D["ARK-2017-002|2020"] = {
 "overview": ("In its final year the LPBF monitoring workstream validates the 2019 classifier, which detected 95% of defects with 4% false calls on "
  "development builds, on real flight-part geometries. Twenty-four builds of brackets, liners and ducts were monitored and CT-scanned. Detection "
  "was 94% with 5% false calls, enough for Arkwell's materials review board to accept the monitor as a basis for reducing CT sampling. R&D ended "
  "in October 2020. Roll-out of the monitor to production machines and changes to inspection procedures followed and are excluded."),
 "aif": None}

# ------------------------------------------------------------------ ARK-2019-006
D["ARK-2019-006|2019"] = {
 "overview": ("This workstream investigates building airframe parts larger than an LPBF machine's build chamber. Segments are built separately and "
  "joined, and the joined part is finish-machined. LPBF chambers in 2019 were limited to about 400 mm, while some airframe fittings are up to "
  "900 mm long. The question is whether joins between LPBF segments can match the parent material, especially in fatigue. In 2019 the team built "
  "Ti-6Al-4V segments with machined interfaces, joined them by laser welding, and tested 30 fatigue coupons across the joins. Fatigue strength "
  "across the joins was 30% below the parent material. Cracks started at fusion-zone porosity and at the change in microstructure. A revised join "
  "design and local post-weld heat treatment were planned for 2020."),
 "aif": None}

D["ARK-2019-006|2020"] = {
 "overview": ("In 2020 the hybrid LPBF and joining workstream addresses the 30% fatigue shortfall across joins found in 2019. The team redesigned the "
  "join with a stepped interface and a backing strip to reduce fusion-zone porosity. It also added local post-weld heat treatment to blend the "
  "microstructure. Some trials were delayed by COVID-19 site restrictions in the spring. By December, fatigue across joins was 15% below parent. "
  "CT found remaining porosity at weld start and stop points, which became the focus for 2021."),
 "aif": None}

D["ARK-2019-006|2021"] = {
 "overview": ("In its final year the hybrid LPBF and joining workstream closes the remaining fatigue gap. In 2020 joined Ti-6Al-4V segments reached 85% "
  "of parent fatigue strength, with porosity remaining at weld starts and stops. The team moved start and stop points into run-off tabs that are "
  "machined away, and changed laser ramp profiles. It also set CT acceptance criteria for joins. Fatigue across joins reached 92% of parent, "
  "within the 10% target. A 750 mm joined demonstrator fitting passed inspection. The method was codified in the group AM design and qualification "
  "standard, and the ARK-P02 programme closed."),
 "aif": {
  "programme": P02,
  "field_science_technology": "Materials science and engineering: metallurgy - fatigue of laser-welded joints between laser powder bed fusion titanium segments",
  "dates": "Project started January 2019; this period January-November 2021. R&D ended November 2021; ARK-P02 closed.",
  "people": [SOB2, FER, CAL],
  "baseline_facts": [
   "At the end of 2020 Arkwell's stepped-interface laser-welded joins between LPBF Ti-6Al-4V segments reached fatigue strength 15% below parent material, an improvement from 30% below in 2019.",
   "CT showed remaining porosity concentrated at weld start and stop points.",
   "LPBF build chambers (2021) were typically 400-500 mm; larger machines were emerging but expensive and not yet qualified.",
   "Published work on welding LPBF titanium showed fusion-zone porosity and microstructure mismatch reducing fatigue, with limited data on joining segments for flight parts.",
   "Target: fatigue across joins within 10% of parent, and CT acceptance criteria that allow qualification."
  ],
  "advance_facts": [
   "Achieve fatigue strength across LPBF segment joins within 10% of parent material.",
   "Establish CT acceptance criteria linking join porosity to fatigue.",
   "Enable LPBF parts larger than build chambers for airframe use."
  ],
  "uncertainties": [
   U("Whether moving starts and stops into run-off tabs removes the porosity without new defects.", "Tab geometry changes heat flow at the joint ends."),
   U("What CT porosity limit corresponds to fatigue within 10% of parent.", "The link between pore size, location and fatigue was not established for these joins."),
   U("Whether results on coupons hold for a 750 mm fitting with complex geometry.", "Distortion and residual stress grow with size.")
  ],
  "work_chronology": [
   C("February 2021", "Run-off tab design and laser ramp profiles.", "Start/stop porosity fell 80%."),
   C("April 2021", "Fatigue coupons (36) across revised joins.", "92% of parent fatigue strength."),
   C("June 2021", "Pore size versus fatigue study.", "Pores above 200 µm controlled failure; acceptance set at 150 µm."),
   C("August 2021", "750 mm demonstrator fitting built and joined.", "Distortion 0.4 mm before machining; within tolerance after machining."),
   C("October 2021", "Demonstrator CT and proof load.", "No indications above acceptance limit; passed proof load."),
   C("November 2021", "Codification in the group AM design and qualification standard.", "R&D ended; ARK-P02 closed.")
  ],
  "outcome_and_boundary": [
   "Resolved: joins reach 92% of parent fatigue, with CT acceptance at 150 µm.",
   "R&D ended November 2021 when the method was codified in the group AM standard.",
   "Excluded: later part-by-part introductions, which are production engineering."
  ],
  "era_notes": ERA_1921,
  "writer_only_plant": None, "writer_only_hard_negative": None}}

# ------------------------------------------------------------------ overview-only
D["ARK-2016-013|2016"] = {"overview": ("This workstream embeds fibre Bragg grating (FBG) optical strain sensors inside thermoplastic composite laminates. "
  "The aim is structures that can report impact damage and strain over their life. FBG sensors survive thermoset curing at about 180 °C, but "
  "thermoplastic processing at about 380 °C degrades standard acrylate-coated fibres and the gratings themselves. In 2016 the team embedded "
  "sensors in in-situ consolidated laminates at Thornmere and measured how many survived and how accurately they read strain. Only 30% of sensors "
  "survived processing, mostly where the fibres left the laminate edge. The team identified high-temperature polyimide coatings and new "
  "edge-exit designs to try in 2017."), "aif": None}
D["ARK-2016-013|2017"] = {"overview": ("In 2017 the embedded sensing workstream tests polyimide-coated fibre Bragg gratings and new edge ingress and "
  "egress designs, after only 30% of standard sensors survived thermoplastic processing in 2016. Gratings written to withstand higher temperatures "
  "were also trialled. Survival rose to 85%. Strain readings agreed with surface strain gauges to within 4% in four-point bending, but there was "
  "a small calibration offset after processing. The remaining question for 2018 was whether embedded sensors could detect and locate impacts on "
  "panels."), "aif": None}
D["ARK-2016-013|2018"] = {"overview": ("In its final year the embedded sensing workstream shows impact detection and location on thermoplastic panels "
  "fitted with 2017's polyimide-coated gratings, which had 85% survival. Twelve sensors were embedded in each of three 1 x 1 m panels, and "
  "drop-weight impacts were applied. Impacts above 10 J were detected every time and located within 30 mm, using an algorithm that compares "
  "strain changes between sensors. R&D ended in September 2018, and the method was documented. The sensing approach later informed Arkwell's "
  "structural twin work. The panels and records transferred with the civil division."), "aif": None}
D["ARK-2016-014|2016"] = {"overview": ("A one-off 2016 study of laser shock peening to improve fretting-fatigue life of titanium fan-blade roots. Laser "
  "shock peening drives deeper compressive residual stresses than shot peening, but how those stresses relax under fretting contact was not well "
  "understood. The team peened Ti-6Al-4V dovetail specimens at three laser intensities and ran fretting-fatigue tests on a dedicated rig. They "
  "measured residual stress before and after cycling by X-ray diffraction and hole drilling. The middle intensity gave a 2.1x life improvement "
  "over shot-peened specimens, and about 60% of the compressive stress was retained after 10^6 cycles. The highest intensity caused surface "
  "cracking. The study ended in December 2016 with a written report."), "aif": None}
D["ARK-2016-015|2016"] = {"overview": ("A one-off 2016 pilot that used a Hadoop and Spark cluster to search 20 years of unstructured maintenance records "
  "from Arkwell's supported fleets for early signs of corrosion. The records are free text written by technicians, full of abbreviations and "
  "inconsistent part names. The technical question was whether entities such as part, location and defect type could be extracted reliably enough "
  "to link findings across aircraft and years. The team built rule-based and statistical extraction (conditional random fields) and tested it on "
  "4,000 hand-labelled records. Extraction reached an F1 score of 0.62. That was enough to find two previously unnoticed corrosion clusters, but "
  "not enough for routine use. Building the cluster and analytics platform is excluded; only the extraction research is claimed."), "aif": None}
D["ARK-2016-016|2016"] = {"overview": ("A one-off 2016 project on why polyurethane erosion-protection coatings on composite leading edges fail early in "
  "service, and whether a new elastomeric binder could survive 50 hours on a whirling-arm rain-erosion rig. Analysis of failed coatings showed "
  "failure began with debonding at the primer, driven by repeated water-droplet impact stress waves, rather than by surface wear. Three binders "
  "were formulated and tested. Two failed below 30 hours through debonding. The third, with a lower-modulus primer layer, passed 50 hours in "
  "November 2016 with no debonding. The project ended with a materials specification."), "aif": None}
D["ARK-2016-017|2016"] = {"overview": ("A one-off 2016 project to repair corroded magnesium gearbox housings with aluminium cold-spray deposits. "
  "Magnesium is prone to corrosion, and cold spray can rebuild lost material without melting it. Two questions were open: the bond strength of "
  "aluminium on magnesium, and the galvanic corrosion risk at the boundary between them. The team sprayed coupons with three aluminium powders "
  "and two surface preparations. They measured bond strength by pull-off testing and ran salt-fog exposure tests. Unsealed deposits suffered "
  "galvanic attack at the edges within 300 hours. A sealed deposit with a chromate-free conversion coating passed 1,000 hours of salt-fog "
  "testing, with bond strength above 40 MPa. The project ended with a documented repair procedure."), "aif": None}
D["ARK-2016-019|2016"] = {"overview": ("A one-off 2016 project on suppressing helicopter blade-pass vibration in avionics racks. Vibration at the "
  "blade-pass frequency shortens the life of electronics. Passive isolators work poorly at this low frequency, because they would need to be very "
  "soft. The team fitted piezoelectric stack actuators to a rack mounting and developed an adaptive feed-forward controller that tracks rotor "
  "speed. On a shaker rig replaying recorded flight vibration, the system reduced vibration by 17 dB against a 20 dB target. Analysis showed the "
  "shortfall came from actuator authority at the highest vibration levels. The project ended in December 2016 with the limits documented."), "aif": None}
D["ARK-2016-021|2016"] = {"overview": ("This workstream seeks a low-cost MEMS attitude and heading reference for light and uncrewed aircraft, with "
  "gyro bias stability below 1 degree per hour. Commercial MEMS gyros in 2016 offered around 10 degrees per hour and shifted bias under engine "
  "vibration and temperature change. The team designed a vibration-isolated mount and characterised six MEMS gyro types under recorded vibration "
  "profiles from small aircraft. With the isolated mount, vibration-induced bias shift fell from 8 to 2 degrees per hour. After thermal cycling, "
  "however, bias shifted unpredictably by up to 6 degrees per hour. That pointed to packaging stress as the next problem."), "aif": None}
D["ARK-2016-021|2017"] = {"overview": ("In 2017 the MEMS attitude reference workstream investigates the bias shifts of up to 6 degrees per hour that "
  "appeared after thermal cycling in 2016. Finite-element modelling and tests on decapped sensors showed that stress from the die attach "
  "changed with temperature history, moving the gyro's resonant behaviour. The team tested stress-isolating die attach using a soft adhesive and "
  "an isolation frame. Bias shift after cycling fell to 1.8 degrees per hour. That was closer, but still above target. A compensation model using "
  "temperature history was planned for 2018."), "aif": None}
D["ARK-2016-023|2016"] = {"overview": ("This workstream develops wire-arc additive manufacture (WAAM) of large titanium airframe frames up to 2 m "
  "long. WAAM deposits metal from wire with an arc, so it is fast and suited to large parts, but titanium picks up oxygen if not fully shielded. "
  "Parts distort as heat builds up, and large columnar grains give direction-dependent properties. In 2016 the Brackenford team developed a "
  "trailing local shield to protect hot deposits. This held oxygen pick-up within specification, below 0.2%. Distortion of 1 m walls remained "
  "above 3 mm, and grains were coarse and columnar, several millimetres long. Inter-pass rolling was chosen for 2017."), "aif": None}
D["ARK-2016-023|2017"] = {"overview": ("In 2017 the WAAM titanium workstream adds inter-pass cold rolling. A roller deforms each deposited layer before "
  "the next is added, which refines grains and relieves stress. The open question was how rolling load interacts with deposition heat input, "
  "since too little load does nothing and too much damages the wall. The team tested loads of 25, 50 and 75 kN on straight walls. 50 kN refined "
  "grains to under 1 mm and cut distortion of 1 m walls from 3 mm to 1.4 mm. 75 kN caused wall buckling. Fatigue performance in different "
  "directions was the next question."), "aif": None}
D["ARK-2016-023|2018"] = {"overview": ("In 2018 the WAAM titanium workstream tests whether 2017's rolled deposits, with refined grains and 1.4 mm "
  "distortion, show different fatigue strength depending on build direction. This had not been characterised for rolled WAAM titanium. Forty-"
  "eight fatigue specimens were cut in the build, travel and diagonal directions and tested. Without rolling, the difference between directions "
  "was 25%. With 50 kN rolling it fell to 12%, close to the 10% target. Residual stress mapping showed the remaining difference came from layer-"
  "boundary features."), "aif": None}
D["ARK-2016-023|2019"] = {"overview": ("In its final year the WAAM titanium workstream demonstrates a 2 m airframe frame. It uses 2018's rolled process, "
  "which had a 12% difference in fatigue strength between directions. Rolling parameters were adjusted at layer boundaries, and a stress-relief "
  "step was added. The frame was built in two halves and finish-machined. Distortion was 0.8 mm, and the directional fatigue difference was 9%, "
  "within the 10% target. R&D ended in November 2019. Production introduction of WAAM frames is excluded."), "aif": None}
D["ARK-2017-005|2017"] = {"overview": ("A one-off 2017 study that tested candidate ultra-high-temperature ceramics, zirconium and hafnium diborides with "
  "silicon carbide additions, in an arc-jet heater. The 2016 feasibility study had identified these as candidates for sharp leading edges in very "
  "high-temperature flows. Coupons were exposed to high-enthalpy flow at surface temperatures of 1,900-2,100 °C. They suffered oxidation recession "
  "of about 0.5 mm in 120 seconds, and their oxide scale spalled on cooling. The study concluded that monolithic ultra-high-temperature ceramics "
  "could not meet the durability needed, and pointed to ceramic matrix composites. It informed the later ARK-P06 high-temperature materials "
  "programme."), "aif": None}
D["ARK-2019-007|2019"] = {"overview": ("A one-off 2019 project to see whether hot-pressed magnesium aluminate spinel windows could replace sapphire in "
  "airborne camera pods. Spinel has good optical transmission from visible to mid-wave infrared and is cheaper to shape than sapphire, but "
  "rain-erosion resistance at flight speeds was uncertain. Windows from two powder routes were tested for transmission and on a whirling-arm "
  "rain-erosion rig. The standard powder route showed grain-boundary pull-out and lost 15% transmission after erosion. A finer-grained powder "
  "route held transmission loss below 3% and met the target in October 2019. The project then ended."), "aif": None}

EXTRA = {
 "ARK-2017-002|2020": "The validation data set of 24 CT-scanned builds and the classifier description were archived as part of the technical-close record.",
 "ARK-2019-006|2020": "Distortion of joined segments stayed within 0.5 mm before machining, so geometry was not the limiting factor; 30 further coupons were tested across the revised joins.",
 "ARK-2019-006|2021": "Later introductions of joined parts are production engineering and fall outside the claim.",
 "ARK-2016-013|2017": "All trials used development panels at Thornmere, with 40 sensors embedded across eight laminates; no parts were supplied to customers.",
 "ARK-2016-013|2018": "The work transferred to the hive-down subsidiary on 1 January 2019.",
 "ARK-2016-016|2016": "Qualifying the coating for production use was not part of the project.",
 "ARK-2016-021|2017": "Tests used 24 sensors over 50 thermal cycles from -40 to +70 °C.",
 "ARK-2016-023|2017": "Oxygen pick-up stayed below 0.2% with the 2016 shield throughout.",
 "ARK-2016-023|2018": "Specimens were cut from four walls built in 2017. Adjusting rolling at layer boundaries was planned for 2019, together with a stress-relief step before machining.",
 "ARK-2016-023|2019": "Fatigue was confirmed on 36 specimens cut from offcuts. The process parameters and inspection criteria were documented at the technical-close gate, and oxygen pick-up stayed below 0.2%.",
 "ARK-2017-005|2017": "Twelve coupons were tested in total.",
 "ARK-2019-007|2019": "Twelve windows were tested in total, six from each powder route.",
}
for _k, _s in EXTRA.items():
    D[_k]["overview"] += " " + _s

# ------------------------------------------------------------------ write + validate
EXPECTED = {
 "ARK-2016-001": [2016, 2017, 2018], "ARK-2016-002": [2016, 2017], "ARK-2016-003": [2016, 2017, 2018],
 "ARK-2016-004": [2016, 2017], "ARK-2016-005": [2016, 2017, 2018, 2019, 2020], "ARK-2016-012": [2016, 2017],
 "ARK-2017-001": [2017, 2018], "ARK-2017-002": [2017, 2018, 2019, 2020], "ARK-2019-006": [2019, 2020, 2021],
 "ARK-2016-013": [2016, 2017, 2018], "ARK-2016-014": [2016], "ARK-2016-015": [2016], "ARK-2016-016": [2016],
 "ARK-2016-017": [2016], "ARK-2016-019": [2016], "ARK-2016-021": [2016, 2017], "ARK-2016-023": [2016, 2017, 2018, 2019],
 "ARK-2017-005": [2017], "ARK-2019-007": [2019],
}
AIF = {("ARK-2016-001", y) for y in (2016, 2017, 2018)} | {("ARK-2016-002", y) for y in (2016, 2017)} | \
      {("ARK-2016-003", y) for y in (2016, 2017, 2018)} | {("ARK-2016-004", y) for y in (2016, 2017)} | \
      {("ARK-2016-005", y) for y in (2017, 2018, 2019, 2020)} | {("ARK-2016-012", 2016), ("ARK-2017-001", 2018),
       ("ARK-2017-002", 2018), ("ARK-2017-002", 2019), ("ARK-2019-006", 2021)}
keys = {f"{p}|{y}" for p, ys in EXPECTED.items() for y in ys}
assert set(D) == keys, (set(D) ^ keys)
import re
for k, v in D.items():
    p, y = k.split("|"); y = int(y)
    n = len(v["overview"].split())
    assert 100 <= n <= 200, (k, n)
    if (p, y) in AIF:
        a = v["aif"]; assert a, k
        assert 5 <= len(a["baseline_facts"]) <= 8, (k, "baseline", len(a["baseline_facts"]))
        assert 3 <= len(a["advance_facts"]) <= 6, (k, "adv")
        assert 3 <= len(a["uncertainties"]) <= 5, (k, "unc")
        assert 5 <= len(a["work_chronology"]) <= 9, (k, "chron", len(a["work_chronology"]))
        assert 3 <= len(a["outcome_and_boundary"]) <= 5, (k, "out")
        assert len(a["field_science_technology"].split()) <= 35, (k, "field")
    else:
        assert v["aif"] is None, k
txt = json.dumps(D)
assert "£" not in txt
bad = re.findall(r"missile|weapon|munition|combat|warhead|seeker|Ramanathan|Wierzbicki|Gallacher|Achterberg|Ingham|Mensah", txt, re.I)
assert not bad, bad
OUT.write_text(json.dumps(D, indent=1, ensure_ascii=False) + "\n")
print("ok", len(D), "entries,", sum(1 for v in D.values() if v["aif"]), "AIF")
