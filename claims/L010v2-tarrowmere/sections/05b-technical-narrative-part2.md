### 5.9 Work log: third formulation iteration (October to November 2024)

**1 to 31 October 2024: molecular dynamics study.** To find out why the glass formers were failing to protect the hydrophobic bridge, the Company built an atomistic model of the conjugate and simulated it in amorphous trehalose, sucrose and trehalose-dextran mixtures, using rented GPU capacity from a cloud computing service [invoices CLD-2024-10 and CLD-2024-11]. Dr Rhydderch and Dr Valtonen analysed the simulations. They indicated that small sugars were kept away from the hydrophobic patch, leaving it exposed, and that a higher-molecular-weight polymer in the glass would slow the patch's movement and raise the glass transition of the dried matrix. This was a hypothesis rather than a proof and needed experimental testing [TBL-LB-0244 to 0262; simulation files TBL-SIM-0001 to 0014].

**4 to 22 November 2024: binary glass formulation TBL-F7.** Building on the simulations, the Company prepared TBL-F7 (4% trehalose, 2% dextran 40, 25 mM arginine glutamate, 20 mM histidine, 0.02% polysorbate 20). Freeze-drying microscopy at the university [invoice UW-2024-203] gave a collapse temperature of −26°C, about eight degrees above TBL-F5. That allowed a shelf temperature of −24°C in primary drying and cut primary drying time to 38 hours. Small-angle X-ray scattering on the same invoice showed a homogeneous glass with no phase separation between trehalose and dextran in the dried cake. Total cycle time fell to 64 hours, with residual moisture of 1.2%. After four weeks at 40°C, TBL-F7 kept 90.6% of signal, with 2.1% high-molecular-weight species.

**Vial-to-vial variability.** Although the mean performance of TBL-F7 met the target, the coefficient of variation of signal between vials in a single run was 14.2%, with a clear pattern: vials at the front of the shelf, which froze first, differed from those at the back. The Company judged this most likely to come from random ice nucleation giving different pore structures and drying rates. It tried a controlled-nucleation step, in which the chamber is rapidly depressurised after a hold at −5°C, on the pilot-scale freeze-dryer in three runs on 18, 20 and 22 November 2024 [TBL-LB-0281 to 0290]. With controlled nucleation the coefficient of variation fell to 6.1%. A fourth run at a slightly lower nucleation temperature (−3°C) gave 9.8%, which showed the effect was sensitive to nucleation conditions, fixed at −5°C.

### 5.10 Work log: stability study and prediction of long-term behaviour (December 2024 to March 2025)

**2 December 2024: study start.** Three lots of TBL-F7 were made on the pilot freeze-dryer with the controlled-nucleation cycle (lots TBL-F7-A, -B and -C) and put on stability at 5°C, at 25°C with 60% relative humidity, and at 40°C with 75% relative humidity, with 30 vials per lot, per condition, per time point. The protocol [TBL-DOC-P1-004] called for testing at time zero and at 4, 8, 12, 26 and 52 weeks. From week 4 onwards, testing was done by an agency analytical scientist engaged for the period, working to the Company's methods under Dr Rhydderch's supervision, to ease the load on the Company's own analytical capacity [invoices AGY-2024-117 and AGY-2025-009].

**30 December 2024 and 27 January 2025: 4-week and 8-week time points.** Every lot met every criterion except the cake moisture at 40°C, which rose from 1.2% to 1.7% in lot A.

**24 February 2025: 12-week time point.** Results are summarised below.

| Condition | Mean signal retained (3 lots) | HMW species | Residual moisture |
|---|---:|---:|---:|
| 5°C | 98.1% | 1.3% | 1.2% |
| 25°C / 60% RH | 93.4% | 2.2% | 1.4% |
| 40°C / 75% RH (lots A and B) | 81.2% | 3.9% | 2.1% |

The 40°C result came in below the Company's Arrhenius extrapolation from the 4-week and 8-week points, which had forecast about 88%. This unexpected shortfall at 40°C, while the 25°C data stayed within target, was investigated and logged at TBL-LB-0330 to 0344. The investigation found that vials stoppered with the standard chlorobutyl stopper gained mass at 40°C and 75% relative humidity over the study, consistent with moisture ingress, and that moisture content tracked signal loss across individual vials (a coefficient of determination of 0.84). The degradation at 40°C was therefore not purely thermal: a moisture-dependent term, absent at lower humidity, was driving the shortfall. A purely Arrhenius model was consequently unreliable as a predictor for this product.

**3 to 28 March 2025: stopper change and a moisture-corrected model.** The Company made a fourth lot (TBL-F7-D) with a bromobutyl stopper of lower moisture-vapour transmission. At 40°C and 75% relative humidity, after four weeks, TBL-F7-D kept 94.1% of signal, against 90.3% for lots A to C at the same point, which supports the explanation. Using statistical software and a stability modelling package [licences SW-2024-03 and SW-2024-07], the Company fitted a two-term kinetic model, with a thermal term and a moisture term, to data from all four lots. Applied to the 25°C data up to 12 weeks, the fitted model predicts a signal retention of 91.5% (95% prediction interval 89.8% to 93.0%) at twelve months at 25°C and 60% relative humidity. The 26-week and 52-week points will confirm or contradict that prediction, and both fall after the end of the accounting period.

### 5.11 Outcomes at the end of the period

By 31 March 2025 the project had achieved the following against the acceptance criteria.

| Criterion | Target | Result at 31 March 2025 |
|---|---|---|
| Signal at 12 months at 25°C / 60% RH | at least 90% | 93.4% at 12 weeks; 91.5% predicted at 12 months (real-time continuing) |
| Signal at 12 weeks at 40°C / 75% RH | at least 85% | 81.2% (chlorobutyl stopper); 89.2% projected for bromobutyl stopper, confirmed at 4 weeks only |
| HMW species | no more than 3% | 2.2% at 25°C |
| Residual moisture | no more than 1.5% | 1.2% to 1.4% |
| Vial-to-vial CV | below 8% | 6.1% with controlled nucleation |
| Reconstitution time | under 60 seconds | 34 seconds mean |
| Cycle time | under 72 hours | 64 hours |

TBL-F7, the controlled-nucleation freeze-drying cycle and the bromobutyl stopper together make up the formulation system the Company will carry forward. The main technical lessons were that a crystalline component should be avoided for this class of conjugate, that a binary trehalose-dextran glass raised the collapse temperature enough to allow a practical cycle, that controlled nucleation was needed for acceptable uniformity, and that accelerated stability at 40°C is not a reliable predictor for a conjugate whose degradation depends on moisture ingress, unless moisture is controlled or modelled explicitly.

### 5.12 Project boundaries

**Start.** The project began on 1 April 2024 with the baseline characterisation in section 5.7. Work on the conjugate itself and on the assay's analytical sensitivity, which came before it, is not claimed.

**End or continuation.** The project is still going at the end of the period. The 26-week and 52-week stability points, and any refinement of the stopper and cycle they call for, will be done in the next period.

**Excluded activities.** The following activities were carried out during the period but were not part of the project, and no cost has been included for them: routine production of catalogue conjugates and reagents; customer assay-transfer projects; clinical performance evaluation and sample collection for the assay; preparation of regulatory documentation for the in-vitro diagnostic device, including the technical file and instructions for use; production scale-up for commercial supply; and sales and marketing support for the reagent.

### 5.13 Competent professional statement

Dr Ingrid Valtonen directed the project. She holds a doctorate in protein biochemistry from the University of Calderbridge and has fourteen years' experience in protein formulation and lyophilisation, including six years in the formulation group of a diagnostic reagent manufacturer. She set the acceptance criteria and the experimental plan, reviewed all results, and is satisfied that the advance sought could not readily have been deduced by a competent professional in the field. In her professional judgment, drawn from her knowledge of the literature and of commercial practice, the uncertainties described in section 5.5 were genuine, could not be resolved from published sources, and called for the experimental programme set out in this report. Her curriculum vitae is in section 07.

### 5.14 Systematic approach and records

The work followed a written protocol, with predefined acceptance criteria, recorded hypotheses and monthly review. The records supporting this report are: laboratory notebooks TBL-LB-0101 to TBL-LB-0344; designed-experiment file TBL-DOE-0001; simulation files TBL-SIM-0001 to TBL-SIM-0014; stability protocol TBL-DOC-P1-004 and results files TBL-STB-0001 to TBL-STB-0040; third-party reports from the University of Penmarsh; and monthly project review minutes. An index appears in section 07.
