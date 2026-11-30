## 5. Technical Narrative

This section takes each project in turn. For each one we set out the baseline, the advance sought, the uncertainties, the work carried out in date order, the outcome, the boundaries of the R&D and the competent professional. Evidence references are listed in section 7.

### Project 1: TW-STABLE (TPL-P1) – Stable machining of thin-walled titanium housings

**Field:** Mechanical engineering. **Competent professional:** Dr Martin Ashgrove. **Dates of R&D:** 12 June 2023 to 28 March 2024.

#### 5.1.1 Background and baseline

1. A customer in scientific instrumentation asked the company in May 2023 to quote for a family of Ti-6Al-4V housings with a 0.8 mm wall, 120 mm high, machined from solid bar.
2. The company's existing method selects spindle speed from a stability lobe diagram obtained by tap testing. That assumes the dynamics of the workpiece do not change during the cut. In a thin wall they change substantially as material is removed.
3. A review of the published literature and of two commercial chatter-monitoring packages (TPL-RPT-P1-01) found that spindle-speed variation has been shown on stiff parts and in turning; that the monitoring packages detect chatter and then reduce feed, speed or depth of cut, which reduces removal rate; and that no source reported chatter-free cutting over the full height of a wall of this slenderness in titanium.
4. Using the existing method, the best result was a finishing pass at a metal removal rate of 3.5 cm³/min with surface roughness of Ra 2.4 µm and a wall thickness variation of ±0.06 mm. About one part in three was scrapped.

#### 5.1.2 Advance sought

A machining strategy that holds chatter-free cutting over the full wall height, with Ra of 1.6 µm or better, wall thickness within ±0.03 mm and a removal rate at least 60% above baseline (5.6 cm³/min). The strategy uses spindle-speed variation, with modulation settings adjusted in real time from a vibration signal.

#### 5.1.3 Technical uncertainties

1. Whether any fixed modulation amplitude and frequency could suppress chatter across the whole of the change in wall dynamics (first bending mode estimated to move from about 1.8 kHz to 3.4 kHz).
2. Whether chatter onset could be told apart from tooth-passing harmonics in the accelerometer signal quickly enough (target 20 ms) for a control routine to act.
3. Whether the spindle drive of the machine could follow the modulation without faulting or overheating.
4. Whether tool life and surface integrity in titanium would stay acceptable with modulated speed.

#### 5.1.4 Work carried out

| Date | Work | Evidence |
|---|---|---|
| 12 June 2023 | Project record opened. Baseline cuts on three blanks to confirm the starting figures. | TPL-LB-0101 to 0104 |
| 26 June to 14 July 2023 | Tap testing of the wall at five heights; stability lobe diagrams plotted. First bending mode measured at 1.9 kHz at full height, rising to 3.3 kHz at 25% height. | TPL-LB-0105 to 0112 |
| 17 July to 20 September 2023 | 22 test cuts with fixed modulation (amplitude 5–20%, frequency 0.5–3 Hz). Chatter suppressed in the upper half of the wall but returned below mid-height in every case. Conclusion: fixed settings cannot cover the range. | TPL-LB-0113 to 0141, TPL-DAT-P1-001 |
| 9 October 2023 | CNC programmer (agency worker) starts, to write controller macros under Dr Valsden's and Dr Ashgrove's direction. | TPL-LB-0142 |
| 9 October to 14 December 2023 | Accelerometer on the workpiece fixture; band-pass filtering and a tooth-pass notch filter tested offline on logged data. First routine detected chatter in 41 ms, too slow. Changed to a short-window energy ratio; detection time fell to 14 ms. Routine then used to adjust modulation amplitude and frequency in steps. | TPL-LB-0143 to 0178, TPL-DAT-P1-002 |
| 21 to 24 November 2023 | Drive tracking tests: ±10% at 1.5 Hz tracked without faults; ±15% at 2 Hz tripped the drive overload twice. Limits fixed at ±10%, 1.5 Hz. | TPL-LB-0166 to 0169 |
| 8 January to 22 February 2024 | Closed-loop trials on 12 blanks. Chatter-free cutting achieved on 9 blanks; three showed chatter near the wall top as the controller reacted to a spurious filter trigger. Filter threshold revised. | TPL-LB-0179 to 0211 |
| 26 February to 28 March 2024 | Validation on 20 housings: Ra 1.2 µm (mean), wall within ±0.03 mm on 17 of 20 parts, removal rate 6.1 cm³/min. Tool wear measured; no increase in flank wear against baseline over the full pass. | TPL-LB-0212 to 0244, TPL-RPT-P1-02 |

#### 5.1.5 Outcome

1. Chatter-free cutting over the full wall height was achieved with a feedback routine that adjusts modulation in steps within ±10% and 1.5 Hz.
2. Measured Ra was 1.2 µm. Wall tolerance of ±0.03 mm was met on 17 of 20 parts. The removal rate was 6.1 cm³/min, which is 74% above baseline.
3. The three out-of-tolerance parts had chatter marks at the wall top, caused by a delay in the filter. This was recorded but not resolved before work ended.

#### 5.1.6 Boundaries

R&D started on 12 June 2023 with the baseline cuts and ended on 28 March 2024 when the validation report was signed. Production of the customer's housings after that date, and the cost of the titanium used in production parts, are excluded. The first article samples, made after the signed report, are excluded.

#### 5.1.7 Competent professional

Dr Ashgrove has a doctorate in machining dynamics and 21 years of experience in the field. He defined the experiments, reviewed each stage and signed the final report. A summary CV is in section 7.

### Project 2: CLAD-AL (TPL-P2) – Laser-clad wear-resistant coatings on aluminium bores

**Field:** Materials science. **Competent professional:** Dr Priya Valsden. **Dates of R&D:** 3 July 2023 to 15 March 2024.

#### 5.2.1 Background and baseline

1. A motorsport customer needed a lightweight 6082-T6 housing with a bore (60 mm diameter, 4 mm wall) able to resist sliding wear against a steel shaft, without a pressed-in steel sleeve.
2. Laser cladding of iron- and nickel-based powders is established on steel. On aluminium, the high reflectivity and conductivity of the substrate, together with its much lower melting range, are known to cause excessive dilution, cracking and brittle intermetallic phases.
3. A literature review (TPL-RPT-P2-01) showed that published aluminium claddings use aluminium-silicon powders (soft, about 150 HV) or are made by cold spray (limited bond strength). We did not find a published route to 450 HV or harder with direct cladding on 6082.
4. Hard anodising gave about 400 HV on 6082 but cracked under point loading in the customer's own test.

#### 5.2.2 Advance sought

A cladded layer of 0.8–1.2 mm on the bore with hardness of at least 450 HV0.5, dilution of less than 10%, no through-thickness cracking, substrate softening confined to 3 mm from the interface and bore roundness change below 0.05 mm.

#### 5.2.3 Technical uncertainties

1. Whether a metallurgical bond could be formed without a continuous brittle intermetallic layer at the interface.
2. Whether dilution could be held below 10% given the rapid heat extraction of the substrate.
3. Whether cracking could be prevented given the mismatch in thermal expansion between clad and substrate.
4. Whether bore roundness could be kept within the limit on a 4 mm wall.

#### 5.2.4 Work carried out

| Date | Work | Evidence |
|---|---|---|
| 3 July 2023 | Project record opened. Powders and 6082 test bar ordered. | TPL-LB-0301 |
| 10 July to 29 September 2023 | 58 single-track trials on flat coupons with an iron-based and a nickel-based powder, varying power (1.0–2.4 kW), speed and powder feed. Dilution 35–60%; sectioning and hardness traverses showed continuous brittle phases at the interface in all tracks. Direct cladding rejected. | TPL-LB-0302 to 0361, TPL-DAT-P2-001 |
| 2 October to 3 November 2023 | Bond layer concept: thin nickel-based layer (0.3 mm) to limit mixing, iron-based top layer. Dilution in the top layer fell to 12–15% with continuous-wave power. | TPL-LB-0362 to 0384 |
| 6 November to 19 December 2023 | Pulsed power profile introduced. Dilution of 7–9% achieved on flat coupons. Interface phases reduced to isolated particles. | TPL-LB-0385 to 0413 |
| 8 January to 16 February 2024 | Fourteen multi-track coupons. Cracks found in the first eight; a preheat of 120 °C on the substrate removed cracking in 10 of 12 later coupons. | TPL-LB-0414 to 0449, TPL-DAT-P2-002 |
| 19 February to 15 March 2024 | Four bore demonstrators: hardness 480–520 HV0.5, dilution 7–9%, roundness change 0.04 mm after a spiral path with alternating direction. Substrate softening confined to 2.5 mm. | TPL-LB-0450 to 0477, TPL-RPT-P2-02 |

#### 5.2.5 Outcome

1. The process route (nickel bond layer, iron-based top layer, pulsed power, 120 °C preheat, alternating spiral path) met the hardness, dilution, softening and roundness targets on all four demonstrators.
2. Cracking was not eliminated: two of the twelve later coupons still showed fine cracks, and the company treats the route as suitable for the customer's loading but not yet fully repeatable.

#### 5.2.6 Boundaries

R&D started on 3 July 2023 and ended on 15 March 2024 with the demonstrator report. Machining of clad bores to final size for the customer, and the purchase of the laser cell, are excluded.

#### 5.2.7 Competent professional

Dr Valsden holds a doctorate in materials science and has 14 years of experience in polymer composites and surface engineering. She designed the experiment programme, carried out the metallographic examination and wrote both reports.
