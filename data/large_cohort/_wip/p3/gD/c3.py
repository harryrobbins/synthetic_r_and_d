from lib import *
ERA_LATE = "Use 2021-25 terms: 'net zero', 'decarbonisation', 'electrification', 'heat flux mapping', 'model-based feedforward control', 'off-peak tariff'. Avoid buzzwords not tied to the work ('AI-driven oven', 'smart factory'); do not describe the oven as a digital twin product; no generative AI terms."
EO_PEOPLE = ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Chidi Okafor, Principal Process Engineer, Thermal Systems, project lead (competent professional)",
             "Dr Joanna Threlfall, Chief R&D Officer from October 2021, cereal science (competent professional)",
             "Dr Lucy Penhallow, Sensory Science Manager (competent professional)"]
EO_NAME = "Electrified band ovens for biscuit baking"
EO_PROG = THERMA + "phase 3 (2022-25): electrification of thermal processes for the 2030 net-zero-operations target"

write(2022, "FCB-2022-003",
 "THERMA's third phase starts here. Energy prices and Ferngrove's 2030 net-zero-operations target led the process team to test whether the gas-fired band ovens that bake Halloway's biscuits can be replaced with electric heating. Gas burners supply heat and also add water vapour from combustion, and their heat flux profile is what Ferngrove's recipes were developed around. Electric ovens existed for small batch bakeries but not at 1.2 m band width and 2.5 t/h. In FY2022 the team built a single 6 m electric pilot zone with resistive radiant elements and forced convection on the Innovation Centre pilot band oven, mapped its heat flux, and matched gas-baked colour (L* 62 plus or minus 2) in that zone. Bakes were 4% lower in lift and showed more checking, which pointed to the missing combustion humidity. Work continues into FY2023 with a full-length pilot oven.",
 {"project_name": EO_NAME, "programme": EO_PROG,
  "field_science_technology": "Engineering: heat and mass transfer - replicating direct-fired gas heat flux and oven atmosphere with electric radiant and convective heating in continuous biscuit baking",
  "dates": "Project start September 2021; FY2022 phase September 2021 to June 2022; continues into FY2023",
  "people": EO_PEOPLE,
  "baseline_facts": [
   "Halloway's biscuits are baked on 80 m direct-fired gas band ovens; after the 2018 hybrid entry-zone work, line 3 uses 353 kWh of gas per tonne of baked product.",
   "Electric ovens in 2021 were used in artisan and in-store bakeries and in some small indirect tunnel ovens; no published data or supplier reference covered electric baking at 1.2 m band width and 2.5 t/h.",
   "Ferngrove's heat-flux mapping of line 3 showed zone 1 delivering about 18 kW/m2 total, roughly 55% radiant, with a characteristic profile that the recipes depend on.",
   "Combustion of natural gas in a direct-fired oven adds water vapour; measured zone 1-2 humidity on line 3 was about 0.12 kg water per kg dry air, and its contribution to crust formation had never been isolated because gas ovens cannot be run without it.",
   "Published work on electric radiant baking reported faster surface drying and colour development than gas at equal temperatures, but only for bread and at small scale.",
   "THERMA's earlier phases (hybrid baking to 2018; PEF and heat recovery to 2021) improved gas ovens; they did not address replacing combustion."],
  "advance_facts": [
   "Reproduce the gas-fired heat flux profile and bake quality (colour L* 62 plus or minus 2, lift within 2%, checking at or below 0.8%) with all-electric heating in a pilot zone, then across a full-length oven.",
   "Quantify the separate role of combustion humidity in crust formation and lift for biscuit doughs, which could not be measured before.",
   "Specific energy below 270 kWh per tonne of electricity, so that the oven is viable on a low-carbon supply.",
   "No electric oven at this scale and product type had been demonstrated in the field."],
  "uncertainties": [
   U("Whether resistive radiant elements plus forced convection could match the gas zone's heat flux magnitude and radiant fraction.", "Element emission spectrum and view factors differ from flame and hot-gas radiation; the achievable profile could only be found by building and mapping a zone."),
   U("How much of crust formation, lift and checking depends on combustion humidity.", "In gas ovens humidity cannot be separated from heating; no data existed on biscuit behaviour in a dry, electrically heated atmosphere."),
   U("Whether element surface temperatures needed for the flux would scorch dough or degrade elements in a fat-laden atmosphere.", "Element life and fat-aerosol fouling at these temperatures in a biscuit oven had not been reported."),
   U("Whether colour, lift and moisture could be matched simultaneously or would need different settings.", "The three respond differently to radiant and convective heat; the interaction for these doughs was unknown.")],
  "work_chronology": [
   C("September 2021", "Mapped heat flux and humidity along gas line 3 at 20 positions over 10 runs.", "Zone 1 total flux 18.0 kW/m2 (55% radiant); zone 1-2 humidity 0.12 kg/kg."),
   C("November 2021", "Built a 6 m electric pilot zone (240 kW resistive radiant elements, two convection fans) replacing gas zone 1 on the Innovation Centre pilot oven.", "Commissioned; first mapping gave 16.5 kW/m2 at 62% radiant."),
   C("January 2022", "Re-spaced elements and added reflectors; remapped.", "Flux 17.8 kW/m2 at 56% radiant, within 2% of the gas profile."),
   C("February to April 2022", "Ran 38 bakes of rich tea and digestive doughs through the electric zone with gas downstream zones.", "Colour L* 61.6-62.8 (in specification); lift 4% below gas-only bakes; checking 1.9% against 0.8%."),
   C("May 2022", "Measured zone humidity and dough surface temperature.", "Electric zone humidity 0.04 kg/kg against 0.12 for gas; surface set 9 s earlier, consistent with reduced lift."),
   C("June 2022", "Inspected elements after 300 operating hours.", "Light fat deposits; no measurable output loss; specific energy in the zone equivalent to 262 kWh/t.")],
  "outcome_and_boundary": [
   "Resolved: an electric zone can match gas heat flux and colour; electric specific energy (262 kWh/t equivalent) is well below gas (353 kWh/t).",
   "Identified but unresolved: lower lift (4%) and higher checking (1.9%) caused by the missing combustion humidity.",
   "Next year: a full-length electric pilot oven with humidity control.",
   "All bakes were on the pilot oven; no production oven was changed and no product was sold."],
  "era_notes": ERA_LATE})

write(2023, "FCB-2022-003",
 "Second year of THERMA's electrified band oven. In FY2022 a single electric pilot zone matched gas heat flux and colour, but biscuits had 4% less lift and 1.9% checking, traced to the absence of combustion humidity (0.04 against 0.12 kg water per kg dry air). In FY2023 Ferngrove built a 24 m, four-zone all-electric pilot oven at Kelbridge Biscuit Works and studied the oven atmosphere. With no gas anywhere in the oven, the crust set earlier, lift fell 11% and checking rose to 4.8%. Controlled steam injection in zones 1 and 2, sized from humidity measurements, restored lift to within 3% of gas bakes and cut checking to 1.2%. Specific energy across the oven was 264 kWh/t. Work continues into FY2024 on how the oven responds to changes in load.",
 {"project_name": EO_NAME, "programme": EO_PROG,
  "field_science_technology": "Engineering: heat and mass transfer - humidity control of an all-electric band oven atmosphere to reproduce combustion-driven crust formation in biscuit baking",
  "dates": "Project running since September 2021; FY2023 phase July 2022 to June 2023 (full-length pilot oven commissioned January 2023); continues into FY2024",
  "people": EO_PEOPLE,
  "baseline_facts": [
   "At the end of FY2022 a single 6 m electric zone matched the gas zone's heat flux (17.8 against 18.0 kW/m2) and colour (L* 61.6-62.8).",
   "In that zone, humidity was 0.04 kg water per kg dry air against 0.12 in the gas oven, and the dough surface set 9 s earlier.",
   "Bakes through the electric zone showed 4% less lift and 1.9% checking, against 0.8% for gas-only bakes.",
   "The FY2022 bakes still had gas zones downstream, so the effect of a fully electric oven atmosphere was unknown.",
   "Steam injection is standard in bread ovens for crust gloss, at much higher humidity; no published dosing method existed for thin biscuit doughs where excess humidity causes blistering and slow drying.",
   "Electric zone specific energy was equivalent to 262 kWh/t against 353 kWh/t of gas on the hybrid line."],
  "advance_facts": [
   "An all-electric, full-length oven producing biscuits with lift within 3% and checking at or below 1.2% of gas-baked product, on the way to full parity.",
   "A humidity dosing method that reproduces the role of combustion moisture for biscuit doughs, quantified by zone.",
   "Specific energy for the whole oven below 270 kWh/t."],
  "uncertainties": [
   U("How a fully electric, dry atmosphere would change crust formation across all zones, not just the first.", "Moisture leaving the dough in later zones also affects atmosphere and drying; the full-oven effect could not be inferred from one zone."),
   U("How much steam, in which zones, would recover lift without blistering or lengthening the bake.", "The window between too little humidity (early crust set) and too much (blistering, wet centres) for these doughs had not been mapped."),
   U("Whether steam injection would erode the energy advantage.", "Steam raising energy depends on the dose needed, which was unknown until the window was found."),
   U("Whether results would hold for the high-sugar ginger dough, which browns faster.", "Sugar content changes how surface moisture affects colour and crust; separate trials were needed.")],
  "work_chronology": [
   C("July to December 2022", "Designed and built a 24 m four-zone all-electric pilot oven (960 kW radiant and convective) on the Kelbridge Biscuit Works pilot line.", "Commissioned January 2023; heat flux in all zones within 3% of the gas line 3 profile."),
   C("January 2023", "Ran 24 baseline bakes without humidity control.", "Lift 11% below gas bakes; checking 4.8%; zone 1-2 humidity 0.03 kg/kg."),
   C("February 2023", "Fitted steam injection lances in zones 1 and 2 with humidity sensors.", "Humidity controllable from 0.03 to 0.18 kg/kg."),
   C("March to April 2023", "Ran 48 bakes across 6 humidity levels on rich tea and digestive doughs.", "Best setting 0.10 kg/kg in zone 1 and 0.07 in zone 2: lift within 3% of gas, checking 1.2%; blistering above 0.14 kg/kg."),
   C("May 2023", "Ran 16 ginger dough bakes at the best setting.", "Colour 1.5 L* units darker than target; reduced zone 1 radiant share to bring it within specification."),
   C("June 2023", "Measured whole-oven specific energy including steam raising.", "264 kWh/t, against 353 kWh/t gas; sensory panel (n=72) found no difference for rich tea and digestive.")],
  "outcome_and_boundary": [
   "Resolved: the role of combustion humidity is quantified, and steam dosing recovers lift (within 3%) and cuts checking to 1.2%.",
   "Open: full parity on checking (0.8%) and the oven's response to load changes (gaps and restarts on the band), the FY2024 work.",
   "The pilot oven is a test facility; no production line was converted and pilot output was not sold.",
   "Energy figures are pilot measurements, not production performance."],
  "era_notes": ERA_LATE})

write(2024, "FCB-2022-003",
 "Third year of the electrified band oven. FY2023's 24 m all-electric pilot oven, with steam dosing, matched gas-baked lift within 3% and cut checking to 1.2%. Production ovens, however, see constant load changes: gaps on the band, product changes and restarts after stoppages. Gas burners in a refractory-lined oven ride through these; electric elements and the lighter oven structure do not. In FY2024 trials showed that after a 5-minute gap the first 4 m of product came out up to 7 L* units too dark. The team developed model-based feedforward control that uses an upstream dough-sheet sensor to anticipate load and pre-adjusts element power and steam. This brought colour within 2.5 L* units in three of four load-change scenarios, but restarts after stops longer than 20 minutes still failed. Work continues into FY2025.",
 {"project_name": EO_NAME, "programme": EO_PROG,
  "field_science_technology": "Engineering: process control and heat transfer - feedforward control of a low-thermal-mass electric band oven under transient product loading",
  "dates": "Project running since September 2021; FY2024 phase July 2023 to June 2024; continues into FY2025",
  "people": EO_PEOPLE,
  "baseline_facts": [
   "By June 2023 the 24 m all-electric pilot oven, with steam dosing of 0.10 kg/kg in zone 1 and 0.07 in zone 2, gave lift within 3% of gas and checking of 1.2%; whole-oven specific energy was 264 kWh/t.",
   "All FY2023 trials ran at steady load; the oven's response to gaps, product changes and restarts had not been tested.",
   "Direct-fired gas ovens have refractory and burner mass that buffers load changes; Ferngrove's gas line 3 holds colour within 2 L* units after a 5-minute gap.",
   "Published oven control used feedback on air temperature; feedforward from product load was described for dryers but not for electric band ovens.",
   "Electric elements respond in seconds, but the lighter oven structure stores about 40% less heat per metre than the gas oven, so the band and air overshoot when load drops.",
   "Fixed lid-temperature control on the pilot oven left colour drifting by up to 7 L* units after gaps."],
  "advance_facts": [
   "Hold colour within plus or minus 2 L* units and checking at or below 1.0% through four defined load changes: 5-minute gap, 20-minute gap, product change and restart after a stoppage over 20 minutes.",
   "A control method combining a thermal model of the oven with upstream load sensing, transferable to other electrified ovens.",
   "Close the remaining checking gap to the gas-oven rate of 0.8%."],
  "uncertainties": [
   U("Whether an upstream dough-sheet sensor gives enough warning to pre-adjust element power before the load change reaches each zone.", "Required lead time depends on zone thermal time constants, which had to be measured on the pilot oven."),
   U("How to coordinate element power and steam dosing during transients without over-humidifying an unloaded oven.", "Humidity and heat interact; transient behaviour of the steam system had not been characterised."),
   U("Whether restarts after long stops could be handled at all without pre-heat sacrifice product.", "After long stops the band and structure cool unevenly; no model of this recovery existed."),
   U("Whether the residual checking gap was due to transients or to steady-state settings.", "The two effects were mixed in earlier data and needed separating.")],
  "work_chronology": [
   C("July to August 2023", "Characterised zone thermal time constants with step tests.", "Time constants 95-140 s against an estimated 300+ s for the gas oven."),
   C("September 2023", "Ran the four load-change scenarios with existing feedback control.", "Colour up to 7 L* units dark in the first 4 m after a 5-minute gap; 9 L* units after long-stop restarts."),
   C("October to December 2023", "Built a zone-by-zone thermal model and feedforward controller using a dough-sheet laser sensor 6 m upstream.", "Model predicted band temperature within 3 C during transients."),
   C("January to March 2024", "Ran 40 transient trials with feedforward control.", "Colour within 2.5 L* units for 5-minute gap, 20-minute gap and product change; long-stop restarts still 6 L* units out."),
   C("April 2024", "Separated steady-state from transient checking by long steady runs.", "Steady-state checking 0.9%; transients added 0.3 points."),
   C("May to June 2024", "Tested coordinated steam ramp during transients.", "Checking during transients down to 1.0%; long-stop restart problem unchanged.")],
  "outcome_and_boundary": [
   "Resolved: feedforward control handles three of four load-change scenarios within 2.5 L* units.",
   "Open: restarts after long stops (6 L* units out) and the final checking gap (0.9-1.0% against 0.8%).",
   "Next year: element pre-loading and zone-coupled control for restarts.",
   "All work on the pilot oven; no production product sold."],
  "era_notes": ERA_LATE})

write(2025, "FCB-2022-003",
 "Final year of THERMA's electrified band oven. FY2024 feedforward control held colour within 2.5 L* units for three of four load-change scenarios, but restarts after stops longer than 20 minutes left product up to 6 L* units too dark and checking sat at 0.9-1.0%. In FY2025 the team added a restart strategy that pre-loads elements zone by zone from a model of the cooled oven structure, coupled control across zones, and fine-tuned steady-state humidity. All four scenarios met plus or minus 2 L* units, and checking fell to 0.8%, matching gas. The design and control method were codified in March 2025 and the R&D ended. Commissioning of the first production electric oven line at Kelbridge Biscuit Works, which uses the codified design, is excluded.",
 {"project_name": EO_NAME, "programme": EO_PROG + "; final year",
  "field_science_technology": "Engineering: process control and heat transfer - restart and transient control of an all-electric band oven to reach gas-oven bake parity",
  "dates": "Project running since September 2021; FY2025 phase July 2024 to March 2025 (R&D ended at codification, 31 March 2025)",
  "people": EO_PEOPLE,
  "baseline_facts": [
   "By June 2024 the all-electric pilot oven with model-based feedforward held colour within 2.5 L* units through a 5-minute gap, a 20-minute gap and a product change.",
   "Restarts after stops longer than 20 minutes left the first product up to 6 L* units darker than target.",
   "Steady-state checking was 0.9% and 1.0% during transients, against 0.8% on gas line 3.",
   "Zone thermal time constants were 95-140 s, and the oven structure stores about 40% less heat per metre than the gas oven.",
   "Whole-oven specific energy was 264 kWh/t against 353 kWh/t on gas.",
   "No published or supplier method existed for restart control of a low-thermal-mass electric band oven; gas ovens rely on refractory heat storage."],
  "advance_facts": [
   "Colour within plus or minus 2 L* units in all four load-change scenarios, including long-stop restarts.",
   "Checking at or below 0.8%, giving full bake parity with gas.",
   "A codified design and control specification for an all-electric biscuit band oven, the first demonstrated at this scale and product type."],
  "uncertainties": [
   U("Whether the cooled oven structure's state could be estimated well enough to pre-load elements without overshoot.", "Uneven cooling of band, side walls and roof during stops had not been measured or modelled."),
   U("Whether coupling control across zones would remove the long-stop colour error or create oscillation.", "Zones interact through air and band transport; coupled control of this system was untested."),
   U("Whether the last 0.1-0.2 points of checking could be removed by humidity tuning alone.", "Earlier data showed checking near the limit of what steam dosing had achieved."),
   U("Whether the method would hold for all three dough types.", "Ginger dough's faster browning made it the hardest case.")],
  "work_chronology": [
   C("July to August 2024", "Instrumented the pilot oven structure with 48 thermocouples and logged 30 stops of 20-90 minutes.", "Roof cooled 2.3 times faster than the band; built a cooling model with errors under 4 C."),
   C("September to October 2024", "Developed zone-by-zone element pre-loading for restarts.", "Long-stop restart colour error down from 6 to 3.2 L* units."),
   C("November 2024 to January 2025", "Implemented coupled control across zones 1-4 and ran 36 restart trials.", "Colour within 1.9 L* units for all restarts; no oscillation."),
   C("December 2024", "Tuned steady-state humidity in 0.01 kg/kg steps.", "Checking 0.8% at zone 1 humidity 0.11 kg/kg."),
   C("February 2025", "Ran the full four-scenario test on rich tea, digestive and ginger doughs (54 runs).", "All scenarios within 2 L* units; checking 0.7-0.8%; sensory parity (n=84)."),
   C("March 2025", "Issued design and control specification and close-out report.", "Codified 31 March 2025.")],
  "outcome_and_boundary": [
   "Resolved: all-electric baking at full parity with gas in all tested scenarios.",
   "R&D ended on 31 March 2025, when the specification was issued.",
   "Excluded: commissioning and validation of the first production electric oven line at Kelbridge Biscuit Works, and all production on it.",
   "Pilot output was not sold."],
  "era_notes": ERA_LATE})

write(2023, "FCB-2023-003",
 "A THERMA phase 3 project to replace steam-heated evaporation of squash fruit concentrates at Larchfield Drinks with mechanical vapour recompression (MVR) and a high-temperature heat pump. The existing triple-effect evaporator uses about 0.42 kg of steam per kg of water removed. MVR re-uses the vapour by compressing it, cutting energy by roughly a factor of ten, but it works at temperature differences of only 4-6 K across the heating surface. Fruit concentrates rich in pectin and sugars foul heat-transfer surfaces, and at low temperature difference fouling quickly cuts capacity. In FY2023 the team ran a 500 kg/h pilot falling-film MVR evaporator on three concentrates. Heat transfer fell 35% within 9 hours at the 62 Brix finishing stage, well short of the 20-hour run length needed. Work continues into FY2024.",
 {"project_name": "MVR and heat-pump evaporative concentration",
  "programme": THERMA + "phase 3 (2022-25): electrification of thermal processes for the 2030 net-zero-operations target",
  "field_science_technology": "Engineering: heat transfer and fouling - mechanical vapour recompression evaporation of high-sugar, pectin-rich fruit concentrates at low temperature difference",
  "dates": "Project start September 2022; FY2023 phase September 2022 to June 2023; continues into FY2024",
  "people": ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Chidi Okafor, Principal Process Engineer, Thermal Systems, project lead (competent professional)",
             "Dr Grace Ofori, Head of Food Safety & Microbiology, cleaning validation (competent professional)"],
  "baseline_facts": [
   "Larchfield Drinks concentrates fruit juices for Merrow squash in a steam-heated triple-effect evaporator using about 0.42 kg of steam per kg of water evaporated.",
   "MVR evaporators were established in dairy and sugar, at temperature differences of 4-6 K, with energy use of about 15-25 kWh of electricity per tonne of water.",
   "Fouling studies in the literature covered milk and clarified sugar solutions; pectin-rich fruit concentrates finishing at 60-65 Brix were not covered.",
   "On the existing evaporator, temperature differences of 15-25 K allow 20-hour runs between cleans; whether this holds at 4-6 K was unknown.",
   "High-temperature heat pumps delivering 120 C were newly available commercially but untested on fruit concentrate finishing.",
   "THERMA's earlier flue-gas economiser work (FY2020-21) dealt with gas-side fouling, not product-side fouling in evaporators."],
  "advance_facts": [
   "An MVR and heat-pump evaporation process for pectin-rich concentrates that runs at least 20 hours between cleans at design capacity.",
   "Specific energy below 30 kWh of electricity per tonne of water removed, replacing steam.",
   "Fouling-rate data and a predictive fouling model for fruit concentrates at low temperature difference, which did not exist in the field."],
  "uncertainties": [
   U("How fast pectin-sugar deposits build at 4-6 K temperature difference and high Brix.", "Fouling depends on wall temperature, concentration and pectin type; no data existed for these products at low temperature difference."),
   U("Whether falling-film distribution would stay even as viscosity rises towards 62 Brix.", "Dry patches promote burnt-on fouling; film stability for these viscosities at MVR conditions was not characterised."),
   U("Whether a heat pump could handle the finishing stage, where MVR compressor ratio limits are reached.", "Boiling-point elevation at high Brix pushes compressors beyond their range; the split between MVR and heat pump had to be found experimentally."),
   U("Whether cleaning regimes could restore surfaces quickly enough to keep throughput.", "Cleaning chemistry for pectin-sugar films at low wall temperatures was not established.")],
  "work_chronology": [
   C("September to November 2022", "Installed a 500 kg/h pilot falling-film MVR evaporator and a 60 kW high-temperature heat pump at Larchfield.", "Commissioned; specific energy 21 kWh/t water at 30 Brix."),
   C("December 2022 to February 2023", "Ran 18 trials on apple, blackcurrant and orange concentrates to 62 Brix.", "Heat transfer coefficient fell 35% within 9 hours at the finishing stage; first stages lost 8% in 20 hours."),
   C("March 2023", "Measured film distribution with conductivity probes.", "Dry patches above 55 Brix on 12% of tube length, coinciding with heaviest deposits."),
   C("April 2023", "Moved the finishing stage (55-62 Brix) to the heat pump at 9 K temperature difference.", "Finishing run length 13 hours; combined specific energy 27 kWh/t."),
   C("May to June 2023", "Analysed deposits and tested three cleaning chemistries.", "Deposits 70% pectin-calcium complexes; enzyme-assisted alkaline clean restored 96% of heat transfer in 45 minutes.")],
  "outcome_and_boundary": [
   "Resolved: MVR works for the lower-concentration stages; the fouling mechanism at the finishing stage is identified.",
   "Unresolved: finishing run length is 13 hours against the 20-hour target.",
   "Next year: flow regimes to suppress dry patches and pectin-calcium deposition.",
   "All concentrate made was pilot material and discarded."],
  "era_notes": ERA_LATE})

write(2024, "FCB-2023-003",
 "Final phase of THERMA's MVR and heat-pump evaporation project at Larchfield Drinks. FY2023 had shown that MVR handles the lower-concentration stages, but at the 55-62 Brix finishing stage pectin-calcium deposits limited runs to 13 hours, against the 20 hours needed. In FY2024 the team tested pulsed recirculation flow to keep the falling film wetted and a short in-run enzymatic rinse. Pulsed flow removed dry patches and, combined with tighter control of concentrate calcium, let the evaporator hold design duty for 22 hours at 25 kWh of electricity per tonne of water removed, about a tenth of the steam-based energy. The process was codified in December 2023 and the project ended. Installing a production-scale MVR evaporator is excluded.")

ST_PEOPLE = ["Dr Chidi Okafor, Principal Process Engineer, Thermal Systems, project lead (competent professional)",
             "Dr Kieran Doyle, Head of Process Engineering (competent professional)"]
write(2024, "FCB-2024-002",
 "A THERMA phase 3 project to buffer the electric band ovens with phase-change thermal storage. Electric ovens draw high power continuously and react quickly to load changes; storing heat in a molten salt that melts at about 220 C could smooth load swings and let the oven run on off-peak electricity. The hard part is moving heat out of the salt fast enough: salts conduct heat poorly, so discharge power is limited. In FY2024 the team built a 250 kWh test module using a nitrate salt eutectic. Plain salt discharged at 18 kW, against the 60 kW needed for one oven zone. Adding graphite foam inserts and finned tubes raised this to 41 kW, but the foam lost 15% of its effect after 40 cycles as salt infiltration changed. Work continues into FY2025.",
 {"project_name": "Phase-change thermal storage for electrified baking",
  "programme": THERMA + "phase 3 (2022-25): electrification and the energy system around the electric ovens",
  "field_science_technology": "Engineering: heat transfer - latent heat storage in molten nitrate salts with conductivity enhancement for high-power discharge to industrial ovens",
  "dates": "Project start August 2023; FY2024 phase August 2023 to June 2024; continues into FY2025",
  "people": ST_PEOPLE,
  "baseline_facts": [
   "The FY2023 pilot electric oven drew about 960 kW peak, and FY2024 transient trials showed load swings of up to 35% within 2 minutes.",
   "Nitrate salt eutectics melting near 220 C were used for sensible-heat storage in concentrated solar plants at multi-megawatt scale, but as liquid tanks, not latent storage in compact modules.",
   "Published latent-heat storage work at 200-300 C was mostly laboratory scale (under 20 kWh) and reported discharge powers limited by salt conductivity of about 0.5 W/mK.",
   "Graphite foam and finned-tube enhancements raised effective conductivity in laboratory studies, but long-term cycling stability with nitrate salts was not reported beyond about 20 cycles.",
   "No published system delivered heat from phase-change storage to a band oven zone at the 60 kW needed for one zone."],
  "advance_facts": [
   "A latent storage module delivering at least 60 kW discharge per 250 kWh capacity to an oven heating circuit.",
   "Stable performance over at least 200 charge-discharge cycles.",
   "Design data relating enhancement geometry to discharge power and cycling stability for nitrate salts at oven temperatures."],
  "uncertainties": [
   U("Whether conductivity enhancement could raise discharge power over threefold.", "Discharge depends on how the solid front grows around tubes during freezing; the effect of foam and fins together was not predictable."),
   U("Whether enhancements would stay effective over repeated cycles.", "Salt infiltration, voids and corrosion in graphite foam over many cycles had not been characterised."),
   U("How to transfer stored heat into the oven's air circuit at the right temperature.", "The heat exchanger arrangement between storage and oven had no precedent."),
   U("Whether supercooling or incomplete melting would reduce usable capacity.", "Nitrate eutectic behaviour in confined module geometries was not documented.")],
  "work_chronology": [
   C("August to October 2023", "Built a 250 kWh test module with plain finned tubes and nitrate eutectic.", "Discharge 18 kW at 30 K approach; usable capacity 228 kWh."),
   C("November 2023", "Added graphite foam inserts between fins.", "Discharge 41 kW; effective conductivity about 4.8 W/mK."),
   C("December 2023 to March 2024", "Ran 40 charge-discharge cycles.", "Discharge fell 15% to 35 kW; CT scans showed voids forming at the foam-salt interface."),
   C("April 2024", "Tested two foam pre-infiltration methods on samples.", "Vacuum pre-infiltration cut void formation by 70% over 30 cycles."),
   C("May to June 2024", "Built a salt-to-air heat exchanger and linked the module to a pilot oven zone.", "Delivered 38 kW to the zone air circuit at 245 C; supercooling of 6 K observed.")],
  "outcome_and_boundary": [
   "Resolved: enhancement raises discharge from 18 to 41 kW; the cause of cycling loss is identified.",
   "Unresolved: the 60 kW target and long-term cycling stability; charge rate for off-peak operation is untested.",
   "Next year: rebuilt module with pre-infiltrated foam and charge-rate trials.",
   "Test module only; no production storage installed."],
  "era_notes": ERA_LATE})

write(2025, "FCB-2024-002",
 "Second year of THERMA's phase-change thermal storage for electric ovens. FY2024's 250 kWh module, with graphite foam and finned tubes, discharged at 41 kW against a 60 kW target and lost 15% after 40 cycles through void formation. In FY2025 the team rebuilt the module with vacuum pre-infiltrated foam and a denser fin pattern, reaching 58 kW stable over 120 cycles. Attention then moved to the charge rate needed to fill the store during a 7-hour off-peak window. Scaled to a 1.2 MWh store for one oven zone, the first design took 9.5 hours to charge because the salt melted unevenly around the heaters. Redistributing heater power brought this to 7.4 hours. Work continues past FY2025.",
 {"project_name": "Phase-change thermal storage for electrified baking",
  "programme": THERMA + "phase 3 (2022-25): electrification and the energy system around the electric ovens",
  "field_science_technology": "Engineering: heat transfer - charge and discharge rates of conductivity-enhanced molten nitrate salt latent heat storage for off-peak supply to industrial ovens",
  "dates": "Project running since August 2023; FY2025 phase July 2024 to June 2025; continues into FY2026",
  "people": ST_PEOPLE,
  "baseline_facts": [
   "FY2024's 250 kWh module discharged at 18 kW with plain fins and 41 kW with graphite foam inserts, against a 60 kW target.",
   "Over 40 cycles discharge fell 15% to 35 kW as voids formed at the foam-salt interface; vacuum pre-infiltration cut void formation 70% in sample tests.",
   "The module delivered 38 kW to a pilot oven zone air circuit at 245 C, with 6 K supercooling.",
   "The all-electric pilot oven uses about 264 kWh/t (whole-oven, FY2023-24 measurements), and Ferngrove's electricity supply offers a 7-hour off-peak window.",
   "Published latent storage studies reported discharge; charge behaviour with electric heaters in salt at megawatt-hour scale was not reported."],
  "advance_facts": [
   "Stable discharge of at least 60 kW per 250 kWh over 200 cycles.",
   "A 1.2 MWh store design that fully charges within a 7-hour off-peak window without overheating salt above its stability limit.",
   "Design rules for heater placement and enhancement geometry in charge-limited latent storage."],
  "uncertainties": [
   U("Whether pre-infiltrated foam would hold discharge performance over many more cycles.", "Sample tests covered 30 cycles; long-term behaviour at module scale was unknown."),
   U("How fast a large module can be charged by embedded heaters without local overheating.", "Melting fronts around heaters interact with natural convection in the liquid salt; this could not be calculated reliably for the geometry."),
   U("Whether uneven melting would leave unmelted regions that reduce usable capacity.", "Melt-front behaviour in enhanced modules at this scale was not documented.")],
  "work_chronology": [
   C("July to September 2024", "Rebuilt the 250 kWh module with vacuum pre-infiltrated foam and 30% denser fins.", "Discharge 58 kW; supercooling reduced to 3 K."),
   C("October 2024 to February 2025", "Ran 120 charge-discharge cycles.", "Discharge held at 56-58 kW; no measurable void growth on CT scans."),
   C("November 2024", "Modelled a 1.2 MWh store with embedded heaters and validated the melt model on a 250 kWh section.", "Melt-front predictions within 8% of measured."),
   C("February to April 2025", "Built and tested a 400 kWh section of the 1.2 MWh design at full heater density.", "Scaled charge time 9.5 hours; local salt temperatures reached 420 C near heaters, leaving unmelted pockets."),
   C("May to June 2025", "Redistributed heater power and added convection baffles.", "Scaled charge time 7.4 hours, peak salt 330 C; 4% of salt still unmelted at end of charge.")],
  "outcome_and_boundary": [
   "Resolved: discharge target essentially met (58 kW) and stable over 120 cycles.",
   "Open: charge time 7.4 hours against a 7-hour window, and 4% unmelted salt; 200-cycle target not yet reached.",
   "Work continues into FY2026; no production store has been built.",
   "Test modules only."],
  "era_notes": ERA_LATE})

write(2025, "FCB-2025-007",
 "A new THERMA phase 3 project to electrify continuous crisp frying at Stanmoor using induction heating. Kestle fryers heat oil through gas-fired external heat exchangers; replacing these with induction heating of the oil circuit would remove gas and allow faster control. The difficulty is heating oil evenly: induction heats metal surfaces, and local hot spots above about 200 C accelerate oil breakdown, raising polar compounds and off-flavours. In FY2025 the team built a 150 kW induction-heated pipe section on the pilot fryer loop and mapped wall and oil temperatures with fibre-optic sensors. The first design produced wall hot spots 28 C above the oil temperature and raised polar compounds 30% faster than the gas reference. A revised coil spacing with turbulence inserts cut hot spots to 11 C. Work continues into FY2026.")
