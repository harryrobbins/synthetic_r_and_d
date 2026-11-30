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

Three people stand behind the technical work. Dr Tomasz Wieczorek, Principal Engineer for electronics and software, holds a PhD in power electronics and battery estimation and spent fourteen years in automotive battery management; he led TMS-P1. Dr Imran Qureshi, Principal Engineer for thermal and structures, holds a PhD in heat transfer and brings twelve years of automotive thermal systems and composites work; he led TMS-P2. Dr Rosalind Hartnell, the Technical Director, holds a PhD in electrochemical engineering and oversaw both programmes.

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

Both programmes were paid for entirely by the company, which took on all of the technical and commercial risk. No grant or subsidy was received.

### 3.8 Projects

#### Project 1: VOLTAMESH – proprietary cell-level state estimation and active balancing for a 400 V pack

**Main field of science or technology.** Electrical engineering, namely battery state estimation, embedded real-time control and power electronics.

**Baseline.** Production battery management still relies on coulomb counting with open-circuit-voltage correction to find state of charge in a 96-cell-series pack, and that drifts to a 4% to 6% error as cells age at different rates. The cutting-edge academic observers either need a temperature sensor on every cell or a full thermal model too heavy for an automotive controller. Commercial 3 A active balancers stand more than 20 mm tall and need shielding to pass CISPR 25 class 4. We reviewed 31 papers, bought two competitor units and examined six balancing integrated circuits, and none offered cell-level accuracy from one sensor per twelve cells, in real time, with a slim balancer that needs no shielding.

**Advance sought.** The goal is a bespoke estimator that combines an electro-thermal observer with a proprietary AI correction network. It should run in 8 ms on a 300 MHz automotive microcontroller and deliver 1.5% RMS cell state-of-charge error and 2.0 K core-temperature error across -10 °C to 45 °C and 20% fade. Next to it sits a 3 A bidirectional balancer, at 91% efficiency or better, within 14 mm, passing class 4 emissions unshielded. Taken together, this would be a large jump beyond the state of the art in compact battery management: fewer sensors, lower mass, less energy lost, and a system that stays accurate as the pack ages, which no management system on the market manages today.

**Uncertainties.** Three questions were open:

- whether the sparse-sensing observer could become observable enough to hold 2 K through transients and ageing;
- whether adaptive parameters and the learned correction would stay stable under noise while still fitting the 8 ms budget;
- whether a slim 3 A converter could reach 91% efficiency and the emissions limits, and be delivered within the time and budget.

The three are tangled together. A shorter balancer means a higher switching frequency and a power stage coupled to the sensing harness, and richer estimation uses up the computing budget. Published data and calculation alone could not settle them, so they needed experiments on real cells and hardware.

**How and when the uncertainties were resolved.** Between November 2024 and September 2025 the team characterised 240 cells and worked through four generations of observer. The last of these reached 1.9 K on the hardware-in-the-loop bench by April 2025, after 4.8 K, 3.1 K and 2.3 K along the way. Covariance bounding fixed an adaptation divergence, and pruning took the learned correction from 11.4 ms down to 7.2 ms. Across three balancer board revisions from February to June 2025, efficiency rose to 91.6% with a 1.5 dB emissions margin, measured independently. In August 2025 the 96-cell demonstrator, run on a drive-cycle rig with two aged modules at 15% and 20% fade, confirmed 1.3% RMS state-of-charge error and 1.8 K temperature error. The technical steering group closed the programme on 25 September 2025.

#### Project 2: COLDSPINE – bespoke lightweight structural pack enclosure with integrated cooling and propagation barriers

**Main field of science or technology.** Mechanical engineering, drawing on thermal management, composite and metal structures, and thermal runaway barrier design.

**Baseline.** Published literature treats composite structure and cooling as separate subjects, relies on constant-width channels in metal, and reports that thin barriers (aerogel, mica, ceramic paper) slow module-level propagation without stopping it. Composite enclosures to date are one-off bespoke builds for premium vehicles. We found no source on a composite-aluminium joint carrying a coolant path through -40 °C to 85 °C cycling, and nothing combining structure, cooling and barriers in one moulding at this mass. The incumbent 62 kWh enclosure is a welded steel tray with a separate brazed aluminium cold plate and 3 mm module barriers. It weighs 55 kg and shows a 5.4 K cell temperature spread at 2C charge.

**Advance sought.** The aim is an integrated enclosure and cooling system that delivers four things together:

- mass at or below 41 kg, a 25% reduction;
- cell spread held to 3 K at 2C charge, with flow within 8 L/min and pressure within 40 kPa;
- at least 20 minutes without propagation at module level, using 1.2 mm barriers;
- a composite-aluminium joint keeping IP67 and coolant sealing through 3,000 thermal cycles and ISO 16750-3 vibration.

Achieving all four at once would be a step-change in pack energy density and safety for commercial vehicles, and a new benchmark for compact structural battery enclosures.

**Uncertainties.** Nobody could say whether a 1.2 mm barrier would stop propagation without also choking normal heat extraction, whether channels moulded into a composite floor could balance temperatures within the pressure budget, or whether the joint would hold its seal over 3,000 cycles. Each of these also raised the question of whether the target could be reached inside the available time and budget. Barrier insulation and heat extraction pull the materials in opposite directions, the composite floor is unlike any published cooling geometry, and the joint has to carry both structure and coolant. Competent professionals could not deduce any of this from existing knowledge, so prototypes were designed, built and tested in an ordered series of iterations.

**How and when the uncertainties were resolved.** Hot-plate and three-cell tests in February 2025 showed aerogel propagating at 6 minutes and a mica-intumescent laminate at 11. By May 2025 a laminate of mica, ceramic fibre and phase-change material (B3) had reached 24 minutes at module level. Cold plate C2 reached 3.4 K and 38 kPa by March 2025, and then improved with a manifold baffle and a larger plate contact area. In April 2025 a bonded and clinched joint got through 3,000 cycles on coupons. The final prototype pack passed thermal cycling and vibration in September and October 2025, with a 2.8 K spread and 40.3 kg, and design was frozen on 17 October 2025. Mass was 27% below the incumbent and pressure drop was 37 kPa, so every element of the advance was met.
