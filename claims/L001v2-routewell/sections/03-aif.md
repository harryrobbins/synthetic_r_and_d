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

Priya Venkataraman, Principal Engineer, is the competent professional for both projects. She holds an MEng in computer science and has fourteen years' experience building distributed and real-time systems in the logistics and telecoms sectors. She has led the company's platform architecture since 2019. Her curriculum vitae is in section 7.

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

**Main field of science or technology.** Distributed systems (computer science covering consistency, coordination and real-time optimisation across partly connected nodes, applied to vehicle routing).

**Baseline.** At the beginning of 2024 the company's route planner worked out each day's schedule on a central server and sent it to driver tablets. Published research and open-source frameworks covered distributed optimisation and replicated data types. However, the company reviewed academic papers, open-source libraries and the commercial fleet-management products its customers used, and found nothing able to re-optimise a live delivery plan while individual vehicles, each holding a local copy of the plan, were offline for several minutes at a time. Commercial products re-planned only through a central server. The baseline the advance is measured against is therefore a central solver with dispatchers intervening by hand when connectivity was lost. In the company's 2023 operating data, routes stayed stale for an average of eleven minutes after a disruption.

**Advance sought.** The company wanted a bespoke, proprietary mechanism that lets a fleet of up to 300 vehicles keep re-optimising its routes as conditions change. Every vehicle node would be able to propose swaps of stops, and the fleet would deterministically converge on one consistent plan when connectivity returned. The targets were a local re-solve in under two seconds on the tablets carried by drivers, and a guarantee that no stop is served twice or dropped after a merge. The advance was a capability for consistent decentralised re-planning under time-window and capacity constraints, which did not exist in distributed systems as applied to logistics.

**Uncertainties.** It was not known whether swap proposals made independently by partitioned nodes could be merged without breaking time-window and vehicle-capacity constraints, or whether any conflict-free merge rule existed for plans carrying these constraints at all. It was unclear whether a local re-solve could finish within two seconds on the low-power tablets in use, given the combinatorial nature of the problem. It was also unclear whether the state needed for merging would fit in the device's memory. Finally, it was uncertain whether the whole could be delivered within the company's time and budget.

**How and when the uncertainties were resolved.** From January to June 2024 the team built a simulation harness and tested three merge strategies against recorded partition traces from customer fleets. Two strategies failed on capacity violations (design reviews RW-DES-011 and RW-DES-014). A constraint-aware merge with a deterministic tie-break was prototyped in May 2024, and a compact plan representation settled the memory question in July 2024. The merge met the conflict and latency targets in field trials on two customer networks in September 2024 (test reports RW-REP-007 to RW-REP-009). Remaining edge cases were closed in November, and the work finished on 13 December 2024.

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering (real-time control software, integration of heterogeneous systems and applied machine learning for demand forecasting).

**Baseline.** Warehouse operators at the company's customers ran each robot vendor's own fleet manager. The vendors' products gave no shared timing guarantee, and the open-source robotics middleware the company examined passed messages with no limit on end-to-end command latency across vendors. Where demand forecasts were used at all, they were computed overnight and applied as static slotting plans. The baseline was therefore a set of vendor-specific controllers coordinated by the operator against fixed daily plans. The company's own measurements showed pickers waiting on average 38 seconds per task for a robot to arrive.

**Advance sought.** The company set out to build a cutting-edge orchestration layer that issues tasks to robots from different vendors through one common abstraction, with a verified upper bound on command-to-acknowledgement latency. It would also use a short-horizon demand forecast to position robots and stock during the shift. The aim was a 95th-percentile command latency below 120 ms and a measurable cut in picker waiting time. Achieving both inside a single proprietary software layer, across vendors whose controllers had never been designed to work together, was described as a technological advance in warehouse control software.

**Uncertainties.** It was not known whether a single abstraction could keep each vendor's safety interlocks intact while holding the latency bound, because the vendors' controllers handshake and retry differently. It was also unclear whether intraday forecasts of order arrivals, at fifteen-minute granularity, would be accurate enough to drive pre-positioning without causing aisle congestion. Whether a deadline-aware scheduler could run alongside the forecasting service on the on-site edge servers was another open question. It was also uncertain whether the project could be delivered within the available time and budget.

**How and when the uncertainties were resolved.** From February 2024 the team built adapters for three vendor controllers and a latency test rig (RW-REP-002). Early adapters breached the bound under retries, so a deadline-aware queue with vendor-specific back-off was adopted in June 2024. Forecasting models were compared between April and August 2024 (RW-DES-022), and a gradient-boosted hybrid was selected. A pilot at a customer warehouse in October and November 2024 met the latency target and reduced picker waiting time (RW-REP-015). Work ended on 20 December 2024.
