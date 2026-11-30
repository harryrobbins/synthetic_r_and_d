## 5. Technical Narrative

### 5.1 Introduction

1. This section covers the two projects, taking TMS-P1 first and then TMS-P2. For each project it sets out the baseline, the advance sought, the uncertainties, the work carried out in date order, the outcome and the project boundaries.
2. The standard applied is that in the DSIT Guidelines on the meaning of R&D for tax purposes. An advance in science or technology is sought where the knowledge or capability of the field is extended, not merely the company's own. An uncertainty exists where a competent professional working in the field could not readily deduce whether, or how, the advance could be achieved.
3. The two projects ran side by side for the whole period and share a common test and validation team. Costs were attributed to each project through Jira time codes (section 6).
4. The competent professionals are named in section 3.5. Evidence references use the prefixes explained in section 4.8.

### 5.2 Project TMS-P1 "VOLTAMESH"

#### 5.2.1 Objective

1. The aim is a battery management function for a 96-cell-series, 400 V pack that (a) estimates cell-level state of charge and core temperature from sparse sensing, and (b) balances cells by transferring charge rather than dissipating it, all within a tight mechanical and emissions envelope.
2. The project began on 4 November 2024 and ended on 30 September 2025.

#### 5.2.2 Baseline: the state of the art at the start

1. Pack-level estimation. Production systems use coulomb counting with periodic correction from an open-circuit-voltage curve. They do not track individual cell ageing, so error grows to 4% to 6% in packs with unevenly aged cells (benchmark report TMS-LB-0101).
2. Cell-level observers in the literature (extended and unscented Kalman filters on second-order equivalent-circuit models) assume either a temperature measurement for each cell, or a measured surface temperature fused with a distributed thermal model. A sensor per cell adds wiring and cost that the target customers will not accept, and a distributed model needs more computing than is available.
3. Active balancing. Passive balancing wastes energy as heat and is slow. Commercial active balancers of the required current are over 20 mm tall and need shielding to pass CISPR 25 class 4 limits, which adds mass.
4. The sources reviewed were 31 papers, two purchased competitor management units (teardown, TMS-LB-0104) and the data sheets of six balancing integrated circuits. None of them combined sparse sensing with a cell-level accuracy of 1.5% and a core-temperature accuracy of 2 K inside a real-time budget.

#### 5.2.3 Advance sought

1. Cell-level state-of-charge error no higher than 1.5% RMS, across -10 °C to 45 °C and up to 20% capacity fade.
2. Cell core-temperature error no higher than 2.0 K at 2C current, using one temperature sensor for each twelve cells.
3. Estimator execution time no higher than 8 ms for 96 cells on a 300 MHz dual-lockstep automotive microcontroller with 2 MB flash and 512 kB RAM.
4. A 3 A bidirectional balancing converter that is at least 91% efficient, no more than 14 mm high, and passes CISPR 25 class 4 conducted emissions without added shielding.

#### 5.2.4 Technical uncertainties

1. **U1: observability.** It was uncertain whether a reduced-order electro-thermal model, with one sensor per twelve cells, could estimate the core temperature of the eleven unsensed cells to within 2 K. This was especially doubtful through current transients and as internal resistance rose with ageing. Observability analysis could show a necessary condition, but it could not show whether noise and parameter drift would allow it in practice.
2. **U2: stability and computing.** It was uncertain whether an observer with online parameter adaptation and a learned correction term would remain stable against measurement noise and cell-to-cell variation, and still fit within 8 ms on the target microcontroller.
3. **U3: balancer.** It was uncertain whether a 3 A bidirectional converter could reach 91% efficiency and pass class 4 conducted emissions at 14 mm. Reducing the height forces a higher switching frequency and tighter coupling between the power stage and the sensing harness, and each of those degrades one of the other targets.

#### 5.2.5 Method

1. A first characterisation campaign supplied data for the model parameters. From then on, each iteration was simulated first and then run on the target microcontroller or bench hardware.
2. Success criteria for each iteration were set before testing and recorded in the notebook. Failures were analysed to a cause before the next design step was taken.

#### 5.2.6 Chronological work log

1. **4 to 29 November 2024: benchmark and characterisation.** The team benchmarked the incumbent estimator on a 96-cell pack and recorded a worst-case state-of-charge error of 5.1%, with no core-temperature estimate (TMS-LB-0101). It then characterised 240 cells using hybrid pulse power characterisation and electrochemical impedance spectroscopy at five temperatures (-10, 5, 25, 35 and 45 °C), working with Ruth Anstey-Clarke and Anil Chaudhary (dataset TMS-DS-01).
2. **2 to 18 December 2024: observer v1.** Elements of a second-order equivalent circuit with a two-node thermal model were implemented as an extended Kalman filter in the simulation environment (TMS-SIM-07). Against measured data, core-temperature error was 4.8 K during 2C transients, because the estimator could not tell heat coming from the sensed neighbour apart from heat generated locally. The experiment failed the U1 target.
3. **8 to 22 December 2024: balancer topology.** Three candidate topologies (switched capacitor, multi-winding flyback, inductive bidirectional) were compared by simulation for losses and height (TMS-SIM-09). The flyback with a planar magnetic was chosen as the only one able to meet the height limit, although its simulated efficiency was marginal at 90%.
4. **6 to 31 January 2025: observer v2.** A neighbour-coupling term was added to the thermal model, and the estimate was fused across the twelve-cell group. Error fell to 3.1 K but went above 5 K when internal resistance was raised by 20%, as it would be in an aged cell. Rank analysis of the observability matrix (TMS-LB-0131) showed the aged-cell case was close to unobservable with fixed parameters, which indicated that online parameter adaptation was needed.
5. **3 to 28 February 2025: adaptation and the first balancer board.** Recursive least-squares adaptation of resistance and heat capacity was added. It diverged on noisy current measurements in 9 of 40 replayed drive cycles (TMS-SIM-14). Bounding the covariance and gating adaptation by excitation level removed the divergence in all 40 cycles, but it slowed convergence. In parallel, balancer board rev A was built (TMS-LB-0152). It reached 84.0% efficiency, and its conducted emissions exceeded the class 4 limit by 9 dB near 2.1 MHz.
6. **3 to 28 March 2025: learned correction.** A three-layer neural network of 1,900 weights was trained on the characterisation data to predict the residual of the thermal model. In simulation, core-temperature error fell to 2.3 K. On the target microcontroller the execution time was 11.4 ms, which is 3.4 ms over budget (TMS-HIL-01).
7. **1 to 30 April 2025: fixed-point implementation.** The network was pruned to 1,150 weights and the observer was converted to fixed point with scaled state variables. Execution time came down to 7.2 ms. On the hardware-in-the-loop bench (TMS-HIL-03), core-temperature error was 1.9 K and state-of-charge error 1.4% RMS over 18 profiles. The first fixed-point build lost 0.4 K of accuracy to quantisation in the thermal states, and holding those states in 32-bit recovered it.
8. **5 April to 30 May 2025: balancer rev B.** Gate-drive slew control and a re-laid-out ground return were introduced (TMS-LB-0188). Efficiency rose to 88.7%, but emissions still exceeded the limit by 4 dB. A near-field probe investigation located the main radiator in the flyback clamp loop.
9. **2 to 27 June 2025: balancer rev C.** The revision used interleaved windings on a planar core, a smaller clamp loop and a spread-spectrum switching clock. Efficiency was 91.6%, and the unit passed class 4 limits with a 1.5 dB margin at the university EMC laboratory (TMS-TR-12, measured 24 June 2025).
10. **7 July to 29 August 2025: demonstrator.** The estimator and three rev C balancers were integrated on a 96-cell demonstrator pack and tested on a drive-cycle rig with aged cells (two modules at 15% and 20% fade). State-of-charge error was 1.3% RMS and core-temperature error 1.8 K (TMS-TR-18, 28 August 2025). Four of 120 test cycles exceeded 2 K, all of them at -10 °C. The limits were set against the 95th percentile, as the test plan defined.
11. **1 to 30 September 2025: close-out.** Parameters were frozen, the results were reviewed with the technical steering group on 25 September 2025 (TMS-GOV-0011), and the work was recorded as complete.

#### 5.2.7 Outcome

1. All four elements of the advance were achieved: 1.3% RMS state-of-charge error, 1.8 K core-temperature error, 7.2 ms execution time, and a balancer with 91.6% efficiency, 13.6 mm height, passing class 4.
2. The company has not published the method. It is held as confidential know-how, and a patent application (GB reference withheld here) was filed on 14 July 2025.

#### 5.2.8 Boundaries

1. Start: 4 November 2024, with the benchmark in TMS-LB-0101. Work on the observer concept before that date is excluded.
2. End: 30 September 2025, when the targets were demonstrated. Later work (production software, integration into the vehicle network, customer calibration and the production release of the balancer board) is routine and is not claimed.
3. Excluded: sales demonstrations, customer quotations, and work on the pack's contactor control and fault logging, which used established methods.
