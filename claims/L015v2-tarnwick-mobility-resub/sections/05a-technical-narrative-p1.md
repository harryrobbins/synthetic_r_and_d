## 5. Technical Narrative

### 5.1 Overview: why this is genuine, cutting-edge R&D

The market had not yet delivered what Tarnwick was aiming for: a pack management system and a pack structure that are smarter and lighter at once, relying on fewer sensors, thinner materials and less mass than the best options available. Both programmes are built on real scientific and technological uncertainty, which was tested against the DSIT Guidelines:

- **A real advance.** Each programme fixed measurable targets that went past both the published state of the art and what supplier data sheets promised.
- **Real uncertainty.** Skilled professionals could not tell beforehand whether the targets were reachable, or reachable within the available time and budget.
- **Systematic work.** Each iteration was planned, checked against success criteria set in advance, and written up.
- **Competent professionals.** Dr Wieczorek (TMS-P1) and Dr Qureshi (TMS-P2) led the work, with Dr Hartnell overseeing.

What follows is arranged by programme. The evidence references match those in the earlier claim.

### 5.2 Programme TMS-P1: VOLTAMESH

#### The ambition

VOLTAMESH is Tarnwick's custom battery intelligence layer for a 96-cell-series, 400 V pack. It pairs an in-house, AI-assisted electro-thermal observer with a very compact active balancer. The aim is a pack that knows where every cell stands and can rebalance them efficiently, without the sensors, wiring and shielding that rival systems need. The programme ran from 4 November 2024 to 30 September 2025.

#### Where the market stood

Production battery management systems still work out state of charge by coulomb counting, corrected with open-circuit voltage. Benchmarking the incumbent estimator on a 96-cell pack gave a worst-case error of 5.1% and no core-temperature estimate (TMS-LB-0101). The cell-level observers in the 31 papers we went through either need a temperature sensor on every cell or depend on a fused distributed thermal model that an automotive controller cannot run. Commercial 3 A active balancers stand over 20 mm tall and need shielding to meet CISPR 25 class 4 (teardown of two competitor units, TMS-LB-0104). This was the starting point.

#### The advance we sought

1. State-of-charge error at cell level held to 1.5% RMS or less across -10 °C to 45 °C and 20% fade.
2. Core-temperature error of 2.0 K or less at 2C, using one sensor per twelve cells.
3. Completing the calculation for 96 cells in 8 ms or less on a 300 MHz dual-lockstep automotive microcontroller with 2 MB flash and 512 kB RAM.
4. A 3 A bidirectional balancer that reaches at least 91% efficiency, stands no more than 14 mm high, and passes class 4 conducted emissions without shielding.

#### The uncertainties

- **Observability.** Could a reduced-order electro-thermal model, fed by one sensor per twelve cells, estimate the eleven cells without a sensor to within 2 K through transients and ageing? The maths gave only a necessary condition. Whether it could actually be done, in the time and at the cost available, was not known.
- **Stability and compute.** Could adaptive parameters combined with a proprietary AI correction network remain stable under noise and cell-to-cell variation while still fitting inside 8 ms?
- **Balancer.** Could a slim 3 A bidirectional converter hit 91% efficiency and pass class 4 inside 14 mm? Lowering the height pushes up the switching frequency and links the power stage to the sensing harness.

#### Programme timeline

**Characterisation and benchmark (4 to 29 November 2024).** The team benchmarked the incumbent system (TMS-LB-0101) and measured 240 cells using hybrid pulse power and impedance spectroscopy at -10, 5, 25, 35 and 45 °C, which produced dataset TMS-DS-01. The campaign was run by Ruth Anstey-Clarke and Anil Chaudhary.

**Observer v1 (2 to 18 December 2024).** A second-order equivalent circuit with a two-node thermal model was implemented as an extended Kalman filter (TMS-SIM-07). In 2C transients the core-temperature error reached 4.8 K, since the filter could not tell heat from neighbouring cells apart from heat generated locally. The U1 target was missed.

**Balancer topology (8 to 22 December 2024).** Simulation compared switched-capacitor, multi-winding flyback and inductive topologies (TMS-SIM-09). Only the flyback with planar magnetics met the height limit, and its simulated efficiency was a borderline 90%.

**Observer v2 (6 to 31 January 2025).** Adding a neighbour-coupling term and fusing data across each twelve-cell group brought the error down to 3.1 K. However, raising resistance by 20% to mimic an aged cell pushed it above 5 K. An observability rank analysis (TMS-LB-0131) found the aged case close to unobservable with fixed parameters, which pointed towards online adaptation.

**Adaptation and balancer board A (3 to 28 February 2025).** Recursive least-squares adaptation became unstable on noisy current in 9 of the 40 replayed drive cycles (TMS-SIM-14). Covariance bounding and excitation gating fixed all 40, though convergence became slower. Balancer board A (TMS-LB-0152) reached 84.0% efficiency and exceeded the class 4 limit by 9 dB near 2.1 MHz.

**Proprietary AI correction (3 to 28 March 2025).** Trained on TMS-DS-01 to predict the residual of the thermal model, a three-layer network with 1,900 weights reduced the simulated core-temperature error to 2.3 K. On the target microcontroller, though, it needed 11.4 ms, which was 3.4 ms over budget (TMS-HIL-01).

**Fixed-point implementation (1 to 30 April 2025).** Pruning the network to 1,150 weights and rebuilding it in fixed-point arithmetic cut execution time to 7.2 ms. Across 18 profiles on the HIL bench (TMS-HIL-03), results were 1.9 K and 1.4% RMS. Quantisation had cost 0.4 K until the thermal states were stored at 32 bits.

**Balancer board B (5 April to 30 May 2025).** Slew control on the gate drive and a re-routed ground return lifted efficiency to 88.7%, yet emissions were still 4 dB over the limit. A near-field survey traced the source to the flyback clamp loop (TMS-LB-0188).

**Balancer board C (2 to 27 June 2025).** Board C paired interleaved windings on a planar core with a tighter clamp loop and a spread-spectrum clock. At the University of Ashworth EMC laboratory it achieved 91.6% efficiency and a 1.5 dB pass margin (TMS-TR-12, 24 June 2025).

**Demonstrator (7 July to 29 August 2025).** The estimator and three board C balancers were built into a 96-cell demonstrator, which included two aged modules at 15% and 20% fade, and was tested on a drive-cycle rig. It returned 1.3% RMS state-of-charge error and 1.8 K core-temperature error (TMS-TR-18, 28 August 2025).

**Close-out (1 to 30 September 2025).** Parameters were locked, and the technical steering group examined the result on 25 September 2025 (TMS-GOV-0011).

#### Outcome and boundary

Every element of the advance was reached: 1.3% RMS, 1.8 K, 7.2 ms, and a balancer that is 13.6 mm high, 91.6% efficient and passes class 4. A patent application was lodged on 14 July 2025. The programme runs from 4 November 2024 (benchmarking) to 30 September 2025 (targets shown). Production software, integration into vehicle networks, customer calibration and production release of the balancer board all come afterwards and are excluded from the claim. So are quotation and sales demonstration work, along with contactor control and fault logging, which rely on established methods.
