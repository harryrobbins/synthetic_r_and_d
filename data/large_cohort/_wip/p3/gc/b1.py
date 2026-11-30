from lib import *
P="FCB-2016-009"; N="Cold-wash (20 C) enzyme system for liquid laundry"
FS="Biochemistry and colloid science: enzyme stability and activity in concentrated surfactant systems at low wash temperature"
W(2016,P,"The project aims to design a protease, amylase and lipase system for Tidemark liquid laundry detergent that removes stains at 20 C as well as the current product does at 40 C. Lower wash temperatures cut household energy use, but enzyme turnover falls sharply below 30 C and the enzymes must also survive months of storage in a liquid that is roughly 30% surfactant. In FY2016 the Ollerby Home Care Technical Centre screened 31 commercial and pre-commercial enzyme variants, built a 24-stain test set and ran 1,150 Terg-O-Tometer washes. The best three-enzyme system reached a stain removal index of 85% of the 40 C benchmark at 20 C, up from 68% for the current liquid. Protease self-digestion in the liquid during storage and weak lipase action on body soils were identified as the remaining barriers, carried into FY2017.",
dict(project_name=N, programme=CW, field_science_technology=FS,
dates="Project started 1 July 2015 (FIF Feasibility gate passed 14 July 2015); this claim covers 1 July 2015 to 30 June 2016; continues into FY2017.",
people=["Dr Simon Vreeland, Head of Home Care R&D, PhD Colloid Science (competent professional)","Dr Rowena Castell, Chief R&D Officer, PhD Food Physics (programme sponsor)"],
baseline_facts=[
"Tidemark liquid in 2015 used a single subtilisin protease and an alpha-amylase; at 20 C it achieved a stain removal index (SRI) of 68% of its own 40 C performance on Ferngrove's 24-stain set.",
"Cold-wash claims on the UK market in 2015 were for 30 C; the best published 20 C performance for liquids from enzyme suppliers' technical literature was about 70-75% of 40 C on mixed stain sets.",
"Published cold-active protease variants had been shown in powders; in liquids above 25% surfactant, their storage half-life at 37 C was reported at 2-4 weeks, against a shelf-life need of 12 months at ambient.",
"Commercial lipases were known to perform poorly below 30 C on sebum and body soils because the triglyceride substrate is solid at 20 C.",
"Enzyme stabilisation in liquids relied on borate-polyol systems; borate was under regulatory pressure (classified reprotoxic in the EU since 2010) and Ferngrove's policy was to remove it.",
"No public data described how protease, amylase and lipase interact in a single borate-free liquid at 20 C, where the protease degrades the other enzymes during storage."],
advance_facts=[
"A borate-free three-enzyme liquid detergent achieving at least 95% of 40 C SRI at 20 C across 24 stains, beyond the 70-75% then published for liquids.",
"Protease storage half-life of at least 12 weeks at 37 C (equivalent to 12 months at 20 C) in a 30% surfactant liquid without borate.",
"Lipase performance at 20 C on sebum and body-soil stains of at least 80% of the 40 C benchmark, against about 50% for available systems.",
"A predictive understanding of enzyme-enzyme and enzyme-surfactant interactions at low temperature that a competent formulator could not derive from supplier data."],
uncertainties=[
("Whether any combination of available protease variants could hold activity at 20 C while surviving 12 months in a borate-free liquid.","Supplier data covered activity or stability separately, in buffers or powders; the trade-off in a concentrated anionic-nonionic surfactant matrix had not been published."),
("Whether the protease would degrade the amylase and lipase during storage faster than stabilisers could prevent.","Cross-degradation rates depend on surfactant micelle structure and water activity of the specific liquid and could only be found experimentally."),
("Whether lipase could act on solid-phase triglyceride soils at 20 C at all in the presence of anionic surfactant.","Published lipase work used 30-40 C washes where body soils are liquid; the interfacial mechanism at 20 C was unknown."),
("Whether surfactant changes needed for low-temperature soil removal would destabilise the liquid's phase behaviour.","The phase map of the existing Tidemark base had not been characterised below 25 C.")],
work_chronology=[
("July 2015","Built a 24-stain test set (8 protease-, 6 amylase-, 6 lipase-sensitive, 4 bleachable) and baseline SRI at 20, 30 and 40 C.","Baseline 20 C SRI 68% of 40 C; lipase stains 44%."),
("September 2015","Screened 31 enzyme variants from four suppliers in a borate-free Tidemark base, 3 replicates each in Terg-O-Tometer at 20 C.","Six protease and four lipase variants exceeded 75% of 40 C activity; 21 rejected."),
("November 2015","Storage trials at 37 C of the six proteases with polyol and calcium stabilisation.","Best protease half-life only 3.5 weeks; target 12 weeks not met."),
("January 2016","Designed three-enzyme combinations (DoE, 18 runs) and measured cross-degradation of amylase by protease.","Amylase lost 60% of activity in 4 weeks with the most active protease; a less aggressive variant cut loss to 25%."),
("March 2016","Tested surfactant ratio changes (LAS:AES:nonionic) for low-temperature soil removal.","Raising nonionic from 8% to 12% added 6 points of SRI but clouded the liquid below 10 C."),
("May 2016","Full-scale wash tests in 12 domestic machines, 20 C cotton cycle, 360 washes.","Best system reached 85% of 40 C SRI; lipase stains 61%."),
("June 2016","FIF Develop gate review.","Remaining barriers defined as protease storage stability and lipase performance; continued to FY2017.")],
outcome_and_boundary=[
"Resolved: a protease-amylase-lipase combination that reaches 85% of 40 C SRI at 20 C in a borate-free base.",
"Open: protease half-life of 3.5 weeks at 37 C (target 12) and lipase stains at 61% (target 80%).",
"Open: low-temperature clouding from the higher nonionic level.",
"Consumer research, claims substantiation and marketing work were not part of the project and are excluded."],
era_notes="2015-16 terms: 'cold wash', '20 C cycle', 'borate-free', 'subtilisin protease', 'Terg-O-Tometer', 'stain removal index'. Avoid later terms: 'microplastics restriction', 'net zero', 'biosurfactant', 'AI', 'machine learning'."))

W(2017,P,"Building on FY2016's three-enzyme system that reached 85% of 40 C stain removal at 20 C, FY2017 tackled the two barriers left open: protease self-digestion during storage in a borate-free liquid, and weak lipase performance on solid body soils at 20 C. The Ollerby team, now joined by Dr Nadia Ferreira-Holt, developed a reversible protease inhibitor system based on a peptide aldehyde and a calcium-formate complex, which raised protease half-life at 37 C from 3.5 to 14 weeks. Amylase loss fell from 25% to 9% over 12 weeks. Lipase screening at 20 C showed that performance depended on surfactant partitioning more than on enzyme choice. By June 2017 the overall stain removal index reached 89% of the 40 C benchmark, with lipase-sensitive stains at 68%. Lipase performance and compatibility with the new 3x concentrate became the FY2018 work.",
dict(project_name=N, programme=CW, field_science_technology=FS,
dates="Continuing project, started July 2015. This claim covers 1 July 2016 to 30 June 2017; continues into FY2018.",
people=["Dr Simon Vreeland, Head of Home Care R&D, PhD Colloid Science (competent professional)","Dr Nadia Ferreira-Holt, Principal Formulation Chemist, PhD Enzyme Biochemistry (competent professional)"],
baseline_facts=[
"At the end of FY2016 Ferngrove's borate-free three-enzyme liquid reached a stain removal index (SRI) of 85% of 40 C performance at 20 C on its 24-stain set.",
"Protease storage half-life at 37 C in that liquid was 3.5 weeks, against a 12-week target equivalent to 12 months' ambient shelf life.",
"Amylase lost 25% of its activity in 4 weeks through protease attack, even with the less aggressive protease variant.",
"Lipase-sensitive stains reached only 61% of the 40 C benchmark at 20 C.",
"Published stabilisation of liquid proteases without borate relied on peptide aldehyde inhibitors described in patents for 30-40 C products; their behaviour with cold-active protease variants and high nonionic levels was not reported.",
"Industry cold-wash liquids still made 30 C claims; no 20 C liquid with near-40 C performance was on the UK market."],
advance_facts=[
"Borate-free protease stabilisation giving a 37 C half-life of at least 12 weeks with a cold-active protease.",
"Amylase and lipase retention of at least 85% over 12 weeks at 37 C in the presence of active protease.",
"SRI of at least 90% of 40 C at 20 C, with lipase stains moving towards 80%.",
"Mechanistic understanding of how surfactant partitioning controls lipase access to solid soils at 20 C."],
uncertainties=[
("Whether a reversible inhibitor could hold the protease inactive in storage yet release it fast enough on dilution at 20 C.","Inhibitor dissociation slows at low temperature; published release kinetics were measured at 40 C and could not be extrapolated."),
("Whether the inhibitor would also protect amylase and lipase from protease attack in a 30% surfactant matrix.","Cross-degradation depends on the specific enzyme and micelle environment; no data existed for this combination."),
("Why lipase performance at 20 C plateaued regardless of enzyme variant.","Competing hypotheses (enzyme kinetics, soil phase, surfactant competition at the interface) required experiments to separate."),
("Whether stability gains would survive the 0-40 C storage range.","Inhibitor-enzyme binding and phase behaviour both change with temperature in ways not predictable from room-temperature data.")],
work_chronology=[
("July 2016","Screened 9 peptide aldehyde and boronic-acid-free inhibitor options with calcium formate in the FY2016 base.","Two inhibitors raised protease half-life to over 8 weeks; one slowed release on dilution so much that 20 C SRI fell 7 points."),
("October 2016","Optimised inhibitor dose against release kinetics at 20 C (12-run DoE).","Selected dose gave 14-week protease half-life with less than 2 points SRI loss."),
("December 2016","12-week 37 C storage of full three-enzyme liquids.","Amylase loss cut from 25% to 9%; lipase loss 11%."),
("February 2017","Interfacial studies of lipase on model sebum at 20 C (contact angle and soil-film ellipsometry) with varying anionic levels.","Lipase activity rose 40% when anionic surfactant at the soil interface was reduced, showing surfactant competition, not enzyme kinetics, as the main limit."),
("April 2017","Reformulated surfactant ratio to reduce anionic interface competition.","Lipase stains rose from 61% to 68%; overall SRI 89%."),
("June 2017","Storage stability 0-40 C cycling (8 weeks) and FIF review.","No phase separation; lipase still below target; continued to FY2018.")],
outcome_and_boundary=[
"Resolved: borate-free protease stabilisation, 14-week half-life at 37 C, amylase loss below 10%.",
"Resolved: mechanism of the lipase plateau identified as surfactant competition at the soil interface.",
"Open: lipase stains at 68% (target 80%); overall SRI 89% (target 95%); compatibility with the 3x concentrate (FCB-2016-010, completed March 2017) not yet tested.",
"Packaging, artwork and consumer testing for any future launch are excluded."],
era_notes="2016-17: 'borate-free', 'peptide aldehyde inhibitor', 'cold-active protease', '20 C wash'. Avoid 'biosurfactant', 'microplastics', 'net zero', 'AI'."))

W(2018,P,"Building on FY2017's borate-free stabilisation (14-week protease half-life) and the finding that anionic surfactant competition limited lipase at 20 C, FY2018 aimed to lift lipase-sensitive stain removal from 68% towards 80% and to transfer the enzyme system into the 3x concentrated Tidemark liquid. The team tested a lipase with a modified lid domain, a short-chain nonionic co-surfactant and a soil-swelling solvent. The combination raised lipase stains to 82% and overall stain removal to 94% of the 40 C benchmark in the standard liquid. Transfer to the 3x concentrate was harder: the higher surfactant activity cut protease half-life to 9 weeks and reduced lipase performance by 6 points. By June 2018 a revised inhibitor dose had restored protease stability to 12 weeks in the concentrate, but full performance in the concentrate remained open for FY2019.",
dict(project_name=N, programme=CW, field_science_technology=FS,
dates="Continuing project, started July 2015. This claim covers 1 July 2017 to 30 June 2018; continues into FY2019.",
people=["Dr Simon Vreeland, Head of Home Care R&D, PhD Colloid Science (competent professional)","Dr Nadia Ferreira-Holt, Principal Formulation Chemist, PhD Enzyme Biochemistry (competent professional)"],
baseline_facts=[
"At the end of FY2017 the borate-free liquid reached 89% of 40 C SRI at 20 C on the 24-stain set; protease half-life at 37 C was 14 weeks.",
"Lipase-sensitive stains were at 68% of the 40 C benchmark; interfacial studies had shown anionic surfactant competition at the soil surface as the main limit.",
"The 3x concentrated liquid (FCB-2016-010, codified March 2017) had about 55% surfactant actives and had never carried enzymes.",
"Published lipase variants with engineered lid domains for low-temperature activity were described in supplier literature but tested only in powders at 30 C.",
"Co-surfactant approaches to improve soil wetting were known for hard-surface cleaners, not for enzyme-containing laundry liquids.",
"The best UK liquids in 2017 claimed effective cleaning at 20 C on 'everyday stains' only; independent tests showed 75-80% of 40 C performance on mixed sets."],
advance_facts=[
"Lipase-sensitive stain removal at 20 C of at least 80% of 40 C performance in a liquid detergent.",
"Overall SRI of at least 95% of 40 C at 20 C.",
"Protease half-life of at least 12 weeks at 37 C in a 3x concentrate with about 55% actives, borate-free.",
"Transferable rules for enzyme stability as surfactant concentration increases."],
uncertainties=[
("Whether a lid-modified lipase would work on solid soils at 20 C in a liquid rather than a powder.","The enzyme's interfacial activation depends on surfactant environment, which differs completely between powder and liquid washes."),
("Whether a short-chain co-surfactant could reduce interface competition without destabilising the liquid or harming other stains.","Its partitioning between micelles, soil and enzyme surface could not be predicted from existing data."),
("How enzyme stability would change at 55% actives in the 3x concentrate.","Water activity and surfactant-protein interactions are non-linear with concentration; no published data at this level."),
("Whether the inhibitor dose that worked at 30% actives would still release the protease fast enough on dilution of a 3x concentrate.","Dilution ratio and release kinetics both change, so the earlier optimum was not transferable.")],
work_chronology=[
("August 2017","Tested 5 lid-modified lipase variants in the FY2017 liquid at 20 C, 6 lipase-sensitive stains, 4 replicates.","Best variant raised lipase stains from 68% to 74%."),
("October 2017","Screened 7 short-chain nonionic co-surfactants and 3 soil-swelling solvents.","One C8 co-surfactant plus a glycol ether raised lipase stains to 82%; two solvents caused clouding and were dropped."),
("December 2017","Full 24-stain validation in 12 domestic machines, 432 washes.","Overall SRI 94% of 40 C at 20 C."),
("February 2018","Transferred enzyme system into the 3x concentrate; 37 C storage.","Protease half-life fell to 9 weeks; lipase performance down 6 points after dilution."),
("April 2018","Re-optimised inhibitor dose and calcium level for the concentrate (10-run DoE).","Protease half-life restored to 12 weeks; release on dilution slowed, SRI 91% in concentrate."),
("June 2018","FIF review of concentrate performance.","Concentrate SRI 91% vs 94% in standard liquid; continued to FY2019 to close the gap.")],
outcome_and_boundary=[
"Resolved: lipase stains at 82% and overall SRI 94% in the standard liquid.",
"Resolved: protease half-life of 12 weeks in the 3x concentrate.",
"Open: overall SRI in the concentrate at 91% (target 95%), due to slower inhibitor release on dilution.",
"No factory or launch work took place; commercial supply contracts for enzymes are excluded."],
era_notes="2017-18: 'lid-modified lipase', 'co-surfactant', 'borate-free', '3x concentrate', '20 C'. Avoid 'microplastics restriction', 'biosurfactant', 'AI', 'net zero'."))

W(2019,P,"Final year of the cold-wash enzyme project. Building on FY2018, where the borate-free enzyme system reached 94% of 40 C stain removal at 20 C in the standard liquid but only 91% in the 3x concentrate, the team addressed slow protease release on dilution. A two-stage inhibitor system, with a weaker inhibitor that releases rapidly at low temperature, closed the gap. In January 2019 the concentrate reached 97% of the 40 C benchmark at 20 C across the 24-stain set, with a protease half-life of 13 weeks at 37 C and lipase-sensitive stains at 84%. The formulation and test method were codified in a Home Care technical standard on 18 January 2019, which marks the end of R&D. Factory scale-up at Ollerby, stability release testing and the launch of Tidemark Cool20 from February 2019 are excluded from the claim.")

P="FCB-2016-010"; N="Super-concentrated liquid detergent stability"
W(2016,P,"The project aims to formulate a laundry liquid at three times the usual concentration that stays clear, isotropic and pourable from 0 to 40 C, so that Tidemark bottles can be a third of the size. At about 55% surfactant actives, laundry liquids tend to form liquid-crystal mesophases that gel or separate. In FY2016 the team mapped phase behaviour of the anionic-nonionic-soap system across 140 compositions and four temperatures, and tested hydrotropes and polymers to suppress gel phases. By June 2016 a 3x prototype was isotropic from 5 to 35 C but turned cloudy and viscous below 4 C and separated after six weeks at 40 C. Choice of hydrotrope and a polymeric structurant to cover the full range became the FY2017 work.",
dict(project_name=N, programme=CW, field_science_technology="Chemistry: colloid and surfactant science - phase behaviour of highly concentrated anionic-nonionic surfactant systems",
dates="Started 1 July 2015; this claim covers 1 July 2015 to 30 June 2016; continues into FY2017 (completed March 2017).",
people=["Dr Simon Vreeland, Head of Home Care R&D, PhD Colloid Science (competent professional)","Dr Rowena Castell, Chief R&D Officer, PhD Food Physics (sponsor)"],
baseline_facts=[
"Tidemark liquid in 2015 was a 1x formulation at about 28% surfactant actives, dosed at 70 ml per wash.",
"2x 'small and mighty' liquids were common on the UK market by 2015 at about 40% actives; 3x liquids were limited to unit-dose capsules with very low water content.",
"Published phase diagrams for LAS-AES-nonionic-water systems showed hexagonal and lamellar gel phases forming above about 45% actives at room temperature.",
"Hydrotropes such as sodium cumene sulfonate and propylene glycol could suppress gel phases but at high levels reduced cleaning and raised cost per wash; their combined effect with soap was not mapped.",
"Ferngrove had no phase data for its own surfactant system below 25 C or above 35 C.",
"Low-temperature stability matters because liquids are stored in unheated sheds and garages in UK winters."],
advance_facts=[
"A pourable, isotropic 3x laundry liquid (about 55% actives, viscosity below 600 mPa.s) stable from 0 to 40 C for 12 months, without moving to a capsule format.",
"A full phase map of the anionic-nonionic-soap system at 0-40 C that defines a stable isotropic window at 3x concentration.",
"Cleaning per wash at 25 ml dose equal to the 70 ml 1x liquid.",
"Compatibility with an enzyme system (to be confirmed in later work)."],
uncertainties=[
("Whether an isotropic window exists at 55% actives across 0-40 C for this surfactant mix.","Published diagrams covered pure systems at 25 C; multi-component behaviour with soap and electrolyte had to be measured."),
("Which hydrotrope combination suppresses gel phases at low temperature without reducing cleaning.","Hydrotrope effects are composition-specific and non-additive; no model predicted them for this mix."),
("Whether a polymer could prevent slow separation at 40 C.","Depletion-driven separation timescales are long and could only be found through storage trials.")],
work_chronology=[
("July 2015","Defined targets and test methods: polarised-light microscopy, rheology, 0/5/25/40 C storage.","Baseline: current 1x base gelled at 45% actives."),
("September 2015","Phase mapping of 140 compositions at 4 temperatures.","Isotropic window found at 52-56% actives only between 12 and 30 C."),
("December 2015","Screened 8 hydrotropes and blends at 3 levels.","Cumene sulfonate plus glycerol widened the window to 5-35 C; cleaning loss 4%."),
("February 2016","Prototype 3x liquids washed at 25 ml dose vs 1x at 70 ml, 240 washes.","Cleaning parity within 2%."),
("April 2016","Storage trials at 0, 4 and 40 C.","Clouding and viscosity above 2,000 mPa.s below 4 C; separation after 6 weeks at 40 C."),
("June 2016","FIF review.","Low-temperature clouding and 40 C separation carried into FY2017.")],
outcome_and_boundary=[
"Resolved: phase map and an isotropic window at 5-35 C for a 3x liquid with cleaning parity at 25 ml.",
"Open: clouding below 4 C and separation at 40 C.",
"Enzyme compatibility deferred to the cold-wash project (FCB-2016-009).",
"Bottle design and supply-chain changes for a smaller pack are not part of the project and are excluded."],
era_notes="2015-16: 'concentrated liquid', 'hydrotrope', 'isotropic', 'lamellar phase'. Avoid 'refill', 'microplastics', 'net zero', 'biosurfactant'."))
W(2017,P,"Final phase of the 3x concentrated laundry liquid project. FY2016 had mapped the phase behaviour of Ferngrove's surfactant system and found a hydrotrope combination that kept the 3x liquid isotropic from 5 to 35 C, but the liquid clouded below 4 C and separated after six weeks at 40 C. In FY2017 the Ollerby team tested branched-alcohol hydrotropes and a hydrophobically modified polymer to stop both failures. A combination of a short-chain branched alcohol and a low-molecular-weight polymer kept the liquid clear and pourable from 0 to 40 C, with viscosity below 550 mPa.s and no separation after 16 weeks at 40 C. The formulation rules were codified in a technical standard in March 2017, ending R&D. Enzyme loading was then taken up in the cold-wash project. Pack design and production trials at Ollerby are excluded.")
