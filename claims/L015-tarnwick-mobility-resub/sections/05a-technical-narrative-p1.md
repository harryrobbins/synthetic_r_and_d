## 5. Technical Narrative

### 5.1 Overview: why this is genuine, cutting-edge R&D

Tarnwick set out to do something the market had not delivered: a pack management system and a pack structure that are both smarter and lighter, using fewer sensors, thinner materials and less mass than the best available alternatives. Both programmes rest on genuine scientific and technological uncertainty, tested against the DSIT Guidelines:

- **A real advance.** Each programme set quantified targets beyond the published state of the art and beyond the supplier data sheets.
- **Real uncertainty.** Competent professionals could not know in advance whether the targets could be reached, or whether they could be reached within the time and budget available.
- **Systematic work.** Every iteration was planned, measured against pre-set success criteria and recorded.
- **Competent professionals.** Dr Wieczorek (TMS-P1) and Dr Qureshi (TMS-P2), under Dr Hartnell, directed the work.

The narrative that follows is organised programme by programme. Evidence references are the same as in the earlier claim.

### 5.2 Programme TMS-P1: VOLTAMESH

#### The ambition

VOLTAMESH is Tarnwick's bespoke battery intelligence layer for a 96-cell-series, 400 V pack. It combines a proprietary AI-assisted electro-thermal observer with an ultra-compact active balancer, so that a pack can know the state of every cell, and rebalance them efficiently, without the sensors, wiring and shielding that competing systems demand. The programme ran from 4 November 2024 to 30 September 2025.

#### Where the market stood

Production battery management still estimates state of charge by coulomb counting with open-circuit-voltage correction. Our benchmark of the incumbent estimator on a 96-cell pack found 5.1% worst-case error and no core-temperature estimate (TMS-LB-0101). Cell-level observers in 31 papers we reviewed assume one temperature sensor per cell, or a fused distributed thermal model that cannot run on an automotive controller. Commercial active balancers at 3 A exceed 20 mm in height and need shielding to pass CISPR 25 class 4 (teardown of two competitor units, TMS-LB-0104). That was the baseline.

#### The advance we sought

1. Cell-level state-of-charge error of no more than 1.5% RMS from -10 °C to 45 °C and 20% fade.
2. Core-temperature error of no more than 2.0 K at 2C from one sensor per twelve cells.
3. Execution within 8 ms for 96 cells on a 300 MHz dual-lockstep automotive microcontroller (2 MB flash, 512 kB RAM).
4. A 3 A bidirectional balancer of at least 91% efficiency, no more than 14 mm high, passing class 4 conducted emissions unshielded.

#### The uncertainties

- **Observability.** Could a reduced-order electro-thermal model with one sensor per twelve cells estimate the eleven unsensed cells to 2 K through transients and ageing? Mathematical analysis suggested a necessary condition only. Whether it was achievable, and within the time and budget, was unknown.
- **Stability and compute.** Could adaptive parameters plus a proprietary AI correction network stay stable under noise and cell-to-cell variation and still fit 8 ms?
- **Balancer.** Could a slim 3 A bidirectional converter reach 91% efficiency and pass class 4 within 14 mm? Reducing height raises switching frequency and couples the power stage to the sensing harness.

#### Programme timeline

**Characterisation and benchmark (4 to 29 November 2024).** The team benchmarked the incumbent system (TMS-LB-0101) and characterised 240 cells with hybrid pulse power and impedance spectroscopy at -10, 5, 25, 35 and 45 °C, producing dataset TMS-DS-01. Ruth Anstey-Clarke and Anil Chaudhary ran the campaign.

**Observer v1 (2 to 18 December 2024).** A second-order equivalent circuit with a two-node thermal model was built as an extended Kalman filter (TMS-SIM-07). Core-temperature error was 4.8 K in 2C transients, because the filter could not distinguish neighbour heat from local heat. U1 target missed.

**Balancer topology (8 to 22 December 2024).** Switched-capacitor, multi-winding flyback and inductive options were compared by simulation (TMS-SIM-09). The flyback with planar magnetics alone fitted the height limit, at a marginal 90% simulated efficiency.

**Observer v2 (6 to 31 January 2025).** A neighbour-coupling term and fusion across each twelve-cell group cut the error to 3.1 K, but it exceeded 5 K when resistance was raised by 20% to emulate an aged cell. Observability rank analysis (TMS-LB-0131) showed the aged case was near-unobservable with fixed parameters, which pointed to online adaptation.

**Adaptation and balancer board A (3 to 28 February 2025).** Recursive least-squares adaptation diverged on noisy current in 9 of 40 replayed drive cycles (TMS-SIM-14). Covariance bounding and excitation gating cured all 40, at the price of slower convergence. Balancer board A (TMS-LB-0152) achieved 84.0% efficiency and breached class 4 by 9 dB near 2.1 MHz.

**Proprietary AI correction (3 to 28 March 2025).** A three-layer network of 1,900 weights, trained on TMS-DS-01 to predict the thermal-model residual, cut simulated core-temperature error to 2.3 K. On the target microcontroller it took 11.4 ms, 3.4 ms over budget (TMS-HIL-01).

**Fixed-point implementation (1 to 30 April 2025).** Pruning to 1,150 weights and a fixed-point rebuild brought execution to 7.2 ms. On the HIL bench (TMS-HIL-03), 18 profiles gave 1.9 K and 1.4% RMS. Quantisation had cost 0.4 K until the thermal states were held in 32 bits.

**Balancer board B (5 April to 30 May 2025).** Gate-drive slew control and a re-laid ground return raised efficiency to 88.7%, but emissions still breached the limit by 4 dB; a near-field survey located the radiator in the flyback clamp loop (TMS-LB-0188).

**Balancer board C (2 to 27 June 2025).** Interleaved windings on a planar core, a smaller clamp loop and a spread-spectrum clock delivered 91.6% efficiency and a 1.5 dB pass margin at the University of Ashworth EMC laboratory (TMS-TR-12, 24 June 2025).

**Demonstrator (7 July to 29 August 2025).** The estimator and three board C balancers were integrated on a 96-cell demonstrator with two aged modules (15% and 20% fade) and run on a drive-cycle rig. Results: 1.3% RMS state-of-charge error and 1.8 K core temperature error (TMS-TR-18, 28 August 2025).

**Close-out (1 to 30 September 2025).** Parameters were frozen and the technical steering group reviewed the outcome on 25 September 2025 (TMS-GOV-0011).

#### Outcome and boundary

All four elements of the advance were met: 1.3% RMS, 1.8 K, 7.2 ms, and a 91.6% efficient, 13.6 mm balancer passing class 4. A patent application was filed on 14 July 2025. The programme boundary is 4 November 2024 (benchmark) to 30 September 2025 (targets demonstrated). Production software, vehicle network integration, customer calibration and production release of the balancer board come after the programme and are not claimed. Neither is quotation or sales demonstration work, nor contactor control and fault logging, which use established methods.
