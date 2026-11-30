## 5. Technical Narrative

### 5.1 Scope

1. This section covers the one project, ZIFLOW, run between 2 September 2024 and 22 August 2025.
2. The evidence references (TCT-LB lab book pages and indexed TCT-EV documents) match the original claim and are listed in section 07.
3. The narrative deals only with the experimental programme. Section 5.5 sets out the boundary.

### 5.2 Objective, baseline and advance

**5.2.1 Objective.** Build a 100 cm² alkaline zinc-iron flow cell that runs at 100 mA/cm² and 80 mAh/cm² per charge for at least 500 cycles, with coulombic efficiency of at least 98 per cent and no dendritic short-circuit, using a polyolefin separator costing less than £25 per square metre (specification signed 2 September 2024, TCT-EV-01).

**5.2.2 Baseline.** The literature review dated 6 September 2024 (TCT-EV-02) reached these findings.

1. The strongest published zinc-iron flow cells run at 80 to 160 mA/cm² with polybenzimidazole-type membranes, typically at areal capacities under 40 mAh/cm².
2. Cells with microporous separators suffer dendrite penetration above roughly 40 to 50 mA/cm² once areal capacity passes 50 to 60 mAh/cm².
3. Low-loading deposits are smoothed by polyethylene glycol and quaternary ammonium additives. Their performance with ferricyanide over hundreds of cycles has not been recorded, and ferricyanide could oxidise or displace them.
4. Pulse-reverse charging has been reported for zinc-air and zinc-nickel cells below about 20 mAh/cm², but never for a flow cell with thick carbon felt.
5. Published models treat the felt as uniform and use hydrogen evolution kinetics measured on bare zinc.
6. Nothing in the literature combines a commodity separator, 100 mA/cm² and 80 mAh/cm². The company's own 2023–24 cell short-circuited above about 40 mA/cm².

**5.2.3 Advance sought.** A charging method, additive package and electrode structure that keep the zinc deposit compact at 100 mA/cm² and 80 mAh/cm² with a low-cost separator, shown over several hundred cycles. If achieved, the operating window would widen by at least two times in current density, and separator cost would fall by more than half.

### 5.3 Uncertainties

1. **U1. Pulse-reverse waveform.** Whether some combination of forward time, reverse time and reverse current fraction can keep the deposit compact at 80 mAh/cm² while holding coulombic efficiency at or above 98 per cent. The two aims pull against each other, and published work does not reach this loading.
2. **U2. Additive stability.** Whether any additive mix stays effective for several hundred cycles with ferricyanide crossover, without raising hydrogen evolution.
3. **U3. Distribution through the felt.** A 6 mm felt has a steep potential gradient, which pushes zinc towards the separator face. Whether the structure could correct this, and how additives change matters, could not be modelled, because kinetics for additive-modified zinc are unpublished.
4. **U4. Separator durability.** Whether a microporous separator can withstand zincate crossover and penetration for 500 cycles while carrying a compact but heavy deposit.

### 5.4 Method and work log

**5.4.1 Method.** Every iteration ran through a hypothesis, an experiment, an analysis and a decision. Half-cell tests screened additives and waveforms, and 100 cm² cells tested the combinations. Success criteria were fixed in advance: no feature taller than 150 µm after 20 cycles, coulombic efficiency above 98 per cent, and no short-circuit by the target cycle count. Each result was reviewed at the fortnightly meetings (TCT-EV-04).

**5.4.2 Phase 1: baseline cell (2 September to 31 October 2024).**

1. Mr Wierzbicki fabricated new polypropylene frames and flow fields between 2 and 20 September (TCT-LB-0101 to 0119). The cell contained 6 mm graphite-impregnated carbon felt, a microporous polyolefin separator and the 2023–24 electrolyte with no additives.
2. Cycling at 60 mA/cm² and 60 mAh/cm² started on 23 September.
3. On 8 October, at cycle 14, the voltage collapsed, signalling a short. Teardown revealed a dendritic zinc mass passing through the separator at the felt face (TCT-LB-0124 to 0128; TCT-EV-03).
4. Conclusion: scaled up directly, the baseline chemistry fails at 60 mAh/cm². That result became the reference for every later change.
5. October also went on setting up the multi-channel cycler for the screening runs and calibrating its channels against a reference shunt, so that half-cell tests could run in parallel (TCT-LB-0131 to 0140). The cell was held at 30 °C throughout.

**5.4.3 Phase 2: additive screening (4 November to 20 December 2024), U2.**

1. Twenty-five half-cell runs (zinc-plated copper working electrode, nickel counter electrode, reference, 4 cm²) were carried out with 1 mM ferricyanide added to mimic crossover (TCT-LB-0150 to 0212).
2. Polyethylene glycol (4,000 molecular weight) at 0.5 g/L kept deposits compact at 30 mA/cm², but the effect was lost after about 40 cycles. Infrared analysis pointed to oxidative breakdown (TCT-EV-07).
3. Tetrabutylammonium bromide at 2 mM gave compact deposits at 60 mA/cm², yet cut coulombic efficiency by roughly 4 points.
4. A combination of 0.5 g/L polymer and 0.8 mM quaternary salt, with the polymer topped up every 50 cycles, gave compact deposits at 60 mA/cm², losing only about 0.8 points of efficiency.
5. The package was locked in on 20 December 2024 (TCT-EV-08). This made a dosing port in the cell design necessary.

**5.4.4 Phase 3: modelling and distribution (6 January to 14 February 2025), U3.**

1. Dr Rhodri extended the two-dimensional felt model. Tafel experiments in half cells, run from 8 to 17 January, measured the hydrogen evolution parameters for additive-modified zinc (TCT-LB-0220 to 0236).
2. Parameter sweeps over thickness, porosity and conductivity ran on rented cloud compute from 20 January to 12 February, and again in March and April for the electrode structure study (TCT-EV-09). The model placed more than 70 per cent of the zinc in the first 1.5 mm of felt at 80 mA/cm².
3. A direct-current full cell with additives, run at 80 mA/cm² from 20 January, short-circuited at cycle 61 on 4 February.
4. On 10 and 11 February, Northmere Materials Characterisation Ltd sectioned the felt into four layers and analysed them by SEM and XRD (TCT-EV-10). The measured distribution agreed with the model to within about 12 per cent per layer.
5. Conclusion: the model is a usable design tool, and distribution, not additives, was the dominant cause of failure.

**5.4.5 Phase 4: waveform development (17 February to 28 March 2025), U1.**

1. Factorial series: forward time of 4, 8 or 16 s; reverse time of 0.2, 0.4 or 0.8 s; reverse current of 8, 12 or 20 per cent of the forward current. Twenty-seven half-cell runs of 30 cycles each, at 80 mA/cm² and 40 mAh/cm² (TCT-LB-0250 to 0318).
2. Deposits were judged by optical microscopy, taking the maximum feature height across 50 points.
3. Short forward pulses gave smooth deposits but poor efficiency; long forward pulses gave nodules.
4. The best result was 8 s forward, 0.4 s reverse and 12 per cent reverse current: maximum feature 90 µm, coulombic efficiency 98.6 per cent. The runner-up gave 140 µm and 97.2 per cent (TCT-EV-11). The optimum is narrow.
