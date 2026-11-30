import json, os
S = os.path.dirname(os.path.abspath(__file__))

def U(u, w):
    return {"uncertainty": u, "why_not_readily_deducible": w}

def C(d, a, r):
    return {"date": d, "activity": a, "result": r}

def save(fy, pid, overview, aif=None):
    os.makedirs(f"{S}/frags/{fy}", exist_ok=True)
    json.dump({"overview": overview, "aif_brief": aif}, open(f"{S}/frags/{fy}/{pid}.json", "w"), indent=1, ensure_ascii=False)

def A(name, programme, field, dates, people, base, adv, unc, chron, out, era, hn=None):
    return {"project_name": name, "programme": programme, "field_science_technology": field, "dates": dates,
            "people": people, "baseline_facts": base, "advance_facts": adv, "uncertainties": unc,
            "work_chronology": chron, "outcome_and_boundary": out, "era_notes": era,
            "writer_only_plant": None, "writer_only_hard_negative": hn}

SW = "SWEETSPOT (FCB-P02) - Ferngrove's sugar-reduction programme, launched July 2016 after the Soft Drinks Industry Levy announcement and PHE sugar-reduction targets"
BAL = "BALANCE (FCB-P03) - Ferngrove's salt, saturated-fat, acrylamide and later HFSS reformulation programme (2016-2023)"
LECKIE = "Dr Fiona Leckie, Principal Scientist, Nutrition & Reformulation; BALANCE programme lead; PhD Lipid Science, RNutr (competent professional)"
THRELFALL_D = "Dr Joanna Threlfall, Director of Food Science; PhD Cereal Science, FIFST (competent professional)"
THRELFALL_C = "Dr Joanna Threlfall, Chief R&D Officer from October 2021; PhD Cereal Science, FIFST (competent professional)"
RAMAN = "Dr Anjali Raman, Head of Sweetness & Flavour Science; SWEETSPOT programme lead; PhD Flavour Chemistry (competent professional)"
PENH = "Dr Lucy Penhallow, Sensory Science Manager; PhD Sensory Science, CSci (competent professional)"
OFORI = "Dr Grace Ofori, Head of Food Safety & Microbiology; PhD Food Microbiology (competent professional)"
CASTELL = "Dr Rowena Castell, Chief R&D Officer; PhD Food Physics, FIFST (competent professional)"
DOYLE = "Dr Kieran Doyle, Head of Process Engineering; PhD Heat Transfer, CEng FIChemE (competent professional)"

ERA_1617 = ("Use: oleogels, ethylcellulose, structured oils, solid fat content (SFC) by pulsed NMR, texture analyser, spray drying, "
            "PHE salt targets (2017), Responsibility Deal, triangle and difference-from-control sensory tests. Avoid: HFSS restrictions "
            "(2020s policy), machine learning, AI, 'plant-based' marketing language, net zero, anything after mid-2017.")

# =========================== FCB-2016-005 oleogel ===========================
N5 = "Palm-free oleogel fats for biscuit doughs"
save(2016, "FCB-2016-005",
 "BALANCE's largest FY2016 workstream set out to replace palm fat in Halloway's short and laminated biscuit doughs with a structured liquid oil (oleogel), cutting saturated fat while removing palm from the supply chain. "
 "Palm gives biscuit doughs a solid-fat profile that holds air during creaming, resists oiling-out during sheeting and sets crumb structure in the oven. Published oleogel work used ethylcellulose (EC) gels in meat and chocolate products, not in sheeted doughs. "
 "During the year the team screened EC grades, wax co-gelators and oil types at bench and in the Kelbridge pilot bakery. A 10% EC / 2% candelilla wax sunflower-oil gel held structure to 45 C and produced short-dough biscuits with 55% less saturated fat, but dough hardness was only 70% of control and biscuits were 18% weaker. Laminated doughs were not yet attempted. The work continues into FY2017 with hybrid gel systems.",
 A(N5, BAL, "Food science: lipid science and cereal science - structured oil (oleogel) systems replacing palm fat in sheeted biscuit doughs",
   "Project start 1 July 2015 (FIF Feasibility gate passed July 2015); FY2016 activity July 2015 to June 2016; continuing.",
   [LECKIE, THRELFALL_D, PENH],
   ["Halloway's short-dough and laminated biscuits used palm and palm-fraction shortenings at 18-24% of dough weight; saturated fat was 46-50% of total fat in the finished biscuits.",
    "Palm's solid fat content (SFC) of about 32% at 20 C and 12% at 35 C, measured by pulsed NMR, is what lets dough hold air in creaming and keep discrete fat layers during sheeting; liquid oils at 0% SFC give oily, unsheetable doughs.",
    "Published oleogel research (to 2015) showed ethylcellulose gels in liquid oils could structure frankfurters, cream fillings and heat-resistant chocolate, but no public study reported an oleogel surviving high-shear mixing, sheeting and baking at 200 C in a commercial biscuit dough.",
    "Interesterified non-palm fats existed but still carried 35-40% saturated fat, so they did not deliver the saturated-fat reduction sought.",
    "Ferngrove bench screening before July 2015 found that a simple 10% EC gel in high-oleic sunflower oil lost its network above about 45 C, well below dough temperatures reached in the mixer (up to 28 C) plus the shear heating and the oven ramp.",
    "There was no published method relating oleogel rheology (storage modulus G', yield stress) to dough sheetability or finished biscuit break force."],
   ["A palm-free structured fat delivering at least 40% less saturated fat in Halloway's short-dough biscuits, with biscuit break force and spread ratio within 5% of control.",
    "A gel system that keeps its network through mixing (shear rates up to 100 s^-1) and holds oil without visible oiling-out for 9 months' ambient shelf life (oil loss below 1% by blotting test).",
    "A quantitative relationship between gel G' at 20-30 C and dough hardness, which the field did not have for oleogel-structured doughs.",
    "This would extend oleogel technology from soft and chilled products to baked, sheeted cereal systems - an appreciable advance for the field, not just Ferngrove."],
   [U("Whether any EC/co-gelator combination could keep a gel network through mixing shear and oven heating up to the point where starch gelatinisation sets the crumb.",
      "Published EC gel melting and recovery data were for quiescent gels; the effect of mixer shear, sugar crystals and flour particles on network breakdown and reformation had not been reported."),
    U("How a gel-structured fat would distribute in the dough (continuous phase versus discrete particles) and what that would do to gas retention and biscuit texture.",
      "Fat distribution in doughs had been described for crystalline fats; gel fats break into particles of uncontrolled size, and no model predicted the result."),
    U("Whether oil would migrate out of the gel during biscuit storage, giving greasy surfaces and accelerated oxidation.",
      "Oil-binding capacity of oleogels in baked matrices over months had not been measured in the literature; bench oil-loss tests did not reproduce baked conditions."),
    U("Whether wax co-gelators would leave a waxy mouthcoating at the levels needed for structure.",
      "Melting behaviour of waxes inside a baked, low-moisture matrix differs from bulk; the threshold level was unknown.")],
   [C("July 2015", "Bench screening of 4 EC viscosity grades (10-100 cP) at 8-12% in high-oleic sunflower and rapeseed oils; G' measured by oscillatory rheology.", "10 cP EC at 10% gave the highest G' (about 2.1 x 10^5 Pa at 20 C) but collapsed at 45 C in every oil."),
    C("September 2015", "Co-gelator screen: candelilla wax, rice-bran wax, glyceryl monostearate at 1-4%.", "2% candelilla wax raised the gel softening point to 52 C; monostearate at 3% gave smoother texture but softening at 47 C."),
    C("November 2015", "First short-dough bakes in the Kelbridge pilot bakery (12 kg batches) with EC/candelilla gel replacing 100% of palm shortening.", "Doughs mixed but were 35% softer (texture analyser) than control; spread ratio 8.9 versus 8.1 control; 55% less saturated fat."),
    C("January 2016", "Mixing-sequence trials: gel added after sugar creaming versus with flour, at 18-24 C dough temperatures.", "Late addition reduced oil smearing; dough hardness rose to 70% of control. Spread ratio 8.5."),
    C("March 2016", "Break-force and storage testing of biscuits from the best formulation (n = 30 biscuits per batch, 3 batches).", "Break force 18% below control; oil loss by blotting 2.1% after 8 weeks at 30 C, above the 1% target."),
    C("May 2016", "Exploratory sheeting of a cracker dough with the same gel through 3 lamination passes.", "Gel smeared between layers and the dough tore on the third pass; laminated application judged not feasible with first-generation gel."),
    C("June 2016", "Year-end review at the FIF Develop gate; G'-to-dough-hardness data compiled across 22 formulations.", "Linear correlation found between gel G' at 25 C and dough hardness (r = 0.81) for short doughs; carried forward as the design rule for FY2017.")],
   ["By June 2016 a first-generation EC/candelilla oleogel produced short-dough biscuits with 55% less saturated fat but 18% lower break force and 2.1% oil loss - neither target met.",
    "The G'-to-dough-hardness relationship (r = 0.81) was established for short doughs; laminated doughs failed outright.",
    "Open for FY2017: a gel that survives baking without oil loss and gives full biscuit strength; laminated application remains unresolved.",
    "No product was launched; all work was bench and pilot bakery. Supplier qualification of EC and wax ingredients was commercial and excluded."],
   ERA_1617))

save(2017, "FCB-2016-005",
 "In FY2017 the oleogel workstream built on FY2016's ethylcellulose/candelilla gel, which held structure to 52 C but gave short-dough biscuits 18% weaker than palm controls and 2.1% oil loss on storage. "
 "The team developed hybrid gels that combine ethylcellulose with monoglyceride crystals, so that one network carries the oil at rest and the other reforms after shear. Trials in the Kelbridge pilot bakery and on a 600 mm pilot sheeter tested mixing, baking and 12-week storage. "
 "Short-dough biscuits reached break force within 6% of control with oil loss of 0.4%, solving the short-dough application at 48% less saturated fat. Laminated cracker doughs still failed: layers fused during repeated sheeting and lift fell by a third. "
 "The laminated application carries into FY2018 as the main remaining uncertainty.",
 A(N5, BAL, "Food science: lipid science and cereal science - hybrid ethylcellulose-monoglyceride oleogels replacing palm fat in short and laminated biscuit doughs",
   "Project started July 2015; FY2017 activity 1 July 2016 to 30 June 2017; continuing.",
   [LECKIE, THRELFALL_D, PENH],
   ["At the start of FY2017 the best Ferngrove gel was 10% EC (10 cP) plus 2% candelilla wax in high-oleic sunflower oil, softening at 52 C (FY2016 result).",
    "Short-dough biscuits made with it carried 55% less saturated fat than palm controls but had 18% lower break force and 2.1% oil loss after 8 weeks at 30 C, against a 1% target.",
    "FY2016 established a design correlation between gel G' at 25 C and dough hardness (r = 0.81), but gels stiff enough to match palm dough hardness lost oil on storage.",
    "Laminated cracker doughs failed outright in FY2016: the gel smeared between layers and the dough tore on the third lamination pass.",
    "Published work by 2016 had begun to describe hybrid oleogels (EC with monoglycerides or phytosterols) for spreads, but none reported performance after baking or under sheeting shear.",
    "Commercial non-palm shortenings available in 2016 still contained 35-40% saturated fat, so the gap to a low-saturate structured fat remained open in the field."],
   ["Short-dough biscuits with at least 40% less saturated fat, break force within 5% of control and oil loss below 1% over 12 weeks at 30 C.",
    "A hybrid gel that recovers at least 80% of its G' within 10 minutes after mixing shear, so dough handling matches palm.",
    "First demonstration that an oleogel can keep discrete fat layers through at least 6 lamination passes in a cracker dough.",
    "Design rules linking gel recovery and melting range to baked texture, extending oleogel science from unbaked to baked sheeted products."],
   [U("Whether monoglyceride crystals could reinforce an EC network so that it reforms after mixer shear rather than leaving free oil.",
      "Interaction of EC chains with monoglyceride crystal networks under shear and sugar-particle contact had not been characterised; published hybrid gels were tested quiescent."),
    U("Whether the reinforced gel would bind oil through baking and storage without the hardness that wax levels above 3% cause.",
      "Oil-binding after a 200 C bake depends on how the network re-forms on cooling inside the biscuit, which no published method predicted."),
    U("Whether any gel could maintain discrete layers in laminated dough through 6 sheeting passes.",
      "Lamination needs a plastic fat with a wide working range at 15-20 C; whether a gel could behave plastically rather than flowing or fracturing was unknown.")],
   [C("August 2016", "Bench screen of EC/glyceryl monostearate (GMS) hybrids at 6-10% EC and 2-5% GMS; shear-recovery test at 100 s^-1 then rest.", "8% EC / 4% GMS recovered 84% of G' within 10 min versus 41% for the FY2016 gel."),
    C("October 2016", "Pilot-bakery short-dough trials (3 x 12 kg) with the 8/4 hybrid gel.", "Dough hardness 92% of control; spread ratio 8.2 versus 8.1; 48% less saturated fat."),
    C("December 2016", "Biscuit break-force testing (n = 30 x 3 batches) and 12-week storage at 30 C.", "Break force 6% below control; oil loss 0.4% at 12 weeks - storage target met."),
    C("February 2017", "Difference-from-control sensory test on short-dough biscuits (n = 48 trained panel).", "No significant difference in hardness or mouthcoating (p = 0.21); waxy note absent."),
    C("March 2017", "Laminated cracker trials on the 600 mm pilot sheeter, 6 lamination passes at 16 C.", "Layers fused after pass 4; baked lift 66% of control. Gel flowed under sheeting pressure."),
    C("May 2017", "Cold-sheeting (12 C) and higher-GMS (6%) variants for laminated dough.", "Higher GMS made the gel brittle; dough cracked at pass 3. Lift no better than 68% of control."),
    C("June 2017", "Programme review; short-dough formulation codified in a technical specification; laminated work re-planned.", "Short-dough application resolved; laminated application identified as the remaining uncertainty for FY2018.")],
   ["Short-dough application resolved by June 2017: 48% less saturated fat, break force within 6% of control, oil loss 0.4% at 12 weeks, sensory parity.",
    "The short-dough specification was codified in June 2017; transfer of the recipe to Kelbridge Biscuit Works production is outside the R&D boundary and excluded.",
    "Laminated cracker doughs remain unresolved: best lift 68% of control; gel flows or cracks under sheeting.",
    "FY2018 will investigate gels with a wider plastic range for lamination."],
   ERA_1617))

save(2018, "FCB-2016-005",
 "With the short-dough application codified in June 2017 (48% less saturated fat, break force within 6% of control), FY2018 focused entirely on laminated crackers, where FY2017 gels flowed or cracked and baked lift reached only 68% of control. "
 "Lamination requires a fat that stays plastic over a working range of roughly 12-20 C. The team studied wax-reinforced gels, in which rice-bran wax crystals give a yield stress while the ethylcellulose-monoglyceride network holds the oil. "
 "Pilot-sheeter trials at Kelbridge across the year raised baked lift from 68% to 78% of control and kept layers distinct through five passes, but the sixth pass still fused layers. "
 "The project closed the year with a candidate wax ratio and continues into FY2019 to complete laminated performance.",
 A(N5, BAL, "Food science: lipid science and cereal science - wax-reinforced oleogels with a plastic working range for laminated cracker doughs",
   "Project started July 2015; FY2018 activity 1 July 2017 to 30 June 2018; continuing (laminated application only).",
   [LECKIE, THRELFALL_D, PENH],
   ["At the start of FY2018 the 8% EC / 4% GMS hybrid gel was codified for short doughs (June 2017): 48% less saturated fat, break force within 6% of control, oil loss 0.4% at 12 weeks.",
    "In laminated crackers the same gel fused layers after the fourth of six sheeting passes, giving baked lift of 66-68% of the palm control.",
    "Raising GMS to 6% made the gel brittle and the dough cracked at the third pass (FY2017 result), so stiffening by monoglyceride alone does not give plasticity.",
    "Published oleogel literature to 2017 reported wax oleogels (rice-bran, candelilla, sunflower wax) for spreads and fillings, with yield stresses of 100-1,000 Pa, but none for laminated doughs.",
    "Conventional laminating fats are designed around a palm-fraction SFC of about 25% at 15 C and 10% at 25 C; no oleogel had matched that plastic range.",
    "No method existed in the field to predict laminated lift from gel rheology; FY2017's G' correlation held for short doughs only."],
   ["A palm-free laminated cracker with at least 40% less saturated fat and baked lift at least 95% of control after 6 lamination passes.",
    "A gel with yield stress of 400-800 Pa and no flow at 16 C over 30 minutes, giving a plastic working range comparable to palm laminating fat.",
    "A predictive link between gel yield stress and laminated lift, which would let the approach be transferred to other sheeted products."],
   [U("Whether rice-bran wax crystals could give the gel a yield stress without making it brittle under sheeting.",
      "Wax crystal morphology in mixed EC-GMS-oil systems depends on cooling rate and composition in ways not described in published work."),
    U("Whether layers of gel would stay discrete through six passes, given that sheeting both shears and warms the dough.",
      "Laminated dough behaviour depends on fat plasticity at the sheeter roll temperature; no data existed for gels in this regime."),
    U("Whether baked lift would follow gel yield stress or be limited by water migration from dough into the gel layer.",
      "Steam generation and layer separation in baking with a gel-phase fat had not been studied.")],
   [C("August 2017", "Bench formulation of EC/GMS gels with 1-4% rice-bran wax; yield stress by vane rheometry at 12, 16 and 20 C.", "3% rice-bran wax gave 520 Pa yield stress at 16 C, no flow over 30 min."),
    C("October 2017", "Pilot-sheeter trials, 6 passes at 16 C, crackers baked in the pilot band oven.", "Layers distinct through 4 passes, fused at 5-6; lift 72% of control."),
    C("December 2017", "Cooling-rate study for gel preparation (1, 5 and 10 C/min) to control wax crystal size.", "Slow cooling (1 C/min) gave larger crystals and 15% higher yield stress but grainy gel."),
    C("February 2018", "Sheeting trials with 5 C/min gels and reduced dough water (from 28% to 26%).", "Lift 76% of control; layers distinct through 5 passes."),
    C("April 2018", "Microscopy (CLSM) of laminated dough after each pass.", "Gel layers thinned unevenly at pass 6, forming bridges between dough layers; identified as the fusion mechanism."),
    C("June 2018", "Year-end trial combining 3% wax, 5 C/min cooling and lower dough water.", "Lift 78% of control at 6 passes; saturated fat 42% below control. Target of 95% not met.")],
   ["By June 2018 laminated lift reached 78% of control (from 68% in FY2017), with layers distinct to pass 5.",
    "The fusion mechanism was identified (uneven gel thinning and bridging at pass 6), which sets the FY2019 approach.",
    "The 95% lift target remains open; the work continues in FY2019.",
    "Short-dough production use is outside the boundary and excluded; only laminated R&D is claimed."],
   "Use: oleogel, ethylcellulose, rice-bran wax, yield stress, lamination, confocal microscopy, pilot sheeter. Avoid: HFSS restrictions, machine learning, 'plant-based', anything after mid-2018."))

save(2019, "FCB-2016-005",
 "The oleogel workstream's final year completed the laminated cracker application. FY2018 ended with wax-reinforced ethylcellulose gels reaching 78% of control lift because gel layers thinned unevenly and bridged at the sixth sheeting pass. "
 "In FY2019 the team adjusted wax crystal habit with a small addition of sorbitan tristearate and redesigned the gel-sheet feed so the fat layer entered the laminator at uniform thickness. "
 "Pilot trials in the Kelbridge bakery reached 96% of control lift with 40% less saturated fat and no sensory difference in a trained-panel test. The formulation and process window were codified in June 2019, ending the R&D. "
 "BALANCE then moved its lipid work to palm reduction in biscuit creams.",
 A(N5, BAL, "Food science: lipid science and cereal science - wax-reinforced oleogel laminating fat for palm-free cracker doughs",
   "Project started July 2015; FY2019 activity 1 July 2018 to June 2019; R&D ended with codification on 28 June 2019. Final year.",
   [LECKIE, THRELFALL_D, PENH],
   ["At the start of FY2019 the best gel (8% EC, 4% GMS, 3% rice-bran wax, cooled at 5 C/min) gave laminated crackers 78% of control lift after 6 passes, with 42% less saturated fat (FY2018).",
    "Confocal microscopy in April 2018 showed the failure mechanism: gel layers thinned unevenly at pass 6 and bridged adjacent dough layers.",
    "Yield stress at 16 C was 520 Pa; slower cooling raised it but made the gel grainy.",
    "Short-dough biscuits had been codified since June 2017 and were outside the project.",
    "Published work to 2018 still reported no oleogel laminating fat; commercial non-palm laminating fats remained interesterified blends with 35-40% saturated fat.",
    "Crystal-habit modifiers (sorbitan esters) were known in chocolate tempering but their effect on wax crystals inside an EC network had not been described."],
   ["Laminated crackers with at least 40% less saturated fat and at least 95% of control lift after 6 passes.",
    "Uniform gel layer thickness (coefficient of variation below 10%) through pass 6.",
    "No detectable sensory difference in flakiness or mouthcoating versus palm control.",
    "A codified laminating-oleogel design that extends the field's oleogel capability to laminated baked goods."],
   [U("Whether a crystal-habit modifier could make wax crystals smaller and more plate-like inside the EC network, giving plasticity without graininess.",
      "Sorbitan ester effects on waxes were known in bulk oils but not in a three-component gel; outcomes could not be predicted from the literature."),
    U("Whether feeding the gel as a pre-formed sheet of controlled thickness would prevent thinning at pass 6.",
      "Layer thinning depends on the interaction of roll gap, dough rheology and gel yield behaviour; no model existed for gel fats."),
    U("Whether the modified gel would keep oil-binding and shelf stability over 9 months in a low-moisture cracker.",
      "Changing crystal habit can open oil channels; long-term oil retention had to be measured.")],
   [C("August 2018", "Screen of sorbitan tristearate (STS) at 0.2-1.0% in the FY2018 gel; crystal imaging by polarised light.", "0.5% STS halved mean wax crystal length (from 18 to 9 micrometres) and removed graininess; yield stress 560 Pa."),
    C("October 2018", "Pilot laminating trials with the STS gel fed as pellets.", "Lift 84% of control; thinning still seen at pass 6."),
    C("December 2018", "Built an R&D gel-sheet extruder head on the pilot laminator to feed a 3 mm gel sheet.", "Layer thickness CV fell from 24% to 9%."),
    C("February 2019", "Full 6-pass trials with STS gel fed as sheet (4 batches).", "Lift 96% of control; saturated fat 40% below control."),
    C("April 2019", "Trained-panel difference-from-control test (n = 40) and 9-month accelerated storage (equivalent 37 C).", "No significant difference in flakiness or mouthcoating (p = 0.34); oil loss 0.6%."),
    C("June 2019", "Codification of formulation, gel-sheet feed parameters and process window in the BALANCE technical file.", "R&D boundary set at 28 June 2019 by the boundary review panel.")],
   ["Resolved: palm-free laminated crackers with 40% less saturated fat, 96% of control lift and sensory parity; knowledge codified June 2019.",
    "The R&D ended on 28 June 2019. Factory implementation (gel-sheet feeder installation on Kelbridge production laminators, line trials, supplier approval) is outside the boundary and excluded.",
    "No work remains open on this project; BALANCE's lipid effort moves to palm reduction in creams and fillings (FY2020).",
    "Throughout the project the advance was in structuring liquid oil for baked sheeted doughs, which no published method achieved at the start."],
   "Use: oleogel, ethylcellulose, rice-bran wax, crystal habit modifier, lamination, confocal and polarised-light microscopy. Avoid: HFSS (policy not yet relevant), machine learning, net zero, pandemic references, anything after mid-2019."))

# =========================== FCB-2016-004 micro-salt ===========================
N4 = "Hollow micro-salt spheres for snack seasoning"
save(2016, "FCB-2016-004",
 "This BALANCE workstream aimed to cut sodium on Kestle crisps by about 25% without loss of perceived saltiness. Conventional flake or vacuum salt is 200-400 micrometres across, and much of each crystal dissolves too slowly to be tasted before swallowing. "
 "The team spray-dried salt with a carrier to produce hollow microspheres 10-30 micrometres across with thin shells, so that the salt dissolves almost instantly on the tongue. Work at the Innovation Centre spray dryer and in the Stanmoor snack pilot hall covered shell formation, adhesion to oiled crisp surfaces and survival in seasoning drums. "
 "By June 2016 crisps with microspheres matched control saltiness with 18% less sodium, but 30% of spheres broke in the drum, losing the advantage. Shell reinforcement continues in FY2017.",
 A(N4, BAL, "Food science: food physics and particle engineering - spray-dried hollow salt microspheres for sodium reduction on snack surfaces",
   "Project start July 2015; FY2016 activity July 2015 to June 2016; continuing.",
   [LECKIE, PENH, DOYLE],
   ["Kestle crisps carried 1.2-1.5 g salt per 100 g, mostly as vacuum salt crystals of 200-400 micrometres applied in a tumble drum after frying.",
    "The 2017 voluntary PHE salt targets were in preparation, and the earlier Responsibility Deal targets had already taken most of the 'easy' 10% reduction; the industry view was that further cuts gave a perceptible loss of saltiness.",
    "Published sensory research showed that only a fraction of surface salt dissolves in the mouth before swallowing, and that smaller particles increase perceived saltiness, but commercial fine salts below 50 micrometres caked and dusted badly.",
    "Spray-dried hollow salt particles had been described in the literature and patents, but no public data showed whether such particles survive industrial tumble-drum seasoning or adhere to fried surfaces.",
    "Potassium chloride replacers gave metallic bitterness above about 25% substitution, so a physical (particle) route was preferred."],
   ["Crisps with at least 25% less sodium at sensory parity for saltiness (triangle test, no significant difference).",
    "Hollow salt microspheres 10-30 micrometres with shell thickness controllable within 1-3 micrometres.",
    "Breakage in the seasoning drum below 10% and adhesion to oiled crisps at least equal to flake salt (about 80% of applied seasoning retained).",
    "A demonstrated link between shell thickness and both dissolution time and mechanical survival - knowledge not available in the field."],
   [U("Whether spray-drying conditions could control shell thickness independently of particle size.",
      "Shell formation depends on droplet drying kinetics, solute concentration and carrier type; published models did not cover salt-carrier systems at these sizes."),
    U("Whether thin-shelled spheres would survive drum tumbling with crisps.",
      "Breakage depends on impact energy in a drum and on shell mechanics; no data existed for hollow salt."),
    U("Whether microspheres would adhere to a fried, oiled surface as well as larger crystals, given their low mass.",
      "Adhesion of fine particles to oil films depends on wetting and electrostatics; behaviour on crisps could not be deduced.")],
   [C("August 2015", "Spray-drying trials of 20% NaCl solutions with 2-8% maltodextrin carrier at inlet 180-220 C.", "Hollow spheres formed at 5% carrier and 200 C; mean diameter 22 micrometres; shells 1-4 micrometres (SEM)."),
    C("October 2015", "Dissolution-time measurement in artificial saliva versus vacuum salt.", "Microspheres dissolved in 0.8 s versus 6.5 s for vacuum salt."),
    C("December 2015", "Seasoning trials in the Stanmoor pilot drum (50 kg/h crisps).", "Adhesion 74% versus 80% for vacuum salt; 30% of spheres fractured (SEM count)."),
    C("February 2016", "Triangle tests (n = 60) at 15%, 20% and 25% sodium reduction.", "Parity at 15% and 18% (p > 0.05); detectable at 25% (p = 0.02)."),
    C("April 2016", "Drum speed and flight-design study to reduce impact energy.", "Halving drum speed reduced breakage to 22% but cut throughput 40%."),
    C("June 2016", "Year-end review.", "18% sodium reduction at parity achieved at bench/pilot; breakage (30% at standard drum speed) is the key barrier for FY2017.")],
   ["By June 2016: hollow microspheres with 0.8 s dissolution and 18% sodium reduction at parity, but 30% breakage in drums.",
    "Shell reinforcement and gentler application carry forward to FY2017.",
    "No factory implementation; all work at Innovation Centre and Stanmoor pilot hall.",
    "Supplier discussions about commercial spray-drying capacity were commercial and excluded."],
   ERA_1617))

save(2017, "FCB-2016-004",
 "The micro-salt workstream entered FY2017 with hollow salt microspheres that gave 18% sodium reduction at parity on crisps, but 30% of them broke in seasoning drums. "
 "This year the team reinforced the shells by changing the maltodextrin grade and adding a small gum arabic fraction, and studied adhesion to oiled crisps. Pilot work at the Innovation Centre spray dryer and the Stanmoor pilot drum showed breakage falling to 12% and sodium reduction rising to 20% at parity, but thicker shells slowed dissolution and adhesion dropped to 68%. "
 "The trade-off between shell strength and dissolution became the defined problem for FY2018, where gentler application is planned.",
 A(N4, BAL, "Food science: food physics and particle engineering - shell-reinforced spray-dried salt microspheres for reduced-sodium snack seasoning",
   "Project started July 2015; FY2017 activity 1 July 2016 to 30 June 2017; continuing.",
   [LECKIE, PENH, DOYLE],
   ["At the start of FY2017 Ferngrove's microspheres (5% maltodextrin carrier, 200 C inlet) had mean diameter 22 micrometres, shells of 1-4 micrometres and dissolved in 0.8 s versus 6.5 s for vacuum salt (FY2016).",
    "They delivered 18% sodium reduction at sensory parity (triangle test n = 60) but 30% fractured in the drum at standard speed; halving drum speed cut breakage to 22% but lost 40% throughput.",
    "Adhesion was 74% of applied seasoning versus 80% for vacuum salt.",
    "PHE published revised salt reduction targets in 2017 for 2017-2020, with crisps among the categories; the industry view remained that physical routes were needed beyond 10-15% reduction.",
    "Published particle engineering work offered shell-reinforcement strategies (higher-DE maltodextrins, gums) for flavour encapsulates, but salt's fast crystallisation during drying behaves differently and no results for salt shells were public.",
    "No published method predicted the trade-off between shell thickness, impact strength and in-mouth dissolution."],
   ["Breakage below 10% at standard drum speed while keeping dissolution below 1.5 s.",
    "Sodium reduction of at least 22% at parity.",
    "Adhesion at or above 78% of applied seasoning.",
    "A quantified shell-thickness / strength / dissolution map for salt microspheres, which the field lacked."],
   [U("Whether changing carrier composition would strengthen shells without thickening them so much that dissolution slows.",
      "Carrier effects on salt crystallisation in drying droplets were not described; the outcome needed experiment."),
    U("Whether reinforced spheres would still adhere to oiled crisp surfaces.",
      "Surface composition of the sphere changes with carrier, and wetting by frying oil could not be predicted."),
    U("Whether the sensory benefit would hold once a proportion of spheres was thicker-walled.",
      "Saltiness depends on the dissolution profile across the particle population, not just the mean.")],
   [C("August 2016", "Spray-drying trials with DE 18 and DE 28 maltodextrins and 0.5-2% gum arabic.", "DE 18 + 1% gum arabic gave shells 2-5 micrometres and 2.3x higher crush strength (micro-compression)."),
    C("October 2016", "Dissolution tests on the reinforced spheres.", "Dissolution 1.3 s (versus 0.8 s FY2016); within the 1.5 s limit."),
    C("December 2016", "Stanmoor pilot-drum trials at standard speed.", "Breakage 12%; adhesion 68% - worse than FY2016."),
    C("February 2017", "Triangle tests (n = 60) at 20% and 22% reduction.", "Parity at 20% (p = 0.31); detectable at 22% (p = 0.04)."),
    C("April 2017", "Adhesion study varying oil temperature at seasoning and electrostatic charge on the particles.", "Seasoning at higher oil temperature (55 C crisp surface) improved adhesion to 72%."),
    C("June 2017", "Year-end review; strength/dissolution/adhesion data compiled for 14 shell variants.", "Defined trade-off map; gentler low-shear application identified as route to keep thinner shells.")],
   ["By June 2017: breakage cut to 12% and sodium reduction to 20% at parity, but adhesion fell to 68-72%.",
    "The shell strength / dissolution / adhesion trade-off was mapped across 14 variants.",
    "Open for FY2018: low-shear application to allow thinner shells and recover adhesion.",
    "No production use; all work in pilot facilities."],
   ERA_1617))

save(2018, "FCB-2016-004",
 "In its final year the micro-salt workstream resolved the trade-off it had mapped in FY2017, where reinforced shells cut drum breakage to 12% but lowered adhesion to about 70% and capped sodium reduction at 20%. "
 "Rather than strengthen the spheres further, the team developed a low-shear tumble application in which seasoning is introduced on a vibratory feeder into a slower, longer drum section, allowing a thinner-shelled sphere to be used. "
 "Stanmoor pilot trials reached 5% breakage, 79% adhesion and 22% sodium reduction at sensory parity. The sphere specification and application window were codified in April 2018, ending the R&D. Line conversion at Stanmoor was excluded.",
 A(N4, BAL, "Food science: food physics and particle engineering - salt microspheres and low-shear seasoning application for reduced-sodium crisps",
   "Project started July 2015; FY2018 activity 1 July 2017 to April 2018; R&D ended with codification on 20 April 2018. Final year.",
   [LECKIE, PENH, DOYLE],
   ["At the start of FY2018 the reinforced spheres (DE 18 maltodextrin + 1% gum arabic) had shells 2-5 micrometres, dissolution 1.3 s and 2.3x the crush strength of FY2016 spheres.",
    "In the standard drum they broke at 12% and adhered at 68-72% of applied seasoning; sodium reduction was 20% at parity, 22% detectable (FY2017).",
    "FY2017's map of 14 variants showed that further shell thickening would push dissolution above 1.5 s and erode the sensory benefit.",
    "Industry seasoning practice (2017) relied on high-speed tumble drums designed for robust crystals; low-shear applicators were used for delicate flakes but not characterised for microspheres.",
    "PHE 2017 salt targets for crisps required continued reduction to 2020."],
   ["At least 22% sodium reduction at parity.",
    "Breakage below 10% and adhesion of at least 78% at production-equivalent throughput.",
    "A specified application window (feed rate, drum speed, residence time, surface temperature) for microsphere seasoning.",
    "First demonstration of thin-shelled hollow salt surviving continuous snack seasoning at throughput."],
   [U("Whether a low-shear applicator could keep breakage below 10% at full throughput.",
      "Impact energy distribution in a modified drum with vibratory feed had not been measured for fragile hollow particles."),
    U("Whether adhesion would recover with thinner shells and gentler contact.",
      "Adhesion depends on the timing of contact with the cooling oil film; residence time changes could cut either way."),
    U("Whether the reduction would hold at 22% with the thinner-shelled population.",
      "Sensory parity depends on the dissolution distribution of surviving particles.")],
   [C("August 2017", "Built an R&D vibratory feeder and extended low-speed drum section on the Stanmoor pilot line.", "Feeder delivered 0.5-3 kg/h of microspheres at +/- 4% accuracy."),
    C("October 2017", "Trials with FY2016-type thin-shelled spheres (1-4 micrometres) in the low-shear drum.", "Breakage 7%; adhesion 76%."),
    C("December 2017", "Crisp surface-temperature study (45-60 C) at point of seasoning.", "Adhesion 79% at 55 C surface temperature; breakage unchanged."),
    C("February 2018", "Throughput trials at 200 kg/h equivalent.", "Breakage 5%, adhesion 79% sustained over 4-hour runs."),
    C("March 2018", "Triangle tests (n = 60) at 22% and 25% reduction.", "Parity at 22% (p = 0.38); 25% detectable (p = 0.03)."),
    C("April 2018", "Codification of sphere specification and application window.", "R&D boundary set 20 April 2018 by the boundary review panel.")],
   ["Resolved: 22% sodium reduction at parity, 5% breakage, 79% adhesion at production-equivalent throughput.",
    "R&D ended 20 April 2018 with the codified specification and application window.",
    "Stanmoor line conversion, commercial supply of spheres and launch work from April 2018 are outside the boundary and excluded.",
    "The 25% target was not reached; the achievable limit for this route was established at 22%."],
   "Use: microspheres, spray drying, SEM, triangle test, PHE 2017 salt targets, vibratory feeder. Avoid: HFSS restrictions, machine learning, anything after mid-2018."))
