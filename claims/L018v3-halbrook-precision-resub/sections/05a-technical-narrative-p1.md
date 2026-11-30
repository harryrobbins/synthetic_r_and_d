## 5. Technical Narrative

### 5.1 Scope

Three projects are covered, all within 1 November 2023 to 31 October 2024.

| Project | Title | Dates | QE |
|---|---|---|---:|
| HPC-P1 | STRATA | 1 Nov 2023 to 25 Oct 2024 | £1,700,437 |
| HPC-P2 | TOOLX | 5 Feb 2024 to 13 Sep 2024 | £179,515 |
| HPC-P3 | CTS-VB | 12 Mar 2024 to 18 Oct 2024 | £291,396 |
| | Total | | £2,171,348 |

HPC-P1 is restated from the original claim without change. Evidence references follow section 7.

## 5A. Project HPC-P1: STRATA

### 5A.1 Problem

The part is an annular HX-series casing with a 1.2 to 2.0 mm wall, OD 310 to 480 mm and length 90 to 160 mm. Blanks are ring-rolled Inconel 718 or forged Ti-6Al-4V, solution treated and aged, and about 94% of the blank mass is removed. Requirements are circularity 0.05 mm (bore and spigot) and flatness 0.04 mm (faces).

Machining releases the blank's initial residual stress, and the part distorts. In a 1.2 mm wall the stiffness that would resist distortion is cut away at the same time, and stress in the machined layer compounds the problem.

### 5A.2 Baseline at 1 November 2023

| Area | State of the art |
|---|---|
| Initial stress measurement | Contour, slitting, hole drilling, XRD, neutron: destructive or on sacrificial parts only. Ultrasonic acoustoelastic: poor in textured, coarse-grained nickel alloy |
| Distortion prediction | FE element deactivation, mostly aluminium monolithic parts. Initial stress assumed. Reported error 15 to 30% of distortion |
| Stability | Lobe theory for stiff workpieces. Thin walls: modal data needed at each stage |
| Commercial CAM | Stock balancing, symmetric removal, fixed geometric offset. No blank-specific compensation |
| Suppliers | Three machine-tool and metrology suppliers asked, Nov 2023 (HPC-LB-0103). No solution offered |
| Company practice | Anneal, symmetric roughing (2.5 mm stock), interim anneal, semi-finish, 2 to 4 finish passes with manual CMM-led correction |

The company's own data for 1 Nov 2022 to 31 Oct 2023 (310 casings) show first-pass conformance of 71%, scrap of 14% and rework of 15%. Non-conformance cost roughly £1.1 million (HPC-TR-01, Appendix B).

### 5A.3 Advance sought

| Objective | Target |
|---|---|
| Blank stress inference | Hoop stress error not more than 40 MPa RMS vs contour method |
| FE prediction | Circularity error prediction not more than 0.02 mm RMS |
| First-pass conformance | At least 92% (circularity 0.05 mm, flatness 0.04 mm) |
| Scrap | Not more than 3% |
| Surface | Ra not more than 1.6 µm, no chatter |

These targets were set at design review HPC-DR-01, 17 November 2023.

### 5A.4 Uncertainties

- **U1.** Could an individual blank's initial stress be inferred to 40 MPa without destroying it? Options included ultrasonic time-of-flight, hardness mapping and trial slot release. Lot-to-lot stress variation was unknown, and supplier certificates do not report stress.
- **U2.** Could FE predict circularity to 0.02 mm when initial stress, layer stress, fixture compliance and clamp order all interact in a 1.2 mm wall?
- **U3.** Could toolpath offsets change between roughing and finishing without chatter or thermal drift, given the modal shift as the wall thins?

### 5A.5 Method

Each experiment began with a hypothesis and acceptance criterion in the notebook, and four formal design reviews (HPC-DR-01 to 04) examined the work. The sequence ran: baseline; contour-method ground truth from NMRC; surrogate measurements judged against it (40 MPa); FE built one physical effect at a time; the adaptive loop and modal tests; then verification and validation batches.

| Role | Staff |
|---|---|
| Technical direction | Dr Rowan Thackeray (S01) |
| Project management | Sandra Whitlock (S11), Derek Plowright (S17), Catherine Lindqvist (S20), Naomi Ashdown (S24), Gwen Hartigan (S26) |
| Residual stress, metallurgy | Dr Priya Venkataraman (S03, lead), Dr Imogen Calloway (S12) |
| FE and data analysis | Dr Marek Zielinski (S06), Dr Alasdair Brough (S27), Yusuf Demir (S28) |
| Machining process | Neil Fothergill (S09), Peter Hallworth (S14), Martin Quayle (S30), Ruth Ansdell (S05) |
| Metrology | Helen Strudwick (S07, lead), Tomasz Brandt (S08), Jamal Rahimi (S13), Fiona Maclaren (S16), Ben Ostrowski (S19), Stuart Penhale (S23), Vikram Joshi (S25), Hannah Prewitt (S29) |
| Technicians | Liam Trevanion (S02), Callum Greaves (S04), Kieran Boateng (S10), Owen Dacre (S15), Aisha Karimi (S18), Reece Tolliver (S21), Jodie Marchetti (S22) |

NMRC supplied the contour and XRD work. Two Kestrel contract engineers covered metrology and machining.

### 5A.6 Work log

| Dates | Work | Result | Evidence |
|---|---|---|---|
| 1 to 17 Nov 2023 | Literature review, supplier enquiry, objectives | Targets fixed | HPC-LB-0101 to 0106, HPC-DR-01 |
| 20 Nov to 12 Dec 2023 | Baseline: 24 casings (12 Inconel, 12 Ti), 4 lots, probing at 4 stages | 17 of 24 first-pass (70.8%); 3 scrap (12.5%); 4 rework (16.7%); RMS circularity 0.118 mm (SD 0.041); lot means differ by up to 1.9x | HPC-LB-0107 to 0118, HPC-TR-01 (14 Dec 2023) |
| 15 Jan to 28 Feb 2024 | Contour method, 6 blanks, NMRC (contract placed 8 Jan) | Inconel peak hoop +310 MPa bore, -270 MPa mid-wall; 2.1x lot variation. Titanium peak 160 MPa | HPC-TR-02 (28 Feb 2024) |
| 21 Feb to 8 Mar 2024 | Ultrasonic acoustoelastic, 36 positions per blank, 6 blanks with ground truth plus 12 more | r-squared 0.41; RMS error 112 MPa. Fails 40 MPa criterion. Route abandoned | HPC-LB-0131 to 0149, HPC-DR-02 (11 Mar 2024) |
| 11 to 29 Mar 2024 | Slot-release deflection: 3 mm wide, 2.5 mm deep slot in discard flange; 4 angular positions per blank; 2-term Fourier regression | r-squared 0.83; RMS error 38 MPa. Passes | HPC-LB-0150 to 0171 |
| 8 Apr to 3 May 2024 | FE v1 (element deactivation, stress from slot release), 8 casings | RMS error 0.094 mm | HPC-LB-0172 to 0195, HPC-TR-03 (3 May 2024) |
| 6 May to 7 Jun 2024 | FE v2: layer stress from 42 XRD coupons at 3 wear levels. v3: fixture compliance and clamp order | Layer stress 180 to 340 MPa compressive, 0.05 to 0.09 mm deep, sign reversal at high wear. v2 0.046 mm; v3 0.026 mm (12 casings) | HPC-LB-0196 to 0236, HPC-TR-04 (7 Jun 2024), HPC-DR-03 (20 Jun 2024) |
| 24 Jun to 26 Jul 2024 | Adaptive finishing post-processor; first 8 casings | 3 of 8 chatter on passes 3 and 4; Ra above 1.6 µm | HPC-LB-0237 to 0262 |
| 17 to 30 Jul 2024 | Tap tests at 5 wall thicknesses, 2.0 to 1.2 mm; stability lobes; spindle modulation (plus or minus 8% at 0.7 Hz) | Mode 1,380 Hz at 2.0 mm to 910 Hz at 1.2 mm; stable depth of cut down 54%. 14 casings: no chatter, Ra 0.8 to 1.2 µm | HPC-LB-0263 to 0281, HPC-TR-05 (31 Jul 2024) |
| 5 to 30 Aug 2024 | Verification: 40 casings (20 each alloy), 6 lots | 34 first-pass (85.0%); 2 scrap (5.0%); 4 rework (10.0%); RMS 0.027 mm. All 6 non-conforming from 2 lots with peak hoop stress above 330 MPa, outside calibration | HPC-LB-0282 to 0313, HPC-TR-06 (2 Sep 2024) |
| 9 to 27 Sep 2024 | Recalibration: 4 more blanks by contour method; nonlinearity term added | Prediction error 0.019 mm RMS on extended set | HPC-LB-0314 to 0338, HPC-DR-04 (27 Sep 2024) |
| 30 Sep to 22 Oct 2024 | Validation: 60 casings (30 each alloy), 8 lots, 3 new | 56 first-pass (93.3%); 1 scrap (1.7%); 3 rework (5.0%); RMS 0.019 mm; Ra not more than 1.3 µm; no chatter | HPC-LB-0339 to 0372, HPC-TR-07 (25 Oct 2024) |

### 5A.7 Results

| Metric | Baseline | Verification | Validation | Target |
|---|---|---|---|---|
| First-pass conformance | 70.8% | 85.0% | 93.3% | at least 92% |
| Scrap | 12.5% | 5.0% | 1.7% | not more than 3% |
| Rework | 16.7% | 10.0% | 5.0% | n/a |
| RMS circularity | 0.118 mm | 0.027 mm | 0.019 mm | not more than 0.02 mm |
| Stress inference error | n/a | 38 MPa | 38 MPa | not more than 40 MPa |

By 25 October 2024, all three of U1 to U3 had been resolved.

### 5A.8 Why not routine

- The acoustoelastic route failed on test (r-squared 0.41).
- Models v1 and v2 missed target by 4.7x and 2.3x.
- Machined-layer stress changing sign at high tool wear is not described in the literature for this alloy.
- First adaptive trials gave chatter on 3 of 8.
- In verification, 6 of 40 were non-conforming, traced to blanks outside the calibrated envelope.

### 5A.9 Boundaries

**Start.** 1 November 2023: objectives, supplier enquiry, literature review.
**End.** 25 October 2024, on HPC-TR-07. Excluded: SOP release (4 November 2024), operator training, roll-out to other casing variants, production machining, inspection and customer qualification, sales and marketing, and routine maintenance of cell 4 outside trial shifts.

### 5A.10 Competent professionals

Three competent professionals are named: Dr Rowan Thackeray (PhD in precision manufacturing, CEng, 22 years), Dr Priya Venkataraman (PhD in materials science, residual stress, 14 years) and Dr Marek Zielinski (PhD in computational mechanics, 12 years). CVs are in section 7.
