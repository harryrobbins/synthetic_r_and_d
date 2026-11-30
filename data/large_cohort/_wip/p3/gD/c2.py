from lib import *
ERA_MID = "Use 2018-20 terms: 'pulsed electric field (PEF)', 'cell disintegration index', 'energy efficiency', 'carbon reduction'; 'net zero' only from mid-2019 (UK target legislated June 2019). Avoid: 'digital twin' as a product term, 'machine learning control', 'electrified oven', 'AI'."
PEF_PEOPLE = ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
              "Dr Chidi Okafor, Principal Process Engineer, Thermal Systems (competent professional)",
              "Dr Fiona Leckie, Principal Scientist, Nutrition & Reformulation, oil uptake and acrylamide (competent professional)"]

write(2019, "FCB-2019-004",
 "THERMA's second phase moves from heat input to non-thermal pretreatment. Pulsed electric field (PEF) treatment applies short, high-voltage pulses to whole potatoes, opening cell membranes so that tubers slice more cleanly, lose less starch and take up less oil when fried. PEF was used commercially for French fries, but crisp slices (1.3 mm) fry differently and Kestle uses several varieties held in store for up to eight months. In FY2019 the team installed a 4 t/h pilot PEF chamber at Stanmoor and ran 38 trials on four varieties at storage ages of one to eight months. On fresh tubers slicing force fell 22% and oil content 5%, but on tubers stored six months or more the effect dropped to 9% and 2%, because tuber conductivity and cell structure change in storage. Work continues into FY2020 on adapting the dose to the incoming crop.",
 {"project_name": "Pulsed electric field pretreatment of crisping potatoes",
  "programme": THERMA + "phase 2 (2019-21): non-thermal processing and heat recovery to cut energy and oil use",
  "field_science_technology": "Engineering: food process engineering - pulsed electric field electroporation of plant tissue and its effect on slicing and oil uptake during frying",
  "dates": "Project start September 2018; FY2019 phase September 2018 to June 2019; continues into FY2020",
  "people": PEF_PEOPLE,
  "baseline_facts": [
   "By 2018 PEF pretreatment of whole potatoes was used commercially for French fry lines, where published results showed 20-30% lower cutting force and reduced shattering at specific energies of about 1 kJ/kg.",
   "Published work on crisps was limited to laboratory studies on single varieties freshly harvested; results on 1.3 mm crisp slices and on stored tubers were not reported.",
   "Kestle crisps are made from four main varieties stored for up to eight months at 8-10 C; tuber dry matter and reducing sugar change through storage.",
   "Tuber electrical conductivity varies with variety, temperature and storage age, so a fixed field strength delivers different degrees of cell disintegration.",
   "Kestle crisps averaged 33.5% oil content in FY2018; slicer blade life on the Stanmoor lines was about 6 hours.",
   "THERMA phase 1 (hybrid baking) had closed in February 2018; this project starts a new phase with its own baseline in non-thermal technologies."],
  "advance_facts": [
   "Reduce slicing force by at least 25% and crisp oil content by at least 7% across all four varieties and storage ages, with no loss of crunch.",
   "Establish how variety and storage age change the PEF dose needed to reach a target cell disintegration index (CDI), which was not published for crisping potatoes.",
   "Develop a dose-control method that adapts treatment to incoming tubers, making PEF robust for a stored crop."],
  "uncertainties": [
   U("Whether PEF benefits seen in fries would transfer to thin crisp slices, where oil uptake is mostly surface-controlled.", "Oil uptake in crisps happens largely during cooling at the slice surface; whether membrane opening affects it could not be predicted from fry studies."),
   U("How storage age changes the response of tubers to PEF.", "Cell wall and membrane changes during storage are documented, but their effect on electroporation of crisping varieties was not."),
   U("Whether PEF would raise acrylamide by releasing reducing sugars into the slice surface.", "Electroporation increases solute leaching; whether this lowers or raises surface sugars before frying was unknown."),
   U("How to measure dose effect fast enough to control it on a continuous line.", "CDI is normally measured offline by impedance analysis; an in-line surrogate had not been demonstrated for potatoes.")],
  "work_chronology": [
   C("September 2018", "Installed a 4 t/h pilot PEF treatment chamber ahead of a pilot slicer and batch fryer at Stanmoor.", "Commissioned at field strengths of 0.5-2.0 kV/cm and specific energies of 0.3-2.0 kJ/kg."),
   C("October to December 2018", "Ran 22 trials on four varieties at one to three months' storage.", "Slicing force down 22% and oil content down 5% (33.5% to 31.8%) at 1.0 kJ/kg; crunch unchanged in sensory testing (n=60)."),
   C("January 2019", "Measured CDI and conductivity on 400 tubers across storage ages.", "Conductivity rose 35% between one and eight months' storage; CDI at fixed dose fell from 0.48 to 0.29."),
   C("February to April 2019", "Ran 16 trials on tubers stored six to eight months.", "Slicing force reduction only 9%, oil reduction 2%; higher doses (2 kJ/kg) caused slice softening and 6% breakage."),
   C("May 2019", "Measured acrylamide on 120 batches with and without PEF.", "PEF with a 30 s wash reduced acrylamide by 11%; without washing it rose 8%."),
   C("June 2019", "Tested tuber impedance at intake as a predictor of required dose.", "Intake impedance predicted CDI response with R2 0.81; basis for adaptive dosing in FY2020.")],
  "outcome_and_boundary": [
   "Resolved: PEF transfers to crisps on fresh tubers, and the acrylamide effect is understood (wash step needed).",
   "Unresolved: performance on stored tubers (9% slicing force, 2% oil) is well below target; adaptive dosing is the FY2020 work.",
   "All trials were on the pilot chamber; crisps made were trial material, not sold.",
   "No production-line PEF equipment was bought or installed in FY2019."],
  "era_notes": ERA_MID})

write(2019, "FCB-2018-002",
 "Final phase of THERMA's in-line frying-oil quality sensing at Stanmoor. In FY2018 prototype dielectric probes tracked total polar compounds well on one oil blend (R2 0.88) but drifted as starch and seasoning residues fouled the probe, and calibration did not transfer between sunflower and rapeseed blends. From July to December 2018 the team developed a probe with a heated, self-cleaning face, using brief temperature pulses to shed residues, and built a calibration that corrects for blend using a second dielectric frequency. Across a 10-week trial on three blends the probe tracked laboratory polar compounds with R2 0.94 and drift under 0.5 percentage points per week. The method was codified in December 2018. Installing probes on all fryers was routine engineering and is excluded.")

write(2020, "FCB-2019-004",
 "Final year of the PEF pretreatment project for Kestle crisps. FY2019 had shown a 22% cut in slicing force on fresh tubers, but only 9% on tubers stored six months or more, and intake impedance was found to predict the needed dose (R2 0.81). In FY2020 the team built an adaptive dosing loop that sets field strength and pulse frequency from impedance measured on each incoming load, and tested it across the 2019 crop from harvest to February 2020. Slicing force fell 30% and oil content 8% (from 33.5% to 30.8%) across all four varieties and storage ages, with crunch unchanged and acrylamide 10% lower with the wash step. The method was codified in February 2020, just before the pandemic closed the pilot hall. Installing PEF units on the production lines is excluded.",
 {"project_name": "Pulsed electric field pretreatment of crisping potatoes",
  "programme": THERMA + "phase 2 (2019-21): non-thermal processing and heat recovery",
  "field_science_technology": "Engineering: food process engineering - adaptive dosing of pulsed electric field treatment for variable stored potato tissue",
  "dates": "Project running since September 2018; FY2020 phase July 2019 to February 2020 (R&D ended at codification, 21 February 2020)",
  "people": PEF_PEOPLE,
  "baseline_facts": [
   "At the end of FY2019, PEF at a fixed 1.0 kJ/kg cut slicing force 22% and oil content 5% on fresh tubers, but only 9% and 2% on tubers stored six to eight months.",
   "Ferngrove found that tuber conductivity rises about 35% over eight months' storage and the cell disintegration index (CDI) at fixed dose falls from 0.48 to 0.29.",
   "Raising the dose to 2 kJ/kg on stored tubers softened slices and raised breakage to 6%, so a fixed higher dose was not an option.",
   "Intake impedance measured in June 2019 predicted CDI response with R2 0.81, but no closed-loop PEF dosing had been reported for potatoes.",
   "Commercial PEF systems for fries ran at fixed settings chosen per season; suppliers offered no adaptive control.",
   "A 30 s post-PEF wash was needed to avoid an 8% acrylamide increase."],
  "advance_facts": [
   "Adaptive PEF dosing that holds CDI at 0.45 plus or minus 0.05 for all four varieties across eight months' storage.",
   "Slicing force reduction of at least 25% and oil reduction of at least 7% on all tubers, without softening or loss of crunch.",
   "A codified dose model linking intake impedance to field strength and pulse number, transferable to other potato products."],
  "uncertainties": [
   U("Whether a single impedance measurement per load can represent tubers that vary within the load.", "Within-load variation in size and dry matter was not characterised against PEF response."),
   U("Whether raising pulse number rather than field strength would avoid the softening seen at high dose.", "The separate effects of field strength and pulse number on stored potato tissue were not published."),
   U("Whether the dose model would hold for a new crop year.", "Crop-year effects on tuber composition can shift the impedance-response relationship; this could only be tested across the 2019 harvest."),
   U("Whether oil reductions would hold at production fry rates.", "Pilot batch frying differs from continuous frying in oil turnover and slice residence time.")],
  "work_chronology": [
   C("July 2019", "Measured within-load variation on 30 loads of 2018-crop tubers.", "Impedance coefficient of variation 7% within loads, against 24% between loads: one reading per load adequate."),
   C("August to September 2019", "Separated field-strength and pulse-number effects in a 3x3 design on stored tubers.", "Pulse number raised CDI with less softening; breakage held under 1.5% at 1.6 kJ/kg delivered as more, weaker pulses."),
   C("October 2019", "Built and commissioned an adaptive dosing loop on the pilot chamber.", "Dose set automatically within 4 s of impedance reading."),
   C("November 2019 to January 2020", "Ran 41 trials on 2019-crop tubers from harvest to five months' storage, with the pilot continuous fryer.", "CDI held at 0.44-0.48; slicing force down 30%; oil 30.8% (down 8%)."),
   C("January 2020", "Ran sensory tests (n=90) and acrylamide tests on 160 batches.", "Crunch and flavour at parity; acrylamide 10% lower with the 30 s wash."),
   C("February 2020", "Issued the dose model and close-out report.", "Method codified 21 February 2020; slicer blade life up from 6 to 8.5 hours in trials.")],
  "outcome_and_boundary": [
   "Resolved: adaptive dosing gives consistent PEF benefit across varieties and storage ages; all targets met.",
   "R&D ended on 21 February 2020 at codification, before the March 2020 pilot-hall closure, which therefore did not affect the work.",
   "Excluded: buying and installing PEF units on the Stanmoor production lines and operator training.",
   "Trial crisps were not sold."],
  "era_notes": ERA_MID})

write(2020, "FCB-2020-005",
 "A THERMA phase 2 project to recover heat from the flue gas of the gas-fired band ovens at Kelbridge Biscuit Works. About 25% of oven input energy leaves as hot flue gas at 220-260 C. A condensing economiser could recover much of this, but biscuit oven flue gas carries fat aerosols and, once cooled below its dew point, forms acidic condensate that fouls and corrodes heat-exchanger surfaces. In FY2020 the team fitted a pilot economiser to one oven exhaust and tested three surface coatings and two cleaning regimes. Uncoated stainless tubes lost 40% of their heat transfer within three weeks; a fluoropolymer-coated tube held 85% after six weeks. The pandemic paused trials from March to June 2020. Work continues into FY2021.")

write(2021, "FCB-2020-005",
 "Final phase of THERMA's flue-gas heat recovery project on Kelbridge band ovens. FY2020 had shown that uncoated condensing economiser tubes fouled quickly with fat aerosol and acidic condensate, while a fluoropolymer-coated tube kept 85% of its heat transfer after six weeks. In FY2021 the team extended trials to 16 weeks, added an automatic hot-water spray clean triggered by measured pressure drop, and tested how far the flue gas could be cooled before condensate pH fell below 3.5. The coated economiser with triggered cleaning recovered 9% of oven input energy, with heat transfer held above 80% over 16 weeks. The design was codified in March 2021; fitting economisers to other ovens is excluded.")

write(2021, "FCB-2021-011",
 "A THERMA phase 2 project to build a computational model of the seasoning-powder spray dryer at Stanmoor, calibrated against plant data, that predicts particle size and stickiness for new seasoning recipes. Reduced-salt and reduced-sugar seasonings from the BALANCE and SWEETSPOT programmes behave differently in drying: some stick to the chamber wall and build deposits. In FY2021 the team combined a CFD model of the chamber's airflow and droplet trajectories with a particle drying model, and calibrated it with temperature and humidity probes added to the dryer. The model predicted outlet moisture within 0.3% and median particle size within 8%, but did not yet predict wall deposition. Work continues into FY2022.")

write(2022, "FCB-2021-011",
 "Final phase of the spray-dryer model for Stanmoor seasonings. In FY2021 the calibrated CFD and drying model predicted outlet moisture within 0.3% and particle size within 8%, but not wall deposition. In FY2022 the team added a stickiness criterion based on each recipe's glass transition temperature, measured by calorimetry for 14 recipes, and tracked where particles hit the wall above their sticky point. The model then ranked deposition risk correctly for 12 of 14 recipes and predicted the location of the main deposit band. The model was codified in April 2022. It later served as part of the baseline for FORESIGHT's hybrid dryer models. Routine use of the model for recipe screening is excluded.")
