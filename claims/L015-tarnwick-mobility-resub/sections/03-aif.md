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

- **Dr Tomasz Wieczorek**, Principal Engineer, electronics and software: PhD in power electronics and battery estimation, fourteen years in automotive battery management. Directed TMS-P1.
- **Dr Imran Qureshi**, Principal Engineer, thermal and structures: PhD in heat transfer, twelve years in automotive thermal systems and composites. Directed TMS-P2.
- **Dr Rosalind Hartnell**, Technical Director: PhD in electrochemical engineering; oversight of both programmes.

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

No grant or subsidy was received. The programmes were fully funded by the company, which carried the technical and commercial risk of both.

### 3.8 Projects

#### Project 1: VOLTAMESH – proprietary cell-level state estimation and active balancing for a 400 V pack

**Main field of science or technology.** Electrical engineering: battery state estimation, embedded real-time control and power electronics.

**Baseline.** Today's production battery management systems estimate state of charge for a 96-cell-series pack by coulomb counting with open-circuit-voltage correction, which drifts to 4% to 6% error as cells age at different rates. The cutting-edge academic observers need a temperature sensor on every cell, or a full thermal model too heavy for an automotive controller. Commercial active balancers rated at 3 A stand more than 20 mm tall and need shielding to pass CISPR 25 class 4. Our review of 31 papers, two purchased competitor units and six balancing integrated circuits found nothing offering cell-level accuracy from one sensor per twelve cells, in real time, with a slim, shield-free balancer.

**Advance sought.** A bespoke estimator combining an electro-thermal observer with a proprietary AI correction network, running in 8 ms on a 300 MHz automotive microcontroller, to deliver 1.5% RMS cell state-of-charge error and 2.0 K core-temperature error across -10 °C to 45 °C and 20% fade; plus a 3 A bidirectional balancer at 91% efficiency or better, within 14 mm, passing class 4 emissions unshielded. This leaps beyond the state of the art in compact battery management: fewer sensors, lower mass, less wasted energy, and a system that stays accurate as a pack ages, which no commercially available management system does today.

**Uncertainties.** It was uncertain whether the sparse-sensing observer could ever be made observable enough to hold 2 K through transients and ageing; whether adaptive parameters and the learned correction would remain stable under noise and still fit the 8 ms budget; and whether a slim 3 A converter could be achieved at 91% efficiency and within emissions limits, and delivered within the time and budget available. Each question interacts with the others: reducing balancer height raises switching frequency and couples the power stage to the sensing harness, while richer estimation consumes the computing budget. These could not be resolved by a competent professional from published data or by calculation alone, and needed experimental work on real cells and hardware.

**How and when the uncertainties were resolved.** From November 2024 to September 2025 the team characterised 240 cells, iterated four observer generations (4.8 K, 3.1 K, 2.3 K and finally 1.9 K on the hardware-in-the-loop bench by April 2025), solved an adaptation divergence by covariance bounding, and pruned the learned correction from 11.4 ms to 7.2 ms. The balancer went through three board revisions between February and June 2025, reaching 91.6% efficiency and a 1.5 dB emissions margin, independently measured. The 96-cell demonstrator, run on a drive-cycle rig with two aged modules at 15% and 20% fade, confirmed 1.3% RMS state-of-charge error and 1.8 K temperature error in August 2025. The programme was reviewed and closed by the technical steering group on 25 September 2025.

#### Project 2: COLDSPINE – bespoke lightweight structural pack enclosure with integrated cooling and propagation barriers

**Main field of science or technology.** Mechanical engineering: thermal management, composite and metal structures, and thermal runaway barrier design.

**Baseline.** The incumbent 62 kWh enclosure uses a welded steel tray, a separate brazed aluminium cold plate and 3 mm module barriers, at 55 kg and a 5.4 K cell temperature spread at 2C charge. The published literature treats composite structure and cooling separately, uses constant-width channels in metal, and reports thin barriers (aerogel, mica, ceramic paper) delaying but not stopping module-level propagation. No source we found describes a composite-aluminium joint carrying a coolant path through -40 °C to 85 °C cycling. Existing composite enclosures are bespoke one-offs for premium vehicles, and none combines structure, cooling and barriers in one moulding at this mass.

**Advance sought.** A cutting-edge, integrated enclosure and cooling system at or below 41 kg (a 25% reduction), holding cell spread to 3 K at 2C charge within 8 L/min and 40 kPa, with 1.2 mm barriers giving at least 20 minutes without propagation at module level, and a composite-aluminium joint keeping IP67 and coolant sealing through 3,000 thermal cycles and ISO 16750-3 vibration. Achieving all four together would deliver a step-change in pack energy density and safety for commercial vehicles, and sets a new benchmark for compact structural battery enclosures.

**Uncertainties.** It was uncertain whether a 1.2 mm barrier could resist propagation without choking normal heat extraction; whether channels moulded into a composite floor could balance temperatures within the pressure budget; and whether the joint would hold its seal over 3,000 cycles, in each case whether the target could be achieved within the available time and budget. Barrier insulation and heat extraction pull the material properties in opposite directions, the composite floor moulding is unlike any published cooling geometry, and the joint has to carry both structure and coolant. Competent professionals could not deduce the answers from existing knowledge, so the answers were sought by designing, building and testing prototypes in an ordered series of iterations.

**How and when the uncertainties were resolved.** Hot-plate and three-cell testing in February 2025 showed aerogel propagating at 6 minutes and a mica-intumescent laminate at 11; a mica, ceramic-fibre and phase-change laminate (B3) achieved 24 minutes at module level in May 2025. Cold plate C2 reached 3.4 K and 38 kPa by March 2025, improved by a manifold baffle and larger plate contact area. A bonded and clinched joint passed 3,000 cycles on coupons in April 2025. The final prototype pack passed thermal cycling and vibration and delivered a 2.8 K spread and 40.3 kg in September to October 2025; design freeze followed on 17 October 2025. Mass fell 27% against the incumbent and pressure drop was 37 kPa, so every element of the advance was met.
