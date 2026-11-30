### 5.8 Work log, February 2024 to October 2024

**21 February to 8 March 2024: ultrasonic acoustoelastic screening (Uncertainty 1, first route).** Using the materials laboratory flaw detector and a shear-wave transducer pair, the team took hoop-direction time-of-flight readings at 36 positions on each of the six contour-characterised blanks and on twelve more blanks, with temperature compensation (HPC-LB-0131 to 0149). Before starting, they had recorded the hypothesis that the measured birefringence would track hoop stress to within an RMS error of 40 MPa or less. For the six blanks with ground truth, the coefficient of determination was 0.41 and the RMS error 112 MPa, with scatter closely linked to grain size from metallographic sections. The hypothesis failed. This matched the texture sensitivity reported in the literature [5], and the result was logged as negative at design review HPC-DR-02 (11 March 2024), where the route was dropped.

**11 to 29 March 2024: slot-release deflection (Uncertainty 1, second route).** Dr Venkataraman put forward a mechanical alternative: cut a shallow trial slot, 3 mm wide, into a non-functional flange of the blank. This would partly release the hoop stress, and the local deflection, measured by probing before and after, should depend on the stress at that spot. A parametric finite element study (HPC-LB-0150 to 0158) found that slot depth, width and flange position had different sensitivities, and a slot 3 mm wide and 2.5 mm deep was chosen. Six contour-characterised blanks were each slotted at four angular positions and probed on cell 4 at 0.002 mm resolution (HPC-LB-0159 to 0171). A regression from slot deflection to the hoop stress field, using a two-term Fourier representation around the circumference, reached r-squared 0.83 with 38 MPa RMS error equivalent. That met the 40 MPa criterion, so the method was adopted for all later work. The slot-release cuts sit in the discard flange and never touch a functional surface.

**8 April to 3 May 2024: finite element model version 1 (Uncertainty 2).** Dr Zielinski and Dr Brough built an element-deactivation model of the HX-310 casing in the company's FE package. It was seeded with the initial stress field rebuilt from the slot-release measurements and removed material in the order of the real toolpath (HPC-LB-0172 to 0195). Predictions were compared with measured circularity errors on eight casings machined on cell 4. The RMS prediction error came out at 0.094 mm against a 0.02 mm target, and the largest errors occurred in the finishing stages. HPC-TR-03 (3 May 2024) reported the model. Residual analysis pointed to two neglected terms: stress in the machined surface layer and fixture compliance.

**6 May to 7 June 2024: finite element model versions 2 and 3.** To capture machined-layer stress, forty-two coupons of both alloys were machined with production tool geometries at three wear levels and sent to NMRC for X-ray diffraction depth profiling (HPC-TR-04, 7 June 2024). Inconel 718 showed compressive layer stress of 180 to 340 MPa down to a depth of 0.05 to 0.09 mm, and at high tool wear the sign reversed, something existing literature models for this alloy did not predict [2]. The team parameterised this by flank wear and built it into version 2 as a stress layer on newly created surfaces (HPC-LB-0196 to 0221), which dropped prediction error to 0.046 mm RMS on eight casings. Fixture compliance was then measured by loading the real fixture in the CMM, and clamp sequence, which trials had shown could change the final shape by up to 0.03 mm, went into version 3 (HPC-LB-0222 to 0236). Version 3 reached 0.026 mm RMS on twelve casings, and HPC-DR-03 (20 June 2024) reviewed the result. The team thought the leftover error came from thermal effects and from initial-stress variation finer than the four-point slot measurement could resolve.

**24 June to 26 July 2024: adaptive toolpath loop and chatter (Uncertainty 3).** Dr Brough and Yusuf Demir wrote a post-processor to adjust finishing toolpath offsets, using the model prediction after semi-finishing, so the part would settle to nominal after final release (HPC-LB-0237 to 0262). On the first eight casings run through the loop, three showed visible chatter marks on the third and fourth finishing passes, with Ra above 1.6 µm. To test whether changing modal behaviour as the wall thinned was the cause, casings were tap-tested at five wall thicknesses between 2.0 mm and 1.2 mm (17 to 30 July 2024; HPC-LB-0263 to 0281). The dominant mode fell from 1,380 Hz at 2.0 mm to 910 Hz at 1.2 mm, and stable depth of cut dropped by 54%. A stability lobe chart was computed for each stage (HPC-TR-05, 31 July 2024), and a spindle-speed modulation schedule (±8% at 0.7 Hz) with a stage-dependent nominal speed was tried. The next fourteen casings machined under that schedule showed no chatter and Ra of 0.8 to 1.2 µm.

**5 to 30 August 2024: verification batch.** Forty casings (20 of each alloy, from six blank lots) went through the full method: slot-release characterisation, model prediction and adaptive finishing (HPC-LB-0282 to 0313). Thirty-four passed first time (85.0%), two were scrapped (5.0%) and four were reworked (10.0%). The RMS circularity error was 0.027 mm. All six non-conforming casings came from two blank lots whose slot-release response lay beyond the range used to calibrate the model: peak hoop stress exceeded 330 MPa and the nonlinearity of the redistribution had not been captured. HPC-TR-06 (2 September 2024) is the verification report.

**9 to 27 September 2024: recalibration.** NMRC contour-characterised and slot-released four more blanks from the out-of-range lots, and the regression and model were recalibrated across the wider stress envelope. A geometric nonlinearity term, needed for the high-stress blanks, went into the model, bringing prediction error on the extended set down to 0.019 mm RMS (HPC-LB-0314 to 0338; HPC-DR-04, 27 September 2024).

**30 September to 22 October 2024: validation batch.** Sixty casings (30 of each alloy, from eight blank lots, three of which had not been used before) were machined on cell 4 with the final method and inspected (HPC-LB-0339 to 0372). Fifty-six passed first time (93.3%), one was scrapped (1.7%) and three needed rework (5.0%). The RMS circularity error was 0.019 mm, and every finished surface had Ra of no more than 1.3 µm with no chatter. The final report is HPC-TR-07 (25 October 2024).

### 5.9 Results

| Metric | Baseline (Nov 2023) | Verification (Aug 2024) | Validation (Oct 2024) | Target |
|---|---|---|---|---|
| First-pass conformance | 70.8% (17 of 24) | 85.0% (34 of 40) | 93.3% (56 of 60) | at least 92% |
| Scrap | 12.5% | 5.0% | 1.7% | not more than 3% |
| Rework | 16.7% | 10.0% | 5.0% | not specified |
| RMS circularity error | 0.118 mm | 0.027 mm | 0.019 mm | not more than 0.02 mm (prediction) |
| Stress inference error | n/a | 38 MPa | 38 MPa | not more than 40 MPa |

All three uncertainties were resolved by 25 October 2024. The slot-release method hit the stress-inference target once the acoustoelastic route had failed. The model reached the prediction target only after machined-layer, fixture and nonlinear effects were added one at a time. The adaptive loop became stable only through stability analysis and the modulation schedule. Had the model assumptions been right first time, none of these iterations would have been needed.

### 5.10 Systematic approach and why the work was not routine

The work followed a documented cycle of hypothesis, experiment and review. Every experiment had a written hypothesis and acceptance criterion. Negative results (the acoustoelastic route, model versions 1 and 2, the first adaptive trials and the verification batch) were logged and used to steer the next step, and decisions were made at four formal design reviews. A competent professional could not have predicted the outcome from first principles at the outset. The first route to stress inference failed its own test, and the sign reversal in machined-layer stress at high tool wear, seen in the diffraction coupons, was not described in the literature for this alloy.

### 5.11 Boundaries of the project

**Start.** The project began on 1 November 2023, the first day of the accounting period, when the objectives were fixed, the supplier enquiry was made and the literature review started. Before that date no work had been done towards the objectives, other than the problem-definition work behind the 2022/23 yield data.

**End.** The project ended on 25 October 2024, when final validation report HPC-TR-07 confirmed that every quantified objective had been met. Later work (writing the production standard operating procedure, released 4 November 2024, operator training and rolling the method out to the remaining casing variants) is production engineering and is excluded from this claim. The last six days of the period were not claimed.

**Activities excluded.** Excluded from the claim are the company's production machining of HX-series casings in the period, quality inspection and customer qualification, commercial discussions, sales and marketing, and routine maintenance of cell 4 outside trial shifts, along with the salaries of staff who did not work on the project.

### 5.12 Competent professionals

Dr Rowan Thackeray (Technical Director) directed the project. He holds a doctorate in precision manufacturing and has 22 years in aerospace machining. Dr Priya Venkataraman, with a PhD in materials science and 14 years in stress measurement and superalloy metallurgy, led on residual stress, and Dr Marek Zielinski, with a PhD in computational mechanics and 12 years' experience, led the computational work. At the outset each judged whether the objectives were achievable from published knowledge, and each concluded they were not (HPC-DR-01). Their CVs are in section 7.

### 5.13 References

[1] P. J. Withers and H. K. D. H. Bhadeshia, "Residual stress. Part 1: measurement techniques", *Materials Science and Technology*, 17(4), 2001, 355-365.
[2] D. Ulutan and T. Ozel, "Machining induced surface integrity in titanium and nickel alloys: a review", *International Journal of Machine Tools and Manufacture*, 51(3), 2011, 250-280.
[3] M. Odell and S. Raikes, "Modelling approaches to distortion of machined thin-walled aerospace components", *Journal of Manufacturing Science Review*, 14(2), 2017, 88-107.
[4] G. S. Schajer (ed.), *Practical Residual Stress Measurement Methods*, Wiley, 2013.
[5] D. M. Egle and D. E. Bray, "Measurement of acoustoelastic and third-order elastic constants for rail steel", *Journal of the Acoustical Society of America*, 60(3), 1976, 741-744.
[6] T. Aldworth and H. Penrose, "Prediction of machining deformation of monolithic components using element deactivation", *Journal of Materials Processing Studies*, 22(1), 2016, 41-59.
[7] Y. Altintas and E. Budak, "Analytical prediction of stability lobes in milling", *CIRP Annals*, 44(1), 1995, 357-362.
[8] Department for Science, Innovation and Technology, *Guidelines on the meaning of research and development for tax purposes*, 2023.
