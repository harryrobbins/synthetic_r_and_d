from lib import *
ERA_EARLY = "Use 2015-18 terms: 'energy efficiency', 'carbon reduction', 'Lighter Footprint commitments', 'short-wave infrared emitters', 'CFD airflow model', 'tristimulus colour (L*a*b*)'. Avoid anachronisms: 'net zero' (UK target legislated 2019), 'digital twin', 'electrification', 'machine learning', 'Industry 4.0 platform'."

# ---------- FCB-2016-006 hybrid baking ----------
P06a = ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
        "Dr Joanna Threlfall, Director of Food Science, cereal science (competent professional)",
        "Tom Haverley, Principal Polymer Engineer - not involved; see process team below" ]
write(2016, "FCB-2016-006",
 "THERMA's first-phase flagship. Halloway's biscuits are baked on 80 m direct-fired gas band ovens at Kelbridge Biscuit Works, using about 410 kWh of gas per tonne of baked product. The project tests whether short-wave infrared emitters placed in the entry zones, combined with re-profiled air impingement, can cut gas use without spoiling the colour and moisture profile of the biscuit. In FY2016 the process team built a 12 m hybrid entry section on the Innovation Centre pilot band oven and ran 46 trial bakes of a rich tea-type dough. Gas use fell 8% to 377 kWh/t, but biscuits at the band edges scorched: edge colour was 6 L* units darker than the centre against a tolerance of plus or minus 2, and moisture ranged from 1.6% to 2.4% across the band. The scorching traced to IR flux peaking near the oven entry, where the dough surface is still wet. Work continues into FY2017.",
 {"project_name": "Hybrid impingement-infrared baking",
  "programme": THERMA + "phase 1 (2016-18): cutting gas use in thermal processing ahead of the 2015 'Lighter Footprint' commitments",
  "field_science_technology": "Engineering: heat and mass transfer - combined radiant (short-wave infrared) and convective (air impingement) heating in continuous biscuit baking",
  "dates": "Project start July 2015; FY2016 phase July 2015 to June 2016 (pilot hybrid section built October 2015); continues into FY2017",
  "people": ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Joanna Threlfall, Director of Food Science, cereal science (competent professional)",
             "Dr Rowena Castell, Chief R&D Officer, food physics (competent professional, programme sponsor)"],
  "baseline_facts": [
   "Industrial biscuit baking in 2015 used direct-fired gas band ovens with ribbon burners above and below the band; Ferngrove's Kelbridge line 3 used about 410 kWh of gas per tonne of baked product.",
   "Air impingement ovens were known to raise convective heat transfer coefficients to 60-90 W/m2K and shorten bake times, but published work covered cakes and pizza bases, not thin sheeted biscuit doughs of 3-5 mm.",
   "Short-wave infrared emitters (peak wavelength about 1.2 micrometres) were used in drying and in finishing (colouring) at the oven exit; their use at the oven entry, where dough surface moisture is highest, was not described in the open literature.",
   "Infrared absorption by biscuit dough depends strongly on surface moisture and sugar content; published absorption data covered bread crust and starch films, not high-sugar biscuit doughs.",
   "Combined radiant-convective models in the literature assumed uniform radiant flux across the band and did not predict edge effects where reflection from oven side walls increases flux.",
   "Halloway's specification requires biscuit colour of L* 62 plus or minus 2 and final moisture of 1.8% plus or minus 0.3% across the full 1.2 m band width."],
  "advance_facts": [
   "A hybrid oven entry zone that cuts specific gas consumption by at least 15% (target below 350 kWh/t) while holding colour and moisture within specification across the band.",
   "Quantified understanding of how IR flux, impingement velocity and dough surface moisture interact in the first 12 m of a band oven, which was not available for sheeted biscuit doughs.",
   "A zone design method that a competent oven engineer could apply to other biscuit formats, codified as a Ferngrove design standard.",
   "The advance is in the field, not only for Ferngrove: no oven supplier or published study had demonstrated entry-zone short-wave IR on high-sugar biscuit doughs at production band widths."],
  "uncertainties": [
   U("Whether short-wave IR at the oven entry could raise heat input without case-hardening or scorching the still-wet dough surface.", "Absorption of IR by wet, high-sugar dough and the resulting surface temperature rise had not been measured; existing absorption data for bread crust did not transfer because sugar caramelises at lower temperatures."),
   U("How to keep colour uniform across the 1.2 m band when IR flux is non-uniform near the side walls.", "Published radiant models assumed uniform flux; the reflection contribution from stainless side walls at the entry zone was unknown and could not be calculated without measurement."),
   U("Whether higher impingement velocity would dry the surface faster than heat could penetrate, giving a moisture gradient that causes checking (post-bake cracking).", "The balance between surface drying and internal moisture migration in thin biscuits under combined heating had not been characterised; checking depends on gradients that standard bake profiles do not reveal."),
   U("Whether gas savings in the entry zone would be lost through compensating firing in later zones.", "Interaction between zones in a direct-fired oven depends on the moisture leaving each zone; it could only be established by full-length trials.")],
  "work_chronology": [
   C("July 2015", "Mapped heat flux on the existing line 3 oven with a band-mounted heat-flux logger over 12 runs.", "Entry-zone total flux 14-16 kW/m2, 55% radiant; side-wall areas ran 9% higher than band centre."),
   C("September 2015", "Measured IR absorption of three doughs (rich tea, digestive, ginger) at surface moisture 10-22% using a laboratory emitter rig.", "Absorption rose from 0.62 to 0.81 as moisture fell; ginger dough (higher sugar) reached caramelisation temperature 40% sooner."),
   C("October 2015", "Built a 12 m hybrid entry section on the Innovation Centre pilot band oven: 3 banks of short-wave IR emitters (total 96 kW) and re-profiled impingement nozzles.", "Section commissioned; band temperature stability plus or minus 3 C."),
   C("November 2015 to February 2016", "Ran 46 trial bakes of rich tea dough at four IR power levels and three impingement velocities.", "Gas use fell up to 8% (377 kWh/t) at the highest IR setting; edge biscuits 6 L* units darker than centre, outside the plus or minus 2 tolerance."),
   C("March 2016", "Measured final moisture across the band at 9 positions per bake.", "Moisture 1.6% at the edges to 2.4% at centre; checking rate 2.7% against 0.8% on the gas-only control."),
   C("April 2016", "Ran thermal-imaging studies of dough surface temperature in the hybrid section.", "Edge surface temperatures reached 168 C within 40 s, versus 141 C at centre: scorching traced to wall reflection plus peak IR at entry."),
   C("May to June 2016", "Built a first CFD airflow model of the entry zone to test emitter zoning and baffle options.", "Model reproduced measured surface temperatures within 6 C at centre but under-predicted edge temperatures by 14 C; model refinement carried into FY2017.")],
  "outcome_and_boundary": [
   "Resolved: entry-zone IR can save gas (8% demonstrated) and the dough absorption behaviour is now quantified for three doughs.",
   "Unresolved at year end: edge scorching (6 L* units), the moisture gradient and checking; the 15% target is not yet met.",
   "Next year: zoned emitters with independent edge control and a refined airflow model.",
   "All work was on the pilot band oven; no production line was modified and no saleable product was made."],
  "era_notes": ERA_EARLY})

# ---------- FCB-2016-007 ohmic ----------
write(2016, "FCB-2016-007",
 "Fenwade ambient soups with large vegetable pieces are retorted in cans and pouches, which overcooks the broth to sterilise particle centres. This project applies ohmic heating, passing an alternating current through the product so heat is generated within particles and liquid together, to reach lethality at particle centres without overcooking. In FY2016 a 30 kW pilot ohmic heater was trialled with a minestrone-type soup carrying 15-20 mm carrot and potato pieces. Carrot pieces conducted far less current than the broth, so their centres ran 12-18 C cooler than the liquid: the opposite of what the technology needs. The team began salt-infusing particles before heating to match conductivities. Work continues into FY2017.",
 {"project_name": "Ohmic heating of particulate soups",
  "programme": THERMA + "phase 1 (2016-18): gentler, more efficient thermal processing for Fenwade soups",
  "field_science_technology": "Engineering: food process engineering - ohmic (electrical resistance) heating of two-phase solid-liquid foods and validation of particle-centre lethality",
  "dates": "Project start August 2015; FY2016 phase August 2015 to June 2016; continues to December 2016",
  "people": ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Grace Ofori, Head of Food Safety & Microbiology, lethality validation (competent professional)",
             "Dr Hamish Struan, Principal Microbiologist (competent professional)"],
  "baseline_facts": [
   "Ambient low-acid soups must deliver an F0 of at least 3 minutes at the slowest-heating point; for Fenwade soups that point is the centre of the largest vegetable piece.",
   "Conventional retorting of 400 g pouches took 48 minutes to reach F0 3 at particle centres, by which time broth colour and vegetable texture were degraded (carrot firmness down 70%).",
   "Ohmic heating was commercially used for fruit preparations and some particulate products with small (under 10 mm) pieces; published studies warned that particles less conductive than the carrier liquid heat more slowly.",
   "Electrical conductivity of raw carrot (about 0.3 S/m at 25 C) is roughly one fifth that of a salted broth (about 1.4 S/m), and the published data did not cover the blanched, partly cooked pieces Ferngrove uses.",
   "Proving lethality inside a moving particle in a continuous ohmic heater cannot be done with thermocouples; magnetic particle-tracking and time-temperature indicator methods existed in research but had not been applied to soups with 15-20 mm pieces."],
  "advance_facts": [
   "A continuous ohmic process that delivers F0 3 at the centre of 15-20 mm vegetable pieces while cutting broth thermal load by at least 50% compared with retorting.",
   "A method to match particle and carrier conductivity within 10%, applicable to mixed vegetables of different tissue types.",
   "A validated way to demonstrate particle-centre lethality in continuous flow, accepted by Ferngrove's food safety function.",
   "This extends ohmic heating to large, low-conductivity particles, which the published literature identified as an unsolved limitation."],
  "uncertainties": [
   U("Whether particle centres could be brought to lethality at all when particles conduct less than the broth.", "Heating rates depend on conductivity ratio, particle orientation and residence time distribution together; published models gave contradictory predictions for ratios below 0.5."),
   U("Whether conductivity could be raised inside particles (by salt infusion) uniformly without unacceptable salt levels or texture loss.", "Diffusion of salt into blanched vegetable tissue of different types had not been characterised for this purpose."),
   U("How to verify the coldest-particle temperature in continuous flow.", "No validated method existed for 15-20 mm particles in an ohmic heater; thermocouples cannot travel with the particles."),
   U("Whether electrode fouling and electrolysis at soup pH (5.6-6.2) would limit run length.", "Electrode behaviour depends on product chemistry and current density and had to be established by trial.")],
  "work_chronology": [
   C("August 2015", "Measured conductivity of carrot, potato, onion and broth from 20 C to 120 C.", "Carrot conductivity ratio to broth 0.21 at 25 C, rising to 0.46 at 110 C; potato 0.38 to 0.61."),
   C("October 2015", "Installed a 30 kW pilot ohmic heater on loan from an equipment supplier in the Innovation Centre pilot hall.", "Commissioned at 150 kg/h."),
   C("November 2015 to January 2016", "Ran 18 trials with minestrone-type soup, measuring particle temperatures by implanted-probe sampling at the holding-tube exit.", "Particle centres 12-18 C cooler than broth; F0 at particle centre 0.4-1.1, well below 3."),
   C("February 2016", "Tested salt infusion of blanched particles at 1-3% brine for 10-40 minutes.", "Ratio raised to 0.74 for carrot at 2% brine, 30 minutes, but soup sodium rose 0.2 g/100 g above specification."),
   C("April 2016", "Trialled magnetic particle tracking with simulant particles carrying ferrite cores.", "Residence time distribution measured; fastest particle 32% quicker than mean, defining the worst case."),
   C("June 2016", "Combined lower-salt infusion with a calcium step to firm tissue.", "Ratio 0.83 with sodium within specification; carrot firmness retained at 58% of raw versus 30% after retort.")],
  "outcome_and_boundary": [
   "Resolved this year: the conductivity mismatch is quantified and partly corrected (ratio 0.83 against a target of 0.9 or better).",
   "Open for FY2017: reaching the 10% match, then proving F0 3 at the fastest-moving coldest particle.",
   "No commercial production took place; all soup made was trial material and discarded.",
   "The loaned heater rental is a pilot equipment cost; the later decision on commercial equipment is outside the project."],
  "era_notes": ERA_EARLY})

write(2016, "FCB-2016-021",
 "A one-off THERMA project to measure biscuit moisture continuously at the oven exit using near-infrared (NIR) reflectance, so that oven settings can be trimmed in real time rather than from hourly laboratory samples. Moisture readings from NIR on a moving bed of biscuits are distorted by colour, surface sugar and the uneven height of the product. In FY2016 the process team mounted a diode-array NIR sensor over the Kelbridge pilot line and built calibrations for three biscuit types against oven-drying reference tests on 640 samples. A calibration using two wavelength ratios and a colour correction brought prediction error to 0.12% moisture, against 0.3% for the supplier's default model. The method was codified in May 2016; fitting sensors to production lines was outside the project.")

# ---------- FY2017 hybrid baking ----------
write(2017, "FCB-2016-006",
 "Second year of the hybrid impingement-infrared oven entry for Halloway's biscuits. FY2016 had shown an 8% gas saving (377 kWh/t against 410) but biscuits at the band edges scorched, 6 L* units darker than the centre, and checking rose to 2.7%. In FY2017 the process team split the infrared banks into independently controlled edge and centre modules, added side-wall shields, and refined the CFD airflow model so it predicted edge temperatures. Over 64 pilot bakes the edge-to-centre colour difference fell to 3.1 L* units and gas use fell 12%, to 361 kWh/t. Checking remained above target at 1.6% because surface drying still outran internal moisture migration at the higher impingement velocities. Work continues into FY2018 on the moisture gradient.",
 {"project_name": "Hybrid impingement-infrared baking",
  "programme": THERMA + "phase 1 (2016-18): cutting gas use in thermal processing",
  "field_science_technology": "Engineering: heat and mass transfer - zoned radiant and convective heating control in continuous biscuit baking",
  "dates": "Project running since July 2015; FY2017 phase July 2016 to June 2017; continues into FY2018",
  "people": ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Joanna Threlfall, Director of Food Science, cereal science (competent professional)",
             "Dr Rowena Castell, Chief R&D Officer (competent professional, programme sponsor)"],
  "baseline_facts": [
   "Ferngrove's FY2016 pilot hybrid entry section (12 m, 96 kW short-wave IR plus re-profiled impingement) cut gas use 8%, from 410 to 377 kWh per tonne.",
   "The same trials showed edge biscuits 6 L* units darker than the centre (tolerance plus or minus 2) and a moisture spread of 1.6-2.4% across the band.",
   "Thermal imaging in April 2016 traced the scorching to side-wall reflection plus peak IR flux at the entry: edge surface temperature 168 C against 141 C at centre.",
   "Checking (post-bake cracking) rose to 2.7% against 0.8% on gas-only bakes, indicating a steeper moisture gradient inside the biscuit.",
   "Ferngrove's first CFD model under-predicted edge temperatures by 14 C; no published model handled wall reflection in band-oven entry zones.",
   "Oven suppliers offered IR only as uniform-power banks; independently zoned short-wave arrays across a band width were not available off the shelf."],
  "advance_facts": [
   "Cut specific gas use by at least 15% (target under 350 kWh/t) with edge-to-centre colour difference within 2 L* units and checking under 1.0%.",
   "A validated radiant-convective model of the oven entry that includes wall reflection, usable to design zoned emitter layouts.",
   "Understanding of the relationship between impingement velocity, surface drying rate and checking in thin biscuits under combined heating."],
  "uncertainties": [
   U("Whether independent edge zoning could remove the colour difference without leaving centre biscuits underbaked.", "Edge and centre flux interact through wall reflection and air movement; the effect of turning down edge modules on centre heat input could not be calculated from first principles."),
   U("Whether the CFD model could be made predictive at the edges.", "The reflection properties of oxidised stainless steel at oven temperatures and the emitter beam spread were not available in published data."),
   U("How to reduce checking while keeping the higher impingement velocities needed for the gas saving.", "Checking depends on the internal moisture gradient at the oven exit, which is not directly measurable during baking and had to be inferred from trials."),
   U("Whether side-wall shields would themselves overheat and re-radiate.", "Shield temperature in a direct-fired environment depends on combustion gas flow and could only be established on the pilot oven.")],
  "work_chronology": [
   C("July 2016", "Measured emissivity of oxidised oven wall panels at 150-250 C in the laboratory.", "Emissivity 0.38-0.44, much higher than the 0.2 assumed in the FY2016 model."),
   C("September 2016", "Rebuilt the IR banks as 8 centre and 4 edge modules per bank with independent control, and fitted ceramic-coated side shields.", "Commissioned; shield surface temperature stable at 212 C."),
   C("October 2016", "Updated the CFD model with measured emissivity and emitter beam profiles.", "Edge temperature prediction error fell from 14 C to 4 C."),
   C("November 2016 to February 2017", "Ran 64 pilot bakes across rich tea and digestive doughs at 3 edge power settings.", "Edge-to-centre colour difference down from 6.0 to 3.1 L* units; gas use 361 kWh/t (12% saving)."),
   C("March 2017", "Measured checking 24 hours after baking on 2,400 biscuits per setting.", "Checking 1.6% at the highest impingement velocity, 0.9% at the lowest, but the low setting lost half the gas saving."),
   C("May 2017", "Tested a short humidified hold after the hybrid section to slow surface drying.", "Checking reduced to 1.2% with gas saving held at 11%; further trials needed."),
   C("June 2017", "Reviewed results at the programme gate.", "Approved to proceed to the moisture-gradient phase in FY2018.")],
  "outcome_and_boundary": [
   "Resolved: the model now predicts edge temperatures within 4 C, and zoning reduces the colour difference to 3.1 L* units.",
   "Unresolved: colour still outside the 2 L* tolerance, checking at 1.2-1.6%, and the 15% saving not reached.",
   "Next year: combine edge zoning with a controlled humidity profile and finer impingement control.",
   "All bakes were on the pilot oven; product was trial material and not sold."],
  "era_notes": ERA_EARLY})

write(2017, "FCB-2016-007",
 "Final phase of the ohmic heating project for Fenwade soups with large vegetable pieces. FY2016 had raised the conductivity of carrot pieces to 0.83 of the broth's by salt and calcium infusion, but lethality at the slowest particle centre had not been shown. From July to December 2016 the team refined the infusion step to reach a conductivity ratio of 0.92 and validated particle-centre lethality using magnetic particle tracking combined with time-temperature indicator beads placed in the fastest-moving particles. The fastest particles reached an F0 of 3.4, above the required 3, while broth heat load was 58% lower than retorting. The process window was codified in December 2016 and the project ended. A decision on commercial equipment was taken separately and is not part of the R&D.")

# ---------- FY2018 hybrid baking final ----------
write(2018, "FCB-2016-006",
 "Final year of THERMA's hybrid impingement-infrared oven entry. By June 2017 the zoned pilot oven gave an 11-12% gas saving and colour within 3.1 L* units edge to centre, but checking was still 1.2-1.6%. In FY2018 the team added a controlled humidity profile in the first two zones, by recirculating moist exhaust, and tuned impingement velocity by zone using the validated model. Fifty-two pilot bakes and a four-week trial on a production-width test section met all targets: 14% gas saving (353 kWh/t), colour difference within 1.8 L* units and checking at 0.8%. The zone design method was codified in a Ferngrove design standard in February 2018 and the project ended. Converting further production lines to the hybrid design is engineering work using the codified standard and is excluded.",
 {"project_name": "Hybrid impingement-infrared baking",
  "programme": THERMA + "phase 1 (2016-18), final year: closing the hybrid oven work before the programme moves to non-thermal and heat-recovery technologies",
  "field_science_technology": "Engineering: heat and mass transfer - humidity-controlled combined radiant and convective heating to control moisture gradients in biscuit baking",
  "dates": "Project running since July 2015; FY2018 phase July 2017 to February 2018 (R&D ended at codification, 28 February 2018)",
  "people": ["Dr Kieran Doyle, Head of Process Engineering (competent professional)",
             "Dr Chidi Okafor, Principal Process Engineer, Thermal Systems (competent professional, joined January 2018)",
             "Dr Joanna Threlfall, Director of Food Science, cereal science (competent professional)"],
  "baseline_facts": [
   "At the end of FY2017 the zoned hybrid entry section gave a gas saving of 11-12% (361 kWh/t against a 410 kWh/t gas-only baseline).",
   "Edge-to-centre colour difference was 3.1 L* units, against a tolerance of plus or minus 2.",
   "Checking was 1.2% with a short humidified hold and 1.6% without, against 0.8% on gas-only bakes.",
   "Ferngrove's CFD model predicted edge surface temperatures within 4 C after the FY2017 emissivity measurements, but it did not model moisture transport inside the biscuit.",
   "Published work on humidity control in ovens related mainly to bread (steam for crust gloss); its effect on checking in thin, low-moisture biscuits under high IR flux had not been reported.",
   "Recirculating exhaust is used in indirect-fired ovens, but in direct-fired ovens it raises combustion product levels, and the effect on burner stability and product was not established."],
  "advance_facts": [
   "A hybrid entry zone achieving at least 14% gas saving with colour within 2 L* units and checking at or below the 0.8% gas-only rate.",
   "A coupled heat and moisture model that predicts checking risk from zone settings, extending the FY2017 thermal model.",
   "A codified zone design standard that lets a competent oven engineer specify hybrid entries for other biscuit formats without further trials."],
  "uncertainties": [
   U("Whether recirculated humid exhaust could slow surface drying enough to stop checking without lengthening the bake.", "The trade-off between surface vapour pressure and internal moisture migration in thin biscuits under high IR flux was unknown."),
   U("Whether burners would stay stable with higher water vapour and carbon dioxide in the combustion air.", "Burner behaviour with recirculated exhaust in direct-fired band ovens had not been characterised by the supplier or in published work."),
   U("Whether results on the 0.6 m pilot band would hold at the 1.2 m production width.", "Edge effects scale with width and wall geometry; the model had only been validated on the pilot oven."),
   U("Whether a moisture-transport model could predict checking well enough to replace trials.", "Checking depends on stress from moisture gradients after cooling, which had not been modelled for these doughs.")],
  "work_chronology": [
   C("July 2017", "Fitted an exhaust recirculation loop with damper control to the first two pilot zones.", "Zone humidity adjustable from 0.06 to 0.14 kg water per kg dry air."),
   C("August 2017", "Burner stability tests at four recirculation levels.", "Stable flame up to 0.12 kg/kg; flame lift-off above that, so 0.12 set as the limit."),
   C("September to November 2017", "Ran 52 pilot bakes across rich tea, digestive and ginger doughs.", "Checking fell to 0.7-0.9%; gas saving 14%; colour difference 1.8 L* units."),
   C("October 2017", "Added a moisture-transport module to the CFD and thermal model.", "Predicted exit moisture gradient within 0.15% of measured values; checking risk ranking matched trials in 11 of 12 settings."),
   C("December 2017 to January 2018", "Built a 1.2 m production-width test section on Kelbridge line 3 during planned shutdowns and ran a four-week trial.", "Gas 353 kWh/t (14% saving); colour within 1.8 L* units across the full width; checking 0.8%."),
   C("February 2018", "Wrote and issued the hybrid entry-zone design standard and close-out report.", "Design method codified; R&D boundary set at 28 February 2018.")],
  "outcome_and_boundary": [
   "Resolved: all targets met at production width - 14% gas saving, colour within 2 L* units, checking at 0.8%.",
   "The R&D ended on 28 February 2018, when the design standard was issued.",
   "Excluded from the claim: converting lines 1, 2 and 4 to the hybrid design, which used the codified standard, and all production on line 3 after the trial.",
   "Trial output from the four-week line trial was not sold; it was disposed of as animal feed."],
  "era_notes": ERA_EARLY})

write(2018, "FCB-2018-002",
 "A THERMA project to measure frying-oil degradation in-line on Kestle crisp fryers at Stanmoor, so that fresh-oil top-up and oil discard are controlled by measured oil quality rather than fixed schedules. Oil quality is normally measured as total polar compounds in the laboratory a few times a day. The project tests whether a dielectric (capacitance) probe mounted in the fryer's oil circuit can track polar compounds reliably. In FY2018 the first prototype probes correlated well with laboratory results on a single oil blend (R2 0.88), but readings drifted as starch and seasoning residues fouled the probe face, and calibration did not transfer between the sunflower and rapeseed blends used across sites. Work continues into FY2019 on a self-cleaning probe and blend-independent calibration.")
