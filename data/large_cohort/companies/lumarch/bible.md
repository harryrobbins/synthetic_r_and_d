# Lumarch Semiconductor Ltd: company bible (cohort 4, company n=6)

**Organiser-only working document.** Single source of truth for Lumarch's history, people, programmes and
R&D claims for accounting periods ending 30 June 2016 to 30 June 2025. The structured version is `bible.json`
in the same folder; where the two differ, `bible.json` governs project ids, weights and statuses.

| Item | Value |
|---|---|
| Claimant company | Lumarch Semiconductor Ltd |
| Company number | ZZ922264 |
| UTR | 9999983393 |
| SIC | 26110 (manufacture of electronic components; in practice a fabless design house) |
| Registered office and HQ | Lumarch House, Harbourside Park, Bristol, ZZ56 7PX |
| Year end | 30 June (FY2016 = 1 July 2015 to 30 June 2016) |
| Scheme | Large-company RDEC FY2016 to FY2024; merged scheme FY2025 |
| Adviser | Thornleigh Tax LLP (R&D specialist practice; technical and thorough), every year |
| Profile | Clean: no engineered issues. Two hard negatives (FY2019 failed project, FY2024 properly stopped project) |
| Project prefix | `LUM` |

---

## 1. Company profile

### 1.1 History before 2016

Lumarch was founded in 2004 by Dr Malcolm Ferrier and three colleagues from a West Country university's
microelectronics group, where Ferrier had led research into sub-threshold logic. The name comes from the
"lume arch", a low-power lighting circuit in Ferrier's doctoral thesis. The founders' thesis was simple: the
coming wave of battery-powered connected devices would be limited by energy, not by compute, and a fabless design
house that obsessed over microamps could win sockets that the large microcontroller vendors neglected.

The first decade went through three phases:

- **2004–2008: design services.** The company paid its way doing mixed-signal design services, then launched its
  first low-power 8-bit microcontroller in 2007.
- **2009–2011: growth and flotation.** Lumarch moved to 32-bit cores licensed from a UK processor IP vendor. It
  won sockets in smart meters, white goods and fitness wearables, and floated on the London Stock Exchange main
  market in 2011 as Lumarch Group plc. The UK operating and IP-owning company was, and remains, Lumarch
  Semiconductor Ltd, which employs almost all UK engineers and is the R&D claimant.
- **2012–2015: radios and scale.** The Edinburgh design centre opened in 2012, bringing analogue and security
  expertise from a closed defence-electronics site. By 2015 Lumarch was shipping about 400 million units a year
  and had added Bluetooth Low Energy radios to its parts. Turnover passed £500m in FY2015.

Lumarch is fabless: wafers are made by foundries (a Taiwanese pure-play foundry for bulk CMOS and FinFET, a European
foundry for 22nm FD-SOI), and assembly and test are outsourced in Asia. Its R&D cost base is overwhelmingly
engineering staff, plus prototype wafers (multi-project-wafer shuttles and dedicated test-chip mask sets),
EDA software licences and, from 2023, cloud compute for simulation and model studies.

### 1.2 Sites

| Site | Opened | Role |
|---|---|---|
| Bristol (HQ), ZZ56 7PX | 2004 | Head office, MCU platforms, RF, power management, CPU, physical design; later CAIRN architecture |
| Edinburgh | 2012 | Hardware security (BASTION), analogue and mixed-signal, side-channel laboratory |
| Cambridge AI Centre | 2018 (July) | Edge AI: FATHOM, ORRERY, numerics; later CAIRN numerics |
| Manchester | 2021 | Verification, ML compiler (FOXGLOVE) and software tools |
| Bangalore (Lumarch Design India Pvt Ltd) | 2019 | Physical design and verification support; separate Indian company, **never in the UK claim** |
| Austin, Texas (Lumarch Inc.) | 2023 | Datacentre customer architecture and ecosystem team; US company, **never in the UK claim** |
| Hsinchu office | 2014 | Foundry liaison and customer support only; no R&D |

### 1.3 Divisions and products

To FY2022 the company ran three business units, then reorganised into two after the take-private:

- **Connected Devices:** ultra-low-power MCUs (WR40 and WF22 families from WREN), BLE and multiprotocol radios
  (MERLINWAVE-derived), sensor interfaces, energy-harvesting PMICs. The bulk of revenue to FY2020; declining share after.
- **Secure Devices:** secure elements and security subsystems (BASTION-derived), sold to smart-meter, payment-
  terminal, EV-charger and automotive customers, and licensed as IP.
- **Edge AI** (from FY2020): ORRERY NPU-equipped vision and audio processors, the Lumarch "Orrery" chips.
- From FY2024: **Edge** (Connected, Secure and Edge AI merged) and **Datacentre** (CAIRN, CANTILEVER).

### 1.4 Customers and competitors (all fictional or generic)

**Customers:**
- European white-goods and smart-meter makers;
- a top-three smart-home platform;
- two Asian wearable brands;
- a Japanese automotive tier-1 (driver monitoring);
- industrial-sensor makers;
- from FY2024, two hyperscale cloud providers and a large AI model developer, as CAIRN design partners.

**Competitors:**
- **Calvorra Semiconductor** (Netherlands): MCUs and radios;
- **Teshima Devices** (Japan): MCUs and secure elements;
- **Quillon Silicon** (US): edge AI;
- in datacentre inference, a US GPU vendor and several venture-funded accelerator start-ups.

### 1.5 Ownership

- **To March 2023:** Lumarch Group plc, listed in London. Lumarch Semiconductor Ltd is its principal UK subsidiary.
- **From 28 March 2023:** after a recommended cash offer announced on 14 November 2022, the group was taken
  private by **Ardgowan Infrastructure Partners**, an infrastructure fund that classes AI datacentre silicon as
  digital infrastructure. The deal valued the group at about £6.2bn and was implemented by scheme of arrangement.
  - The listed parent was re-registered as Lumarch Holdings Ltd.
  - Acquisition debt sits in a holding company above it.
  - Lumarch Semiconductor Ltd remains the claimant, with unchanged company number and UTR.

### 1.6 Leadership over time

| Role | Holder | Years |
|---|---|---|
| CEO | Dr Malcolm Ferrier | to December 2019 (FY2020) |
| CEO | Nadia Qureshi (COO before) | January 2020 onwards |
| CTO | Prof. Graham Ashdown | to December 2022 (FY2023) |
| CTO | Dr Priya Ramanathan | January 2023 onwards |
| CFO | Catriona Bell | to May 2023 (FY2023) |
| CFO | Daniel Ekwueme (fund appointee) | June 2023 onwards |
| Head of Tax | Gwen Harcourt | to March 2023 (FY2023) |
| Group Tax Director | Marcus Lindqvist | September 2023 (FY2024) onwards |
| R&D Tax Manager | Imran Sadiq | throughout |
| Head of Engineering Finance | Harriet Lyle | throughout |

### 1.7 Culture of the R&D function

Lumarch engineers think in **silicon proof**. A project's technical status is judged by test-chip results, not
simulations. The R&D governance reflects this:

- **Gate reviews.** Every programme runs through gate reviews: G0 idea, G1 feasibility, G2 test chip, G3
  "silicon-proven" and G4 product transfer.
- **R&D boundary.** The company's internal rule, adopted with Thornleigh's help in 2014, is that R&D ends at G3
  when the uncertainty is resolved on silicon. Product tape-out, qualification (AEC-Q100, JEDEC), production test,
  SDK ports and customer enablement are excluded.
- **Technical leadership.** Programme leads are senior PhD engineers with publication records who present at the
  main solid-state circuits and computer architecture conferences. The CTO's office keeps a "state of the art
  file" per programme: a dated literature and competitor-silicon summary updated at each gate. Thornleigh uses it
  as the baseline evidence for the claim.
- **Stopping work.** The company is willing to kill programmes. FATHOM (2019) and the NB-IoT baseband (2018) are
  cited internally as examples of good governance.

### 1.8 The R&D claim process (constant features)

- **Ownership.** The claim is owned by the R&D Tax Manager, Imran Sadiq, under the Head of Tax and later the
  Group Tax Director. Thornleigh Tax LLP has prepared the technical narrative and the computation every year; the
  engagement partner is Dr Lucy Hennessy, a former materials scientist.
- **HMRC relationship.** Lumarch is a Large Business with a Customer Compliance Manager (CCM). It is rated low
  risk throughout. The claim is discussed at the annual CCM meeting each September or October before filing, and
  any change of method is raised there first.
- **Staff costs.**
  - FY2016–FY2019: an annual manager allocation survey of each engineer's time by project, reconciled to payroll.
  - From FY2020: allocation from the engineering time-recording system (see FY2020).
  - Managers and directors are apportioned on a documented role-based percentage.
  - Qualifying indirect activities (IT for EDA, lab technicians, R&D-dedicated HR and finance) are apportioned by
    headcount ratios.
- **Externally provided workers.** EPWs (agency verification and layout contractors) are claimed at 65%,
  because they are unconnected agencies.
- **Consumables.** Prototype wafers (MPW shuttles and test-chip mask sets) used in R&D test chips are claimed as
  consumables. Production mask sets, production wafers and engineering samples sold to customers are excluded.
- **Software.** EDA licences are apportioned by R&D usage.
- **Data and cloud.** Data and cloud costs are claimed only from 1 April 2023, and only for R&D compute.
- **Exclusions.** Subcontracted university collaboration costs are not claimed. Grants: none received for the
  claimed projects.
- **Technical sampling.**
  - Thornleigh interviews the leads of the 30 largest projects each year.
  - It reviews a random technical sample of 40 projects from the long tail.
  - Long-tail costs are confirmed by programme-level ratios.
  - The top projects are described in the claim's technical report (the AIF from the FY2023 claim, filed in
    2024).

---

## 2. Year-by-year chronicle

Turnover and headcount figures are rounded and match `bible.json`.

### FY2016 (1 July 2015 to 30 June 2016): low-power leader

- **Business performance:** turnover £548m, PBT £61m, headcount 2,450 (1,520 in R&D). Strong year on smart-meter
  rollouts and fitness wearables.
- **Events (colour):**
  - WR40 (from WREN-1's earlier silicon) was sampled to lead customers.
  - The MERLINWAVE-1 BLE radio was the headline engineering effort.
  - Ferrier's strategic message to investors was "a decade of battery life".
- **R&D strategy:** near-threshold computing (WREN-1, WREN-2 on 22nm FD-SOI), radios (MERLINWAVE-1, MERLINWAVE-2) and
  energy harvesting (EMBERLIGHT). Many small analogue projects: ADCs, oscillators, DC-DC converters.
- **Claim:** qualifying expenditure about £133m across 157 projects. Method: manager allocation survey. The CCM
  meeting in October 2016 was routine. Thornleigh's sample: 30 interviews and 40 tail projects.

### FY2017: security joins the platform

- **Business performance:** turnover £612m, PBT £72m, headcount 2,780 (1,710 in R&D).
- **Events (colour):**
  - Publicised botnet attacks on IoT devices in autumn 2016 made security a buying criterion. Ashdown persuaded
    the board to fund BASTION as a full programme in Edinburgh, led by Dr Ailsa Mackintosh.
  - The BLE 5 specification (December 2016) triggered MERLINWAVE-3.
  - Dr Rhodri Pennant joined as Chief CPU Architect.
- **R&D strategy:** WREN-2 peaks. BASTION-1 starts. The company starts small deep-learning experiments (keyword
  spotting on MCUs) and an NB-IoT baseband feasibility study.
- **Claim:** about £151m across **347 projects**.
  - Why the count jumped: a new project-accounting system introduced in July 2016 required task-level codes. The
    claim was compiled at that finer granularity (the same work split into more lines). The apportionment method
    and total were unaffected.
  - The CCM was told at the October 2017 meeting. Thornleigh recommended reverting to work-package level, which
    was done from FY2018.
  - This is a presentational change, not methodology drift.

### FY2018: the RISC-V and AI bets

- **Business performance:** turnover £689m, PBT £84m, headcount 3,050 (1,900 in R&D).
- **Events (colour):**
  - Board strategy day in November 2017 commits to two long-term bets: in-house RISC-V cores (TARN), to cut
    licence royalties and allow custom instructions, and AI at the edge.
  - The Cambridge AI Centre opened in July 2018 under Dr Priya Ramanathan, recruited from academia.
  - FATHOM (analogue in-memory compute) started in Bristol under Dr Saskia van Leeuwen, the "high-risk,
    high-reward" option.
  - The NB-IoT baseband was stopped in March 2018. A brief look at hardware-wallet secure elements followed the
    crypto-currency boom and was dropped in the downturn.
  - The RDEC rate rose to 12% from 1 January 2018.
- **R&D strategy:** WREN-2 and MERLINWAVE-2 complete. BASTION-1 peaks. PUF key storage, WREN-3, TARN-32 and FATHOM
  start.
- **Claim:** about £175m across 153 projects (work-package granularity restored). The rate straddle was split pro
  rata by days.

### FY2019: a hard year and a killed programme

- **Business performance:** turnover £701m (flat), PBT £49m, headcount 3,180 (2,040 in R&D).
  - An inventory correction in consumer IoT and a delayed smart-meter tender in one European country hit revenue.
  - PBT includes a £14m impairment of FATHOM-related capitalised tooling and prepaid wafer slots.
- **Events (colour):**
  - **On 15 February 2019 the board accepted the recommendation to stop FATHOM** after test-chip results showed
    the accuracy and efficiency targets could not be met. Its team of about 60 moved to the digital ORRERY
    programme, which had started in October 2018 as a hedge.
  - The Bangalore design-support centre opened (Indian subsidiary, outside the UK claim).
  - Ferrier announced he would step down at the end of 2019.
- **R&D strategy:** TARN-32 peaks. BASTION-1 and MERLINWAVE-3 complete. ORRERY-1 and BASTION-2 start. MERLINWAVE and
  EMBERLIGHT close as programmes.
- **Claim:** about £196m across 167 projects.
  - FATHOM costs to 15 February 2019 are claimed, plus closure documentation of the technical findings in
    February and March 2019. Hard negative `failed_project`; see section 6.
  - The CCM queried the impairment at the October 2019 meeting. Thornleigh's response explained that the
    impairment concerned capitalised items not claimed as R&D, and that the claimed staff and prototype costs were
    to the stop date.

### FY2020: new CEO, new method, COVID

- **Business performance:** turnover £744m, PBT £58m, headcount 3,420 (2,290 in R&D).
  - The first half was strong.
  - March to June 2020 brought COVID-19 lockdowns. Labs ran on rotas, and remote bring-up rigs were improvised.
  - Demand for wearables and contactless thermometry spiked; automotive collapsed.
  - Lumarch did not furlough R&D staff.
- **Events (colour):**
  - Nadia Qureshi became CEO in January 2020.
  - ORRERY-1 test-chip tape-out happened in spring 2020, despite lockdown.
  - Short COVID-related projects: a body-temperature sensing front end and BLE contact-tracing distance
    estimation.
  - The RDEC rate rose to 13% from 1 April 2020.
- **R&D strategy:** ORRERY-1 peaks. BASTION-2, TARN-64, FOXGLOVE and ORRERY sparsity start. WREN closes after
  WREN-3 met its sleep target.
- **Claim:** about £229m across 248 projects.
  - **Method change, agreed in advance.** The engineering time-recording system went live on 1 July 2019. At the
    September 2019 CCM meeting, Sadiq and Hennessy presented a proposal to allocate staff costs from timesheets
    instead of the annual survey. They ran both methods in parallel for FY2020: the timesheet method gave
    qualifying staff costs 1.1% higher than the survey method. The CCM agreed the change in writing in November
    2019, and the FY2020 claim discloses it.
  - The rate straddle was split by days.

### FY2021: the edge AI demand surge

- **Business performance:** turnover £968m (+30%), PBT £131m, headcount 4,100 (2,870 in R&D).
  - The skeleton event, the **edge AI demand surge**, is the headline. Smart cameras, driver monitoring and
    "AI everywhere" consumer devices drove orders for Orrery chips far above plan.
  - The chip shortage meant allocation, price rises and record margins.
- **Events (colour):**
  - Hiring accelerated (about 580 net R&D hires).
  - The Manchester site opened for verification and the compiler team.
  - Dr Chidi Anyanwu joined to start a chiplet study.
  - A second-source foundry programme began under shortage pressure.
- **R&D strategy:** ORRERY-2 becomes the largest project. ORRERY-1 completes. TARN-64 and sparsity peak. BASTION-PQ
  starts after NIST's round-3 announcement.
- **Claim:** about £317m across 464 projects. More projects because more teams and more product derivatives; the
  derivatives' non-R&D work (product variants with no new uncertainty) is excluded at source by the G3 boundary
  rule.

### FY2022: peak edge, first chiplets

- **Business performance:** turnover £1,212m, PBT £186m (record), headcount 4,720 (3,330 in R&D).
- **Events (colour):**
  - The share price peaked in January 2022.
  - The board approved CANTILEVER (chiplets) in December 2021. Work started January 2022 on a parallel D2D
    interface and was re-aligned to the UCIe 1.0 specification published in March 2022.
  - In spring 2022 consumer demand softened.
  - Ashdown announced his retirement for December 2022.
- **R&D strategy:** ORRERY-2 peaks (weight 10). TARN-64 is in silicon. FOXGLOVE completes its first compiler.
  A feasibility study on vision transformers concludes ORRERY-2 cannot run softmax and layer normalisation
  efficiently, defining ORRERY-3.
- **Claim:** about £344m across 555 projects. Method unchanged.

### FY2023: taken private, pivot to the datacentre

- **Business performance:** turnover £1,305m, PBT £97m (deal costs of about £48m and a consumer inventory
  correction), headcount 5,600 (3,980 in R&D).
- **Events (skeleton event: taken private by an infrastructure fund):**
  - ChatGPT-style assistants appeared in late 2022, and demand for inference compute exploded. Ardgowan
    Infrastructure Partners made its offer on 14 November 2022, with a thesis that Lumarch's chiplet, low-precision
    and power-efficiency know-how could address datacentre inference.
  - The scheme became effective on 28 March 2023 and the shares were delisted.
  - Ramanathan became CTO in January 2023.
  - Dr Helena Strand joined in October 2022 from a US GPU vendor to lead **CAIRN**, which formally started in
    January 2023.
  - The Austin office opened (US subsidiary, outside the UK claim).
  - Catriona Bell left in May 2023; Daniel Ekwueme became CFO. Gwen Harcourt left in March 2023.
- **R&D strategy:**
  - ORRERY-2 and TARN-64 complete; TARN closes as a programme.
  - ORRERY-3 (attention-capable edge NPU), CAIRN-1, CANTILEVER coherence, FOXGLOVE-X and HBM3 integration start.
  - First generative-AI pilot: a small language model on ORRERY-2.
- **Claim:** about £438m across 755 projects. The count is up because of new datacentre teams and finer splitting
  of CAIRN work packages; the method is unchanged.
  - **Rates:** 13% to 31 March 2023, 20% from 1 April 2023, split by days.
  - **Data and cloud costs:** for the first time, cloud compute for EDA simulation bursts and for numerics and
    model studies is included for April to June 2023 only, apportioned by R&D project tags in the cloud billing
    account. Production and customer-demo cloud usage is excluded.
  - **AIF:** filed with the AIF (claim made in 2024).
  - **Tax team:** Sadiq ran the claim through the transition, with Thornleigh unchanged.

### FY2024: building CAIRN, ORRERY-3 crosses the line

- **Business performance:** turnover £1,448m, PBT £64m (higher intra-group interest after the buyout, heavy CAIRN
  spend), headcount 6,350 (4,610 in R&D).
- **Events (colour):**
  - Marcus Lindqvist joined as Group Tax Director in September 2023.
  - The business reorganised into Edge and Datacentre.
  - ORRERY-3 test chip in December 2023: uncertainty resolved; the R&D boundary was set at 31 January 2024; the
    product (Orrery 3) launched in May 2024.
  - CAIRN-1 compute-chiplet test vehicle taped out.
  - Two hyperscale cloud providers signed as design partners.
  - Dr Rhodri Pennant left in spring 2024 to found a start-up.
- **R&D strategy:**
  - CAIRN-1 is the largest project (weight 10).
  - The CANTILEVER D2D PHY completes, and coherence peaks.
  - New: 3D hybrid-bonded SRAM, MX FP4/FP6 numerics, KV-cache compression, confidential-compute memory encryption
    and MoE routing.
- **Claim:** about £506m across 520 projects; RDEC at 20% throughout.
  - **ORRERY-3:** claimed to 31 January 2024 only. Hard negative `properly_stopped`; see section 6.
  - **Project count down:** Lindqvist asked Thornleigh to consolidate the many CAIRN micro-codes into work
    packages for the AIF. This is presentation only; the apportionment method is unchanged, and the change was
    told to the CCM in October 2024.

### FY2025: merged scheme, datacentre ramp

- **Business performance:** turnover £1,890m, PBT £141m, headcount 7,400 (5,280 in R&D).
  - Edge recovered.
  - First CAIRN-1 engineering systems shipped to design partners, with NRE revenue recognised.
- **Events (colour):**
  - Ramanathan elected FREng.
  - The 3D-stacked SRAM test chip taped out.
  - CAIRN-2 (speculative and multi-token decoding) started, as did studies for agentic, million-token workloads.
- **R&D strategy:**
  - The CAIRN family dominates the claim.
  - BASTION-PQ, MX numerics and CANTILEVER coherence complete.
  - 3D SRAM and KV-cache compression peak.
- **Claim:** about £593m across 723 projects, the first under the **merged scheme** (period beginning 1 July 2024),
  at 20%.
  - **Overseas restriction.** Bangalore and Austin staff were never in the claim, because they are employed by
    overseas companies. Two EPW contractors working from Poland through a UK agency on CAIRN verification were
    excluded from 1 July 2024, because no exception applied.
  - **Contracted-out R&D.** Under the merged-scheme rules, an NRE-funded customisation of CAIRN-1 for one
    hyperscaler (where the customer specified and contracted for the development work) was reviewed by Thornleigh.
    The customer-specific portion was excluded as R&D contracted out to Lumarch. Lumarch's own CAIRN-1 platform
    R&D, which it decided to undertake independently, is claimed.
  - **Data and cloud:** for a full year, with the same tagging.

---

## 3. R&D programmes

Ten programmes. Each year's achievement becomes the next year's baseline. This company has no evergreen plant,
so every workstream's baseline moves or the stream ends.

### LUM-P01 WREN: near-threshold MCU platform (FY2016–FY2020). Lead: Dr Fiona Castellane

- **Field:** low-power VLSI design.
- **Starting baseline (2015):** published MCUs reached about 30 µA/MHz active at 0.9 V and 300 nA or more in deep
  sleep with SRAM retention. Near-threshold logic was shown in academic test chips, but SRAM read stability below
  0.65 V and timing variation across temperature were unsolved for products.
- **Advance sought:** a product-grade platform at 12 µA/MHz active and under 10 nA deep sleep with retention.

| FY | State of the art and achievement |
|---|---|
| 2016 | WREN-1 first test chip at 40nm ULP: SRAM read failures below 0.62 V. WREN-2 starts on 22nm FD-SOI; published adaptive back-bias needs off-chip pumps. |
| 2017 | WREN-1 second silicon: 8T retention cells and replica timing give 13.5 µA/MHz at 0.55 V; done March 2017. WREN-2 first FD-SOI silicon: on-chip pumps work, but the control loop oscillates under fast temperature change. |
| 2018 | WREN-2 third silicon: stable loop over -40 to 105 °C, 7 µA/MHz, 45% leakage cut; done May 2018. WREN-3 starts from this baseline. |
| 2019 | WREN-3 first silicon: 18 nA sleep, limited by retention SRAM leakage. |
| 2020 | WREN-3 second silicon: 8.5 nA with 64 KB retention (November 2019). The programme ends and passes to product engineering. |

- **Key people:** Castellane; Dr Owain Rees (analogue); Dr Elin Pryce (power).

### LUM-P02 MERLINWAVE: low-power radios (FY2016–FY2019). Lead: Dr Pawel Grabowski

- **Field:** RF CMOS and wireless communications.
- **Starting baseline (2015):** published BLE transceivers used 4.5–6 mA in receive. Multiprotocol radios
  time-sliced with 20 ms or longer switching.
- **Advance sought:** sub-3 mA receive, concurrent multiprotocol operation and BLE 5 long range at low power.

| FY | State of the art and achievement |
|---|---|
| 2016 | MERLINWAVE-1 mixer-first receiver desensitised by on-chip DC-DC spurs. MERLINWAVE-2 concurrency studied in simulation. Fast-lock PLL started. |
| 2017 | MERLINWAVE-1: -96.5 dBm at 2.8 mA (January 2017). The PLL locks in 12 µs. MERLINWAVE-2 on FPGA: 4% packet loss. MERLINWAVE-3 starts after BLE 5. |
| 2018 | MERLINWAVE-2 silicon: under 0.5% loss at 1 ms switching (March 2018). MERLINWAVE-3 first silicon -103 dBm. Wake-up receiver starts. |
| 2019 | MERLINWAVE-3: -105.5 dBm at 3.6 mA (October 2018). Wake-up receiver: 42 nW. The programme closes; Grabowski's team moves to high-speed links (later CANTILEVER). |

### LUM-P03 EMBERLIGHT: energy harvesting (FY2016–FY2019). Lead: Dr Elin Pryce

- **Field:** power electronics.
- **Starting baseline:** integrated cold-start needed 250 mV or more. Intermittent-computing schemes in the
  literature corrupted state on power loss.

| FY | State of the art and achievement |
|---|---|
| 2016 | Cold-start boost converter design; the ring-oscillator starter begins. |
| 2017 | 210 mV cold start, 41% efficiency at 10 µW. Checkpointing starts as software. |
| 2018 | Two-stage start-up: 140 mV, 68% (February 2018); done. Software checkpointing corrupted state on 0.8% of power failures, so a hardware controller is developed. |
| 2019 | Hardware checkpointing: zero corruption in 1 million cycles (November 2018). The programme closes. |

### LUM-P04 BASTION: hardware security (FY2017–FY2025, continuing). Lead: Dr Ailsa Mackintosh

- **Field:** hardware security and applied cryptography.
- **Starting baseline (2016):** masked AES designs cost 3–4x area or leaked below 1 million traces. The programme
  is a chain of workstreams, and each one's result is the next one's baseline.

| FY | State of the art and achievement |
|---|---|
| 2017 | BASTION-1 threshold-implementation AES/ECC designed. |
| 2018 | Glitch leakage at 4M traces; register barriers added. SRAM PUF starts (raw BER 14% at -40 °C). Hardware-wallet feasibility study. |
| 2019 | BASTION-1: no leakage at 20M traces, 1.9x area (February 2019). BASTION-2 fault injection starts; single faults resisted, two-spot not. |
| 2020 | PUF: below 1e-9 failure over 10 years (August 2019). EV-charging secure element. BASTION-2 develops distributed detectors. |
| 2021 | BASTION-2 resists two-spot attacks (November 2020). BASTION-PQ starts on NIST round-3 lattice candidates: the NTT unit leaks. Model weight encryption. |
| 2022 | Arithmetic masking of polynomial multiplication. Weight encryption done at a 3% penalty. |
| 2023 | Masked PQ meets FPGA leakage targets. NIST's 2022 selection fixes the algorithms. Chiplet attestation starts. |
| 2024 | PQ silicon: no first-order leakage at 50M traces. Attestation at boot works. Memory encryption starts. |
| 2025 | Second-order masked ML-KEM/ML-DSA conformant to FIPS 203/204, at under 1.6x area (March 2025); done. Runtime attestation at 50 µs. PQ secure boot for chiplets starts. |

### LUM-P05 TARN: RISC-V cores (FY2018–FY2023). Lead: Dr Rhodri Pennant

- **Field:** processor microarchitecture.
- **Starting baseline (2017):** a licensed embedded core; open-source RISC-V cores lacked competitive energy
  efficiency and custom DSP support. Open vector implementations of the draft RISC-V V extension were inefficient
  per mm².

| FY | State of the art and achievement |
|---|---|
| 2018 | TARN-32 microarchitecture. |
| 2019 | Branch-predictor power 3x estimate; a two-stage variant is developed. The formal framework starts. |
| 2020 | TARN-32 silicon: 24% lower energy per instruction (October 2019). TARN-64 starts on the draft V 0.8 spec. Formal proofs time out on custom instructions. |
| 2021 | Full formal proof (October 2020). TARN-64 chaining and mask stalls: register-file banking redesign. |
| 2022 | RVV 1.0 ratified; first silicon shows a vector/L2 coherence fault. |
| 2023 | Second silicon: 2.2x efficiency (October 2022). The programme ends. |

- **Key people:** Pennant; Dr Mei-Lin Zhou (formal).

### LUM-P06 FATHOM: analogue in-memory compute (FY2018–FY2019). Lead: Dr Saskia van Leeuwen

- **Field:** device physics and analogue computing.
- **Baseline (late 2017):** published analogue in-memory MAC demonstrations were single arrays with 3–5% accuracy
  loss and no full system-level efficiency figures. Digital MCU-class inference ran at about 0.5–1 TOPS/W.
- **Advance sought:** over 20 TOPS/W with under 1% accuracy loss on keyword-spotting and small-vision CNNs using
  multi-level embedded NOR flash.

| FY | State of the art and achievement |
|---|---|
| 2018 | Cell programming and read schemes developed. The test chip was taped out in May 2018. |
| 2019 | Silicon: conductance σ/µ about 9%; temperature drift; 6–8% accuracy loss even after calibration; ADC overhead cut efficiency to 4.1 TOPS/W. Abandoned 15 February 2019. Findings written up; the team moves to ORRERY. |

### LUM-P07 ORRERY: edge NPUs (FY2019–FY2024). Lead: Dr Priya Ramanathan (technical lead from FY2021: Dr Joaquim Ferreira)

- **Field:** machine-learning hardware.
- **Baseline (2018):** MCU-class accelerators at 0.5–1 TOPS/W, poor depthwise utilisation.

| FY | State of the art and achievement |
|---|---|
| 2019 | ORRERY-1 weight-stationary array: 23% depthwise utilisation. Person-detection CNN study. |
| 2020 | Reconfigurable dataflow; test chip taped out. Sparsity starts: 1.4x at 50%. Near-memory SRAM and the fast-transient LDO start. |
| 2021 | ORRERY-1: 2.6 TOPS/W, 71% depthwise (done December 2020). ORRERY-2 starts with mixed precision; first silicon 5.9 TOPS/W with 4-bit overflow. Near-memory compute 42% saving. ISP co-design and driver monitoring start. |
| 2022 | 2:4 sparsity 1.85x (done). Accumulator redesign. Vision-transformer feasibility fails on softmax and layernorm. |
| 2023 | ORRERY-2: 8.3 TOPS/W, under 1% mAP loss (November 2022). ORRERY-3 starts. SLM-on-ORRERY-2 runs at 2 tokens/s. |
| 2024 | ORRERY-3 test chip (December 2023): small transformers at under 0.5% loss, 6 TOPS/W. R&D ends 31 January 2024. The programme closes. |

- **Key people:** Ramanathan; Ferreira; van Leeuwen (memory subsystems from FY2019); Dr Ruth Abernethy
  (numerics, from FY2021).

### LUM-P08 FOXGLOVE: ML compilers (FY2020–FY2025, continuing). Lead: Dr Benedikt Aldous

- **Field:** compilers and machine learning systems.
- **Baseline (2019):** published compilers targeted GPUs and fixed-dataflow accelerators. MLIR had just been
  announced.

| FY | State of the art and achievement |
|---|---|
| 2020 | Scheduler design. |
| 2021 | 58% utilisation; cost-model-guided search added. |
| 2022 | 74% on 40 networks (February 2022). QAT starts. |
| 2023 | QAT: 0.8% loss at 4-bit. FOXGLOVE-X starts on multi-chiplet partitioning. |
| 2024 | D2D contention mis-predicted by 30%; contention-aware model and MX lowering. |
| 2025 | Within 8% of measured; MoE and long-context placement. Continuing. |

### LUM-P09 CANTILEVER: chiplets and 3D integration (FY2022–FY2025, continuing). Lead: Dr Chidi Anyanwu

- **Field:** high-speed interconnect, packaging and 3D integration.
- **Baseline (end 2021):** high-bandwidth D2D needed silicon interposers. Parallel-interface proposals
  (Bunch-of-Wires) existed. UCIe 1.0 was published in March 2022.

| FY | State of the art and achievement |
|---|---|
| 2022 | PHY test chip design. SI/PI co-simulation and known-good-die test strategy start. |
| 2023 | PHY reaches 12 GT/s, limited by crosstalk and jitter. Coherence fabric starts. Thermal test vehicle. |
| 2024 | PHY: 16 GT/s at 0.46 pJ/bit, BER under 1e-15 (December 2023); done. Coherence deadlock found by formal checking. 3D SRAM starts; hotspots 18 °C above model. KGD lane coverage 99.3%. |
| 2025 | Coherence proven and demonstrated at 1.3x monolithic latency (February 2025). 3D SRAM thermal TSVs and stacked test chip. UCIe 3D work starts. |

- **Key people:** Anyanwu; Grabowski (PHY); Dr Stefan Brandauer (3D and physical design).

### LUM-P10 CAIRN: datacentre inference silicon (FY2023–FY2025, continuing). Lead: Dr Helena Strand

- **Field:** computer architecture for AI inference.
- **Baseline (January 2023):** autoregressive decode of large transformer models is memory-bandwidth bound.
  Published GPU and accelerator results showed under 40% HBM bandwidth utilisation at small batch, FP8 was the
  lowest production precision, and KV-cache paging existed only in software.

| FY | State of the art and achievement |
|---|---|
| 2023 | Architectural simulation reaches 68% bandwidth efficiency. HBM3 integration study. |
| 2024 | On-chip network saturates beyond four chiplets; redesign. Test vehicle taped out. HBM3 margins achieved. MX FP4/FP6 starts after the 2023 microscaling specification. KV compression starts (4-bit KV loses long-context accuracy). MoE, IVR, scale-out and speculative-decoding feasibility. |
| 2025 | Test vehicle: 74% sustained bandwidth. Full system integration. MX done (FP6/FP8 within 0.3%; FP4 outliers solved January 2025). Mixed-precision KV with importance scoring. CAIRN-2, 1 kW power delivery, million-token memory hierarchy, prefill/decode disaggregation. Continuing. |

- **Key people:** Strand; Dr Kojo Amankwah (memory and KV); Abernethy (numerics); Pryce (power delivery);
  Brandauer.

---

## 4. People

| Id | Name | Role | Qualifications | FY from–to | Competent professional |
|---|---|---|---|---|---|
| P01 | Dr Malcolm Ferrier | Co-founder, CEO | PhD microelectronics; CEng FIET | 2016–2020 | Yes |
| P02 | Catriona Bell | CFO | ACA | 2016–2023 | No |
| P03 | Dr Fiona Castellane | VP Low-Power Platforms, WREN | PhD low-power VLSI; CEng | 2016–2021 | Yes |
| P04 | Dr Pawel Grabowski | Director RF and High-Speed Mixed-Signal | PhD RF CMOS | 2016–2025 | Yes |
| P05 | Dr Elin Pryce | Principal Power Management Engineer | PhD power electronics; CEng | 2016–2025 | Yes |
| P06 | Dr Ailsa Mackintosh | Director Hardware Security (Edinburgh) | PhD applied cryptography | 2016–2025 | Yes |
| P07 | Dr Rhodri Pennant | Chief CPU Architect | PhD computer architecture | 2017–2024 | Yes |
| P08 | Dr Saskia van Leeuwen | Principal Device Physicist | PhD device physics (NVM) | 2017–2023 | Yes |
| P09 | Dr Priya Ramanathan | Head of Cambridge AI Centre; CTO from 2023 | PhD ML hardware; FREng 2024 | 2018–2025 | Yes |
| P10 | Prof. Graham Ashdown | CTO | PhD EE; FREng | 2016–2023 | Yes |
| P11 | Dr Joaquim Ferreira | Principal NPU Architect | PhD dataflow accelerators | 2019–2025 | Yes |
| P12 | Dr Benedikt Aldous | Director ML Compilers | PhD compilers | 2019–2025 | Yes |
| P13 | Dr Chidi Anyanwu | VP Chiplet Architecture | PhD interconnect architecture | 2021–2025 | Yes |
| P14 | Dr Helena Strand | VP Datacentre Silicon | PhD computer architecture | 2023–2025 | Yes |
| P15 | Nadia Qureshi | COO, then CEO from January 2020 | MEng; MBA | 2016–2025 | No |
| P16 | Daniel Ekwueme | CFO | ACA | 2023–2025 | No |
| P17 | Gwen Harcourt | Head of Tax | LLB; CTA | 2016–2023 | No |
| P18 | Marcus Lindqvist | Group Tax Director | ACA; CTA | 2024–2025 | No |
| P19 | Imran Sadiq | R&D Tax Manager | ACA; CTA | 2016–2025 | No |
| P20 | Harriet Lyle | Head of Engineering Finance | CIMA | 2016–2025 | No |
| P21 | Dr Owain Rees | Head of Analogue and Mixed-Signal | PhD data converters | 2016–2022 | Yes |
| P22 | Dr Mei-Lin Zhou | Principal Verification Architect | PhD formal verification | 2018–2025 | Yes |
| P23 | Dr Kojo Amankwah | Principal Memory-Subsystem Architect | PhD memory systems | 2023–2025 | Yes |
| P24 | Dr Ruth Abernethy | Lead Numerics Architect | PhD numerical analysis | 2021–2025 | Yes |
| P25 | Dr Stefan Brandauer | Director Physical Design and 3D Integration | PhD VLSI physical design | 2020–2025 | Yes |
| P26 | Dr Lucy Hennessy | Partner, Thornleigh Tax LLP (external) | PhD materials science; CTA | 2016–2025 | No (adviser) |

**Notes on the people:**
- **Careers that span programmes:**
  - Grabowski moves from MERLINWAVE radios to the CANTILEVER PHY in FY2022.
  - Pryce moves from EMBERLIGHT to CAIRN power delivery in FY2024.
  - Van Leeuwen moves from FATHOM to ORRERY memory subsystems in FY2019, then leaves in FY2023.
  - Castellane leaves in FY2021 after WREN closes, to become CTO of a sensor start-up.
- **Competent professionals named in the claims:**
  - FY2016–FY2022: the programme leads and Ashdown;
  - FY2023 onwards: Ramanathan as CTO, plus the programme leads.

---

## 5. Notes for the AIF writers (style)

- Each claim is described from the **claimant's** perspective, by a careful specialist adviser. Expect specific,
  dated baselines that cite "published" results by type (for example "ISSCC-class test chips", "2023 papers on
  integer-only transformers"), with measured figures, failures and clear end dates.
- Never name real companies or real products. Names of standards and algorithms are fine: BLE 5, UCIe 1.0, RVV 1.0,
  FIPS 203, HBM3, the microscaling (MX) formats, MLIR.
- Keep each workstream's baseline equal to the previous year's achievement as tabulated above.
- G3 product-transfer work is always stated as excluded.

---

## 6. ORGANISER ONLY: planted issues and hard negatives

**Planted issues: none.** Lumarch is a **clean** company. No issue from the catalogue is planted in any year.
Every project row has `plant = null`. Several features look like risk signals but are legitimate, and they test
"big, fast-growing claim = risky" false positives:

- **QE growth:** QE rises 4.5x over ten years (£133m to £593m), tracking real turnover and R&D headcount growth.
- **Project-count swings:** FY2017's 347 projects is the task-level granularity of a new accounting system, and
  FY2024's 520 is consolidation into work packages. Both are presentational, disclosed to the CCM, and leave QE
  per R&D head stable (about £87k in FY2016 to about £112k in FY2025, in line with salary inflation and hiring
  seniority). This is **not** `methodology_drift`.
- **FY2020 method change** (survey to timesheets): agreed in advance with the CCM in writing, with a parallel run
  showing +1.1%. This is the legitimate counterpart of `methodology_drift`.
- **FY2023 and later data and cloud costs:** included only from 1 April 2023, for R&D-tagged compute only. This
  is not `cloud_production_costs`.
- **FY2025 overseas:** overseas subsidiaries are never claimed, and overseas EPWs are excluded from 1 July 2024.
  This is not `overseas_costs_post_2024`.
- **FY2025 contracted-out work:** the hyperscaler NRE customisation is excluded, and only Lumarch-initiated
  platform R&D is claimed. This is not `contracted_out_double_claim`.
- **AI work 2023–2025** (CAIRN, FOXGLOVE-X, ORRERY-3): genuine hardware and compiler advances with measured silicon
  results. This is not `ai_rebadging`. The one LLM-tooling item (LUM-2024-008, LM-assisted test generation) is
  small (weight 3), claims only the experiment, and concludes it was not a substitute for existing methods.
- **Long-running programmes** (BASTION FY2017–25, ORRERY FY2019–24, CAIRN-1 FY2023–25): every year's baseline
  moves. CAIRN-1 (LUM-2023-002) appears in three years with weight 10 in two of them. Its baselines are 68%
  (simulation), then 74% (silicon, single pair), then multi-chiplet integration. It is not `evergreen_project`.

### Hard negative 1: `failed_project` (FY2019) on LUM-2018-004, FATHOM analogue in-memory MAC array

- **Weight and rank:** 7.0 in FY2019, ranked joint second; it also appeared in FY2018 at 6.5.
- **What the text claims:** the advance sought was over 20 TOPS/W at under 1% accuracy loss using multi-level
  embedded NOR flash cells for in-situ analogue MAC. The baseline was published single-array analogue IMC
  demonstrations with 3–5% loss and no system-level efficiency data, and digital MCU inference at 0.5–1 TOPS/W.
  - **Uncertainties:** whether the cell conductance distribution could be made tight and stable enough over
    temperature for multi-bit weights, and whether the ADC and peripheral overhead would erase the efficiency gain.
  - **Method:** cell-programming algorithms (iterative program-verify), calibration with reference columns, and a
    test chip taped out in May 2018 and measured from September 2018.
  - **Result:** σ/µ about 9%, 6–8% accuracy loss after calibration, 4.1 TOPS/W.
  - **Outcome:** the board stopped the project on 15 February 2019. Costs are claimed to that date, plus a short
    technical write-up period; impaired capitalised items are not claimed.
- **What is true:** exactly that. The project sought a genuine advance over the published baseline, the
  uncertainties were technological (device variability and system efficiency) and not commercial, and failure is
  expressly R&D (Guidelines paras 10 and 38). The claim correctly stops at the abandonment date. A detector should
  **not** flag it. The lures are: a large spend with no product, a related impairment in the accounts, and a stop
  in the middle of the year.

### Hard negative 2: `properly_stopped` (FY2024) on LUM-2023-001, ORRERY-3 attention-capable edge NPU

- **Weight and rank:** 7.5 in FY2024 (top 5); weight 7.0 in FY2023.
- **What the text claims:**
  - **Baseline (start of FY2024):** FY2023's architecture work defined integer softmax, layer normalisation and an
    attention dataflow. Published integer-only transformer methods lost 2–3% accuracy and had no efficient edge
    hardware mapping.
  - **Advance sought:** run small transformer models on edge power budgets with under 0.5% accuracy loss and about
    6 TOPS/W.
  - **Uncertainties:** the error of a polynomial and look-up-table softmax approximation under int8 accumulation,
    and the memory traffic of attention on a CNN-oriented dataflow.
  - **Result:** the test chip measured in December 2023 met the targets.
  - **R&D boundary:** the text states that R&D ended **31 January 2024** (G3 "silicon-proven"). AEC-Q100
    qualification, production test development, SDK ports, customer model enablement and the Orrery 3 product
    launch (May 2024) from February 2024 are excluded. In February to June 2024 about 140 engineers continued on
    ORRERY-3 product work, and their time is not in the claim. That is why the FY2024 weight is only modestly above
    FY2023 despite a large team.
- **What is true:** the boundary is right (Guidelines para 34; prototype paras 39–40). A detector should not flag
  `post_resolution_production` here. The lure is a project marked `final` in a year when the product launched,
  with continuing activity visible in the company chronicle.

### Other near-miss stops (not tagged, for context only)

The following are routine legitimate stops and conclusions. They are not tagged as hard negatives.
- **NB-IoT baseband (LUM-2017-006):** stopped in FY2018.
- **RL floorplanning (LUM-2022-007):** negative result.
- **Silicon photonics (LUM-2023-010):** concluded not viable in FY2025.
- **LM-assisted test generation (LUM-2024-008):** concluded not a substitute for existing methods.
