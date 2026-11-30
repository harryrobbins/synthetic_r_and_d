## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Routewell Systems Ltd |
| Company number | ZZ797755 |
| Corporation tax UTR | 9999992722 |
| Registered office | Unit 4, Quayside Works, Harrowgate Lane, Thornbridge ZZ31 4RT |
| Date of incorporation | 12 June 2017 |
| Accounting period | 1 January 2024 to 31 December 2024 |
| VAT registration | GB 999 797 315 |
| PAYE reference | 999/ZZ79775 |
| Bank sort code and account for repayment | 00-00-79, account ending 7755 |
| Scheme claimed | SME (loss-making, payable credit) |
| Staff headcount at period end | 22 |
| Sector | Software and AI (logistics software), SIC 63110 |
| Claim notification | Not required (claim made within the previous three years) |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Rob Tennant |
| Role | Finance Director |
| Telephone | 01632 960 877 |
| Email | finance@routewell-systems.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Claimwise Innovation Ltd |
| Responsible adviser | Dean Kettering |
| Agent reference | CW/RWS/2025-0931 |
| Telephone | 01632 960 112 |
| Fee basis | Contingent, 25% of relief |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Alison Greaves |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for this claim, responsible for the company's R&D programme and its accounts |

### 3.5 Competent professional

The competent professional for both projects is Priya Venkataraman, Principal Engineer. Her background is an MEng in computer science and fourteen years spent building distributed and real-time systems across logistics and telecommunications. She has led the company's platform architecture since 2019. Her CV is in section 7.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £410,142 |
| Externally provided workers | £16,100 |
| Contracted-out R&D (subcontractors) | £31,400 |
| Consumables | £3,800 |
| Software | £13,900 |
| Data licences and cloud computing | £37,000 |
| Other | £0 |
| **Total qualifying expenditure** | **£512,342** |

### 3.7 Projects

#### Project 1: Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes

**Main field of science or technology.** Distributed systems: consistency, coordination and real-time optimisation across partially connected nodes, applied to vehicle routing.

**Baseline.** Going into 2024, the company's route planner solved each day's plan on a central server and pushed it out to driver tablets. Commercial products re-planned only through a central server, and the company's review of academic papers, open-source libraries and the fleet-management products its customers used turned up nothing that could re-optimise a live delivery plan while individual vehicles, each holding a local copy of the plan, were offline for several minutes. Published literature and open-source frameworks did describe distributed optimisation and replicated data types, but not this. The baseline the advance is measured against is therefore a central solver with dispatchers stepping in by hand when connectivity dropped. The company's 2023 operating data show routes going stale for eleven minutes on average after a disruption.

**Advance sought.** The company wanted a bespoke, proprietary mechanism that would let a fleet of up to 300 vehicles keep re-optimising its routes as conditions changed. Each vehicle node would propose stop swaps of its own, and the fleet would deterministically converge on one consistent plan once connectivity returned. The company aimed to keep the local re-solve under two seconds on the tablets drivers carry, and to guarantee that no stop is served twice or dropped after a merge. What it was after was consistent decentralised re-planning under time-window and capacity constraints, which did not exist in distributed systems as applied to logistics.

**Uncertainties.** It was not known whether swap proposals made independently by partitioned nodes could be merged without violating time-window and vehicle-capacity constraints. It was not even known whether a conflict-free merge rule existed for plans carrying these constraints. A local re-solve might or might not meet the two-second bound on the low-power tablets, given that the underlying problem is combinatorial. Whether the state needed for merging would fit in the device's memory was also open. And it was uncertain whether the whole could be achieved within the company's time and budget.

**How and when the uncertainties were resolved.** Between January and June 2024 the team built a simulation harness and tested three merge strategies against recorded partition traces from customer fleets. Two of them failed on capacity violations (design reviews RW-DES-011 and RW-DES-014). A constraint-aware merge with a deterministic tie-break was prototyped in May 2024, and a compact plan representation settled the memory question in July 2024. In September 2024 the merge met the conflict and latency targets in field trials on two customer networks (test reports RW-REP-007 to RW-REP-009). Edge cases were closed in November, and the work concluded on 13 December 2024.

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering: real-time control software, heterogeneous systems integration and applied machine learning for demand forecasting.

**Baseline.** Warehouse operators at the company's customers ran each robot vendor's own fleet manager. Vendor products carried no common timing guarantee, and the open-source robotics middleware the company looked at offered message passing with no bound on end-to-end command latency across vendors. Where demand forecasts were used, they were produced overnight and applied as static slotting plans. The baseline was therefore vendor-specific controllers coordinated by the operator against static daily plans. The company's own measurements showed pickers waiting an average of 38 seconds per task for a robot to arrive.

**Advance sought.** The aim was a cutting-edge orchestration layer that sends tasks to robots from different vendors through a common abstraction, with a verified upper bound on command-to-acknowledgement latency. It would also use a short-horizon demand forecast to pre-position robots and stock during the shift. The company targeted a 95th percentile command latency below 120 ms and a measurable fall in picker waiting time. Doing both inside one proprietary software layer, across vendors whose controllers were never designed to interoperate, would be a technological advance in warehouse control software.

**Uncertainties.** Vendor controllers differ in their handshake and retry behaviour, so it was not known whether one abstraction could keep each vendor's safety interlocks intact while still holding the latency bound. It was uncertain whether intraday order-arrival forecasts, at fifteen-minute granularity, would be accurate enough to pre-position robots without causing aisle congestion. Whether a deadline-aware scheduler could run alongside the forecasting service on the on-site edge servers was also unclear. And it was uncertain whether the project could be delivered within the time and budget available.

**How and when the uncertainties were resolved.** From February 2024 the team built adapters for three vendor controllers and a latency test rig (RW-REP-002). Early adapters breached the bound whenever retries occurred, so a deadline-aware queue with vendor-specific back-off was adopted in June 2024. Forecasting models were compared between April and August 2024 (RW-DES-022), and a gradient-boosted hybrid was chosen. A pilot at a customer warehouse in October and November 2024 met the latency target and reduced picker waiting time (RW-REP-015). Work ended on 20 December 2024.
