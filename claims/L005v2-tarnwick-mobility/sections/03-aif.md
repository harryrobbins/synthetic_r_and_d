## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Tarnwick Mobility Systems Ltd |
| Company number | ZZ257105 |
| Corporation tax UTR | 9999926600 |
| Registered office | Unit 12, Wrenfield Technology Park, Wrenfield Road, Stourcastle ZZ43 1QN |
| Date of incorporation | 9 June 2014 |
| Accounting period | 1 November 2024 to 31 October 2025 |
| SIC code | 29320 (manufacture of other parts and accessories for motor vehicles) |
| VAT registration | GB 999 257 105 |
| PAYE reference | 999/ZZ25710 |
| Repayment bank account | Sort code 00-00-26, account ending 6605 |
| Scheme claimed | Merged scheme (expenditure credit) |
| Headcount | 111 |
| Size | Medium-sized enterprise |
| First-time claimant | Yes |
| Claim notification | Submitted 12 March 2026 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Pauline Sedgwick |
| Role | Finance Director |
| Telephone | 01632 960 271 |
| Email | finance@tarnwick-mobility.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Pellow & Strand Chartered Accountants |
| Responsible partner | Alan Pellow FCA |
| Agent reference | PS/TMS/2026-01 |
| Telephone | 01632 960 840 |
| Fee basis | Fixed fee |
| Agents named on this form | Pellow & Strand Chartered Accountants |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Martin Aldous-Rowe |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for the claim, with oversight of the company's technical steering group |

### 3.5 Competent professionals

1. Dr Tomasz Wieczorek, Principal Engineer (electrical), has a PhD in power electronics and battery estimation and fourteen years' experience in automotive battery management. He directed TMS-P1.
2. Dr Imran Qureshi, Principal Engineer (thermal and structures), has a PhD in heat transfer and twelve years' experience in automotive thermal systems and composite structures. He directed TMS-P2.
3. Both report to Dr Rosalind Hartnell, Technical Director (PhD, electrochemical engineering). Their curricula vitae are in section 7.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £957,990 |
| Externally provided workers | £8,300 |
| Contracted-out R&D (subcontractors) | £434,400 |
| Consumables | £188,100 |
| Software | £39,100 |
| Data licences and cloud computing | £19,600 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,647,490** |

Attributable expenditure by project: TMS-P1, £648,099; TMS-P2, £999,391; total £1,647,490.

### 3.7 Subsidies and funding

1. No grant or other subsidy has been received for the projects claimed.
2. Neither project was undertaken under a contract for R&D services for a customer. The company bore the risk of failure and owns the resulting intellectual property.

### 3.8 Projects

#### Project 1: VOLTAMESH – cell-level state estimation and active balancing for a 400 V pack

**Main field of science or technology.** Electrical engineering (power electronics, battery state estimation and embedded control).

**Baseline.** Production battery management systems for 96-cell-series packs estimate state of charge by coulomb counting, corrected with an open-circuit-voltage lookup. That gives pack-level errors of 4% to 6% once cells age unevenly. Published electro-thermal observers only reach cell-level accuracy where every cell has its own temperature sensor, or where surface sensors are fused with a 3D thermal model that automotive-grade controllers cannot run. Commercial passive balancers waste excess charge as heat. Commercially available active balancers rated at 3 A are more than 20 mm tall in module height and fail CISPR 25 class 4 conducted emissions unless shielding is added, which adds mass. Our review of the literature, of two competitor systems bought for teardown and of supplier data sheets found no system that estimates cell-level state of charge to 1.5% and core temperature to 2 K from one sensor per twelve cells.

**Advance sought.** An observer-based estimator that runs within 8 ms on a 300 MHz dual-lockstep automotive microcontroller. It must reach a cell-level state-of-charge error no higher than 1.5% RMS and a cell core-temperature error no higher than 2.0 K, using one temperature sensor per twelve cells, across -10 °C to 45 °C and up to 20% capacity fade. It also calls for a 3 A bidirectional balancing converter with efficiency of at least 91%, fitting a 14 mm height envelope and meeting CISPR 25 class 4 conducted emissions without added shielding.

**Uncertainties.** (1) It was not known whether a reduced-order electro-thermal model with sparse sensing could be observable, and whether it could keep core-temperature error within 2 K through current transients and ageing. (2) It was unclear whether an observer with online parameter adaptation and a learned correction term would stay stable under measurement noise and cell-to-cell parameter drift, while still fitting the 8 ms computing budget. (3) It was uncertain whether a 3 A flyback-type balancer could hit 91% efficiency and conducted-emission compliance inside the 14 mm envelope, given the switching losses and parasitic coupling at the required frequency. A competent professional could not have resolved these from published data, because the way sensing sparsity, ageing and computing limits interact is not documented for packs of this size.

**How and when the uncertainties were resolved.** From November 2024 to September 2025 the team characterised 240 cells, built and simulated four observer generations, and moved to fixed-point code on a hardware-in-the-loop bench. Observer v1 produced a 4.8 K core-temperature error (December 2024). v2 brought that down to 3.1 K (January 2025). Adaptation diverged on noisy current (February 2025) until covariance bounding was introduced. A compact learned correction cut the error to 2.3 K (March 2025), but it ran at 11.4 ms. Pruning and fixed-point arithmetic brought the run time to 7.2 ms, with 1.9 K on the bench (April 2025). The balancer went through three board revisions, starting at 84.0% efficiency with a 9 dB emissions failure (February 2025) and reaching 91.6% with a 1.5 dB margin (June 2025, independently measured). A 96-cell demonstrator confirmed 1.3% RMS state-of-charge error and 1.8 K core temperature error in August 2025.

#### Project 2: COLDSPINE – lightweight structural pack enclosure with integrated cooling and propagation barriers

**Main field of science or technology.** Mechanical engineering (thermal management, composite and metal structures, thermal runaway containment).

**Baseline.** The incumbent enclosure for a 62 kWh pack pairs a welded steel tray, a separate brazed aluminium cold plate and 3 mm inter-module barriers, giving a combined mass of 55 kg. Published and supplier-reported cold plates hold the cell temperature spread to 5 K to 6 K at 2C charge. Barriers thin enough for a 1.2 mm cell gap, such as aerogel blankets and mica sheet, are reported to delay propagation at module level but not prevent it. We could not identify any source reporting sustained containment at pack level in a composite-aluminium structure with an integral cooling plate. Joint data for bonded composite to aluminium exist only for ambient or moderate cycling, not for -40 °C to 85 °C with a sealed coolant path.

**Advance sought.** An enclosure and cooling system of no more than 41 kg, a reduction of at least 25%. Cell temperature spread must be no more than 3 K at 2C charge in 35 °C ambient, with coolant flow no higher than 8 L/min and pressure drop no higher than 40 kPa. A forced single-cell thermal runaway must not propagate for at least 20 minutes, at module and at pack level, with 1.2 mm barriers. Finally, a composite-aluminium joint must keep IP67 and coolant sealing through 3,000 thermal cycles and ISO 16750-3 random vibration.

**Uncertainties.** (1) It was uncertain whether a 1.2 mm laminate could stop propagation without blocking heat extraction during normal charging, since the two requirements pull the barrier material properties in opposite directions. (2) It was unclear whether channels formed in a composite floor could hold a 3 K spread within the pressure drop limit, as the available correlations do not cover variable-width channels at this aspect ratio. (3) It was uncertain whether an adhesive and mechanical joint would resist creep and coefficient-of-expansion mismatch over 3,000 cycles. (4) The available models could not predict whether the vent path and barrier would together contain propagation at pack scale, where gas flow dominates.

**How and when the uncertainties were resolved.** Hot-plate and three-cell tests in February 2025 showed an aerogel barrier propagating at 6 minutes and a mica-intumescent laminate at 11 minutes. A mica, ceramic-fibre and phase-change laminate reached 24 minutes at module level in May 2025. Cold-plate variants were modelled in December 2024 and tested from January 2025, reaching a 3.4 K spread and 38 kPa by March 2025. Adhesive A1 failed by creep at 900 cycles. A bonded and clinched joint passed 3,000 cycles on coupons in April 2025. Pack-level forced-runaway campaigns at an accredited laboratory in Germany in June and August 2025 first showed propagation through a vent path at 17 minutes. After the vent duct was redesigned, there was no propagation at 31 minutes. Final mass was 40.3 kg and spread 2.8 K (September 2025), and design freeze came on 17 October 2025.
