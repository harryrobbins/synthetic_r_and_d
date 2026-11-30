## 5. Technical Narrative

### 5.1 Introduction and scope

This section reports the one project undertaken by Halbrook Precision Components Ltd in the accounting period 1 November 2023 to 31 October 2024, project **HPC-P1 "STRATA"**. It follows the structure recommended by the DSIT Guidelines on the meaning of research and development for tax purposes: the state of knowledge at the outset (the baseline), the advance sought, the scientific and technological uncertainties, the methodology adopted to resolve them, a dated record of the work, the outcome, and the boundaries of the project. References to the literature are given in square brackets and listed at the end of section 5.

Evidence references in the form HPC-LB-nnnn (engineering notebook pages), HPC-TR-nn (test reports), HPC-DR-nn (design reviews) and HPC-TS (timesheet extracts) refer to the evidence index in section 7.

### 5.2 Context: distortion of thin-walled annular casings

The HX-series casing is an annular, thin-walled structure with a wall thickness of 1.2 to 2.0 mm over most of its surface, an outside diameter of 310 to 480 mm and axial lengths of 90 to 160 mm. Blanks are ring-rolled Inconel 718 or forged Ti-6Al-4V, solution-treated and aged before machining. Roughly 94% of the blank mass is removed. The functional requirements are a circularity error not exceeding 0.05 mm on the bore and spigot diameters, and a flatness error not exceeding 0.04 mm on the mating faces.

It is well established that the forging, rolling and heat-treatment history of a metallic blank leaves a self-equilibrating field of residual stress, and that material removal disturbs the equilibrium and causes the part to deform until a new equilibrium is reached [1]. For a thin-walled part the effect is amplified, because the stiffness that would resist the deformation is itself being machined away. Machining also introduces its own near-surface layer of residual stress, whose magnitude and sign depend on tool geometry, wear state, feed and cutting speed and thermal loading [2, 3].

### 5.3 The baseline: state of the art at 1 November 2023

**Published knowledge.** Three bodies of work were relevant at the start of the project.

*Measurement of initial residual stress.* Destructive and semi-destructive methods (the contour method, slitting, hole drilling, sectioning) and diffraction methods (X-ray and neutron) are mature [1, 4]. The contour method gives a two-dimensional map of one stress component on a cut plane through a sacrificial part. None of these methods can be applied to a production blank without destroying it or removing material from a functional surface. Ultrasonic acoustoelastic measurement had been reported for stress estimation in steels and aluminium alloys, but reported accuracy in textured, coarse-grained nickel-alloy forgings was poor, with the acoustoelastic constant confounded by texture [5].

*Prediction of machining distortion.* Finite element models using progressive element deactivation to simulate material removal were reported in the aerospace literature, typically for aluminium monolithic structural parts, and generally assume either a measured initial stress field from a sacrificial specimen or a stress field derived from a forging simulation [3, 6]. Reported prediction errors were of the order of 15 to 30% of the observed distortion. We found no published model that combined an individually inferred initial stress state with machined-layer stress and fixture compliance for 1.2 mm nickel-alloy walls.

*Machine-tool stability.* Regenerative chatter theory and stability lobe prediction are well developed for stiff workpieces [7]. For thin-walled workpieces whose modal parameters change during the cut, published methods generally require the dynamic properties to be re-measured at each stage, which is impractical in production.

**Commercially available capability.** Commercial CAM systems provide stock-allowance balancing and symmetric material removal strategies, and the CAM system used by the company includes a simple geometric distortion-compensation module, which applies a fixed offset determined from a previous part. Commercial finite element packages provide element-deactivation functionality but no means of establishing the initial stress state of an individual blank. We enquired of three machine-tool and metrology suppliers in November 2023 (HPC-LB-0103) and none offered a solution for blank-by-blank compensation of nickel-alloy casings.

**The company's own practice.** The established process for the HX-series comprised: a stress-relief anneal after rough machining; symmetric roughing with 2.5 mm stock left; an interim anneal; semi-finishing; and two to four finishing passes, with the part measured on a CMM between passes and a manual correction made to the toolpath by the machinist. Between 1 November 2022 and 31 October 2023, 310 casings were machined by this process. First-pass conformance was 71%, 14% were scrapped and 15% required manual correction or re-machining (HPC-TR-01, Appendix B). The cost of non-conformance in that year was approximately £1.1 million.

### 5.4 The advance sought

The company sought an appreciable improvement in the capability of the machining process for thin-walled nickel-alloy and titanium casings: to move from correction after the event to prediction and compensation before the distortion occurs, individually for every blank, using measurements that could be made on a production part. In the terms of the Guidelines, the project aimed to extend overall technological capability in the field by creating a process that embodies new knowledge [8].

The quantified objectives, fixed at the first design review on 17 November 2023 (HPC-DR-01), were as follows.

| Objective | Target |
|---|---|
| Initial stress characterisation of an individual blank, non-destructive or without damage to functional surfaces | Hoop stress error not more than 40 MPa RMS against the contour method |
| Distortion prediction (finite element) | Circularity error prediction not more than 0.02 mm RMS against CMM |
| Process outcome | First-pass conformance of at least 92% (circularity 0.05 mm, flatness 0.04 mm) |
| Scrap rate | Not more than 3% |
| Surface condition | Ra not more than 1.6 µm on finished functional surfaces, with no chatter marks |

A competent professional, namely a manufacturing engineer or materials scientist familiar with aerospace machining, would not have been able to deduce from published sources that these objectives were achievable, or by what method.

### 5.5 Scientific and technological uncertainties

**Uncertainty 1: inference of the initial residual stress state of an individual blank.** It was not known whether the initial stress field of a ring-rolled Inconel 718 or forged Ti-6Al-4V blank could be estimated from a non-destructive or minimally invasive measurement to within 40 MPa. Candidate measurements were ultrasonic acoustoelastic time-of-flight, hardness mapping and a small trial slot-release deflection. The acoustoelastic relationship in coarse-grained, textured nickel alloy was known to be unreliable [5], and the lot-to-lot variability of the blank stress was unknown, because supplier certificates report only heat-treatment parameters and not stress.

**Uncertainty 2: prediction of final distortion from combined stress sources.** It was not known whether a finite element model could predict the final circularity error to 0.02 mm. The final distortion results from the superposition of the redistributed initial stress, the stress in the machined surface layer, the compliance of the fixture and the effect of the clamping sequence. Each can be modelled in isolation, but for a wall 1.2 mm thick, where the stiffness falls continuously as stock is removed, it was uncertain whether the sources could be superposed linearly or whether their interaction would defeat prediction.

**Uncertainty 3: stability of an adaptive finishing cut.** It was not known whether toolpath offsets derived from the model could be applied between roughing and finishing without introducing regenerative chatter or thermal drift. Modal frequencies of the thinning wall were expected to move by a large margin, and the stability boundary for these geometries was not documented.

### 5.6 Methodology

The project was conducted as a sequence of experiments, each with a stated hypothesis and an acceptance criterion recorded in the engineering notebook before work began, and each reviewed at one of the monthly design reviews chaired by the Technical Director. The overall method was:

1. **Establish the baseline quantitatively** by machining a reference set of casings by the current process and recording every dimensional and stress-related parameter.
2. **Characterise the true initial stress field** of a small number of blanks by the contour method (contracted to NMRC) to provide ground truth against which cheaper surrogate measurements could be judged.
3. **Evaluate candidate surrogate measurements** against the ground truth, with a pre-specified criterion of 40 MPa RMS.
4. **Build and calibrate the finite element model** in stages, adding one physical effect at a time and comparing the prediction with measured distortion on casings machined on cell 4.
5. **Develop and trial the adaptive toolpath loop**, investigating chatter by experimental modal analysis.
6. **Verify and validate** on batches of production-representative casings, with an extension of the calibration envelope where failures indicated that the model was being used outside its range.

The principal team members and their roles were as follows.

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

**1 to 17 November 2023: literature review, baseline definition and project initiation.** Dr Venkataraman and Dr Zielinski reviewed the literature on machining distortion, stress measurement and thin-wall stability (HPC-LB-0101 to 0106), and the supplier enquiry described in 5.3 was made. The first design review (HPC-DR-01, 17 November 2023) fixed the objectives in 5.4 and approved the experimental programme.

**20 November to 12 December 2023: baseline trial.** Twenty-four casings (12 Inconel 718, 12 Ti-6Al-4V) from four blank lots were machined on cell 4 by the established process, with in-process probing at four stages and a full CMM and roundness inspection of each part (HPC-LB-0107 to 0118). Seventeen of the 24 casings were conforming at first pass (70.8%), three were scrapped (12.5%) and four required rework (16.7%). The RMS circularity error after finish machining was 0.118 mm, with a standard deviation of 0.041 mm across the set. The data, reported in HPC-TR-01 (14 December 2023), confirmed that the historical performance was representative and showed that the distortion correlated with the blank lot, with lot means differing by as much as a factor of 1.9. This gave the first indication that the initial stress state varied systematically between lots and could not be assumed.

**15 January to 28 February 2024: contour-method characterisation (Uncertainty 1).** Six blanks (three of each alloy, from different lots) were sectioned by NMRC using wire electrical-discharge machining and the contour method. The contract was placed on 8 January 2024 and the report was received on 28 February 2024 (HPC-TR-02). Peak hoop stress in the Inconel 718 ring-rolled blanks reached +310 MPa at the bore and -270 MPa at mid-wall, with a 2.1-fold variation in peak magnitude between lots. The titanium forgings were lower, with a peak of 160 MPa. The result established that blank stress could not be treated as a constant, and provided the ground-truth data set against which surrogate measurements would be judged.
