## 5. Technical Narrative

### 5.1 Scope

1. This section describes the single project, ZIFLOW, carried out between 2 September 2024 and 22 August 2025.
2. Evidence references (TCT-LB lab book pages; TCT-EV indexed documents) are as in the original claim and are listed in section 07.
3. The narrative is confined to the experimental work. Section 5.5 states the boundary.

### 5.2 Objective, baseline and advance

**5.2.1 Objective.** A 100 cm² alkaline zinc-iron flow cell operating at 100 mA/cm² and 80 mAh/cm² per charge for at least 500 cycles, coulombic efficiency at least 98 per cent, no dendritic short-circuit, using a polyolefin separator costing under £25 per square metre (specification signed 2 September 2024, TCT-EV-01).

**5.2.2 Baseline.** The literature review of 6 September 2024 (TCT-EV-02) found the following.

1. Best published zinc-iron flow cells run at 80 to 160 mA/cm² with polybenzimidazole-type membranes, at areal capacities generally below 40 mAh/cm².
2. Cells with microporous separators fail by dendrite penetration above about 40 to 50 mA/cm² at areal capacities above 50 to 60 mAh/cm².
3. Polyethylene glycol and quaternary ammonium additives smooth deposits at low loading. Behaviour with ferricyanide over hundreds of cycles is undocumented, and ferricyanide may oxidise or displace the additives.
4. Pulse-reverse charging is reported for zinc-air and zinc-nickel cells below about 20 mAh/cm². None is reported for a flow cell with thick carbon felt.
5. Published models treat felt as uniform and use hydrogen evolution kinetics for bare zinc.
6. No source combined a commodity separator, 100 mA/cm² and 80 mAh/cm². The company's own 2023–24 cell shorted above about 40 mA/cm².

**5.2.3 Advance sought.** A charging method, additive package and electrode structure that hold the zinc deposit compact at 100 mA/cm² and 80 mAh/cm² with a low-cost separator, demonstrated over several hundred cycles. This would extend the operating window by a factor of two or more in current density and reduce separator cost by more than half.

### 5.3 Uncertainties

1. **U1. Pulse-reverse waveform.** Whether any forward time, reverse time and reverse current fraction would keep the deposit compact at 80 mAh/cm² without reducing coulombic efficiency below 98 per cent. The two effects pull in opposite directions and published work does not reach this loading.
2. **U2. Additive stability.** Whether any additive combination remains effective for several hundred cycles with ferricyanide crossover, without raising hydrogen evolution.
3. **U3. Distribution through the felt.** A 6 mm felt has a steep potential gradient, so zinc tends to deposit at the separator face. Whether structure could correct this, and how additives alter it, could not be calculated because no kinetics for additive-modified zinc are published.
4. **U4. Separator durability.** Whether a microporous separator resists zincate crossover and penetration for 500 cycles under a compact, heavy deposit.

### 5.4 Method and work log

**5.4.1 Method.** Each iteration had a hypothesis, an experiment, an analysis and a decision. Half-cell tests screened additives and waveforms. 100 cm² cells tested combinations. Success criteria, agreed in advance: no feature above 150 µm after 20 cycles; coulombic efficiency above 98 per cent; no short-circuit within the target cycle count. Results were reviewed at fortnightly meetings (TCT-EV-04).

**5.4.2 Phase 1: baseline cell (2 September to 31 October 2024).**

1. Mr Wierzbicki machined new polypropylene frames and flow fields between 2 and 20 September (TCT-LB-0101 to 0119). The cell used 6 mm graphite-impregnated carbon felt, a microporous polyolefin separator and the 2023–24 electrolyte without additives.
2. Cycling at 60 mA/cm² and 60 mAh/cm² began on 23 September.
3. A voltage collapse on 8 October, at cycle 14, indicated a short-circuit. Dismantling showed a dendritic zinc mass through the separator at the felt face (TCT-LB-0124 to 0128; TCT-EV-03).
4. Result: the baseline chemistry, scaled directly, fails at 60 mAh/cm². This is the reference for all later changes.
5. October was also used to configure the multi-channel cycling set-up for the screening runs and to calibrate channels against a reference shunt, so that half-cell tests could be run in parallel (TCT-LB-0131 to 0140). The cell was held at 30 °C throughout.

**5.4.3 Phase 2: additive screening (4 November to 20 December 2024), U2.**

1. Twenty-five half-cell runs (zinc-plated copper working electrode, nickel counter electrode, reference, 4 cm²) with 1 mM ferricyanide added to simulate crossover (TCT-LB-0150 to 0212).
2. Polyethylene glycol (4,000 molecular weight) at 0.5 g/L: compact at 30 mA/cm², effect lost after about 40 cycles. Infrared analysis showed oxidative degradation (TCT-EV-07).
3. Tetrabutylammonium bromide at 2 mM: compact at 60 mA/cm², but coulombic efficiency reduced by about 4 points.
4. Combination, 0.5 g/L polymer plus 0.8 mM quaternary salt, polymer topped up every 50 cycles: compact at 60 mA/cm², efficiency loss about 0.8 points.
5. Package fixed on 20 December 2024 (TCT-EV-08). The need for a dosing port in the cell design followed.

**5.4.4 Phase 3: modelling and distribution (6 January to 14 February 2025), U3.**

1. Dr Rhodri extended the two-dimensional felt model. Hydrogen evolution parameters for additive-modified zinc were measured in half-cell Tafel experiments on 8 to 17 January (TCT-LB-0220 to 0236).
2. Parameter sweeps over thickness, porosity and conductivity were run on rented cloud compute from 20 January to 12 February, and again in March and April for the electrode structure study (TCT-EV-09). The model predicted more than 70 per cent of zinc in the first 1.5 mm of felt at 80 mA/cm².
3. A direct-current full-cell test with additives at 80 mA/cm² began on 20 January and shorted at cycle 61 on 4 February.
4. The felt was sectioned into four layers and analysed by SEM and XRD by Northmere Materials Characterisation Ltd on 10 and 11 February (TCT-EV-10). Measured distribution matched the model within about 12 per cent per layer.
5. Result: the model is a usable design tool, and distribution rather than additives was the dominant failure cause.

**5.4.5 Phase 4: waveform development (17 February to 28 March 2025), U1.**

1. Factorial series: forward time 4, 8, 16 s; reverse time 0.2, 0.4, 0.8 s; reverse current 8, 12, 20 per cent of forward. Twenty-seven half-cell runs of 30 cycles at 80 mA/cm² and 40 mAh/cm² (TCT-LB-0250 to 0318).
2. Deposits assessed by optical microscopy, maximum feature height at 50 points.
3. Short forward pulses gave smooth deposits but poor efficiency. Long forward pulses gave nodules.
4. Best: 8 s forward, 0.4 s reverse, 12 per cent reverse current. Maximum feature 90 µm, coulombic efficiency 98.6 per cent. Next best: 140 µm and 97.2 per cent (TCT-EV-11). The optimum is narrow.
