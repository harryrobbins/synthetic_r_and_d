## 5. Technical Narrative

### 5.1 Introduction

This section describes the single research and development project carried out by Brenlow Cell Technologies Ltd in the accounting period from 1 September 2024 to 31 August 2025. The project is called ZIFLOW. It is described in the order in which the work was done, with the evidence references (lab book pages with the prefix TCT-LB, and indexed documents with the prefix TCT-EV) given in brackets so that each statement can be checked against the record in section 07.

### 5.2 Project ZIFLOW

#### 5.2.1 Field and objective

The project sits in electrochemistry, within electrodeposition and electrochemical energy storage. The objective, set by the Technical Director on 2 September 2024 (TCT-EV-01), was to demonstrate an alkaline zinc-iron flow cell of 100 cm² active area operating at 100 mA/cm² and 80 mAh/cm² of zinc per charge, for at least 500 cycles, with coulombic efficiency of at least 98 per cent and no dendritic short-circuit, using a microporous polyolefin separator costing less than £25 per square metre.

#### 5.2.2 The baseline: what was already known

In an alkaline zinc-iron cell the negative electrolyte is zincate in potassium hydroxide and the positive electrolyte is ferro/ferricyanide. On charge, zinc is deposited on the negative electrode; on discharge it dissolves again. The central difficulty is that zinc does not deposit uniformly. At higher current density and higher areal loading, deposition becomes mossy and then dendritic, and dendrites grow across the cell and short-circuit it.

The competent professionals on the project reviewed the published position at the start of the project (TCT-EV-02, literature review dated 6 September 2024). It showed the following.

- The best published zinc-iron flow cells operate at 80 to 160 mA/cm², but they use polybenzimidazole-type membranes. These are selective enough to exclude zinc penetration and are expensive. Reported areal capacities are generally below 40 mAh/cm².
- Cells using microporous separators, which are cheap but non-selective, are reported to fail by dendrite penetration above about 40 to 50 mA/cm² at areal capacities above 50 to 60 mAh/cm².
- Organic additives, notably polyethylene glycol and quaternary ammonium salts, are reported to smooth zinc deposits at low loading. Their performance in the presence of ferricyanide over many hundreds of cycles is not documented, and there are indications that ferricyanide crossing the separator can oxidise or displace them.
- Pulsed and pulse-reverse charging is reported for zinc-air and zinc-nickel batteries at loadings below about 20 mAh/cm². There is no published pulse-reverse work in a flow cell with a thick carbon-felt electrode.
- Published two-dimensional models of zinc deposition in porous electrodes treat the felt as uniform and use hydrogen evolution kinetics measured on bare zinc, not on zinc in the presence of additives.

No source the team could find combined a commodity separator, a current density of 100 mA/cm² and an areal capacity of 80 mAh/cm². The company's own earlier work (2023–24) had produced a 25 cm² cell and a zincate/ferrocyanide electrolyte that operated to about 40 mA/cm² before shorting.

#### 5.2.3 The advance sought

The advance sought was an operating envelope and a method that were not available from published knowledge or from the company's own earlier work: a combination of charging waveform, additive package and electrode structure that holds the zinc deposit compact at 100 mA/cm² and 80 mAh/cm² in a cell using a low-cost separator, and a demonstration that this holds for several hundred cycles. If achieved it would extend the usable operating window of zinc-iron flow cells with low-cost separators by a factor of two or more in current density, and would reduce the separator cost of a cell by more than half.

#### 5.2.4 Scientific and technological uncertainties

At the start of the project the following could not be resolved by a competent professional from published sources or by calculation.

**Uncertainty 1: existence of a workable pulse-reverse waveform.** It was not known whether any combination of forward pulse time, reverse pulse time and reverse current fraction would keep the deposit compact at 80 mAh/cm² without losing so much zinc in the reverse (stripping) step that coulombic efficiency fell below 98 per cent. Both effects scale with the same parameters, in opposite directions, and published work covers only low loading.

**Uncertainty 2: additive stability and effect in the presence of ferricyanide.** It was not known whether any additive or combination would remain effective over several hundred cycles when ferricyanide crossed the separator, or whether additives would themselves reduce efficiency or raise hydrogen evolution.

**Uncertainty 3: current and deposit distribution through the felt.** A 6 mm carbon felt of the type needed for 80 mAh/cm² has a steep potential gradient through its thickness. Zinc therefore tends to deposit at the separator face and nowhere else. Whether this could be corrected by structure, and whether the effect would be changed by the additives, could not be calculated because no hydrogen evolution kinetics for additive-modified zinc are published.

**Uncertainty 4: separator durability.** It was not known whether the commodity microporous separator would resist zincate crossover and zinc penetration for 500 cycles when the deposit was compact but heavily loaded.

#### 5.2.5 Method

The method was iterative and empirical, guided by a two-dimensional model. Each iteration had a hypothesis, an experiment designed to test it, an analysis step, and a decision about the next iteration. Half-cell experiments in a three-electrode arrangement were used to screen additives and waveforms quickly, and complete 100 cm² flow cells were used to test combinations. Success criteria were agreed in advance and recorded: a compact deposit (no feature taller than 150 µm after 20 cycles), coulombic efficiency above 98 per cent, and no short-circuit within the target cycle count. Results were reviewed at the fortnightly technical meetings (TCT-EV-04).

### 5.3 Work log

#### 5.3.1 Phase 1: baseline cell and test facility (2 September to 31 October 2024)

The first task was to build a 100 cm² cell on the 25 cm² design. Mr Wierzbicki machined new polypropylene frames and flow fields in the company workshop between 2 and 20 September 2024 (TCT-LB-0101 to 0119). The cell used a 6 mm graphite-impregnated carbon felt as the negative electrode, a microporous polyolefin separator and the earlier zincate/ferrocyanide electrolyte without additives.

The baseline test ran from 23 September 2024. The cell was cycled at 60 mA/cm² and 60 mAh/cm². After 14 cycles a voltage collapse on 8 October indicated a short-circuit. Cell dismantling showed a dendritic zinc mass that had penetrated the separator at the face of the felt and reached the positive side (TCT-LB-0124 to 0128; photographs TCT-EV-03). This established that the baseline chemistry, scaled directly, could not meet even a loading of 60 mAh/cm², and it provided the reference against which every later change was measured.

The existing test equipment, a single-channel potentiostat and a two-channel cycler, could not run enough experiments in parallel to cover the additive and waveform space in the time available. On 2 October 2024 the company therefore ordered an eight-channel cycler with thermal-enclosure interface for the project. It was delivered on 14 October and commissioned between 14 and 25 October. Commissioning included calibration of all channels against a reference shunt, integration of the unit with the thermal enclosure (held at 30 °C throughout), and the writing of a data-export routine to the company's version-controlled store (TCT-LB-0131 to 0140; TCT-EV-05, TCT-EV-06). The cycler was dedicated to ZIFLOW work and was the main test instrument for the rest of the period. The cost of the cycler and the enclosure interface is claimed within "Other" in section 06.

#### 5.3.2 Phase 2: additive screening (4 November to 20 December 2024)

The second phase addressed Uncertainty 2. Half-cell tests used a zinc-plated copper working electrode, a nickel counter electrode and a reference, in a 4 cm² cell fed with the electrolyte plus 1 mM ferricyanide to simulate crossover. Twenty-five runs were carried out between 4 November and 13 December (TCT-LB-0150 to 0212), in four batches on the new cycler.

Findings:

- Polyethylene glycol (molecular weight 4,000) at 0.5 g/L gave a compact deposit at 30 mA/cm² but lost its effect after about 40 cycles when ferricyanide was present. Infrared analysis of the used electrolyte showed oxidative degradation of the polymer (TCT-EV-07).
- Tetrabutylammonium bromide at 2 mM gave compact deposits at 60 mA/cm² but raised hydrogen evolution and reduced coulombic efficiency by about 4 percentage points.
- A combination of the polymer at 0.5 g/L and the quaternary salt at 0.8 mM, with periodic top-up of the polymer every 50 cycles, gave compact deposits at 60 mA/cm² with a coulombic efficiency loss of about 0.8 points. The need for polymer replenishment was itself a finding and shaped the later cell design, which includes a small dosing port.

The package was fixed on 20 December 2024 (TCT-EV-08). It had been established that additives alone would not reach 80 mAh/cm² at 80 mA/cm²; that was confirmed in Phase 3.

#### 5.3.3 Phase 3: modelling and electrode distribution (6 January to 14 February 2025)

The third phase addressed Uncertainty 3. Dr Rhodri extended the company's two-dimensional model of the felt electrode using a multiphysics package with an electrodeposition module. The model needed hydrogen evolution parameters for zinc in the presence of the additives. Those were not available, so they were measured experimentally in half-cell Tafel experiments on 8 to 17 January (TCT-LB-0220 to 0236) and fitted. Parameter sweeps over felt thickness, porosity and conductivity were run on rented cloud compute between 20 January and 12 February, and again in March and April for the electrode structure study (TCT-EV-09). The model predicted that more than 70 per cent of the zinc would deposit in the first 1.5 mm of felt at the separator face at 80 mA/cm².

A full-cell test with the additive package and direct current at 80 mA/cm² ran from 20 January. The cell shorted at cycle 61 on 4 February. To test the model, the used felt was sectioned into four layers and analysed by scanning electron microscopy and X-ray diffraction by an external laboratory, Northmere Materials Characterisation Ltd, on 10 and 11 February (TCT-EV-10). The measured zinc distribution matched the predicted profile to within about 12 per cent in each layer. This showed that the model was a usable design tool and confirmed that the distribution, not the additives, was the dominant cause of the failure.

#### 5.3.4 Phase 4: pulse-reverse waveform development (17 February to 28 March 2025)

The fourth phase addressed Uncertainty 1. A factorial series varied forward pulse time (4, 8 and 16 s), reverse pulse time (0.2, 0.4 and 0.8 s) and reverse current as a fraction of forward current (8, 12 and 20 per cent). Twenty-seven combinations were run in half cells on the eight-channel cycler between 17 February and 21 March (TCT-LB-0250 to 0318), each for 30 cycles at 80 mA/cm² and 40 mAh/cm². Deposits were assessed by optical microscopy of the electrode surface, with maximum feature height measured at 50 points.

Short forward pulses gave smooth deposits but poor efficiency, because the reverse pulse dissolved too much of the freshly deposited zinc. Long forward pulses gave higher efficiency but allowed nodules to form. The combination of an 8 s forward pulse, a 0.4 s reverse pulse and a reverse current of 12 per cent of forward current gave a maximum feature height of 90 µm and a coulombic efficiency of 98.6 per cent (TCT-EV-11). The next best combination gave 140 µm and 97.2 per cent. The optimum was therefore narrow, which had not been predicted from the earlier literature.
