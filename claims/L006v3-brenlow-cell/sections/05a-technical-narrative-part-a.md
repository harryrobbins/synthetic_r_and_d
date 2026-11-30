## 5. Technical Narrative

### 5.1 Introduction

This section covers the single research and development project that Brenlow Cell Technologies Ltd carried out between 1 September 2024 and 31 August 2025. The project is ZIFLOW, and it is told in the order the work happened. Bracketed references (lab book pages prefixed TCT-LB and indexed documents prefixed TCT-EV) let each statement be checked against section 07.

### 5.2 Project ZIFLOW

#### 5.2.1 Field and objective

ZIFLOW sits in electrochemistry, within electrodeposition and electrochemical energy storage. Its objective was fixed by the Technical Director on 2 September 2024 (TCT-EV-01): show an alkaline zinc-iron flow cell with 100 cm² active area running at 100 mA/cm² with 80 mAh/cm² of zinc per charge, for at least 500 cycles, at coulombic efficiency of at least 98 per cent and with no dendritic short-circuit, using a microporous polyolefin separator that costs under £25 per square metre.

#### 5.2.2 The baseline: what was already known

In an alkaline zinc-iron cell the negative electrolyte is zincate in potassium hydroxide and the positive is ferro/ferricyanide. Charging plates zinc onto the negative electrode and discharging strips it off again. The core problem is that zinc does not plate evenly. As current density and areal loading climb, the deposit goes mossy and then dendritic, and dendrites grow across the cell to short it.

At the start of the project the competent professionals reviewed the published position (TCT-EV-02, literature review dated 6 September 2024). Best-performing zinc-iron flow cells run at 80 to 160 mA/cm², but they rely on polybenzimidazole-type membranes, which are selective enough to stop zinc penetration and are expensive; reported areal capacities are generally below 40 mAh/cm². Cells built with microporous separators, which are cheap but unselective, are reported to fail through dendrite penetration above about 40 to 50 mA/cm² at areal capacities over 50 to 60 mAh/cm². Organic additives, mainly polyethylene glycol and quaternary ammonium salts, are reported to smooth zinc deposits at low loading, but nothing is documented on their performance with ferricyanide over many hundreds of cycles, and there are signs that ferricyanide crossing the separator can oxidise or displace them. Pulsed and pulse-reverse charging has been reported for zinc-air and zinc-nickel batteries at loadings below about 20 mAh/cm², but there is no published pulse-reverse work in a flow cell with a thick carbon-felt electrode. Published two-dimensional deposition models treat the felt as uniform and use hydrogen evolution kinetics measured on bare zinc rather than zinc with additives.

No source the team could find combined a commodity separator, 100 mA/cm² and 80 mAh/cm². The company's own 2023–24 work had produced a 25 cm² cell and a zincate/ferrocyanide electrolyte that worked to about 40 mA/cm² before shorting.

#### 5.2.3 The advance sought

The advance sought was an operating envelope and method absent from both published knowledge and the company's earlier work. It would be a combination of charging waveform, additive package and electrode structure that keeps the zinc deposit compact at 100 mA/cm² and 80 mAh/cm² in a cell with a low-cost separator, shown to hold for several hundred cycles. If it worked, the usable operating window of zinc-iron flow cells with low-cost separators would widen by a factor of two or more in current density, and the separator cost of a cell would fall by more than half.

#### 5.2.4 Scientific and technological uncertainties

When the project began, a competent professional could not settle the following from published sources or by calculation.

**Uncertainty 1: existence of a workable pulse-reverse waveform.** Nobody knew whether any mix of forward pulse time, reverse pulse time and reverse current fraction would keep the deposit compact at 80 mAh/cm² without losing so much zinc in the reverse (stripping) step that coulombic efficiency dropped below 98 per cent. The two effects move with the same parameters in opposite directions, and published work covers only low loadings.

**Uncertainty 2: additive stability and effect in the presence of ferricyanide.** It was not known whether any additive or combination would stay effective over several hundred cycles once ferricyanide crossed the separator, or whether the additives would themselves cut efficiency or raise hydrogen evolution.

**Uncertainty 3: current and deposit distribution through the felt.** A 6 mm carbon felt of the kind needed for 80 mAh/cm² has a steep potential gradient through its thickness, so zinc tends to deposit at the separator face only. Whether structure could correct that, and whether additives would change it, could not be calculated, since no hydrogen evolution kinetics for additive-modified zinc are published.

**Uncertainty 4: separator durability.** It was not known whether the commodity microporous separator would resist zincate crossover and zinc penetration for 500 cycles while the deposit was compact but heavily loaded.

#### 5.2.5 Method

The method was empirical and iterative, guided by a two-dimensional model. Every iteration had a hypothesis, an experiment to test it, an analysis step and a decision on what came next. Three-electrode half-cells screened additives and waveforms quickly, and complete 100 cm² flow cells tested combinations. Success criteria were agreed and recorded in advance: a compact deposit with no feature taller than 150 µm after 20 cycles, coulombic efficiency above 98 per cent, and no short-circuit within the target cycle count. Results went to the fortnightly technical meetings (TCT-EV-04).

### 5.3 Work log

#### 5.3.1 Phase 1: baseline cell and test facility (2 September to 31 October 2024)

Phase 1 built a 100 cm² cell on the 25 cm² design. Mr Wierzbicki machined new polypropylene frames and flow fields in the workshop between 2 and 20 September 2024 (TCT-LB-0101 to 0119). The cell had a 6 mm graphite-impregnated carbon felt negative electrode, a microporous polyolefin separator and the earlier zincate/ferrocyanide electrolyte with no additives.

The baseline ran from 23 September 2024 at 60 mA/cm² and 60 mAh/cm². A voltage collapse on 8 October, after 14 cycles, indicated a short-circuit. Dismantling found a dendritic zinc mass that had penetrated the separator at the felt face and reached the positive side (TCT-LB-0124 to 0128; photographs TCT-EV-03). The baseline chemistry, scaled directly, could not handle even 60 mAh/cm², and this cell became the reference for measuring every later change.

The existing equipment, a single-channel potentiostat and a two-channel cycler, could not run enough experiments in parallel to cover the additive and waveform space in the time available. An eight-channel cycler with thermal-enclosure interface was therefore ordered on 2 October 2024, delivered on 14 October and commissioned between 14 and 25 October. Commissioning covered calibrating all channels against a reference shunt, integrating the unit with the thermal enclosure (held at 30 °C throughout) and writing a data-export routine to the version-controlled store (TCT-LB-0131 to 0140; TCT-EV-05, TCT-EV-06). The cycler was dedicated to ZIFLOW and was the main test instrument for the rest of the period. Its cost, with the enclosure interface, is claimed under "Other" in section 06.

#### 5.3.2 Phase 2: additive screening (4 November to 20 December 2024)

Phase 2 addressed Uncertainty 2. Half-cell tests used a zinc-plated copper working electrode, a nickel counter electrode and a reference, in a 4 cm² cell with the electrolyte plus 1 mM ferricyanide to simulate crossover. Twenty-five runs were carried out between 4 November and 13 December (TCT-LB-0150 to 0212), in four batches on the new cycler.

Findings: polyethylene glycol (molecular weight 4,000) at 0.5 g/L gave a compact deposit at 30 mA/cm², but its effect was lost after about 40 cycles with ferricyanide present, and infrared analysis of the used electrolyte showed the polymer had degraded oxidatively (TCT-EV-07). Tetrabutylammonium bromide at 2 mM gave compact deposits at 60 mA/cm², but raised hydrogen evolution and reduced coulombic efficiency by about 4 percentage points. A combination of the polymer at 0.5 g/L and the quaternary salt at 0.8 mM, with the polymer topped up every 50 cycles, gave compact deposits at 60 mA/cm² at a cost of about 0.8 points of coulombic efficiency. The need to replenish the polymer was itself a finding, and it shaped the later cell design, which has a small dosing port.

The package was fixed on 20 December 2024 (TCT-EV-08). By then it was clear that additives alone would not reach 80 mAh/cm² at 80 mA/cm²; Phase 3 confirmed it.

#### 5.3.3 Phase 3: modelling and electrode distribution (6 January to 14 February 2025)

Phase 3 addressed Uncertainty 3. Dr Rhodri extended the company's two-dimensional felt model using a multiphysics package with an electrodeposition module. The model needed hydrogen evolution parameters for zinc with the additives, which did not exist, so they were measured in half-cell Tafel experiments on 8 to 17 January (TCT-LB-0220 to 0236) and fitted. Parameter sweeps over felt thickness, porosity and conductivity ran on rented cloud compute between 20 January and 12 February, and again in March and April for the electrode structure study (TCT-EV-09). The model predicted that more than 70 per cent of the zinc would deposit in the first 1.5 mm of felt at the separator face at 80 mA/cm².

A full-cell test with the additive package and direct current at 80 mA/cm² began on 20 January and shorted at cycle 61 on 4 February. To test the model, the used felt was sectioned into four layers and analysed by scanning electron microscopy and X-ray diffraction at an external laboratory, Northmere Materials Characterisation Ltd, on 10 and 11 February (TCT-EV-10). The measured zinc distribution matched the predicted profile to within about 12 per cent in each layer. The model was therefore a usable design tool, and distribution, not the additives, was confirmed as the dominant cause of failure.

#### 5.3.4 Phase 4: pulse-reverse waveform development (17 February to 28 March 2025)

Phase 4 addressed Uncertainty 1. A factorial series varied forward pulse time (4, 8 and 16 s), reverse pulse time (0.2, 0.4 and 0.8 s) and reverse current as a fraction of forward current (8, 12 and 20 per cent). Twenty-seven combinations ran in half-cells on the eight-channel cycler between 17 February and 21 March (TCT-LB-0250 to 0318), each for 30 cycles at 80 mA/cm² and 40 mAh/cm². Deposits were judged by optical microscopy of the electrode surface, with the maximum feature height measured at 50 points.

Short forward pulses gave smooth deposits with poor efficiency, since the reverse pulse dissolved too much freshly deposited zinc. Long forward pulses gave better efficiency but let nodules form. The best combination, an 8 s forward pulse, a 0.4 s reverse pulse and a reverse current of 12 per cent of forward current, gave a maximum feature height of 90 µm and a coulombic efficiency of 98.6 per cent (TCT-EV-11). The next best gave 140 µm and 97.2 per cent. The optimum was narrow, which the earlier literature had not predicted.
