## 5. Technical Narrative

### 5.1 Introduction and scope

The one project this section reports is HPC-P1 "STRATA", which Halbrook Precision Components Ltd carried out in the accounting period 1 November 2023 to 31 October 2024. The narrative follows the DSIT Guidelines on the meaning of research and development for tax purposes. It covers the state of knowledge at the outset, the advance sought, the uncertainties, how they were tackled, a dated work record, the outcome and the project's edges. Literature is cited in square brackets, with the full list at the end of section 5. Evidence codes such as HPC-LB-nnnn (notebook pages), HPC-TR-nn (test reports), HPC-DR-nn (design reviews) and HPC-TS (timesheet extracts) point to the index in section 7.

### 5.2 Context: distortion of thin-walled annular casings

The HX-series casing is annular and thin-walled, with walls of 1.2 to 2.0 mm over most of its surface. It measures 310 to 480 mm across and 90 to 160 mm axially. Blanks are either ring-rolled Inconel 718 or forged Ti-6Al-4V, solution-treated and aged before machining, and roughly 94% of the blank mass is removed. Functionally, the bore and spigot diameters must hold circularity to 0.05 mm and the mating faces must hold flatness to 0.04 mm.

The forging, rolling and heat-treatment history of a metallic blank leaves a self-equilibrating residual stress field. Removing material disturbs that balance, and the part deforms until it reaches a new one [1]. Thin walls make this worse, because the stiffness that would resist deformation is itself machined away. Machining also leaves a thin near-surface layer of residual stress, whose size and sign depend on tool geometry, wear state, feed, cutting speed and thermal load [2, 3].

### 5.3 The baseline: state of the art at 1 November 2023

**Published knowledge.** Three strands of prior work were relevant when the project began.

*Measurement of initial residual stress.* Mature methods exist, both destructive or semi-destructive (contour, slitting, hole drilling, sectioning) and diffraction-based (X-ray, neutron) [1, 4]. The contour method maps one stress component over a cut plane through a sacrificial part. None of these can measure a production blank without destroying it or removing material from a functional surface. Ultrasonic acoustoelastic stress estimation had been reported for steels and aluminium alloys, yet in textured, coarse-grained nickel-alloy forgings the reported accuracy was poor, because texture confounds the acoustoelastic constant [5].

*Prediction of machining distortion.* Aerospace literature described finite element models that use progressive element deactivation to simulate material removal, typically for aluminium monolithic structural parts. They usually assume the initial stress field, either measured on a sacrificial specimen or taken from a forging simulation [3, 6]. Prediction errors of 15 to 30% of the observed distortion were reported. No published model combined an individually inferred initial stress state with machined-layer stress and fixture compliance for 1.2 mm nickel-alloy walls.

*Machine-tool stability.* Regenerative chatter theory and stability lobe prediction are well developed for stiff workpieces [7]. For thin walls whose modal parameters shift during the cut, the published methods generally need dynamic properties re-measured at each stage, which is impractical in production.

**Commercially available capability.** CAM systems offer stock-allowance balancing and symmetric material removal. The company's CAM includes a simple geometric distortion-compensation module that applies a fixed offset from a previous part. Commercial finite element packages do element deactivation but have no way of establishing an individual blank's initial stress state. In November 2023 three machine-tool and metrology suppliers were asked about this (HPC-LB-0103), and none offered blank-by-blank compensation for nickel-alloy casings.

**The company's own practice.** The HX-series process comprised a stress-relief anneal after rough machining, symmetric roughing that left 2.5 mm of stock, an interim anneal, semi-finishing, and then two to four finishing passes, with CMM checks between passes and manual toolpath correction by the machinist. From 1 November 2022 to 31 October 2023, 310 casings were made this way. Of those, 71% were conforming at first pass, 14% were scrapped and 15% needed manual correction or re-machining (HPC-TR-01, Appendix B). That year, non-conformance cost roughly £1.1 million.

### 5.4 The advance sought

The company wanted a real step forward for thin-walled nickel-alloy and titanium casings. Instead of correcting distortion once it has happened, it sought to predict and compensate for it before it occurs, blank by blank, using measurements that could be made on a production part. In the Guidelines' language, the project aimed to extend overall technological capability in the field by creating a process that embodies new knowledge [8].

At the first design review on 17 November 2023 (HPC-DR-01), the quantified objectives were fixed as follows.

| Objective | Target |
|---|---|
| Initial stress characterisation of an individual blank, non-destructive or without damage to functional surfaces | Hoop stress error not more than 40 MPa RMS against the contour method |
| Distortion prediction (finite element) | Circularity error prediction not more than 0.02 mm RMS against CMM |
| Process outcome | First-pass conformance of at least 92% (circularity 0.05 mm, flatness 0.04 mm) |
| Scrap rate | Not more than 3% |
| Surface condition | Ra not more than 1.6 µm on finished functional surfaces, with no chatter marks |

From published sources alone, a competent professional (a manufacturing engineer or materials scientist with aerospace machining experience) could not have concluded that these targets were attainable, nor how to attain them.

### 5.5 Scientific and technological uncertainties

**Uncertainty 1: inference of the initial residual stress state of an individual blank.** Nobody knew whether the initial stress field of a ring-rolled Inconel 718 or forged Ti-6Al-4V blank could be estimated to within 40 MPa from a non-destructive or minimally invasive measurement. The candidates were ultrasonic acoustoelastic time-of-flight, hardness mapping and a small trial slot-release deflection. The acoustoelastic response of coarse-grained, textured nickel alloy was known to be unreliable [5]. Blank-to-blank stress variation was also unknown, because supplier certificates give heat-treatment parameters and say nothing about stress.

**Uncertainty 2: prediction of final distortion from combined stress sources.** Whether a finite element model could predict the final circularity error to 0.02 mm was unknown. Final distortion is the superposition of redistributed initial stress, surface-layer stress from machining, fixture compliance and clamp sequence. Each can be modelled alone. In a 1.2 mm wall, though, where stiffness falls steadily as stock comes away, it was uncertain whether the sources could be summed linearly, or whether their interaction would defeat prediction.

**Uncertainty 3: stability of an adaptive finishing cut.** It was unknown whether toolpath offsets derived from the model could be applied between roughing and finishing without introducing regenerative chatter or thermal drift. Modal frequencies of the thinning wall were expected to move a great deal, and no stability boundary had been documented for these geometries.

### 5.6 Methodology

Each experiment had a hypothesis and an acceptance criterion written into the engineering notebook before work began, and each was reviewed at one of the monthly design reviews chaired by the Technical Director. The method ran in six stages. First, the baseline was set by machining a reference set of casings with the current process and logging every dimensional and stress-related parameter. Second, the true initial stress field of a small number of blanks was characterised by the contour method, contracted to NMRC, to give ground truth against which cheaper surrogates could be judged. Third, candidate surrogate measurements were scored against that ground truth using the pre-set 40 MPa RMS criterion. Fourth, the finite element model was built and calibrated in stages, adding one physical effect at a time and comparing each prediction with measured distortion on casings machined on cell 4. Fifth, the adaptive toolpath loop was developed and trialled, with chatter investigated by experimental modal analysis. Sixth, verification and validation were run on batches of production-representative casings, and the calibration envelope was widened whenever failures showed the model was being used outside its range.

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

Kestrel Technical Resourcing Ltd supplied two contract engineers who worked within the metrology and machining groups. NMRC carried out the contour-method and diffraction measurements under contract.

### 5.7 Work log, November 2023 to February 2024

**1 to 17 November 2023: literature review, baseline definition and project initiation.** Dr Venkataraman and Dr Zielinski reviewed the literature on machining distortion, stress measurement and thin-wall stability (HPC-LB-0101 to 0106). The supplier enquiry in 5.3 was also made. The first design review (HPC-DR-01, 17 November 2023) fixed the objectives in 5.4 and approved the experimental programme.

**20 November to 12 December 2023: baseline trial.** Using the established process, cell 4 machined twenty-four casings (12 Inconel 718, 12 Ti-6Al-4V) drawn from four blank lots. In-process probing took place at four stages, and every part received a full CMM and roundness inspection (HPC-LB-0107 to 0118). Seventeen of the 24 were conforming at first pass (70.8%), three were scrapped (12.5%) and four needed rework (16.7%). After finish machining, the RMS circularity error was 0.118 mm, with a standard deviation of 0.041 mm. HPC-TR-01 (14 December 2023) reported these figures. It confirmed the historical performance was representative and showed distortion tracking blank lot, with lot means differing by as much as a factor of 1.9. That was the first indication that initial stress varied systematically between lots and could not be assumed.

**15 January to 28 February 2024: contour-method characterisation (Uncertainty 1).** NMRC sectioned six blanks (three of each alloy, from different lots) using wire electrical-discharge machining and the contour method. The contract was placed on 8 January 2024 and the report was received on 28 February 2024 (HPC-TR-02). Ring-rolled Inconel 718 blanks reached +310 MPa hoop stress at the bore and -270 MPa at mid-wall, with peak magnitude varying 2.1-fold between lots. The titanium forgings were lower, peaking at 160 MPa. Blank stress was therefore clearly not constant, and the data set became the ground truth for judging surrogate measurements.
