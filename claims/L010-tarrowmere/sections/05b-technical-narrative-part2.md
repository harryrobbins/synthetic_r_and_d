### 5.9 Work log: third formulation iteration (October to November 2024)

**1 to 31 October 2024: molecular dynamics study.** To understand why the glass formers failed to protect the hydrophobic bridge, the Company built an atomistic model of the conjugate and ran simulations of the conjugate in amorphous trehalose, sucrose and trehalose-dextran mixtures, using rented GPU capacity on a cloud computing service [invoices CLD-2024-10 and CLD-2024-11]. The simulations were analysed by Dr Rhydderch and Dr Valtonen. They suggested that small sugars were excluded from the neighbourhood of the hydrophobic patch, leaving it exposed, and that a higher-molecular-weight polymer in the glass would reduce the mobility of the patch and raise the glass transition of the dried matrix. The result was a hypothesis, not a proof, and it needed testing by experiment [TBL-LB-0244 to 0262; simulation files TBL-SIM-0001 to 0014].

**4 to 22 November 2024: binary glass formulation TBL-F7.** On the strength of the simulations, the Company prepared TBL-F7 (4% trehalose, 2% dextran 40, 25 mM arginine glutamate, 20 mM histidine, 0.02% polysorbate 20). Freeze-drying microscopy at the university [invoice UW-2024-203] gave a collapse temperature of −26°C, some eight degrees higher than TBL-F5, which allowed a shelf temperature of −24°C in primary drying and reduced the primary drying time to 38 hours. Small-angle X-ray scattering on the same invoice showed a homogeneous glass with no phase separation between trehalose and dextran in the dried cake. The total cycle time fell to 64 hours with residual moisture of 1.2%. After four weeks at 40°C, TBL-F7 retained 90.6% of signal with 2.1% high-molecular-weight species.

**Vial-to-vial variability.** Although the mean performance of TBL-F7 met the target, the coefficient of variation of signal between vials in a single run was 14.2%, with a clear pattern: vials at the front of the shelf, which froze earliest, differed from those at the back. The Company recognised that this was probably a result of random ice nucleation giving different pore structures and different drying rates. It trialled a controlled-nucleation step, in which the chamber is depressurised rapidly after a hold at −5°C, on the pilot-scale freeze-dryer in three runs on 18, 20 and 22 November 2024 [TBL-LB-0281 to 0290]. The coefficient of variation fell to 6.1% with controlled nucleation. A fourth run, with a slightly lower nucleation temperature (−3°C), gave a coefficient of variation of 9.8% and showed that the effect was sensitive to the nucleation conditions, which were fixed at −5°C.

### 5.10 Work log: stability study and prediction of long-term behaviour (December 2024 to March 2025)

**2 December 2024: study start.** Three lots of TBL-F7 were manufactured on the pilot freeze-dryer using the controlled-nucleation cycle (lots TBL-F7-A, -B and -C) and placed on stability at 5°C, 25°C with 60% relative humidity, and 40°C with 75% relative humidity, with 30 vials per lot per condition per time point. The protocol [TBL-DOC-P1-004] specified testing at time zero and at 4, 8, 12, 26 and 52 weeks. Testing from 4 weeks onwards was done by an agency analytical scientist engaged for the period, working to the Company's methods under the supervision of Dr Rhydderch, to relieve pressure on the Company's own analytical capacity [invoices AGY-2024-117 and AGY-2025-009].

**30 December 2024 and 27 January 2025: 4-week and 8-week time points.** All lots met every criterion except the cake moisture measurement at 40°C, which showed a rise from 1.2% to 1.7% in lot A.

**24 February 2025: 12-week time point.** Results are summarised below.

| Condition | Mean signal retained (3 lots) | HMW species | Residual moisture |
|---|---:|---:|---:|
| 5°C | 98.1% | 1.3% | 1.2% |
| 25°C / 60% RH | 93.4% | 2.2% | 1.4% |
| 40°C / 75% RH (lots A and B) | 81.2% | 3.9% | 2.1% |

The 40°C result was lower than the Company's Arrhenius extrapolation from the 4-week and 8-week points, which had predicted about 88%. The unexpected shortfall at 40°C, while the 25°C data remained within target, was the subject of an investigation recorded at TBL-LB-0330 to 0344. The investigation found that vials stoppered with the standard chlorobutyl stopper gained mass at 40°C and 75% relative humidity over the study, consistent with moisture ingress, and that moisture content correlated with signal loss across individual vials (a coefficient of determination of 0.84). It showed that the degradation at 40°C was not purely thermal: a moisture-dependent term, which was absent at lower humidity, was driving the shortfall. A purely Arrhenius model was therefore unreliable as a predictor for this product.

**3 to 28 March 2025: stopper change and a moisture-corrected model.** The Company manufactured a fourth lot (TBL-F7-D) with a bromobutyl stopper of lower moisture-vapour transmission. At 40°C and 75% relative humidity, after four weeks, TBL-F7-D retained 94.1% of signal compared with 90.3% for lots A to C at the same point, which supports the explanation. The Company fitted a two-term kinetic model, with a thermal and a moisture term, to data from all four lots, using the statistical software and a stability modelling package [licences SW-2024-03 and SW-2024-07]. The fitted model, when used with the 25°C data to 12 weeks, predicts a signal retention of 91.5% (with a 95% prediction interval of 89.8% to 93.0%) at twelve months at 25°C and 60% relative humidity. The 26-week and 52-week points will confirm or contradict that prediction, and they fall after the end of the accounting period.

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

Formulation TBL-F7, the controlled-nucleation freeze-drying cycle and the bromobutyl stopper together form the formulation system that the Company will carry forward. The principal technical learnings were that a crystalline component should be avoided for this class of conjugate, that a binary trehalose-dextran glass raised the collapse temperature enough to allow a practical cycle, that controlled nucleation was needed for acceptable uniformity, and that accelerated stability at 40°C is not a reliable predictor for a conjugate whose degradation depends on moisture ingress, unless moisture is controlled or modelled explicitly.

### 5.12 Project boundaries

**Start.** The project began on 1 April 2024 with the baseline characterisation in section 5.7. Work on the conjugate itself and on the assay's analytical sensitivity, which preceded it, is not claimed.

**End or continuation.** The project is continuing at the end of the period. The 26-week and 52-week stability points, and any refinement of the stopper and cycle that they may require, will be carried out in the next period.

**Excluded activities.** The following activities, carried out during the period, were not part of the project and no cost has been included for them: routine production of catalogue conjugates and reagents; customer assay-transfer projects; clinical performance evaluation and sample collection for the assay; preparation of regulatory documentation for the in-vitro diagnostic device, including technical file and instructions for use; production scale-up for commercial supply; and sales and marketing support for the reagent.

### 5.13 Competent professional statement

Dr Ingrid Valtonen directed the project. She holds a doctorate in protein biochemistry from the University of Calderbridge and has fourteen years' experience of protein formulation and lyophilisation, including six years in the formulation group of a diagnostic reagent manufacturer. She set the acceptance criteria and the experimental plan, reviewed all results, and is satisfied that the advance sought was not readily deducible by a competent professional in the field. In her professional judgment, based on her knowledge of the literature and of commercial practice, the uncertainties described in section 5.5 were genuine, were not resolvable from published sources, and required the experimental programme described in this report to resolve them. Her curriculum vitae is in section 07.

### 5.14 Systematic approach and records

The work was done in accordance with a written protocol, with predefined acceptance criteria, recorded hypotheses and monthly review. The records that support this report are: laboratory notebooks TBL-LB-0101 to TBL-LB-0344; designed-experiment file TBL-DOE-0001; simulation files TBL-SIM-0001 to TBL-SIM-0014; stability protocol TBL-DOC-P1-004 and results files TBL-STB-0001 to TBL-STB-0040; third-party reports from the University of Penmarsh; and monthly project review minutes. An index is in section 07.
