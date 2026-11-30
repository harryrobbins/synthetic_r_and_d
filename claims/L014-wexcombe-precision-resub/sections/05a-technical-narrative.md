## 5. Technical Narrative

The four projects below are bespoke engineering programmes at the leading edge of what is possible in small-batch precision manufacturing. For each we set out the baseline, the advance, the technical uncertainties, the dated work log, the outcome, the project boundaries and the competent professional. Evidence references are indexed in section 7.

### Project 1: TW-STABLE (TPL-P1) – Stable machining of thin-walled titanium housings

**Field:** Mechanical engineering. **Competent professional:** Dr Martin Ashgrove. **Dates of R&D:** 12 June 2023 to 28 March 2024.

#### 5.1.1 The challenge and the baseline

In May 2023 a scientific instrumentation customer asked the company to quote for a family of Ti-6Al-4V housings with a 0.8 mm wall, 120 mm tall, machined from solid bar. This is one of the most demanding machining tasks in the metals sector: titanium is a poor conductor of heat, and a wall this slender behaves like a moving target, because its stiffness and natural frequency change continuously as the wall is thinned.

The company's established method, like the wider industry's, is to choose a spindle speed from a stability lobe diagram measured by tap test. That approach assumes the workpiece dynamics are constant. A review of the literature and of two commercial chatter-monitoring packages (TPL-RPT-P1-01) found that spindle-speed variation had been demonstrated only on stiff parts and in turning, and that the packages respond to chatter by lowering feed, speed or depth, giving up productivity. No source reported chatter-free cutting over the full height of a wall this slender in titanium.

Using the existing method, the best finishing pass achieved a removal rate of 3.5 cm³/min, Ra 2.4 µm and a wall variation of ±0.06 mm, with about one part in three scrapped.

#### 5.1.2 The advance sought

A bespoke machining strategy giving chatter-free cutting over the entire wall height, with Ra of 1.6 µm or better, wall thickness within ±0.03 mm and a removal rate at least 60% above baseline (5.6 cm³/min), using spindle-speed variation whose settings are tuned in real time from vibration feedback.

#### 5.1.3 Technical uncertainties

1. Whether any modulation amplitude and frequency could suppress chatter across the whole change in wall dynamics (first bending mode expected to move from about 1.8 kHz to 3.4 kHz).
2. Whether chatter onset could be separated from tooth-passing harmonics in the accelerometer signal quickly enough, targeting 20 ms, for a control routine to act on it.
3. Whether the machine's spindle drive could follow the modulation without faults or overheating.
4. Whether tool life and surface integrity would remain acceptable in titanium.

There was, in addition, a project-level question of whether all of this could be achieved within the time and budget available.

#### 5.1.4 Work log

| Date | Work | Evidence |
|---|---|---|
| 12 June 2023 | Project record opened; baseline cuts on three blanks confirm the starting figures | TPL-LB-0101 to 0104 |
| 26 June to 14 July 2023 | Tap testing of the wall at five heights and stability lobe diagrams; first bending mode 1.9 kHz at full height, rising to 3.3 kHz at 25% height | TPL-LB-0105 to 0112 |
| 17 July to 20 September 2023 | 22 test cuts with fixed modulation (5–20%, 0.5–3 Hz): chatter suppressed in the upper half of the wall but returning below mid-height every time, so fixed settings were ruled out | TPL-LB-0113 to 0141, TPL-DAT-P1-001 |
| 9 October 2023 | Externally provided CNC programmer starts, writing controller macros under the direction of Dr Valsden and Dr Ashgrove | TPL-LB-0142 |
| 9 October to 14 December 2023 | Workpiece accelerometer with band-pass and tooth-pass notch filtering tested offline on logged data; first detector took 41 ms, too slow; replaced with a short-window energy ratio at 14 ms; modulation then adjusted in steps | TPL-LB-0143 to 0178, TPL-DAT-P1-002 |
| 21 to 24 November 2023 | Spindle drive tracking tests: ±10% at 1.5 Hz tracked cleanly; ±15% at 2 Hz tripped the overload twice; limits set at ±10% and 1.5 Hz | TPL-LB-0166 to 0169 |
| 8 January to 22 February 2024 | Closed-loop trials on 12 blanks: chatter-free on 9; three showed chatter near the wall top following a spurious filter trigger; threshold revised | TPL-LB-0179 to 0211 |
| 26 February to 28 March 2024 | Validation on 20 housings: mean Ra 1.2 µm, wall within ±0.03 mm on 17 of 20 parts, 6.1 cm³/min; no increase in flank wear against baseline | TPL-LB-0212 to 0244, TPL-RPT-P1-02 |

#### 5.1.5 Outcome

A feedback routine adjusting modulation in steps within ±10% and 1.5 Hz delivered chatter-free cutting over the full wall height. Mean Ra was 1.2 µm and wall tolerance of ±0.03 mm was met on 17 of 20 parts. The removal rate of 6.1 cm³/min is 74% above baseline. The three out-of-tolerance parts showed chatter marks at the wall top from a filter delay, recorded but not resolved before work ended.

#### 5.1.6 Boundaries

R&D began on 12 June 2023 with the baseline cuts and ended on 28 March 2024 when the validation report was signed. Production of the customer's housings, the titanium consumed in production and first-article samples after the signed report are excluded.

#### 5.1.7 Competent professional

Dr Ashgrove holds a doctorate in machining dynamics and has 21 years of experience in the field. He defined the experiments, reviewed each stage and signed the final report (CV in section 7).

### Project 2: CLAD-AL (TPL-P2) – Laser-clad wear-resistant coatings on aluminium bores

**Field:** Materials science. **Competent professional:** Dr Priya Valsden. **Dates of R&D:** 3 July 2023 to 15 March 2024.

#### 5.2.1 The challenge and the baseline

A motorsport customer needed a lightweight 6082-T6 housing with a 60 mm bore and a 4 mm wall, able to withstand sliding wear against a steel shaft without a pressed-in steel sleeve.

Laser cladding of iron- and nickel-based powders is established on steel. Aluminium is a different proposition: the surface reflects the laser, the substrate conducts heat away and melts at far lower temperatures than the powder, and the result is typically heavy dilution, cracking and brittle intermetallic phases. The literature review (TPL-RPT-P2-01) found published aluminium claddings made of soft aluminium-silicon powders (about 150 HV) or by cold spray (limited bond strength), and no route to 450 HV or harder by direct cladding on 6082. Hard anodising gave around 400 HV but cracked under point loading in the customer's own test.

#### 5.2.2 The advance sought

A cladded layer of 0.8–1.2 mm on the bore with hardness of at least 450 HV0.5, dilution below 10%, no through-thickness cracking, substrate softening confined to 3 mm of the interface and bore roundness change below 0.05 mm.

#### 5.2.3 Technical uncertainties

1. Whether a metallurgical bond could be formed without a continuous brittle intermetallic layer.
2. Whether dilution could be held below 10% on a rapidly conducting substrate.
3. Whether cracking could be avoided given the thermal expansion mismatch.
4. Whether bore roundness could be held on a 4 mm wall.

It was also uncertain whether a viable route could be found within the time and budget of the customer's programme.

#### 5.2.4 Work log

| Date | Work | Evidence |
|---|---|---|
| 3 July 2023 | Project record opened; powders and 6082 bar ordered | TPL-LB-0301 |
| 10 July to 29 September 2023 | 58 single-track trials on flat coupons with iron- and nickel-based powders, varying power (1.0–2.4 kW), speed and feed; dilution 35–60% with continuous brittle phases in every track; direct cladding rejected | TPL-LB-0302 to 0361, TPL-DAT-P2-001 |
| 2 October to 3 November 2023 | Nickel-based bond layer (0.3 mm) with iron-based top layer; top-layer dilution fell to 12–15% in continuous-wave mode | TPL-LB-0362 to 0384 |
| 6 November to 19 December 2023 | Pulsed power profile introduced; dilution 7–9% on flat coupons; interface phases reduced to isolated particles | TPL-LB-0385 to 0413 |
| 8 January to 16 February 2024 | Fourteen multi-track coupons; cracks in the first eight; a 120 °C substrate preheat removed cracking in 10 of 12 later coupons | TPL-LB-0414 to 0449, TPL-DAT-P2-002 |
| 19 February to 15 March 2024 | Four bore demonstrators: 480–520 HV0.5, dilution 7–9%, roundness change 0.04 mm using an alternating-direction spiral path; softening confined to 2.5 mm | TPL-LB-0450 to 0477, TPL-RPT-P2-02 |

#### 5.2.5 Outcome

The route of nickel bond layer, iron-based top layer, pulsed power, 120 °C preheat and alternating spiral path met the hardness, dilution, softening and roundness targets on all four demonstrators. Fine cracks persisted in two of the twelve later coupons, and the route is regarded as suitable for the customer's loading but not yet fully repeatable.

#### 5.2.6 Boundaries

R&D began on 3 July 2023 and ended on 15 March 2024 with the demonstrator report. Final machining of clad bores for the customer and the capital cost of the cladding cell are excluded.

#### 5.2.7 Competent professional

Dr Valsden holds a doctorate in materials science and has 14 years of experience in polymer composites and surface engineering. She designed the experiment programme, carried out the metallography and wrote both reports.
