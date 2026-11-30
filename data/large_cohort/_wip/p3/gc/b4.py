from lib import *
P="FCB-2022-004"; N="Sophorolipid biosurfactant laundry liquid"
FS="Chemistry: surfactant and colloid science; enzyme biochemistry - fermentation-derived glycolipid biosurfactants in enzyme laundry liquids"
PRG="CLEANWAVE (FCB-P08) - Ferngrove Home's formulation R&D programme; from 2022 focused on bio-based and microplastic-free ingredients"
PP=["Dr Nadia Ferreira-Holt, Head of Home Care R&D, PhD Enzyme Biochemistry, MRSC (competent professional)","Dr Hamish Struan, Principal Microbiologist, PhD Predictive Microbiology (competent professional, preservation and fermentation-ingredient quality)"]
MET="Ferngrove metrics: stain removal index (SRI) on the 24-stain set as % of the current petrochemical Tidemark liquid (LAS-AES based) washed at the same temperature; overfoaming events in 6 front-loading machines; protease residual activity after 8 weeks at 37 C (reference liquid 85%)."
W(2022,P,"The project aims to replace most of the petrochemical surfactants in Tidemark laundry liquid with sophorolipids, glycolipid biosurfactants made by yeast fermentation from sugar and plant oil. The replacement must keep cleaning performance and remain compatible with the enzyme system Ferngrove had developed for cold washes. Sophorolipids were used commercially in hard-surface and dishwashing products, but their behaviour at high levels in enzyme laundry liquids was not established. In FY2022 the Ollerby team tested acidic and lactonic sophorolipid grades at 30-70% replacement. At 60% replacement, stain removal at 30 C reached 92% of the current liquid, but the acidic grade caused overfoaming in front-loading machines. A late storage test also showed that protease activity fell to 30% after eight weeks. Foam control and enzyme compatibility were carried into FY2023.",
dict(project_name=N, programme=PRG, field_science_technology=FS,
dates="Started 1 September 2021 (FIF Feasibility gate); this claim covers 1 September 2021 to 30 June 2022; continues into FY2023.",
people=PP,
baseline_facts=[
"Tidemark liquid used linear alkylbenzene sulfonate (LAS) and alcohol ethoxysulfate (AES), both petrochemical, as about 80% of its surfactant system.",
"Sophorolipids from yeast fermentation (Starmerella bombicola) were commercially available by 2021 and used in hard-surface cleaners and dishwash at 1-5%; published laundry use was limited to minor co-surfactant roles.",
"Sophorolipids exist as acidic (more soluble, higher foaming) and lactonic (low foaming, poorly soluble) forms; the ratio varies by fermentation batch.",
"Published studies suggested glycolipids can interact with proteins and enzymes, but there was no public data on protease stability in a liquid where sophorolipid is the main surfactant.",
MET,
"Ferngrove's 3x concentrate and borate-free cold-wash enzyme system (codified 2017-2019) were the formulation platform."],
advance_facts=[
"A laundry liquid with at least 60% of surfactant from sophorolipids achieving at least 95% of the reference SRI at 30 C.",
"No overfoaming in front-loading machines at normal dose.",
"Protease residual activity of at least 80% after 8 weeks at 37 C in a sophorolipid-rich liquid.",
"Understanding of how sophorolipid form (acidic versus lactonic) controls detergency, foam and enzyme stability."],
uncertainties=[
("Whether sophorolipids could deliver near-equivalent detergency at 60-70% replacement across protease, amylase, lipase and particulate stains.","Detergency depends on interfacial behaviour on each soil type; data from hard-surface use did not transfer to fabric washing."),
("How to control foam from the acidic form without silicone antifoams that Ferngrove wanted to avoid.","Foam stability depends on interactions between sophorolipid form, remaining AES and soil; the right antifoam chemistry was unknown."),
("Whether sophorolipids would destabilise the protease in storage.","Glycolipid-protein interactions are not predictable from LAS-AES data."),
("How batch-to-batch variation in acidic:lactonic ratio would affect performance.","Fermentation variation was not characterised for laundry use.")],
work_chronology=[
("September 2021","Characterised 4 sophorolipid batches from 2 suppliers (acidic:lactonic ratio, purity).","Ratios ranged from 55:45 to 85:15."),
("November 2021","Formulated liquids at 30, 45, 60 and 70% replacement with acidic-rich grade; Terg-O-Tometer at 30 C.","SRI 97%, 95%, 92% and 86% of reference."),
("January 2022","Machine tests in 6 front-loaders, 216 washes.","Overfoaming in 5 of 6 machines at 60% replacement."),
("March 2022","Tested lactonic-rich grade and blends.","Foam reduced but lactonic grade crystallised in the liquid below 10 C."),
("May 2022","8-week storage at 37 C with the FY2019 enzyme system.","Protease residual activity 30% (reference 85%)."),
("June 2022","FIF review.","Foam and enzyme compatibility defined as FY2023 barriers.")],
outcome_and_boundary=[
"Resolved: detergency at 92% of reference at 60% replacement; the effect of acidic and lactonic forms on foam and solubility.",
"Open: overfoaming in front-loaders and loss of protease activity in storage.",
"Sourcing contracts with sophorolipid suppliers are excluded."],
era_notes="2021-22: 'biosurfactant', 'sophorolipid', 'fermentation-derived', 'bio-based'. Avoid 'generative AI', 'merged scheme'."))

W(2023,P,"Building on FY2022, where a 60% sophorolipid laundry liquid reached 92% of the reference stain removal at 30 C but overfoamed in front-loading machines and lost 70% of its protease activity in eight weeks, FY2023 tackled both problems. In October 2022 the team solved foam with a silicone-free antifoam based on a hydrophobic fatty-acid ester and a controlled share of lactonic sophorolipid. With this, no overfoaming occurred in 216 machine washes. Enzyme deactivation proved harder: protein-binding studies showed that acidic sophorolipid unfolds the protease near its active site. Stabiliser combinations raised residual protease activity from 22% to 58% after eight weeks at 37 C, short of the 80% target. Enzyme stabilisation remained the main FY2024 task.",
dict(project_name=N, programme=PRG, field_science_technology=FS,
dates="Continuing project, started September 2021. This claim covers 1 July 2022 to 30 June 2023; continues into FY2024.",
people=PP,
baseline_facts=[
"At the end of FY2022 a liquid with 60% of surfactant from sophorolipids reached 92% of the reference SRI at 30 C.",
"The acidic-rich grade caused overfoaming in 5 of 6 front-loaders; the lactonic-rich grade crystallised below 10 C.",
"Protease residual activity after 8 weeks at 37 C was 30%, against 85% for the reference liquid.",
MET,
"Silicone antifoams were the industry standard for laundry liquids, but Ferngrove's CLEANWAVE policy excluded them for a bio-based product.",
"Published enzyme stabilisers (polyols, calcium, peptide aldehyde inhibitors) were developed for LAS-AES liquids; no published data covered glycolipid-rich liquids."],
advance_facts=[
"No overfoaming in front-loaders with a silicone-free antifoam in a 60% sophorolipid liquid.",
"Protease residual activity of at least 80% after 8 weeks at 37 C.",
"A mechanistic explanation of sophorolipid-induced protease deactivation that allows targeted stabilisation."],
uncertainties=[
("Whether a silicone-free antifoam could control foam from acidic sophorolipid without harming cleaning.","Antifoam action depends on spreading at foam lamellae stabilised by glycolipids, which had not been studied."),
("By what mechanism sophorolipid deactivates the protease.","Candidate mechanisms (unfolding, autolysis acceleration, inhibitor displacement) had to be separated experimentally."),
("Whether known stabilisers could counter the deactivation or new ones were needed.","Stabiliser effects in a glycolipid matrix could not be predicted.")],
work_chronology=[
("July 2022","Screened 9 silicone-free antifoams (fatty-acid esters, waxes, alcohols) in 6 machines.","2 cut overfoaming to 1 in 6 machines."),
("October 2022","Combined best ester antifoam with 25% lactonic sophorolipid share; 216 machine washes.","No overfoaming; SRI unchanged at 92%."),
("December 2022","Repeat 8-week 37 C storage on the antifoam formulation.","Protease residual activity 22%."),
("February 2023","Protein unfolding studies (intrinsic fluorescence, differential scanning calorimetry) of protease with acidic and lactonic sophorolipid.","Acidic sophorolipid lowered protease unfolding temperature by 9 C; lactonic by 3 C."),
("April 2023","Stabiliser screen: 12 combinations of polyols, calcium and inhibitor levels.","Best combination raised residual activity to 58%."),
("June 2023","FIF review.","Foam resolved; enzyme stability still short of the 80% target; continued to FY2024.")],
outcome_and_boundary=[
"Resolved: overfoaming, using a silicone-free antifoam and controlled lactonic share.",
"Resolved: mechanism identified as acidic-sophorolipid unfolding of the protease.",
"Open: protease residual activity at 58% (target 80%); cold-water performance not yet tested.",
"No factory trials took place."],
era_notes="2022-23: 'biosurfactant', 'glycolipid', 'silicone-free antifoam', 'differential scanning calorimetry'. Avoid 'merged scheme', 'agentic', 'LLM'."))

W(2024,P,"Building on FY2023, where foam was solved and the cause of protease loss was traced to acidic sophorolipid unfolding the enzyme, but residual activity reached only 58% after eight weeks, FY2024 developed stabilisers designed for a glycolipid matrix. The team found that a small amount of a sugar-based nonionic surfactant shields the protease from acidic sophorolipid. Combined with a higher calcium level, this restored residual activity to 84% after eight weeks at 37 C, and activity held for 12 months at 25 C. Attention then turned to cold-water washing, where Tidemark's established 20 C and 15 C claims had to be maintained. At 15 C the sophorolipid liquid cleaned 15% below the reference liquid, mainly on greasy stains. Closing that cold-water gap became the FY2025 objective.",
dict(project_name=N, programme=PRG, field_science_technology=FS,
dates="Continuing project, started September 2021. This claim covers 1 July 2023 to 30 June 2024; continues into FY2025.",
people=PP,
baseline_facts=[
"At the end of FY2023 a 60% sophorolipid liquid with a silicone-free antifoam had no overfoaming and reached 92% of the reference SRI at 30 C.",
"Protease residual activity after 8 weeks at 37 C was 58% (target 80%; reference 85%).",
"Differential scanning calorimetry showed acidic sophorolipid lowered protease unfolding temperature by 9 C, lactonic by 3 C.",
MET,
"Tidemark's 15 C quick-cycle and 20 C claims (FCB-2016-009, FCB-2021-007) set the performance bar for any new base.",
"Published work on sophorolipid detergency was almost all at 30-40 C; no data existed at 15 C."],
advance_facts=[
"Protease residual activity of at least 80% after 8 weeks at 37 C and stable activity for 12 months at 25 C in a 60% sophorolipid liquid.",
"SRI at 15 C of at least 95% of the reference petrochemical liquid at 15 C.",
"A shielding mechanism using a sugar-based co-surfactant that can be applied to other glycolipid systems."],
uncertainties=[
("Whether a co-surfactant could shield the protease from acidic sophorolipid without weakening detergency.","Competitive adsorption between surfactants and the enzyme surface could not be predicted."),
("Why sophorolipid detergency falls at 15 C, especially on greasy soils.","Glycolipid solubility and interfacial tension change sharply with temperature; the cause had to be identified."),
("Whether 12-month stability would follow from 8-week accelerated data.","Accelerated ageing assumptions had not been validated for glycolipid-enzyme systems.")],
work_chronology=[
("August 2023","Tested 6 sugar-based nonionic co-surfactants (alkyl polyglucosides, glucamides) at 2-6%.","4% alkyl glucamide raised residual activity to 76%."),
("October 2023","Added calcium at 3 levels with the best co-surfactant; enzyme stability screening also run at an EU contract laboratory.","Residual activity 84% at 8 weeks."),
("December 2023","Started 12-month real-time storage at 25 C.","Activity 92% of initial at 6 months (June 2024 reading)."),
("February 2024","15 C, 15-minute machine tests on 24 stains, 6 machines.","SRI 85% of the reference at 15 C; greasy stains 72%."),
("April 2024","Interfacial tension and solubility measurements at 15, 20 and 30 C.","Acidic sophorolipid interfacial activity fell 40% at 15 C."),
("June 2024","FIF review.","Enzyme stability resolved; 15 C performance gap remains for FY2025.")],
outcome_and_boundary=[
"Resolved: protease residual activity at 84% after 8 weeks at 37 C, holding for 12 months at 25 C.",
"Open: cold-water (15 C) performance 15% below reference, mainly on greasy stains.",
"Packaging, claims and launch planning are excluded."],
era_notes="2023-24: 'biosurfactant', 'glycolipid', 'enzyme shielding', 'alkyl glucamide'. Avoid 'merged scheme' (FY2025 only); do not describe as AI."))

W(2025,P,"Final year of the sophorolipid laundry liquid project. Building on FY2024, where enzyme stability was solved but cleaning at 15 C was 15% below the petrochemical reference, the team blended in rhamnolipid, a second fermentation-derived glycolipid with higher interfacial activity at low temperature, and adjusted the acidic-to-lactonic sophorolipid ratio. A sophorolipid-rhamnolipid blend reached 98% of the reference stain removal at 15 C and 99% at 30 C, with no overfoaming and protease residual activity of 83% after eight weeks at 37 C. All enzyme screening, previously partly done by an overseas contract laboratory, was moved to a UK laboratory from July 2024. The formulation was codified in a Home Care standard in February 2025, ending R&D. Factory scale-up at Ollerby and the relaunch of Tidemark are excluded.",
dict(project_name=N, programme=PRG, field_science_technology=FS,
dates="Started September 2021. This claim covers 1 July 2024 to 28 February 2025, when the formulation was codified and R&D ended. Later work is excluded.",
people=PP,
baseline_facts=[
"At the end of FY2024 a 60% sophorolipid liquid had no overfoaming and protease residual activity of 84% after 8 weeks at 37 C, holding over 12 months at 25 C.",
"At 15 C its SRI was 85% of the reference petrochemical liquid; greasy stains were 72%.",
"Interfacial measurements showed acidic sophorolipid's interfacial activity fell 40% between 30 and 15 C.",
MET,
"Rhamnolipids (from Pseudomonas fermentation) had become commercially available at scale in 2022-24 and were known for low interfacial tension, but published laundry data at 15 C and in combination with sophorolipids was lacking.",
"Rhamnolipids are anionic and might reverse the enzyme gains achieved in FY2024."],
advance_facts=[
"At least 95% of reference SRI at 15 C, with at least 60% of surfactant from fermentation-derived glycolipids.",
"Protease residual activity kept above 80% at 8 weeks/37 C with rhamnolipid present.",
"Rules for blending two glycolipid biosurfactants for low-temperature detergency."],
uncertainties=[
("Whether rhamnolipid would restore 15 C performance on greasy soils at an acceptable level.","Synergy between two glycolipids at low temperature was not documented."),
("Whether rhamnolipid would re-destabilise the protease.","It is a different glycolipid with different protein interactions; FY2024 shielding might not cover it."),
("Whether changing the acidic:lactonic ratio would bring back foam or low-temperature crystallisation.","Earlier work showed these properties move in opposite directions with ratio.")],
work_chronology=[
("July 2024","Moved enzyme screening from the overseas contract laboratory to a UK contract laboratory; repeated reference tests.","UK results matched earlier data within 2%."),
("August 2024","Blended rhamnolipid at 10, 20 and 30% of the glycolipid fraction; 15 C Terg-O-Tometer tests.","20% rhamnolipid raised 15 C SRI from 85% to 94%."),
("October 2024","Adjusted acidic:lactonic ratio from 75:25 to 65:35 with 20% rhamnolipid.","15 C SRI 98%; no crystallisation at 5 C."),
("November 2024","8-week 37 C enzyme stability.","Protease residual activity 83%."),
("January 2025","Full machine validation: 6 front-loaders, 15 C and 30 C, 288 washes.","SRI 98% at 15 C and 99% at 30 C; no overfoaming."),
("February 2025","Formulation and test methods codified in the Home Care standard.","R&D ended.")],
outcome_and_boundary=[
"Resolved: a sophorolipid-rhamnolipid laundry liquid with 98% of reference cleaning at 15 C, stable enzymes and no overfoaming.",
"R&D ended on 28 February 2025 when the formulation was codified.",
"Excluded: factory scale-up at Ollerby, stability release testing for production, packaging and the Tidemark relaunch.",
"No overseas subcontract or externally provided worker costs are included; all testing in this period was carried out in the UK."],
era_notes="2024-25: 'biosurfactant', 'rhamnolipid', 'sophorolipid', 'low-temperature detergency'. This is a merged-scheme period; do not describe the project in AI terms."))

W(2023,"FCB-2023-004","A CLEANWAVE project to develop an ultra-concentrated Tidemark laundry liquid for refill packs, containing about 60% less water than the existing 3x concentrate. Shoppers dilute it with tap water in a reusable bottle at home. The technical difficulty is that, as water is added, the very concentrated surfactant system passes through gel-forming liquid-crystal phases before it becomes a pourable liquid. Consumers may then see lumps or an unpourable gel. In FY2023 the Ollerby team mapped phase behaviour along the dilution path for 60 compositions and tested hydrotropes and branched surfactants that disrupt gel phases. They also measured dissolution time when the concentrate is shaken with water at 10 and 20 C. By June 2023 a prototype diluted without gel at 20 C, but formed persistent gel lumps at 10 C, which became the FY2024 focus.")
W(2024,"FCB-2023-004","Final phase of the ultra-concentrated refill laundry liquid project. In FY2023 a prototype with about 60% less water than the 3x concentrate diluted cleanly at 20 C but formed persistent gel lumps when diluted with cold 10 C tap water. In FY2024 the Ollerby team added a co-solvent system of a short-chain glycol and a branched alcohol ethoxylate to destabilise the lamellar gel phase along the dilution path. They tested dissolution with consumer-style shaking at 5, 10 and 20 C. The final formulation diluted without gel at all three temperatures within 30 seconds of shaking and matched the cleaning of the 3x liquid at equivalent dose. The formulation was codified in a Home Care standard in December 2023, ending R&D. Refill pack design, retailer trials and launch are excluded.")
W(2023,"FCB-2023-010","A CLEANWAVE project to deliver fragrance in Tidemark fabric conditioner without any intentionally added microplastics. The EU restriction on intentionally added microplastics, then nearing adoption, will bring encapsulated fragrances within scope after a transition period. Ferngrove's earlier biodegradable capsule project (FCB-2019-007) closed in June 2022 with leakage of 12% and dry-fabric burst performance of 70% of the existing capsules. This project explores a different route: carriers made from modified starch and other natural polymers that hold perfume in the bottle and deposit it on fabric, rather than shelled capsules. In FY2023 the Ollerby team screened 16 starch and dextrin carriers for perfume loading and retention in conditioner. Two modified starches retained over 85% of perfume after 12 weeks at 37 C, but deposition on cotton was weak. Deposition became the FY2024 focus.")
W(2024,"FCB-2023-010","Building on FY2023, where modified-starch carriers retained over 85% of perfume in fabric conditioner but deposited poorly on fabric, FY2024 worked on getting the carrier onto cotton and polyester during the rinse. The Ollerby team tested cationic modification of the starch carrier and co-deposition with the conditioner's esterquat vesicles. They measured fragrance on dry fabric by gas chromatography headspace analysis and with a 12-assessor sensory panel. Cationic modification doubled deposition, but dry-fabric fragrance intensity was still only half that of the melamine-formaldehyde capsule benchmark. Polyester was weaker than cotton. A deposition aid that works across fabric types was carried into FY2025.")
W(2025,"FCB-2023-010","Final year of the microplastic-free fragrance delivery project. In FY2024 cationically modified starch carriers retained perfume in the bottle and deposited on fabric, but delivered only half the dry-fabric fragrance intensity of the melamine-formaldehyde capsule benchmark, and less on polyester. In FY2025 the Ollerby team tested cationic polysaccharide deposition aids derived from guar and cellulose. They also tuned carrier particle size to improve retention in the fabric weave. The best system reached 85% of the benchmark intensity on cotton and 78% on polyester, with no intentionally added microplastics. The formulation was codified in a Home Care standard in April 2025, ending R&D. Reformulation of the product range and launch work for the EU restriction deadline are excluded.")
W(2024,"FCB-2024-009","A CLEANWAVE project to develop a unit-dose film for Tidemark laundry capsules that does not use polyvinyl alcohol, the standard water-soluble film. The project responds to questions about how completely polyvinyl alcohol biodegrades in wastewater. The replacement film, made from modified polysaccharides such as starch and pullulan derivatives, must hold a concentrated liquid for months without becoming brittle or leaking, then dissolve fully in cold, short washes. In FY2024 the Ollerby team cast 20 film formulations varying polymer blend and plasticiser and tested them with the 3x concentrate for liquid compatibility, strength and dissolution at 15 and 20 C. Several films dissolved well in cold water but absorbed glycols from the liquid and softened within four weeks. Film-liquid compatibility was carried into FY2025.")
W(2025,"FCB-2024-009","Building on FY2024, where polysaccharide films dissolved in cold water but softened after absorbing glycols from the laundry concentrate, FY2025 reformulated both the film and the liquid. The Ollerby team cross-linked the starch-pullulan film lightly with a food-grade agent and reduced glycol solvents in the concentrate, replacing them with a sugar-based solvent. The revised films stayed intact with the liquid for 16 weeks at 37 C and dissolved within the wash time at 15 C. However, the film became brittle at low humidity, and 9% of capsules cracked in drop tests after storage at 20% relative humidity. Plasticiser balance for low-humidity storage continues beyond FY2025.")
