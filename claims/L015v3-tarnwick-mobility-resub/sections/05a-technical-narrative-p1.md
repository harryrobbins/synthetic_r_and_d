## 5. Technical Narrative

### 5.1 Overview: why this is genuine, cutting-edge R&D

Tarnwick wanted a pack management system and a pack structure that are smarter and lighter at the same time, using fewer sensors, thinner materials and less mass than the best alternatives on the market. Both programmes sit on real scientific and technological uncertainty, judged against the DSIT Guidelines. Each programme had quantified targets beyond the published state of the art and beyond supplier data sheets, which makes it a real advance. Skilled professionals could not know in advance whether those targets were reachable, or reachable within the time and budget, which makes the uncertainty real. Every iteration was planned, checked against success criteria fixed beforehand, and recorded, which makes the work systematic. Dr Wieczorek (TMS-P1) and Dr Qureshi (TMS-P2) directed the work under Dr Hartnell, which makes them the competent professionals. The narrative runs programme by programme, and its evidence references match those in the earlier claim.

### 5.2 Programme TMS-P1: VOLTAMESH

#### The ambition

Tarnwick's battery intelligence layer for a 96-cell-series, 400 V pack is VOLTAMESH. An AI-assisted electro-thermal observer runs alongside an ultra-compact active balancer, so the pack can track every cell and rebalance them efficiently, without the sensors, wiring and shielding that rival systems need. The work ran from 4 November 2024 to 30 September 2025.

#### Where the market stood

Coulomb counting with open-circuit-voltage correction is still the production norm. Benchmarking the incumbent estimator on a 96-cell pack gave a worst-case error of 5.1% and no core-temperature estimate at all (TMS-LB-0101). Of the 31 papers we reviewed, the cell-level observers either assumed one temperature sensor per cell or relied on a fused distributed thermal model that an automotive controller cannot run. Commercial 3 A balancers are over 20 mm high and need shielding to pass CISPR 25 class 4 (teardown of two competitor units, TMS-LB-0104).

#### The advance we sought

The programme set four targets. Cell-level state-of-charge error had to stay at or below 1.5% RMS across -10 °C to 45 °C and 20% fade. Core-temperature error had to stay at or below 2.0 K at 2C, using one sensor per twelve cells. The calculation for 96 cells had to finish within 8 ms on a 300 MHz dual-lockstep automotive microcontroller with 2 MB flash and 512 kB RAM. And the 3 A bidirectional balancer had to reach at least 91% efficiency, stand no more than 14 mm high and pass class 4 conducted emissions without shielding.

#### The uncertainties

- **Balancer.** Could a slim 3 A bidirectional converter reach 91% efficiency and pass class 4 inside 14 mm? Lower height pushes up switching frequency and ties the power stage to the sensing harness.
- **Observability.** Could a reduced-order electro-thermal model, fed by one sensor per twelve cells, estimate the eleven unsensed cells to within 2 K through transients and ageing? The mathematics gave only a necessary condition, so whether it could be done in the time and budget was unknown.
- **Stability and compute.** Could adaptive parameters and a proprietary AI correction network stay stable under noise and cell-to-cell variation and still fit inside 8 ms?

#### Programme timeline

**Characterisation and benchmark (4 to 29 November 2024).** The incumbent system was benchmarked (TMS-LB-0101), and 240 cells were measured with hybrid pulse power and impedance spectroscopy at -10, 5, 25, 35 and 45 °C. The output was dataset TMS-DS-01. Ruth Anstey-Clarke and Anil Chaudhary ran the campaign.

**Observer v1 (2 to 18 December 2024).** A second-order equivalent circuit with a two-node thermal model became an extended Kalman filter (TMS-SIM-07). During 2C transients its core-temperature error reached 4.8 K, because it could not separate heat arriving from neighbouring cells from heat generated locally. The U1 target was missed.

**Balancer topology (8 to 22 December 2024).** Simulation compared switched-capacitor, multi-winding flyback and inductive options (TMS-SIM-09). Only the flyback with planar magnetics fitted the height limit, and it did so at a borderline simulated efficiency of 90%.

**Observer v2 (6 to 31 January 2025).** A neighbour-coupling term and data fusion across each twelve-cell group brought the error to 3.1 K. Raising resistance by 20% to mimic an aged cell pushed it past 5 K, though. An observability rank analysis (TMS-LB-0131) found the aged case nearly unobservable with fixed parameters, which pointed to online adaptation.

**Adaptation and balancer board A (3 to 28 February 2025).** On noisy current, recursive least-squares adaptation diverged in 9 of 40 replayed drive cycles (TMS-SIM-14). Covariance bounding and excitation gating cured all 40, at the cost of slower convergence. Balancer board A (TMS-LB-0152) reached 84.0% efficiency and breached class 4 by 9 dB near 2.1 MHz.

**Proprietary AI correction (3 to 28 March 2025).** Trained on TMS-DS-01 to predict the thermal-model residual, a three-layer network with 1,900 weights cut simulated core-temperature error to 2.3 K. However, on the target microcontroller it took 11.4 ms, which was 3.4 ms over budget (TMS-HIL-01).

**Fixed-point implementation (1 to 30 April 2025).** Pruning to 1,150 weights and a fixed-point rebuild brought execution down to 7.2 ms. Across 18 profiles on the HIL bench (TMS-HIL-03), results were 1.9 K and 1.4% RMS. Quantisation had cost 0.4 K until the thermal states were held in 32 bits.

**Balancer board B (5 April to 30 May 2025).** Gate-drive slew control and a re-laid ground return lifted efficiency to 88.7%, but emissions were still 4 dB over the limit. A near-field survey placed the source in the flyback clamp loop (TMS-LB-0188).

**Balancer board C (2 to 27 June 2025).** Interleaved windings on a planar core, a smaller clamp loop and a spread-spectrum clock together gave 91.6% efficiency and a 1.5 dB pass margin at the University of Ashworth EMC laboratory (TMS-TR-12, 24 June 2025).

**Demonstrator (7 July to 29 August 2025).** The estimator and three board C balancers went into a 96-cell demonstrator, with two aged modules at 15% and 20% fade, and were run on a drive-cycle rig. The results were 1.3% RMS state-of-charge error and 1.8 K core-temperature error (TMS-TR-18, 28 August 2025).

**Close-out (1 to 30 September 2025).** Parameters were frozen, and the technical steering group reviewed the outcome on 25 September 2025 (TMS-GOV-0011).

#### Outcome and boundary

Every element of the advance was delivered: 1.3% RMS, 1.8 K, 7.2 ms, and a 13.6 mm balancer that is 91.6% efficient and passes class 4. A patent application was filed on 14 July 2025. The programme boundary runs from 4 November 2024 (benchmark) to 30 September 2025 (targets demonstrated). Production software, vehicle network integration, customer calibration and production release of the balancer board all fall after the programme and are not claimed. Quotation and sales demonstration work are excluded too, as are contactor control and fault logging, which use established methods.
