### Project 3: OOA-VOID (TPL-P3) – Low-void out-of-autoclave cure of curved carbon-epoxy panels

**Field:** Materials science. **Competent professional:** Dr Priya Valsden. **Dates of R&D:** 4 September 2023 to 26 April 2024.

#### 5.3.1 Background and baseline

1. A motorsport customer required doubly curved carbon-epoxy panels (400 × 300 mm, 3 mm thick, 250 mm radius, with ply drops) with void content below 1%, to be made without the cost of autoclave cure. The company has no autoclave.
2. Out-of-autoclave prepregs are reported by their manufacturers to give 1–2% voids on flat laminates under vacuum only. Autoclave cure normally gives below 1%.
3. On the customer's geometry the manufacturer's recommended cure cycle gave a mean void content of 3.1% in three initial panels (TPL-LB-0501 to 0510), measured on sections.
4. A review of the published work on resin flow and cure kinetics (TPL-RPT-P3-01) found models validated mainly on flat or thin laminates; we found no data on prediction of gel time and void behaviour for thick doubly curved parts under vacuum only.
5. The prepreg for the trials was out-of-life material supplied free of charge by the customer for test purposes; its cost is not claimed.

#### 5.3.2 Advance sought

A cure cycle and bagging arrangement that gives mean void content below 1% (maximum 1.5%) on the customer's panel under vacuum only, and a cure-kinetics and viscosity model that predicts gel time to within 5 minutes so that the cycle can be adapted to other geometries without exhaustive trials.

#### 5.3.3 Technical uncertainties

1. Whether a staged cycle (low-temperature debulk dwell followed by a slower ramp) could remove entrapped air and volatiles before gelation through a 3 mm thickness.
2. Whether a breather and edge-dam arrangement could keep gas pathways open where the prepreg bridges in the curved region.
3. Whether a kinetics and viscosity model built from bench calorimetry and rheometry would predict gel time on the part to ±5 minutes.

#### 5.3.4 Work carried out

| Date | Work | Evidence |
|---|---|---|
| 4 September 2023 | Project record opened; initial panels made and sectioned (void 3.1%). | TPL-LB-0501 to 0510 |
| 4 September to 27 October 2023 | Calorimetry (isothermal and dynamic) at five temperatures; rheometer viscosity curves at four ramp rates. Kinetic parameters fitted. | TPL-LB-0511 to 0540, TPL-DAT-P3-001 |
| 1 October 2023 | Cure-kinetics simulation module licensed for three months. | TPL-INV-SW-01 |
| 30 October to 30 November 2023 | Simulation of candidate cycles. Predicted that a dwell of at least 2.5 hours at 80 °C would keep viscosity below the level needed for air removal until gelation. | TPL-LB-0541 to 0556 |
| 6 November to 15 December 2023 | Trials 1 to 8 with staged cycles; panels scanned by micro-CT at Northmere University (invoice 0391). Void content: 3.1% falling to 1.6% with a 3-hour dwell at 80 °C and a 0.5 °C/min ramp. | TPL-LB-0557 to 0598, TPL-DAT-P3-002 |
| 8 January to 23 February 2024 | Trials 9 to 11 on altered breather layouts. Gas channels were found to be crushed in the curved region in CT images; voids clustered at the ply drops. Gel time prediction error 11 minutes; model refitted with a different cure-rate dependence on conversion. | TPL-LB-0599 to 0634 |
| 5 March to 12 April 2024 | Revised breather and dam layout (edge breather plus a through-thickness pin-prick pattern at ply drops). Gel time error reduced to 6 minutes on average. | TPL-LB-0635 to 0667 |
| 15 to 26 April 2024 | Five confirmation panels scanned (invoice 0447). Mean void 0.7%, maximum 0.9%. Report signed. | TPL-LB-0668 to 0682, TPL-RPT-P3-02 |

#### 5.3.5 Outcome

1. A 3-hour 80 °C dwell, 0.5 °C/min ramp, edge breather and pin-prick layout gave mean void content of 0.7% (maximum 0.9%) on five confirmation panels.
2. The model predicted gel time to within 6 minutes on average, against a target of 5 minutes. It is used by the company as a guide, with a confirmation panel for each new geometry.

#### 5.3.6 Boundaries

R&D started on 4 September 2023 and ended on 26 April 2024 when the report was signed. Production of panels for sale, and the cost of prepreg used in production, are excluded. The capital cost of the oven, calorimeter and rheometer is excluded.

#### 5.3.7 Competent professional

Dr Valsden led the project. She designed the characterisation programme, interpreted the CT images and fitted the model.

### Project 4: FIX-COMP (TPL-P4) – Residual-stress-based distortion compensation for thin aluminium plate parts

**Field:** Mechanical engineering. **Competent professional:** Dr Martin Ashgrove. **Dates of R&D:** 11 September 2023 to 17 May 2024.

#### 5.4.1 Background and baseline

1. A customer in scientific instrumentation required thin pocketed panels (600 × 300 × 6 mm) in 7075-T7351 with flatness of 0.10 mm.
2. Plate in this temper is stress-relieved by stretching, which reduces but does not remove residual stress. When material is removed from one side, the remaining stress redistributes and the part distorts.
3. The company's existing practice (rough, release, re-fixture, finish) gave 0.4–0.9 mm flatness error with an average of three set-ups per part and about 20% scrap. Intermediate thermal stress relief was not acceptable to the customer as it changes the temper.
4. A review of the literature (TPL-RPT-P4-01) found that contour-method and FE prediction of machining distortion has been demonstrated mainly on large aerospace forgings and billets. We found no published practice for small-batch parts where the supplier gives no stress data and measurements must be limited in number.

#### 5.4.2 Advance sought

A method for each plate lot that (1) measures residual stress by incremental hole drilling at nine points, (2) predicts distortion with a calibrated finite element model including material removal, and (3) compensates through toolpath offsets and clamping settings, to give flatness of 0.10 mm or better without intermediate stress relief.

#### 5.4.3 Technical uncertainties

1. Whether nine hole-drilling points were enough to characterise the stress field for prediction of distortion.
2. Whether the model could predict final flatness within 0.05 mm of the measured value.
3. Whether compensation by toolpath offset would hold without the cutting introducing new stresses.
4. Whether clamping force set by torque-controlled clamps would be repeatable enough to use as a compensation variable.

#### 5.4.4 Work carried out

| Date | Work | Evidence |
|---|---|---|
| 11 September 2023 | Project record opened; eight plates from two lots received. | TPL-LB-0701 |
| 18 September to 24 November 2023 | Hole-drilling measurements at nine points on each of eight plates; plates then machined and flatness measured by CMM. Stress varied between plates in the same lot by up to 40%, exceeding the assumption of one lot-average stress state. | TPL-LB-0702 to 0745, TPL-DAT-P4-001 |
| 27 November to 8 December 2023 | First FE model with a lot-average stress field. Prediction error 0.21 mm average. | TPL-LB-0746 to 0759 |
| 11 December 2023 to 9 February 2024 | Model recalibrated using plate-specific stress data interpolated from the nine points; element-deactivation sequence matched to the actual toolpath. Prediction error below 0.06 mm on 14 of 16 validation plates. FE runs were made on rented cloud compute (invoice SCC-0112). | TPL-LB-0760 to 0811, TPL-DAT-P4-002 |
| 19 February to 27 March 2024 | Compensation trials on six parts: toolpath offsets derived from the predicted distortion. Flatness improved to 0.15–0.20 mm. Residual error traced to variation in clamping force; torque-controlled clamps repeatable to ±8%. | TPL-LB-0812 to 0836 |
| 2 April to 17 May 2024 | Clamp sequence and torque specified in the work instruction; 12 compensated parts machined. Mean flatness 0.08 mm, maximum 0.12 mm, within target on 10 of 12. Report signed. | TPL-LB-0837 to 0866, TPL-RPT-P4-02 |

#### 5.4.5 Outcome

1. A method combining nine-point hole drilling, a plate-specific FE model and compensated toolpaths and clamping gave a mean flatness of 0.08 mm and held 0.10 mm on 10 of 12 parts.
2. Model prediction error was below 0.06 mm on 14 of 16 validation plates, slightly above the 0.05 mm target.

#### 5.4.6 Boundaries

R&D started on 11 September 2023 and ended on 17 May 2024. The cost of production plate and machining of customer parts after the report was signed are excluded.

#### 5.4.7 Competent professional

Dr Ashgrove directed the project, specified the measurement plan and reviewed the FE results with Dr Valsden, who carried out the hole-drilling measurements.

### 5.5 General statement

The work in each project went beyond the company's existing practice and beyond what was available in the published literature or from suppliers, for the reasons given. In each case a competent professional with the relevant qualifications judged at the start that the result could not be known in advance, and the project records, notebooks and data referred to in this section document how the uncertainties were resolved. Work that was routine, including setting up production runs, customer samples and reworking, has been excluded.
