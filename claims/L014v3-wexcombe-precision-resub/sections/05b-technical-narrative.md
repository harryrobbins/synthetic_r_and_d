### Project 3: OOA-VOID (TPL-P3) – Low-void out-of-autoclave cure of curved carbon-epoxy panels

**Field:** Materials science. **Competent professional:** Dr Priya Valsden. **Dates of R&D:** 4 September 2023 to 26 April 2024.

#### 5.3.1 The challenge and the baseline

The customer needed doubly curved carbon-epoxy panels, 400 × 300 mm and 3 mm thick, with a 250 mm radius and ply drops, held to under 1% void content, and it would not pay for an autoclave cure. The company does not own an autoclave.

Autoclave cure normally gives sub-1% voids. Out-of-autoclave prepregs are rated at 1–2% on flat laminates under vacuum only. On this geometry the maker's recommended cycle averaged 3.1% voids across three initial panels (TPL-LB-0501 to 0510). Published resin-flow and cure-kinetics models have been validated mostly on flat or thin laminates (TPL-RPT-P3-01), and none predicts gel time and voids in thick curved parts cured under vacuum alone. The out-of-life prepreg used in the trials was supplied free by the customer, so its cost is not claimed.

#### 5.3.2 The advance sought

A cure cycle and bagging arrangement giving mean void content below 1% (maximum 1.5%) on the customer's panel under vacuum only, along with a cure-kinetics and viscosity model that predicts gel time to within 5 minutes, so that cycles can be adapted to new geometries without exhaustive trials.

#### 5.3.3 Technical uncertainties

Three questions were open. Could a staged cycle, a low-temperature debulk dwell followed by a slower ramp, remove entrapped air and volatiles before gelation through 3 mm? Could a breather and edge-dam arrangement keep gas paths open where the prepreg bridges in the curved region? Would a model built from bench calorimetry and rheometry predict gel time on the part to ±5 minutes? It was also uncertain whether the target could be achieved within the time and budget of the programme.

#### 5.3.4 Work log

| Date | Work | Evidence |
|---|---|---|
| 4 September 2023 | Project record opened; initial panels made and sectioned (void 3.1%) | TPL-LB-0501 to 0510 |
| 4 September to 27 October 2023 | Isothermal and dynamic calorimetry at five temperatures; rheometer viscosity curves at four ramp rates; kinetic parameters fitted | TPL-LB-0511 to 0540, TPL-DAT-P3-001 |
| 30 October to 30 November 2023 | Simulation of candidate cycles, predicting that at least 2.5 hours at 80 °C would keep viscosity low enough for air removal until gelation | TPL-LB-0541 to 0556 |
| 6 November to 15 December 2023 | Trials 1 to 8 with staged cycles; micro-CT at Northmere University; voids fell from 3.1% to 1.6% with a 3-hour 80 °C dwell and 0.5 °C/min ramp | TPL-LB-0557 to 0598, TPL-DAT-P3-002 |
| 8 January to 23 February 2024 | Trials 9 to 11 on breather layouts; CT images showed gas channels crushed in the curved region and voids clustered at ply drops; gel time error 11 minutes, so the model was refitted with a different cure-rate dependence on conversion | TPL-LB-0599 to 0634 |
| 5 March to 12 April 2024 | Revised layout with edge breather and a pin-prick pattern at ply drops; gel time error down to 6 minutes on average | TPL-LB-0635 to 0667 |
| 15 to 26 April 2024 | Five confirmation panels scanned: mean void 0.7%, maximum 0.9%; report signed | TPL-LB-0668 to 0682, TPL-RPT-P3-02 |

#### 5.3.5 Outcome

A 3-hour 80 °C dwell at 0.5 °C/min, combined with an edge breather and a pin-prick layout, produced a mean void content of 0.7% (maximum 0.9%) across five confirmation panels. Average gel-time error is 6 minutes against the 5-minute target, so the model is used as a guide, and each new geometry receives its own confirmation panel.

#### 5.3.6 Boundaries

Work spanned 4 September 2023 to 26 April 2024, when the report was signed. Production panels, production prepreg and the capital cost of the oven, calorimeter and rheometer are excluded.

#### 5.3.7 Competent professional

Dr Valsden ran the project, designed the characterisation work, read the CT images and fitted the model.

### Project 4: FIX-COMP (TPL-P4) – Residual-stress-based distortion compensation for thin aluminium plate parts

**Field:** Mechanical engineering. **Competent professional:** Dr Martin Ashgrove. **Dates of R&D:** 11 September 2023 to 17 May 2024.

#### 5.4.1 The challenge and the baseline

A scientific instrumentation customer needed thin pocketed panels, 600 × 300 × 6 mm, in 7075-T7351, held to 0.10 mm flatness.

Stretching relieves some stress in this plate temper but leaves residual stress behind. As one side is cut away, that stress redistributes and the part distorts. The existing practice (rough, release, re-fixture, finish) left flatness errors of 0.4–0.9 mm, about three set-ups per part and around 20% scrap. The customer rejected thermal stress relief, because it alters the temper.

Published work on contour-method and finite element prediction of machining distortion (TPL-RPT-P4-01) mainly covers large aerospace forgings and billets. For small-batch parts with no supplier stress data and only limited measurements, no practice was found.

#### 5.4.2 The advance sought

A method for each plate lot: (1) incremental hole drilling at nine points to measure residual stress; (2) a calibrated finite element prediction of distortion including material removal; and (3) compensation through toolpath offsets and clamping settings. The target is flatness of 0.10 mm or better with no intermediate stress relief.

#### 5.4.3 Technical uncertainties

- Whether torque-controlled clamps would be repeatable enough to serve as a compensation variable.
- Whether toolpath compensation would hold without the cutting itself introducing new stresses.
- Whether the model could predict flatness within 0.05 mm of measured values.
- Whether nine hole-drilling points could characterise the stress field well enough to predict distortion.

It was also uncertain whether the whole method could be delivered within the time and budget available.

#### 5.4.4 Work log

| Date | Work | Evidence |
|---|---|---|
| 11 September 2023 | Project record opened; eight plates from two lots received | TPL-LB-0701 |
| 18 September to 24 November 2023 | Hole-drilling at nine points on each of eight plates, then machining and CMM flatness measurement; stress differed by up to 40% between plates of the same lot, beyond the assumption of a lot-average state | TPL-LB-0702 to 0745, TPL-DAT-P4-001 |
| 27 November to 8 December 2023 | First FE model with a lot-average stress field; average prediction error 0.21 mm | TPL-LB-0746 to 0759 |
| 11 December 2023 to 9 February 2024 | Model recalibrated with plate-specific stress data interpolated from the nine points and element deactivation matched to the actual toolpath; error below 0.06 mm on 14 of 16 validation plates; batch FE runs on rented cloud compute (invoice SCC-0112) | TPL-LB-0760 to 0811, TPL-DAT-P4-002 |
| 19 February to 27 March 2024 | Compensation trials on six parts with toolpath offsets from predicted distortion; flatness improved to 0.15–0.20 mm; remaining error traced to clamp force variation, with torque-controlled clamps repeatable to ±8% | TPL-LB-0812 to 0836 |
| 2 April to 17 May 2024 | Clamp sequence and torque written into the work instruction; 12 compensated parts machined: mean flatness 0.08 mm, maximum 0.12 mm, within target on 10 of 12; report signed | TPL-LB-0837 to 0866, TPL-RPT-P4-02 |

#### 5.4.5 Outcome

The combined approach of nine-point hole drilling, plate-specific FE modelling, and compensated toolpaths and clamping gave a mean flatness of 0.08 mm and met the 0.10 mm target on 10 of 12 parts. Prediction error stayed below 0.06 mm on 14 of 16 validation plates, just above the 0.05 mm target.

#### 5.4.6 Boundaries

R&D began on 11 September 2023 and ended on 17 May 2024. Production plate and machining of customer parts after the report was signed are excluded.

#### 5.4.7 Competent professional

Dr Ashgrove directed the project and set the measurement plan. He reviewed the FE results with Dr Valsden, who carried out the hole-drilling measurements.

### 5.5 Summary

Across the four projects, the company aimed for results that neither its own practice nor the published literature or suppliers could provide. At the outset, a competent professional judged that the outcome could not be known in advance. The project records, notebooks and data indexed in section 7 show how each uncertainty was settled. Routine production, customer samples and rework are excluded.
