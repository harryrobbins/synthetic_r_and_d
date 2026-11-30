from lib import *
P="FCB-2016-001"; N="Ultra-light 500 ml carbonated PET bottle"
FS="Polymer engineering: stretch-blow moulding of PET - preform and base design for lightweight carbonated beverage containers"
PPL=["Dr Owen Pryce, Head of Packaging Technology, PhD Polymer Engineering, CEng FIMMM (competent professional)","Tom Haverley, Principal Polymer Engineer, MEng, CEng MIMMM (competent professional)"]
SPEC="Ferngrove's specification: fill at 4.2 volumes CO2; shelf-life end when loss exceeds 15% (below 3.57 volumes) at 22 C; target 12 weeks; filled top-load at least 250 N; burst at least 10 bar; thermal expansion at 38 C below 3%; no base stress cracking in the 4-hour caustic test."
W(2016,P,"The project aims to cut the weight of the 500 ml carbonated PET bottle used for Brightmead soft drinks from 20.5 g to 16 g while keeping 12 weeks of carbonation shelf life, filled top-load strength and resistance to base stress cracking. Supplier and published practice put the practical floor at 18-19 g for highly carbonated drinks, because thinner sidewalls let CO2 permeate faster and thin petaloid bases crack under pressure. In FY2016 Ferngrove's new packaging technology hall at the Innovation Centre ran stretch-blow trials on 14 preform designs and 6 base geometries, using finite-element models to place material. The best 17.4 g bottle passed top-load, burst and stress-crack tests but fell below the carbonation limit at week 10. Retention and further weight reduction were carried into FY2017.",
dict(project_name=N, programme=LF, field_science_technology=FS,
dates="Started 1 September 2015 (FIF Feasibility gate); this claim covers 1 September 2015 to 30 June 2016; continues into FY2017.",
people=PPL,
baseline_facts=[
"Ferngrove's 500 ml carbonated bottle weighed 20.5 g with a 5-foot petaloid base and a standard 28 mm neck finish.",
"Published and supplier practice in 2015 placed the lightest reliable 500 ml carbonated bottles at about 18-19 g for drinks filled at around 4 volumes CO2; lighter bottles existed for still water (10-12 g) but not for carbonated products.",
"CO2 loss through the PET sidewall is roughly proportional to wall thickness; at 20.5 g Ferngrove bottles lost about 11% of CO2 in 12 weeks against a 15% limit.",
SPEC,
"Thin petaloid bases were known to suffer environmental stress cracking under pressure, and the stretch ratios needed to place material in a thin base were outside standard preform design guides.",
"Finite-element simulation of stretch-blow moulding was available in commercial software but had not been validated for very thin walls at high stretch ratios."],
advance_facts=[
"A 500 ml carbonated PET bottle of 16 g (22% lighter) meeting 12-week carbonation retention and all mechanical tests, well below the 18-19 g floor then accepted in the industry.",
"Preform and base design rules for material distribution at sidewall thicknesses below 0.20 mm under carbonation pressure.",
"A validated simulation method for predicting wall thickness and stress-crack risk in ultra-light carbonated bottles."],
uncertainties=[
("Whether CO2 retention for 12 weeks could be achieved at sidewall thicknesses below 0.20 mm without a barrier layer.","Permeation also depends on strain-induced crystallinity, which varies with stretch ratio and blow conditions in ways that could only be measured."),
("Whether a petaloid base could be made light enough while resisting stress cracking under 4.2 volumes CO2.","Material in the base is poorly stretched and amorphous; no design guide covered bases below about 4 g."),
("Whether stretch-blow simulation would predict thickness reliably at these extremes.","Simulation material models had been calibrated on heavier bottles and lower stretch ratios.")],
work_chronology=[
("September 2015","Characterised the 20.5 g bottle: wall-thickness mapping, CO2 loss, top-load, burst, stress crack.","CO2 loss 11% at 12 weeks; sidewall 0.27 mm."),
("November 2015","Designed 14 preforms (15.5-18.0 g) with FE simulation and blew them on the pilot stretch-blow moulder.","Simulation predicted sidewall thickness within 12%; errors largest in the base."),
("January 2016","Tested 6 base geometries on the 17.4 g and 16.5 g preforms.","16.5 g bottles failed stress-crack test in 2.1 hours (target 4); 17.4 g passed at 4.6 hours."),
("March 2016","CO2 retention trials, 60 bottles per design at 22 C.","17.4 g bottle exceeded 15% loss at week 10; 16.5 g at week 8."),
("May 2016","Recalibrated FE material model with measured strain-crystallinity data.","Base thickness prediction error cut from 25% to 9%."),
("June 2016","FIF review.","17.4 g passed top-load (268 N) and burst (11.2 bar) but not 12-week retention; continued to FY2017.")],
outcome_and_boundary=[
"Resolved: a 17.4 g bottle passing mechanical and stress-crack tests, and a recalibrated simulation method.",
"Open: CO2 retention (10 weeks achieved at 17.4 g, 12 needed) and the path to 16 g.",
"Line trials and bottle supply changes were not started and are outside the project."],
era_notes="2015-16: 'lightweighting', 'stretch-blow moulding', 'petaloid base', 'preform', 'FE simulation'. Avoid 'Plastic Packaging Tax', 'recyclable mono-material', 'net zero', 'AI'."))

W(2017,P,"Building on FY2016's 17.4 g bottle, which passed top-load and stress-crack tests but lost carbonation at week 10, FY2017 aimed to reach 16 g with full 12-week retention. The team used the recalibrated stretch-blow simulation to redesign the preform with a thicker gate area and a longer, thinner body, raising sidewall orientation and crystallinity, which slows CO2 permeation. A new five-foot base with deeper valleys spread pressure stresses. Across 22 preform-base combinations, a 16.4 g bottle reached 11 weeks of retention and passed all mechanical tests, while 16.0 g bottles cracked in the base. The remaining week of retention and the last 0.4 g became the FY2018 work.",
dict(project_name=N, programme=LF, field_science_technology=FS,
dates="Continuing project, started September 2015. This claim covers 1 July 2016 to 30 June 2017; continues into FY2018.",
people=PPL,
baseline_facts=[
"At the end of FY2016 the lightest bottle meeting mechanical tests was 17.4 g: top-load 268 N, burst 11.2 bar, stress-crack resistance 4.6 hours.",
"That bottle exceeded 15% CO2 loss at week 10 against a 12-week requirement; 16.5 g bottles cracked in the base at 2.1 hours.",
"Ferngrove's recalibrated simulation predicted base thickness within 9%, up from 25% error with the supplier's default material model.",
SPEC,
"Published work showed that higher sidewall orientation and strain-induced crystallinity reduce CO2 permeability, but quantified gains at walls below 0.20 mm were not available.",
"Barrier additives or coatings could improve retention, but Ferngrove ruled them out because they complicate recycling and raise weight."],
advance_facts=[
"A 16 g bottle with 12-week carbonation retention and all mechanical tests passed, without barrier layers.",
"Preform design rules linking gate-area thickness and body stretch ratio to sidewall crystallinity and CO2 permeability at walls below 0.20 mm.",
"A base geometry that resists stress cracking at under 3.6 g base weight."],
uncertainties=[
("Whether higher stretch ratios could raise crystallinity enough to offset thinner walls.","The relationship between stretch ratio, crystallinity and permeability at these thicknesses had not been measured."),
("Whether a redesigned five-foot base could resist stress cracking at under 3.6 g.","Stress concentration in the valleys depends on geometry and orientation in ways not covered by existing guides."),
("Whether thicker gate areas would cause pearlescence or blow-out at the higher stretch.","Over-stretching causes stress whitening, and the limit depends on preform temperature profile.")],
work_chronology=[
("July 2016","Designed 8 new preforms (15.8-16.8 g) with thicker gate and longer body.","Simulated sidewall crystallinity up from 24% to 29%."),
("September 2016","Blow trials on pilot moulder, 3 heating profiles each.","3 designs showed pearlescence at the shoulder; 5 taken forward."),
("November 2016","Designed 4 five-foot base variants with deeper valleys; 22 preform-base combinations blown.","16.0 g bottles cracked in 2.8 hours; 16.4 g passed at 4.3 hours."),
("January 2017","CO2 retention, 60 bottles per design, 22 C.","16.4 g reached 11 weeks before 15% loss; measured crystallinity 30%."),
("March 2017","Thermal expansion and top-load tests on 16.4 g.","Expansion 2.6% at 38 C; top-load 258 N; burst 10.6 bar."),
("May 2017","Root-cause study of 16.0 g base failures by birefringence mapping.","Cracks started at low-orientation zones next to valley centre."),
("June 2017","FIF review.","16.4 g/11 weeks achieved; continued to FY2018 for 12 weeks at under 16 g.")],
outcome_and_boundary=[
"Resolved: preform rules raising sidewall crystallinity to 30%; a 16.4 g bottle passing all mechanical tests.",
"Open: one week of carbonation retention short of target; base cracking below 16.4 g traced to low-orientation zones.",
"No line conversion or supplier qualification took place."],
era_notes="2016-17: 'lightweighting', 'strain-induced crystallinity', 'petaloid base', 'birefringence'. Avoid 'Plastic Packaging Tax', 'mono-material', 'net zero'."))

W(2018,P,"Final year of the ultra-light carbonated bottle project. Building on FY2017's 16.4 g bottle, which passed mechanical tests but held carbonation for only 11 weeks, and the finding that base cracks started in low-orientation zones, the team revised the preform gate geometry and the blow-pressure profile. Pre-blow timing changes moved material out of the base valleys and increased orientation there. In October 2017 a 15.8 g bottle reached 12.4 weeks of carbonation retention, passed stress-crack testing at 4.5 hours and met top-load and burst targets. The specification was codified in the packaging standard in October 2017, ending R&D. Conversion of Larchfield bottling lines, supplier preform qualification and commercial supply from November 2017 are excluded from the claim.",
dict(project_name=N, programme=LF, field_science_technology=FS,
dates="Started September 2015. This claim covers 1 July 2017 to 31 October 2017, when the specification was codified and R&D ended. Later work is excluded.",
people=PPL,
baseline_facts=[
"At the end of FY2017 the lightest bottle meeting mechanical tests was 16.4 g: top-load 258 N, burst 10.6 bar, stress-crack 4.3 hours.",
"That bottle reached 11 weeks of carbonation retention before 15% CO2 loss, one week short of the requirement.",
"Sidewall crystallinity had been raised from 24% to 30% by preform design.",
"16.0 g bottles cracked in the base at 2.8 hours; birefringence mapping showed cracks starting in low-orientation zones next to the valley centre.",
SPEC,
"Industry practice in 2017 still treated about 18 g as the floor for 500 ml carbonated bottles; no published bottle below 17 g met 12-week retention at 4.2 volumes."],
advance_facts=[
"A 500 ml carbonated PET bottle of under 16 g meeting 12-week retention and all mechanical tests, about 23% lighter than the starting bottle.",
"A blow-process window (pre-blow timing and pressure) that raises base orientation enough to stop stress cracking at very low base weight.",
"Codified design and process rules transferable to the 330 ml format."],
uncertainties=[
("Whether changing pre-blow timing could raise orientation in base valleys without thinning the sidewall below the retention limit.","Material distribution is a coupled problem; moving material out of the base changes the sidewall in ways the simulation predicted only roughly."),
("Whether retention above 12 weeks was possible at under 16 g without barrier additives.","The FY2017 data gave a trend, but extrapolating the permeability-crystallinity relationship beyond 30% crystallinity was uncertain."),
("Whether the process window would be wide enough to run reliably.","A window that works on the pilot moulder may be too narrow for normal variation in preform temperature.")],
work_chronology=[
("July 2017","Designed 4 preforms (15.6-16.2 g) with revised gate taper.","Simulated base orientation up 18%."),
("August 2017","Pre-blow timing and pressure DoE (16 runs) on the pilot moulder.","Earliest pre-blow moved 0.3 g from base to sidewall; stress-crack 4.5 hours at 15.8 g."),
("September 2017","CO2 retention, 60 bottles per design; mechanical tests.","15.8 g: 12.4 weeks retention, top-load 252 N, burst 10.3 bar, expansion 2.8%; 15.6 g: 11.1 weeks."),
("October 2017","Process window robustness: preform temperature varied by plus or minus 3 C.","All 15.8 g bottles passed; 15.6 g failed at the edges."),
("October 2017","Specification and process window codified in the packaging standard.","R&D ended; project handed to Larchfield operations.")],
outcome_and_boundary=[
"Resolved: a 15.8 g bottle (23% lighter) with 12.4-week retention, codified in October 2017.",
"The 16 g target was beaten; 15.6 g was shown not to be robust.",
"R&D ended on 31 October 2017. Bottling line conversion, preform supplier qualification, production trials and launch are excluded.",
"The rPET content of this preform is handled in FCB-2016-003."],
era_notes="2017: 'lightweighting', 'pre-blow', 'orientation', 'stress cracking'. Avoid 'Plastic Packaging Tax', 'mono-material', 'net zero'."))

P="FCB-2016-002"; N="Thin-wall injection-moulded PP biscuit trays"
W(2016,P,"The project aims to replace thermoformed PVC and PET biscuit trays with thin-wall injection-moulded polypropylene trays of 0.35 mm wall, cutting tray weight by about 30% and moving to a single polymer. At these walls the flow-length to thickness ratio exceeds 300:1. Melt freezes before the cavity fills, and uneven cooling causes warp, which jams high-speed loading of Halloway's biscuits. In FY2016 the packaging team modelled filling and warp, built two single-cavity test tools and tried four PP grades. Trays at 0.40 mm filled reliably with warp below 1.2 mm, while 0.35 mm trays short-shot at the far corners and showed stress whitening at the ribs. Gate layout and a higher-flow resin became the FY2017 work.",
dict(project_name=N, programme=LF, field_science_technology="Polymer engineering: thin-wall injection moulding of polypropylene - flow, crystallisation and warpage at very high flow-length ratios",
dates="Started 1 October 2015; this claim covers 1 October 2015 to 30 June 2016; continues into FY2017 (completed March 2017).",
people=PPL,
baseline_facts=[
"Halloway's biscuit trays in 2015 were thermoformed PVC or PET at 0.45-0.55 mm, weighing 9.8 g for the standard 300 g packet tray.",
"Thin-wall injection moulding of PP at 0.4-0.5 mm was established for yoghurt pots and margarine tubs, with flow-length ratios up to about 250:1.",
"No published process filled a long, ribbed tray at 0.35 mm wall (ratio over 300:1) with warp below 1 mm.",
"Warp above 1.5 mm caused jams on the Kelbridge biscuit loading lines running at 120 trays per minute.",
"PP shrinks more and less evenly than amorphous PET, and crystallisation during fast cooling makes warp hard to predict.",
"Flow simulation software was available but its warp predictions for semi-crystalline polymers at these walls were known to be unreliable."],
advance_facts=[
"A 0.35 mm wall injection-moulded PP tray at 6.8 g (about 30% lighter) with warp below 1.2 mm, filling reliably at flow-length ratios above 300:1.",
"Gate layout and resin rules for long, ribbed thin-wall parts beyond the range used in dairy packaging.",
"A validated warp prediction for nucleated PP at very thin walls."],
uncertainties=[
("Whether the cavity could be filled at 0.35 mm before the melt froze.","Fill depends on resin flow, gate layout and injection speed together; existing ratios in industry stopped at about 250:1."),
("Whether warp could be held below 1.2 mm in a long ribbed part.","Crystallisation-driven shrinkage in thin walls is not well predicted by simulation."),
("Whether stress whitening at ribs could be avoided at very high injection speed.","Whitening depends on shear and cooling rates at the rib junctions, which could only be found through trials.")],
work_chronology=[
("October 2015","Flow and warp simulation of 3 gate layouts at 0.35, 0.40 and 0.45 mm.","Simulation predicted fill at 0.35 mm with 2 gates; warp predicted 0.8 mm."),
("December 2015","Built two single-cavity test tools (2-gate and 3-gate).","Tools delivered February 2016."),
("February 2016","Moulding trials with 4 PP grades (melt flow 45-100 g/10 min).","0.40 mm trays filled with all grades; 0.35 mm short-shot at far corners with grades below 70."),
("April 2016","Warp measurement on 400 trays per condition.","0.40 mm warp 1.1 mm (simulation 0.7 mm); 0.35 mm 2.3 mm."),
("June 2016","Rib whitening study and FIF review.","Whitening at 4 of 12 ribs at 0.35 mm; continued to FY2017 with cascade gating and new resin.")],
outcome_and_boundary=[
"Resolved: 0.40 mm trays at 7.6 g with warp 1.1 mm.",
"Open: fill, warp and rib whitening at 0.35 mm; simulation under-predicts warp by about 40%.",
"Production tooling and line trials were not started and are outside the project."],
era_notes="2015-16: 'thin-wall injection moulding', 'flow-length ratio', 'warp', 'nucleated PP'. Avoid 'recyclable mono-material', 'Plastic Packaging Tax', 'net zero'."))
W(2017,P,"Final year of the thin-wall PP biscuit tray project. In FY2016 trays at 0.40 mm had filled reliably with warp of 1.1 mm, but 0.35 mm trays short-shot at the far corners, warped 2.3 mm and whitened at the ribs. In FY2017 the team built a cascade hot-runner tool that opens gates in sequence to keep the melt front moving, and worked with a resin supplier on a high-flow random copolymer with a nucleating package. By March 2017 0.35 mm trays filled completely, warp fell to 1.0 mm and rib whitening disappeared after rib roots were radiused. The tray weighed 6.8 g, 31% lighter than the thermoformed tray. The design and moulding rules were codified in a packaging design standard in March 2017, ending R&D. Production tooling and loading-line trials at Kelbridge are excluded.")

P="FCB-2016-003"; N="rPET incorporation in lightweight preforms"
RP=PPL+["Dr Lucy Penhallow, Sensory Science Manager, PhD Sensory Science (competent professional, taint panels)"]
W(2016,P,"The project aims to include food-contact recycled PET in the lightweight carbonated bottle preform being developed under FCB-2016-001, targeting 30% recycled content. Recycled PET brings lower and more variable intrinsic viscosity, extra acetaldehyde from repeated melting, and yellowing and haze from contaminants. Each of these matters more in very thin walls, where strength margins are small and clarity defects are more visible. In FY2016 the team blew 17.4 g bottles at 0, 10, 15, 20, 25 and 30% recycled content from two suppliers and measured haze, colour, acetaldehyde, viscosity loss and carbonation. Haze stayed acceptable up to 20% but rose steeply above it. Acetaldehyde at 25% exceeded the taste threshold for lemon-lime drinks. Drying and scavenger work to reach 30% moved into FY2017.",
dict(project_name=N, programme=LF, field_science_technology="Polymer science: degradation chemistry and processing of recycled PET in thin-wall stretch-blow-moulded containers",
dates="Started 1 November 2015; this claim covers 1 November 2015 to 30 June 2016; continues into FY2017.",
people=RP,
baseline_facts=[
"Ferngrove's carbonated bottles in 2015 contained no recycled PET.",
"Food-contact rPET from EFSA-assessed super-clean processes was available in the UK; brand owners typically used 10-25% in standard-weight bottles of about 20 g.",
"rPET has intrinsic viscosity (IV) about 0.03-0.05 dl/g lower than virgin resin and generates more acetaldehyde (AA) during melt processing.",
"Published studies of rPET in lightweight bottles below 18 g were scarce; thinner walls have less strength margin to absorb IV loss.",
"AA migrates into drinks and gives a fruity off-note; delicate flavours such as lemon-lime and water are most sensitive.",
"Haze in rPET bottles was attributed to residual contaminants and crystallisation nuclei, but the dose-response at high stretch ratios was not mapped."],
advance_facts=[
"A 30% rPET content in a sub-18 g carbonated bottle preform with haze below 3%, AA in the drink below the taste threshold and no loss of mechanical performance.",
"Quantified relationships between rPET content, stretch ratio, haze and AA generation for thin-wall preforms.",
"Process conditions (drying and melt temperature) for high-rPET thin-wall preforms."],
uncertainties=[
("Whether haze could be kept below 3% at 30% rPET in walls below 0.22 mm.","Haze depends on crystallisation nucleated by contaminants during fast stretching, which had not been characterised at these stretch ratios."),
("Whether AA could be kept below the taste threshold in lemon-lime drinks.","AA generation depends on melt history and IV, and its taste threshold varies by drink matrix."),
("Whether IV loss would cut top-load or burst below specification in the lightweight design.","The strength margin of the 17.4 g design was small and the effect of a 0.04 dl/g IV drop was not known.")],
work_chronology=[
("November 2015","Characterised rPET from 2 suppliers: IV, colour, AA, contaminant count.","IV 0.76-0.79 dl/g vs virgin 0.82; batch variation plus or minus 0.02."),
("January 2016","Blew 17.4 g bottles at 6 rPET levels (0-30%).","Haze 1.8% at 0%, 2.4% at 20%, 4.6% at 25%, 6.1% at 30%."),
("March 2016","Measured AA in bottles after blow and in drink after 4 weeks.","AA in drink 12 ug/L at 25% rPET vs 6 ug/L at 0%."),
("April 2016","Taint panel (24 trained assessors, triangle tests) on lemon-lime and cola.","Significant difference detected at 25% in lemon-lime (p<0.05); not in cola."),
("June 2016","Mechanical tests at 20% and 30%; FIF review.","Top-load fell 4% at 30%; burst unchanged; continued to FY2017 with scavengers and drying.")],
outcome_and_boundary=[
"Resolved: haze and AA limits for rPET up to 20% in the lightweight preform.",
"Open: reaching 30% with haze below 3% and no taint in lemon-lime.",
"Commercial rPET sourcing agreements are excluded."],
era_notes="2015-16: 'food-contact rPET', 'acetaldehyde', 'intrinsic viscosity', 'haze'. Avoid 'Plastic Packaging Tax' (announced 2018), 'mono-material', 'net zero'."))

W(2017,P,"Building on FY2016, where haze rose steeply above 20% recycled PET and acetaldehyde at 25% caused a detectable taint in lemon-lime drinks, FY2017 worked towards 30% recycled content in the 16.4 g preform being developed under FCB-2016-001. The team tested acetaldehyde scavengers at three loadings, longer and hotter drying of the recycled flake to restore viscosity, and lower melt temperatures. A 0.3% scavenger loading cut acetaldehyde in the drink to the virgin level at 25% and 30%, and lemon-lime taint was no longer detected. Improved drying raised viscosity by 0.02 dl/g. Haze at 30% fell to 3.4%, still above the 3% target, and the scavenger slightly yellowed the bottle. Haze control at 30% remained open for FY2018.",
dict(project_name=N, programme=LF, field_science_technology="Polymer science: degradation chemistry and processing of recycled PET in thin-wall stretch-blow-moulded containers",
dates="Continuing project, started November 2015. This claim covers 1 July 2016 to 30 June 2017; continues into FY2018 (completed February 2018).",
people=RP,
baseline_facts=[
"At the end of FY2016 haze in 17.4 g bottles was 2.4% at 20% rPET, 4.6% at 25% and 6.1% at 30%, against a 3% limit.",
"Acetaldehyde in lemon-lime drinks reached 12 ug/L at 25% rPET, double the virgin level, and a 24-assessor panel detected taint (p<0.05).",
"Top-load fell 4% at 30% rPET; the lightweight design had moved to 16.4 g in FY2017 work, reducing margins further.",
"AA scavengers (such as anthranilamide-type additives) were commercially available for water bottles, but their effect on haze and colour in high-rPET, very thin walls was not reported.",
"Published drying guidance for rPET aimed at preventing hydrolysis, not at recovering IV through solid-state effects during extended drying.",
"No brand owner had published 30% rPET in carbonated bottles below 17 g."],
advance_facts=[
"30% rPET in a 16.4 g carbonated preform with drink AA at the virgin level and no detectable taint in lemon-lime.",
"Haze below 3% at 30% rPET in walls below 0.20 mm.",
"Process rules combining scavenger level, drying and melt temperature for high-rPET thin-wall preforms."],
uncertainties=[
("Whether a scavenger could remove the AA excess without raising haze or yellowness in thin walls.","Scavenger reaction products can nucleate crystallisation and absorb light; effects at this thickness were unknown."),
("Whether extended drying could recover enough IV to restore top-load.","IV recovery during drying is small and depends on flake history; the achievable gain was uncertain."),
("Whether lower melt temperatures would cause unmelts or stress whitening in the preform.","Lower temperature cuts AA but risks incomplete melting of higher-IV virgin pellets in a blend.")],
work_chronology=[
("July 2016","Scavenger trials at 0.1, 0.2 and 0.3% in 25% and 30% rPET preforms.","AA in drink cut to 6-7 ug/L at 0.3%; yellowness index up 1.2 units."),
("September 2016","Drying study: 4 times and 3 temperatures for rPET flake.","IV raised from 0.77 to 0.79 dl/g at 170 C for 6 hours."),
("November 2016","Melt temperature reduced by 5 and 10 C in preform moulding.","Minus 5 C cut AA 15% with no unmelts; minus 10 C gave unmelts in 4% of preforms."),
("January 2017","Blew 16.4 g bottles at 30% rPET with combined changes; haze measured.","Haze 3.4% (target 3%)."),
("March 2017","Taint panel, 24 assessors, lemon-lime and water.","No significant difference from virgin (p>0.05)."),
("May 2017","Mechanical tests at 30% rPET.","Top-load loss reduced from 4% to 1.5%."),
("June 2017","FIF review.","Haze at 30% still above target; continued to FY2018.")],
outcome_and_boundary=[
"Resolved: AA and taint at 30% rPET; IV recovery by drying; melt temperature limit.",
"Open: haze at 30% (3.4% vs 3% target).",
"Recycled flake purchasing and supplier audits are excluded."],
era_notes="2016-17: 'food-contact rPET', 'acetaldehyde scavenger', 'IV', 'taint panel'. Avoid 'Plastic Packaging Tax', 'mono-material', 'net zero'."))
W(2018,P,"Final phase of the recycled PET preform project. Building on FY2017, where acetaldehyde and taint had been solved at 30% recycled content but haze remained at 3.4% against a 3% limit, the team worked on the preform heating profile and on screening recycled flake batches by contaminant count. Lower preform surface temperature at the shoulder reduced stress-nucleated crystallisation, and a tighter incoming specification for fines removed the worst haze sources. In February 2018 the 15.8 g preform at 30% recycled PET reached haze of 2.7% with acetaldehyde at the virgin level and mechanical tests passed. The process and material specification were codified in February 2018, ending R&D. Supplier qualification and introduction of rPET preforms into Larchfield production are excluded from the claim.")

W(2016,"FCB-2016-020","A one-off project to develop a functional barrier coating for recycled-board cartons used for Halloway's biscuits. Recycled board can contain mineral oil hydrocarbons (MOSH and MOAH) from printing inks in newspapers, which migrate into dry, fatty foods over shelf life. Ferngrove wanted a barrier that blocks this migration while keeping the board recyclable. Existing barrier coatings worked on flat board but lost performance where the carton is creased and folded. In FY2016 the packaging team tested acrylic and polyvinyl-alcohol-based coatings at three coat weights, measured migration into a fatty food simulant over 12 weeks at 40 C, and examined coating cracking at fold lines by microscopy. A two-layer coating with a flexible primer kept migration below the detection target at folds. The coating specification was codified in June 2016.")
W(2016,"FCB-2016-011","A LIGHTFRAME project to make the 400 g Fenwade sauce jar about 15% lighter using narrow-neck press-and-blow glass forming. This technique had been used for beverage bottles but rarely for wide-mouth food jars. Thinner glass must still survive hot filling at 85 C and the thermal shock of cooling tunnels. In FY2016 the team worked with a glass supplier on new parison and blank-mould designs, measured wall-thickness distribution on 600 jars and ran thermal-shock and impact tests. Early jars had thin spots at the heel, where cracks started in thermal-shock tests at a 42 C temperature difference against a 45 C requirement. A redesigned blank mould improved heel thickness, and the work continued into FY2017.")
W(2016,"FCB-2016-018","A one-off CLEANWAVE project on why the polyvinyl alcohol film around Larkspur dishwasher gel-packs did not fully dissolve in short, 30 C eco cycles, leaving residues on dishes. The team suspected that plasticisers and solvents in the gel were migrating into the film during storage and changing its dissolution. In FY2016 the Ollerby team stored gel-packs at 20 and 37 C for up to 16 weeks, measured film plasticiser content and crystallinity, and timed dissolution in a controlled 30 C dishwasher cycle. Glycerol migration from the gel into the film raised film crystallinity and slowed dissolution by up to 40% after 12 weeks. A rebalanced gel solvent system and a film grade with a different degree of hydrolysis restored full dissolution in the 30 C cycle. The findings were codified in March 2016.")
