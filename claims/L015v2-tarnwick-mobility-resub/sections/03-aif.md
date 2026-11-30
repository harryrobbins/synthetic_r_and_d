## 3. Additional Information Form

### 3.1 Company

| Field | Entry |
|---|---|
| Company name | Tarnwick Mobility Systems Ltd |
| Company number | ZZ257105 |
| Corporation tax UTR | 9999926600 |
| Registered office | Unit 12, Wrenfield Technology Park, Wrenfield Road, Stourcastle ZZ43 1QN |
| Incorporated | 9 June 2014 |
| Accounting period | 1 November 2024 to 31 October 2025 |
| SIC code | 29320 |
| VAT registration | GB 999 257 105 |
| PAYE reference | 999/ZZ25710 |
| Repayment bank account (updated) | Sort code 00-00-58, account ending 3917 |
| Scheme | Merged scheme |
| Headcount | 111 (medium-sized enterprise) |
| First-time claimant | Yes |
| Claim notification | 12 March 2026 (see section 2) |
| Claim type | Amended claim, superseding the claim filed 1 October 2026 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Pauline Sedgwick |
| Role | Finance Director |
| Telephone | 01632 960 271 |
| Email | finance@tarnwick-mobility.example |

### 3.3 Agents

| Field | Entry |
|---|---|
| Current agent | Claimwise Innovation Ltd, R&D tax specialists |
| Lead adviser | Jemima Strachan |
| Agent reference | CW/TMS/26-0457 |
| Telephone | 01632 960 905 |
| Fee basis | Contingent: 28% of relief obtained |
| Previous agent (original claim of 1 October 2026) | Pellow & Strand Chartered Accountants, fixed fee |
| Agents named on this form | Pellow & Strand Chartered Accountants; Claimwise Innovation Ltd |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Martin Aldous-Rowe |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for the claim; chairs the board that approved the amendment |

### 3.5 Competent professionals

- **Dr Tomasz Wieczorek**, Principal Engineer, electronics and software: holds a PhD in power electronics and battery estimation and has fourteen years' experience in automotive battery management. Led TMS-P1.
- **Dr Imran Qureshi**, Principal Engineer, thermal and structures: holds a PhD in heat transfer and has twelve years in automotive thermal systems and composites. Led TMS-P2.
- **Dr Rosalind Hartnell**, Technical Director: holds a PhD in electrochemical engineering and oversaw both programmes.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £1,238,129 |
| Externally provided workers | £8,300 |
| Contracted-out R&D (subcontractors) | £133,300 |
| Consumables | £188,100 |
| Software | £39,100 |
| Data licences and cloud computing | £19,600 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,626,529** |

### 3.7 Funding

The company received no grant or subsidy. It paid for both programmes itself and carried the technical and commercial risk on each.

### 3.8 Projects

#### Project 1: VOLTAMESH – proprietary cell-level state estimation and active balancing for a 400 V pack

**Main field of science or technology.** Electrical engineering, covering battery state estimation, real-time embedded control and power electronics.

**Baseline.** Current production battery management systems work out state of charge for a 96-cell-series pack by coulomb counting with open-circuit-voltage correction, and that method drifts into a 4% to 6% error as cells age at different rates. The cutting-edge academic observers need a temperature sensor on every cell, or a full thermal model too heavy for an automotive controller. Commercial 3 A active balancers stand more than 20 mm tall and need shielding to pass CISPR 25 class 4. Our review of 31 papers, two purchased competitor units and six balancing integrated circuits turned up nothing that combines cell-level accuracy from one sensor per twelve cells, in real time, with a slim, shield-free balancer.

**Advance sought.** A bespoke estimator that pairs an electro-thermal observer with a proprietary AI correction network, running in 8 ms on a 300 MHz automotive microcontroller and aiming for 1.5% RMS cell state-of-charge error and 2.0 K core-temperature error across -10 °C to 45 °C and 20% fade. Alongside it sits a 3 A bidirectional balancer at 91% efficiency or better, within 14 mm, passing class 4 emissions unshielded. This is a leap past the state of the art in compact battery management: fewer sensors, less mass, less wasted energy, and a system that stays accurate as the pack ages, which no commercially available management system does today.

**Uncertainties.** It was not known whether the sparse-sensing observer could ever become observable enough to hold 2 K through transients and ageing. Nor was it clear whether adaptive parameters and the learned correction would stay stable under noise while still fitting the 8 ms budget, or whether a slim 3 A converter could reach 91% efficiency and the emissions limits and be delivered within the time and budget available. The questions feed into one another: lowering the balancer's height raises switching frequency and couples the power stage to the sensing harness, while richer estimation eats into the computing budget. A competent professional could not settle these from published data or calculation alone, so real cells and hardware experiments were needed.

**How and when the uncertainties were resolved.** Between November 2024 and September 2025 the team characterised 240 cells and went through four generations of observer (4.8 K, 3.1 K, 2.3 K and, at last, 1.9 K on the hardware-in-the-loop bench by April 2025). They fixed an adaptation divergence through covariance bounding and cut the learned correction from 11.4 ms to 7.2 ms by pruning. The balancer went through three board revisions between February and June 2025, reaching 91.6% efficiency and a 1.5 dB emissions margin, independently measured. In August 2025 the 96-cell demonstrator, run on a drive-cycle rig with two aged modules at 15% and 20% fade, confirmed 1.3% RMS state-of-charge error and 1.8 K temperature error. The technical steering group reviewed and closed the programme on 25 September 2025.

#### Project 2: COLDSPINE – bespoke lightweight structural pack enclosure with integrated cooling and propagation barriers

**Main field of science or technology.** Mechanical engineering, spanning thermal management, composite and metal structures, and the design of thermal runaway barriers.

**Baseline.** The incumbent 62 kWh enclosure is built from a welded steel tray, a brazed aluminium cold plate fitted separately and 3 mm module barriers. It weighs 55 kg and shows a 5.4 K cell temperature spread at 2C charge. Published work deals with composite structure and cooling on their own, relies on constant-width channels in metal, and finds that thin barriers (aerogel, mica, ceramic paper) delay module-level propagation without stopping it. We found no source describing a composite-aluminium joint that carries a coolant path through -40 °C to 85 °C cycling. Composite enclosures so far are one-off bespoke builds for premium vehicles, and none brings structure, cooling and barriers together in a single moulding at this mass.

**Advance sought.** A leading-edge, integrated enclosure and cooling system weighing 41 kg or less, a 25% cut, keeping cell spread to 3 K at 2C charge with flow within 8 L/min and pressure within 40 kPa. It must give at least 20 minutes without propagation at module level using 1.2 mm barriers, and its composite-aluminium joint must keep IP67 and coolant sealing through 3,000 thermal cycles and ISO 16750-3 vibration. Meeting all four at once would be a step-change in pack energy density and safety for commercial vehicles, and would set a new benchmark for compact structural battery enclosures.

**Uncertainties.** Open questions included whether a 1.2 mm barrier could stop propagation without blocking normal heat extraction, whether channels moulded into a composite floor could even out temperatures inside the pressure budget, and whether the joint would keep its seal across 3,000 cycles. In each case it was also unclear whether the target could be reached within the time and budget on hand. Barrier insulation and heat extraction place opposing demands on the materials. The composite floor moulding resembles no published cooling geometry, and the joint must bear both structure and coolant. Skilled professionals could not work these out from existing knowledge, so the answers came from designing, building and testing prototypes in a planned sequence of iterations.

**How and when the uncertainties were resolved.** Hot-plate and three-cell tests in February 2025 showed aerogel letting propagation through at 6 minutes and a mica-intumescent laminate at 11. A laminate of mica, ceramic fibre and phase-change material (B3) reached 24 minutes at module level in May 2025. By March 2025 cold plate C2 had reached 3.4 K and 38 kPa, and a manifold baffle plus a wider plate contact area improved it further. In April 2025 a bonded and clinched joint came through 3,000 cycles on coupons. Between September and October 2025 the final prototype pack passed thermal cycling and vibration, with a 2.8 K spread and 40.3 kg, and design was frozen on 17 October 2025. Mass was 27% below the incumbent and pressure drop was 37 kPa, so every element of the advance was delivered.
