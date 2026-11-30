## 5. Technical Narrative

### 5.1 Introduction

This part of the claim describes the one research and development project that Brenlow Cell Technologies Ltd conducted between 1 September 2024 and 31 August 2025, called ZIFLOW. It walks through the work in chronological order. Bracketed references point to lab notebook pages (TCT-LB) and indexed documents (TCT-EV), so every statement can be cross-checked against section 07.

### 5.2 Project ZIFLOW

#### 5.2.1 Field and objective

ZIFLOW lies in electrochemistry, specifically electrodeposition and electrochemical energy storage. On 2 September 2024 the Technical Director fixed its aim (TCT-EV-01): a 100 cm² alkaline zinc-iron flow cell that runs at 100 mA/cm², delivers 80 mAh/cm² of zinc per charge, survives at least 500 cycles at a coulombic efficiency of no less than 98 per cent, shows no dendritic short, and uses a microporous polyolefin separator priced under £25 per square metre.

#### 5.2.2 The baseline: what was already known

In an alkaline zinc-iron cell, zincate in potassium hydroxide forms the negative electrolyte and ferro/ferricyanide forms the positive. Zinc plates onto the negative electrode during charge and redissolves during discharge. The main obstacle is uneven plating. As current density and areal loading rise, the zinc turns mossy and then dendritic, and the dendrites bridge the cell and cause a short.

Before the project began, the competent professionals reviewed the published picture (TCT-EV-02, literature review dated 6 September 2024). They found the following:

- Published zinc-iron flow cells reach 80 to 160 mA/cm², but only with polybenzimidazole-type membranes. Those membranes block zinc crossing well, yet they are expensive. Reported areal capacities are usually under 40 mAh/cm².
- Microporous separators are inexpensive but do not select between ions. Cells built with them are reported to fail through dendrite penetration beyond roughly 40 to 50 mA/cm² once areal capacity goes above 50 to 60 mAh/cm².
- Polyethylene glycol and quaternary ammonium salts are reported to even out zinc deposits at low loading. Little is recorded about how they hold up over many hundreds of cycles alongside ferricyanide, and some evidence suggests that ferricyanide passing through the separator can oxidise them or push them out.
- Pulsed and pulse-reverse charging has been reported for zinc-air and zinc-nickel batteries at loadings below about 20 mAh/cm². Nothing has been published on pulse-reverse use in a flow cell with a thick carbon-felt electrode.
- Published two-dimensional deposition models assume a uniform felt and draw on hydrogen evolution rates measured on bare zinc, not on zinc carrying additives.

The team could find no source that combined a commodity separator, 100 mA/cm² and 80 mAh/cm². The company's own 2023–24 work had produced a 25 cm² cell and a zincate/ferrocyanide electrolyte that ran to about 40 mA/cm² before shorting.

#### 5.2.3 The advance sought

The team needed an operating envelope and a method that went beyond both the published work and the company's previous results. That meant a mix of charging waveform, additive package and electrode structure that keeps zinc compact at 100 mA/cm² and 80 mAh/cm² with a cheap separator, and showing that it holds across several hundred cycles. Success would more than double the usable current density window for zinc-iron flow cells with low-cost separators, and would cut separator cost by more than half.

#### 5.2.4 Scientific and technological uncertainties

Before work started, a competent professional could not settle the following questions from the literature or by calculation.

**Uncertainty 1: existence of a workable pulse-reverse waveform.** Nobody could say whether some combination of forward pulse duration, reverse pulse duration and reverse current fraction would keep deposits compact at 80 mAh/cm² while the stripping step held coulombic efficiency at or above 98 per cent. The two effects respond to the same parameters in opposite directions, and the literature covers only low loadings.

**Uncertainty 2: additive stability and effect in the presence of ferricyanide.** It was unknown whether any additive, alone or combined, would still work over hundreds of cycles with ferricyanide crossing the separator, or whether the additives would themselves reduce efficiency or raise hydrogen evolution.

**Uncertainty 3: current and deposit distribution through the felt.** A 6 mm carbon felt suited to 80 mAh/cm² has a steep potential drop across its thickness, so zinc concentrates at the separator face. No one could calculate whether a structural change would correct this, or whether the additives would alter it, because hydrogen evolution kinetics for additive-treated zinc have not been published.

**Uncertainty 4: separator durability.** It was unclear whether the commodity microporous separator could block zincate crossover and zinc penetration for 500 cycles while the deposit was compact but heavily loaded.

#### 5.2.5 Method

The work proceeded by iteration and trial, steered by a two-dimensional model. Each cycle of work posed a hypothesis, tested it through an experiment, analysed the outcome and then chose the next step. Three-electrode half-cells were used to screen additives and waveforms quickly, and complete 100 cm² flow cells checked the promising combinations. Success thresholds were set before testing: no deposit feature taller than 150 µm after 20 cycles, coulombic efficiency above 98 per cent, and no short within the target cycle count. The fortnightly technical meetings reviewed the results (TCT-EV-04).

### 5.3 Work log

#### 5.3.1 Phase 1: baseline cell and test facility (2 September to 31 October 2024)

Phase 1 began by building a 100 cm² cell on the 25 cm² design. Between 2 and 20 September 2024, Mr Wierzbicki made new polypropylene frames and flow fields in the workshop (TCT-LB-0101 to 0119). The cell carried a 6 mm graphite-impregnated carbon felt negative electrode, a microporous polyolefin separator and the earlier zincate/ferrocyanide electrolyte with no additives.

Baseline testing started on 23 September 2024 at 60 mA/cm² and 60 mAh/cm². A voltage collapse on 8 October, after 14 cycles, signalled a short. Taking the cell apart revealed dendritic zinc that had passed the separator at the felt face and reached the positive side (TCT-LB-0124 to 0128; photographs at TCT-EV-03). The result showed that the baseline chemistry could not cope even with 60 mAh/cm² when scaled up directly, and it became the yardstick for every later change.

The existing kit, a single-channel potentiostat and a two-channel cycler, was too limited to cover the additive and waveform options in the time available. An eight-channel cycler with a thermal-enclosure interface was ordered on 2 October 2024, arrived on 14 October and was commissioned between 14 and 25 October. Commissioning meant calibrating each channel against a reference shunt, fitting the unit to the thermal enclosure (kept at 30 °C throughout) and writing an export routine into the version-controlled store (TCT-LB-0131 to 0140; TCT-EV-05, TCT-EV-06). It was used only for ZIFLOW and remained the main test instrument for the rest of the period. Its cost, together with the enclosure interface, sits under "Other" in section 06.

#### 5.3.2 Phase 2: additive screening (4 November to 20 December 2024)

Phase 2 targeted Uncertainty 2. Half-cell trials used a zinc-plated copper working electrode, a nickel counter electrode and a reference inside a 4 cm² cell. The electrolyte was spiked with 1 mM ferricyanide to imitate crossover. Twenty-five runs were completed between 4 November and 13 December (TCT-LB-0150 to 0212), in four batches on the new cycler.

Findings:

- Polyethylene glycol (molecular weight 4,000) at 0.5 g/L produced a compact deposit at 30 mA/cm², but after about 40 cycles with ferricyanide present it had lost its effect. Infrared analysis of the spent electrolyte showed the polymer had oxidised (TCT-EV-07).
- Tetrabutylammonium bromide at 2 mM yielded compact deposits at 60 mA/cm², yet it increased hydrogen evolution and cut coulombic efficiency by roughly 4 percentage points.
- The polymer at 0.5 g/L combined with the quaternary salt at 0.8 mM, with the polymer topped up every 50 cycles, gave compact deposits at 60 mA/cm² for a coulombic efficiency loss of about 0.8 points. Needing to replenish the polymer was a finding in its own right, and it influenced the later cell design, which has a small dosing port.

The package was locked in on 20 December 2024 (TCT-EV-08). Additives on their own were shown not to reach 80 mAh/cm² at 80 mA/cm²; Phase 3 confirmed this.

#### 5.3.3 Phase 3: modelling and electrode distribution (6 January to 14 February 2025)

Phase 3 targeted Uncertainty 3. Dr Rhodri extended the firm's two-dimensional felt model with a multiphysics package carrying an electrodeposition module. No hydrogen evolution parameters existed for zinc with the additives, so they were measured in half-cell Tafel tests from 8 to 17 January (TCT-LB-0220 to 0236) and then fitted. Sweeps across felt thickness, porosity and conductivity ran on rented cloud compute from 20 January to 12 February, and again through March and April for the electrode structure study (TCT-EV-09). The model forecast that more than 70 per cent of the zinc would plate within the first 1.5 mm of felt at the separator face at 80 mA/cm².

A full cell with the additive package and direct current at 80 mA/cm² started on 20 January and shorted at cycle 61 on 4 February. To test the model, the spent felt was cut into four layers and examined by SEM and XRD at Northmere Materials Characterisation Ltd, an outside laboratory, on 10 and 11 February (TCT-EV-10). The measured zinc distribution sat within about 12 per cent of the predicted profile in each layer. That validated the model as a design tool and showed that distribution, rather than the additives, drove the failure.

#### 5.3.4 Phase 4: pulse-reverse waveform development (17 February to 28 March 2025)

Phase 4 targeted Uncertainty 1 through a factorial study. Forward pulse time was 4, 8 or 16 s, reverse pulse time 0.2, 0.4 or 0.8 s, and reverse current 8, 12 or 20 per cent of forward current. The 27 combinations ran in half-cells on the eight-channel cycler between 17 February and 21 March (TCT-LB-0250 to 0318), each for 30 cycles at 80 mA/cm² and 40 mAh/cm². Surface deposits were judged by optical microscopy, with maximum feature height measured at 50 points.

Short forward pulses gave smooth deposits but weak efficiency, because the reverse pulse stripped too much freshly plated zinc. Long forward pulses improved efficiency but let nodules form. The best pairing, an 8 s forward pulse, 0.4 s reverse and 12 per cent reverse current, produced a maximum feature height of 90 µm and a coulombic efficiency of 98.6 per cent (TCT-EV-11). The runner-up reached 140 µm and 97.2 per cent. The workable window was therefore tight, which the earlier literature had not anticipated.
