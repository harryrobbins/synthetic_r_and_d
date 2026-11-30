from lib import *
MDO = "All-PE MDO laminate for snack and biscuit flowwrap"
MPP = "High-barrier mono-PP film for crisps"
POUCH = "Recyclable mono-PE refill pouch for household liquids"
ERA_PK = "Use: design for recycling, mono-material, machine-direction-oriented polyethylene (MDO-PE), EVOH barrier, OTR and WVTR, seal window, hot tack, Plastic Packaging Tax, extended producer responsibility (EPR), recyclability testing. Refer to industry design-for-recycling guidelines generically. Avoid: naming real resin suppliers or converters, 'AI' or machine learning, 'digital product passport', and any claim that the packs are already recycled at scale in the UK (kerbside film collection was only planned)."

# ---------- FY2021 MDO ----------
W(2021, "FCB-2021-002",
 "CIRCLE's flagship project aims to replace the PET/PE laminate on Halloway's biscuit flowwrap and the OPP/metallised-OPP laminates on Kestle snack bars with an all-polyethylene structure that can be recycled in PE film streams. The concept pairs a printed machine-direction-oriented PE (MDO-PE) outer web with a PE sealant web carrying a thin EVOH barrier layer kept below 5% of pack weight. In FY2021 the team developed three-layer MDO-PE webs on the cast-film line in the packaging technology hall, laminated them with commercial and modified sealant webs, and ran them on a pilot horizontal flowwrapper and then on a Kelbridge biscuit line. Barrier targets were nearly met, but the laminate only ran at 60% of line speed because the PE outer layer softened on the sealing jaws, giving seal-through and wrinkling. The project continued into FY2022.",
 A(MDO, CIRC + ". This is the programme's first and largest project.",
   "Polymer science and packaging engineering: oriented polyethylene film structures for recyclable high-speed flowwrap with controlled heat resistance and gas/moisture barrier.",
   "Project started October 2020 (CIRCLE launch, FIF Feasibility gate 12 October 2020); FY2021 work October 2020 to June 2021; continuing.",
   [PRYCE.replace("(competent professional)", "(competent professional, programme lead to December 2021)"), VARGA_P, HAV],
   ["Ferngrove's biscuit flowwrap was a 12 µm PET / 40 µm PE laminate and its snack-bar wrap an OPP / metallised OPP laminate; neither was recyclable in the PE film stream, and the PET/PE laminate counted against the Plastic Packaging Tax due from April 2022.",
    "MDO-PE films (PE stretched 4-6 times in the machine direction) were offered by film suppliers from about 2019 for stand-up pouches, but published data showed lower stiffness than PET and a melting point near 125-130 C against about 250 C for PET, giving a narrow seal window on high-speed horizontal flowwrappers.",
    "Industry design-for-recycling guidelines accepted EVOH barrier layers in PE packs if they stayed at or below about 5% of pack weight, with compatibilisers.",
    "Ferngrove's biscuit lines run at 90 m/min film speed with jaw temperatures of 150-170 C set for the PET/PE laminate; the seal window of the existing laminate was about 40 C.",
    "Barrier targets for the biscuit packs were WVTR at most 1.5 g/m²/day (38 C, 90% RH) and OTR at most 2 cm³/m²/day (23 C, 50% RH), to hold 9-month shelf life without staling or fat oxidation.",
    "No published or supplier data showed an all-PE laminate running at 90 m/min on horizontal flowwrap at these barrier levels."],
   ["An all-PE laminate (MDO-PE outer, PE/EVOH/PE sealant, EVOH at most 5% of pack weight) running at full line speed of 90 m/min on biscuit flowwrap with fewer than 0.5% seal defects.",
    "Barrier of WVTR at most 1.5 g/m²/day and OTR at most 2 cm³/m²/day, giving 9-month shelf life.",
    "A seal window of at least 15 C, against about 6 C for the MDO-PE structures available at the start.",
    "Pass of an independent recyclability assessment for PE film streams."],
   [U("Whether an MDO-PE outer web could be made heat resistant enough to survive 150-170 C sealing jaws at 90 m/min without seal-through, shrinkage or wrinkling.",
      "MDO-PE's heat resistance depends on resin density, draw ratio and layer design; supplier data covered pouch making at low speed, and the behaviour under continuous rotary jaws at Ferngrove's line speeds was not known."),
    U("Whether a thin EVOH layer (at most 5% of pack weight) inside a PE sealant would retain its oxygen barrier after lamination, folding and flowwrap crimping.",
      "Thin EVOH layers can crack under flexing and lose barrier with humidity; how they behaved in this specific laminate and crimp geometry could not be calculated."),
    U("Whether the combination of a stiffer MDO outer and a softer sealant would give a usable seal window and hot tack.",
      "The seal window of an all-PE laminate is governed by the small melting-point gap between outer and sealant layers; predicting it from layer data was not reliable.")],
   [C("October 2020", "Specified target structures and produced three-layer MDO-PE webs at draw ratios of 4, 5 and 6 on the cast-film line.", "Draw ratio 5 gave tensile modulus of 1,100 MPa (PET reference 4,000 MPa); draw ratio 6 split during orientation."),
    C("December 2020", "Laminated MDO-PE (25 µm) to a 40 µm PE/EVOH/PE sealant with 4% EVOH; measured barrier.", "WVTR 1.8 g/m²/day and OTR 1.5 cm³/m²/day: oxygen target met, moisture target missed."),
    C("January 2021", "Seal window study on a laboratory heat sealer and pilot flowwrapper.", "Seal window 6 C (135-141 C); at 150 C the outer layer stuck to the jaws."),
    C("March 2021", "Increased sealant layer thickness to 50 µm and tested a lower-melting metallocene sealant.", "WVTR improved to 1.6 g/m²/day; seal window widened to 9 C."),
    C("May 2021", "First trial on a Kelbridge biscuit line, 2,000 m of film.", "Stable running at 54 m/min (60% of line speed); above that, seal-through and wrinkling caused 6% defective packs."),
    C("June 2021", "Fold and crimp barrier test (Gelbo flex 20 cycles) on the best laminate.", "OTR rose from 1.5 to 2.4 cm³/m²/day after flexing, indicating EVOH cracking at crimps.")],
   ["By June 2021 the all-PE laminate met the oxygen barrier flat but not after flexing, missed the moisture target (1.6 against 1.5 g/m²/day), and ran at only 60% of line speed.",
    "The limiting problem was heat resistance of the MDO outer layer; FY2022 will test a high-density skin layer on the outer web.",
    "Recyclability assessment was deferred until the structure is fixed.",
    "No production film was bought or used; conversion of lines is outside the project."],
   ERA_PK))

# ---------- FY2021 mono-PP ----------
W(2021, "FCB-2021-003",
 "This CIRCLE project aims to replace the mixed PET / metallised OPP laminate on Kestle crisp packs with a mono-polypropylene structure that is recyclable in PP streams. Crisps need a strong oxygen, moisture and light barrier to prevent rancidity over a 12-week shelf life, which metallisation supplied. The first approach tested in FY2021 was transparent aluminium oxide (AlOx) coated biaxially oriented PP, combined with a white-printed or cavitated BOPP for light barrier. Flat-film barrier was excellent, but the AlOx layer cracked when the film was folded and crimped on the vertical form-fill-seal bagmaker, and oxygen transmission rose about fifteenfold after flexing. By June 2021 the team concluded that vacuum-deposited oxide coatings on BOPP would not survive crisp-pack handling, and planned coating-based barriers for FY2022.",
 A(MPP, CIRC + ".",
   "Polymer science and packaging engineering: barrier coatings on biaxially oriented polypropylene for recyclable, flex-resistant high-barrier crisp packaging.",
   "Project started October 2020 (FIF Feasibility gate 12 October 2020); FY2021 work October 2020 to June 2021; continuing.",
   [PRYCE.replace("(competent professional)", "(competent professional, programme lead to December 2021)"), VARGA_P, HAV, OFORI.replace("project lead", "shelf-life and food-contact testing")],
   ["Kestle crisp packs used a 12 µm PET / 20 µm metallised OPP laminate, giving OTR about 1 cm³/m²/day and WVTR about 0.3 g/m²/day with full light barrier; the PET layer made it non-recyclable in PP streams.",
    "Crisps reach rancidity (hexanal above the sensory threshold of about 1 mg/kg) in 6-7 weeks with OTR above 15 cm³/m²/day; the 12-week shelf life needs OTR at most 5 cm³/m²/day and WVTR at most 0.5 g/m²/day.",
    "AlOx-coated BOPP films were commercially available and gave OTR below 2 cm³/m²/day flat, but published and supplier data warned of barrier loss on flexing because the oxide layer is brittle.",
    "Transparent AlOx gives no light barrier, so a white or cavitated BOPP layer is needed; its effect on the oxide layer during lamination was not reported.",
    "Vertical form-fill-seal bagmakers on Kestle lines run at 120 bags/min and fold the film sharply at the forming shoulder and fin seal."],
   ["A mono-PP crisp laminate with OTR at most 5 cm³/m²/day and WVTR at most 0.5 g/m²/day measured after flexing and bagmaking, not just flat.",
    "12-week shelf life with hexanal below 1 mg/kg and no sensory rancidity (n=40 panel).",
    "Running at 120 bags/min on existing bagmakers with no more than 0.5% seal defects.",
    "Recyclable in PP streams (PP at least 90% of pack weight)."],
   [U("Whether an AlOx barrier layer on BOPP could survive folding at the forming shoulder and fin seal without losing barrier.",
      "The strain an oxide layer can tolerate depends on its thickness, the substrate and lamination adhesive; crack formation under Ferngrove's bagmaker geometry could not be predicted from supplier flat-film data."),
    U("Whether a light-barrier layer (white or cavitated BOPP) could be combined with a transparent barrier without damaging it or making the pack too stiff to seal.",
      "Cavitated films have voids that change how stress transfers to the barrier layer during lamination; this interaction was not published."),
    U("Whether a mono-PP structure could seal at 120 bags/min within the narrow window between the sealant and the oriented PP outer layer.",
      "Both layers are PP with melting points about 20 C apart; whether the seal window would be wide enough at line speed was not known.")],
   [C("November 2020", "Laminated three commercial AlOx-BOPP grades to white BOPP sealant webs.", "Flat OTR 1.2-2.8 cm³/m²/day; WVTR 0.35-0.45 g/m²/day: targets met flat."),
    C("January 2021", "Gelbo flex testing (5, 10 and 20 cycles).", "After 20 cycles OTR rose from 3 to 45 cm³/m²/day in the best grade; SEM showed oxide cracking."),
    C("February 2021", "Tested a protective acrylic topcoat over the AlOx.", "Post-flex OTR fell to 28 cm³/m²/day: still six times over target."),
    C("April 2021", "Bagmaker trial at Stanmoor at 120 bags/min with the topcoated laminate (n=3,000 bags).", "Seal defects 0.8%; OTR on bags taken from the line averaged 31 cm³/m²/day."),
    C("May 2021", "Accelerated shelf-life test (crisps in trial bags, 30 C, 6 weeks).", "Hexanal exceeded 1 mg/kg at week 5; panel detected rancidity at week 6."),
    C("June 2021", "Technical review of oxide versus coating-based barriers.", "Decision to move to water-based polymer barrier coatings, which are less brittle, in FY2022.")],
   ["By June 2021 oxide-coated BOPP was shown to fail after flexing (OTR 31-45 against a target of 5); the crisp shelf life reached only 5-6 weeks.",
    "The seal window at 120 bags/min was adequate (0.8% defects, close to the 0.5% target), so sealing is a secondary problem.",
    "FY2022 will develop coating-based barriers on BOPP; this year's finding is the baseline.",
    "Line conversion, printing changes and supplier qualification are outside the project."],
   ERA_PK))

# ---------- FY2021 overview-only ----------
W(2021, "FCB-2021-004",
 "A CIRCLE project to develop lightweight tethered polyethylene closures for Brightmead and Merrow bottles sold in EU markets, where the Single-Use Plastics Directive requires caps to stay attached to bottles from July 2024. A tethered cap needs a hinge that survives repeated opening and stays out of the way when drinking, while the closure must still seal carbonated drinks at up to 4.2 volumes of CO2. Ferngrove also wanted to cut closure weight from 2.3 g to under 2 g. In FY2021 the team modelled hinge geometries by finite element analysis and moulded 12 prototype designs on a single-cavity tool. The best design survived 30 open-close cycles but the hinge fatigued and cracked by 50 cycles, and lighter shells lost seal integrity under top-load. The project continued into FY2022 to improve hinge fatigue and leak integrity.")
W(2021, "FCB-2021-010",
 "This CIRCLE project tests whether mechanically recycled HDPE (rHDPE) from household waste can make up half the weight of Tidemark and Larkspur household bottles. Recycled HDPE carries odours from previous contents such as shampoo and detergent, and its mixed melt flow and contamination make bottles prone to environmental stress cracking when filled with surfactant-rich liquids. In FY2021 the team, with home care chemists at Ollerby, tested rHDPE from three recycling sources at 25%, 35% and 50% loadings in extrusion-blow-moulded bottles. Odour panels found off-odours above 30% loading, and bottles at 50% failed bent-strip stress cracking tests in concentrated laundry liquid within 120 hours against a 500-hour target. Odour-absorbing additives and a co-extruded virgin inner layer were identified as options for FY2022.")

# ---------- FY2022 overview-only ----------
W(2022, "FCB-2021-004",
 "In its second year the tethered closure project built on FY2021's prototype hinge, which survived 30 open-close cycles but cracked by 50, and on lighter shells that leaked under top-load. The team redesigned the hinge with a thinner, longer strap and a stress-relief radius, and tested HDPE grades with better fatigue resistance. Hinge life rose to more than 100 cycles. Attention then turned to leak integrity of carbonated drinks after repeated opening, where the tether ring disturbed the seal of the 1.95 g shell. By June 2022 leak tests at 4.2 volumes of CO2 passed after 10 opening cycles but not after 30, and the project continued into FY2023.")
W(2022, "FCB-2021-010",
 "The final year of the recycled HDPE household bottle project. Building on FY2021, where odour was detectable above 30% rHDPE and 50% bottles failed stress cracking in 120 hours, the team tested an odour-control additive and a three-layer bottle with a thin virgin HDPE inner layer. The co-extruded design kept surfactant away from the recycled layer and passed bent-strip stress cracking for more than 600 hours, while the additive brought odour panel scores within the range of virgin bottles at 50% recycled content. The specification was codified in March 2022 and the R&D ended. Moulding tool changes and supplier qualification at Ollerby are excluded.")
