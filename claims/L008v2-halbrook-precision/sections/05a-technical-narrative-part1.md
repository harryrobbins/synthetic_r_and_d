## 5. Technical Narrative

### 5.1 Introduction and scope

This section covers the single project Halbrook Precision Components Ltd carried out in the accounting period 1 November 2023 to 31 October 2024, namely project **HPC-P1 "STRATA"**. Its layout follows the DSIT Guidelines on the meaning of research and development for tax purposes: baseline knowledge at the start, the advance sought, the scientific and technological uncertainties, the method used to resolve them, a dated log of the work, the results, and the project's boundaries. Literature references appear in square brackets and are listed at the close of section 5.

Evidence codes take the form HPC-LB-nnnn (engineering notebook pages), HPC-TR-nn (test reports), HPC-DR-nn (design reviews) and HPC-TS (timesheet extracts), and are cross-referenced to the evidence index in section 7.

### 5.2 Context: distortion of thin-walled annular casings

The HX-series casing is a thin-walled annular part, with walls of 1.2 to 2.0 mm across most of its surface, an outside diameter of 310 to 480 mm and axial lengths of 90 to 160 mm. Its blanks are ring-rolled Inconel 718 or forged Ti-6Al-4V and are solution-treated and aged before machining. About 94% of the blank's mass comes off during machining. The part must hold circularity within 0.05 mm on the bore and spigot diameters, and flatness within 0.04 mm on the mating faces.

It is well understood that a metallic blank's forging, rolling and heat-treatment history locks in a self-balancing residual stress field. Removing material upsets that balance, and the part deforms until it settles into a new one [1]. Thin walls magnify the effect, since the very stiffness that would resist distortion is what machining removes. Machining adds a further thin layer of residual stress near the surface, and its size and sign depend on tool geometry, wear state, feed and cutting speed and heat load [2, 3].

### 5.3 The baseline: state of the art at 1 November 2023

**Published knowledge.** Three bodies of prior work mattered when the project began.

*Measurement of initial residual stress.* Destructive and semi-destructive techniques (the contour method, slitting, hole drilling and sectioning), along with diffraction techniques (X-ray and neutron), are well established [1, 4]. The contour method yields a two-dimensional map of one stress component across a cut plane in a sacrificial part. Production blanks cannot be measured with any of these methods without being destroyed or having material taken from a functional surface. Ultrasonic acoustoelastic measurement had been used to estimate stress in steels and aluminium alloys, but in textured, coarse-grained nickel-alloy forgings its accuracy was reported as poor, because texture confounds the acoustoelastic constant [5].

*Prediction of machining distortion.* Aerospace papers reported finite element models that simulate material removal by progressive element deactivation, usually for monolithic aluminium structural parts. These models generally take the initial stress field as given, either measured on a sacrificial specimen or derived from a forging simulation [3, 6]. Published prediction errors sat around 15 to 30% of the observed distortion. We found no published model that combined an individually inferred starting stress state with machined-layer stress and fixture compliance for 1.2 mm nickel-alloy walls.

*Machine-tool stability.* Regenerative chatter theory and stability lobe prediction are mature for stiff workpieces [7]. For thin walls whose modal parameters shift during cutting, published methods typically need the dynamic properties re-measured at every stage, which is not workable in production.

**Commercially available capability.** Commercial CAM systems offer stock-allowance balancing and symmetric removal strategies. The company's CAM system adds a basic geometric distortion-compensation module that applies a fixed offset taken from an earlier part. Commercial finite element packages can deactivate elements but cannot establish the starting stress state of an individual blank. In November 2023 we asked three machine-tool and metrology suppliers (HPC-LB-0103), and none could offer blank-by-blank compensation for nickel-alloy casings.

**The company's own practice.** The HX-series process at the time ran as follows: stress-relief annealing after rough machining; symmetric roughing that left 2.5 mm of stock; an interim anneal; semi-finishing; then two to four finishing passes, with a CMM check between passes and a manual toolpath correction by the machinist. From 1 November 2022 to 31 October 2023, 310 casings went through this process. 71% passed first time, 14% were scrapped and 15% needed manual correction or re-machining (HPC-TR-01, Appendix B). Non-conformance cost roughly £1.1 million that year.

### 5.4 The advance sought

The company wanted a real step up in what its machining process could do for thin-walled nickel-alloy and titanium casings. Rather than correcting distortion after it happens, the aim was to predict and compensate for it before it occurs, for each blank, using measurements that could be taken on a production part. In the Guidelines' terms, the project aimed to raise overall technological capability in the field by building a process that embodies new knowledge [8].

The objectives were set at the first design review on 17 November 2023 (HPC-DR-01) with quantified targets:

| Objective | Target |
|---|---|
| Initial stress characterisation of an individual blank, non-destructive or without damage to functional surfaces | Hoop stress error not more than 40 MPa RMS against the contour method |
| Distortion prediction (finite element) | Circularity error prediction not more than 0.02 mm RMS against CMM |
| Process outcome | First-pass conformance of at least 92% (circularity 0.05 mm, flatness 0.04 mm) |
| Scrap rate | Not more than 3% |
| Surface condition | Ra not more than 1.6 µm on finished functional surfaces, with no chatter marks |

A competent professional, a manufacturing engineer or materials scientist familiar with aerospace machining, could not have worked out from published sources that these targets were achievable, or how to reach them.

### 5.5 Scientific and technological uncertainties

**Uncertainty 1: inference of the initial residual stress state of an individual blank.** It was unknown whether the initial stress field of a ring-rolled Inconel 718 or forged Ti-6Al-4V blank could be estimated to within 40 MPa from a non-destructive or minimally invasive measurement. Candidates were ultrasonic acoustoelastic time-of-flight, hardness mapping and a small trial slot-release deflection. Acoustoelastic response in coarse-grained, textured nickel alloy was known to be unreliable [5], and the blank-to-blank stress variation was unknown, since supplier certificates record only heat-treatment parameters and not stress.

**Uncertainty 2: prediction of final distortion from combined stress sources.** It was unknown whether a finite element model could predict final circularity error to 0.02 mm. Final distortion is the sum of the redistributed initial stress, the stress in the machined surface layer, fixture compliance and the effect of clamp sequence. Each can be modelled alone, but in a 1.2 mm wall whose stiffness drops steadily as stock comes away, it was uncertain whether these sources could be added linearly or whether their interaction would defeat prediction.

**Uncertainty 3: stability of an adaptive finishing cut.** It was unknown whether toolpath offsets derived from the model could be applied between roughing and finishing without bringing in regenerative chatter or thermal drift. Modal frequencies of the thinning wall were expected to shift considerably, and no stability boundary had been documented for these geometries.

### 5.6 Methodology

The project ran as a series of experiments. Before each began, its hypothesis and acceptance criterion went into the engineering notebook, and each was reviewed at one of the monthly design reviews the Technical Director chaired. The overall method was:

1. **Establish the baseline quantitatively** by machining a reference set of casings with the current process and logging each dimensional and stress-related parameter.
2. **Characterise the true initial stress field** of a few blanks using the contour method (contracted to NMRC), creating ground truth for judging cheaper surrogate measurements.
3. **Evaluate candidate surrogate measurements** against that ground truth, using the pre-set criterion of 40 MPa RMS.
4. **Build and calibrate the finite element model** stepwise, introducing one physical effect at a time and checking each prediction against measured distortion on casings machined on cell 4.
5. **Develop and trial the adaptive toolpath loop**, studying chatter through experimental modal analysis.
6. **Verify and validate** using batches of production-representative casings, widening the calibration envelope whenever failures showed the model was operating outside its range.

The core team and their roles are set out below.

| Role in project | Staff |
|---|---|
| Technical direction | Dr Rowan Thackeray (S01) |
| Project management and coordination | Sandra Whitlock (S11), Derek Plowright (S17), Catherine Lindqvist (S20), Naomi Ashdown (S24), Gwen Hartigan (S26) |
| Residual stress, metallurgy and material characterisation | Dr Priya Venkataraman (S03, lead), Dr Imogen Calloway (S12) |
| Finite element modelling and data analysis | Dr Marek Zielinski (S06), Dr Alasdair Brough (S27), Yusuf Demir (S28) |
| Machining process development | Neil Fothergill (S09), Peter Hallworth (S14), Martin Quayle (S30), Ruth Ansdell (S05) |
| Metrology and measurement | Helen Strudwick (S07, lead), Tomasz Brandt (S08), Jamal Rahimi (S13), Fiona Maclaren (S16), Ben Ostrowski (S19), Stuart Penhale (S23), Vikram Joshi (S25), Hannah Prewitt (S29) |
| Technicians (machine operation, probing, specimen preparation) | Liam Trevanion (S02), Callum Greaves (S04), Kieran Boateng (S10), Owen Dacre (S15), Aisha Karimi (S18), Reece Tolliver (S21), Jodie Marchetti (S22) |

Two contract engineers from Kestrel Technical Resourcing Ltd worked within the metrology and machining groups. NMRC performed the contour-method and diffraction measurements under contract.

### 5.7 Work log, November 2023 to February 2024

**1 to 17 November 2023: literature review, baseline definition and project initiation.** Dr Venkataraman and Dr Zielinski went through the literature on machining distortion, stress measurement and thin-wall stability (HPC-LB-0101 to 0106), and the supplier enquiry in 5.3 went out. The first design review (HPC-DR-01, 17 November 2023) set the objectives in 5.4 and signed off the experimental programme.

**20 November to 12 December 2023: baseline trial.** Cell 4 machined twenty-four casings (12 Inconel 718, 12 Ti-6Al-4V) drawn from four blank lots using the established process. Each part had in-process probing at four stages and a full CMM and roundness inspection (HPC-LB-0107 to 0118). Seventeen of the 24 passed first time (70.8%), three were scrapped (12.5%) and four needed rework (16.7%). After finish machining the RMS circularity error was 0.118 mm, with a standard deviation of 0.041 mm across the set. HPC-TR-01 (14 December 2023) reported these results, confirmed that past performance was representative, and showed distortion tracking blank lot, with lot means differing by up to a factor of 1.9. This was the first sign that initial stress varied systematically from lot to lot and could not be taken as constant.

**15 January to 28 February 2024: contour-method characterisation (Uncertainty 1).** NMRC sectioned six blanks (three per alloy, from different lots) by wire electrical-discharge machining and the contour method. The contract went out on 8 January 2024 and the report arrived on 28 February 2024 (HPC-TR-02). Ring-rolled Inconel 718 blanks peaked at +310 MPa hoop stress at the bore and -270 MPa at mid-wall, with peak magnitude varying 2.1-fold between lots. Titanium forgings were lower, peaking at 160 MPa. Blank stress was therefore clearly not a constant, and the data became the ground truth against which surrogate measurements would be judged.
