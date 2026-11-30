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
| Bank sort code and account for repayment | 00-00-79, account ending 7755 (unchanged from the earlier claim) |
| Scheme claimed | SME (loss-making, payable credit) |
| Staff headcount at period end | 22 |
| Sector | Software and AI (logistics software), SIC 63110 |
| Claim notification | Not required (claim made within the previous three years) |
| Status | Amended claim superseding the claim filed on 28 September 2025 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Rob Tennant |
| Role | Finance Director |
| Telephone | 01632 960 877 |
| Email | finance@routewell-systems.example |

### 3.3 Agents

| Field | Entry |
|---|---|
| Current agent | Brightwater Relief Partners Ltd |
| Responsible adviser | Marisa Colquhoun |
| Agent reference | BW/RWS/2026-114 |
| Telephone | 01632 960 340 |
| Fee basis | Contingent, 20% of relief |
| Previous agent (original claim) | Claimwise Innovation Ltd, reference CW/RWS/2025-0931, adviser Dean Kettering |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Alison Greaves |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for this claim, responsible for the company's R&D programme and its accounts |

### 3.5 Competent professional

Priya Venkataraman, Principal Engineer, is the competent professional for both projects. She holds an MEng in computer science and has fourteen years' experience of distributed and real-time systems in the logistics and telecommunications sectors. Her curriculum vitae is in section 7.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £619,333 |
| Externally provided workers | £16,100 |
| Contracted-out R&D (subcontractors) | £31,400 |
| Consumables | £3,800 |
| Software | £13,900 |
| Data licences and cloud computing | £37,000 |
| Other | £0 |
| **Total qualifying expenditure** | **£721,533** |

### 3.7 Projects

#### Project 1: Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes

**Main field of science or technology.** Distributed systems, comprising the end-to-end engineering of the company's platform for consistent, real-time coordination of vehicle routing across partially connected nodes.

**Baseline.** The baseline was the state of the art in distributed systems for logistics at the start of the period. No readily available solution existed that allowed a delivery plan to be re-optimised by vehicle nodes while disconnected and then reconciled consistently. The company's platform at the start of the period relied on a central solver, and the available commercial and open-source alternatives did not offer the required capability. The baseline therefore represents a clear gap in the industry-leading products available to the sector, and the project sought to move beyond it. All engineering workstreams contributing to the platform were assessed against this baseline.

**Advance sought.** The company sought to achieve an appreciable advance in the capability of distributed route optimisation. The project sought to deliver a novel, industry-leading mechanism for decentralised re-planning, with consistent convergence of vehicle plans on reconnection, local solve times suitable for in-vehicle hardware and support for fleets of up to 300 vehicles. The advance is an advance in the overall state of knowledge and capability of the field, as distinct from an advance in the company's own products alone, and it was pursued through the whole of the platform's engineering effort.

**Uncertainties.** Significant scientific and technological uncertainty existed throughout the project. It was uncertain whether a deterministic merge of independently modified plans could preserve capacity and time-window constraints. It was uncertain whether a local re-solve could meet the performance target on in-vehicle hardware. It was uncertain whether the state required could be held within device memory. These uncertainties could not be readily resolved by a competent professional working in the field, and the end-to-end platform required sustained investigation across all engineering workstreams.

**How and when the uncertainties were resolved.** The uncertainties were resolved through a systematic programme of design, prototyping and testing between January and December 2024. Three merge strategies were evaluated (RW-DES-011, RW-DES-014), a constraint-aware merge was prototyped in May 2024, and local solve time and memory were addressed by July 2024 (RW-REP-006). Field trials in September 2024 (RW-REP-007 to RW-REP-009) demonstrated the targeted performance. The project concluded on 13 December 2024 with the production of the final documentation (RW-DES-017).

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering, comprising the end-to-end engineering of the platform's orchestration, control and forecasting software for warehouse automation.

**Baseline.** The baseline was the state of the art in warehouse control software at the start of the period. No readily available solution existed that provided a common, bounded-latency control layer across robots from several vendors together with forecast-driven control. Vendor-specific fleet managers and open-source middleware were available, but they did not provide the required capability. The baseline therefore represents a clear gap in industry-leading products, and all engineering workstreams contributing to the platform were assessed against it.

**Advance sought.** The company sought to achieve an appreciable advance in the capability of warehouse orchestration software. The project sought to deliver a novel, industry-leading orchestration layer providing a common abstraction across vendors, a verified bound on command latency, and the use of short-horizon demand forecasts to pre-position robots. The advance is an advance in the overall state of the field and was pursued across the whole of the platform's engineering effort, end to end, from adapters and scheduling to forecasting and deployment.

**Uncertainties.** Significant scientific and technological uncertainty existed throughout the project. It was uncertain whether a single abstraction could hold the latency bound while preserving the safety behaviour of each vendor's controller. It was uncertain whether intraday forecasts would be sufficiently accurate to drive pre-positioning without causing congestion. It was uncertain whether the scheduler and forecasting service could be co-located on edge servers. These uncertainties could not be readily resolved by a competent professional, and required sustained investigation across all engineering workstreams.

**How and when the uncertainties were resolved.** The uncertainties were resolved through a systematic programme of design, prototyping and testing between February and December 2024. A latency rig was built (RW-REP-002), a deadline-aware queue was adopted in June 2024 (RW-REP-012), forecasting models were compared (RW-DES-022) and co-location was resolved in September 2024 (RW-REP-014). A customer pilot in October and November 2024 (RW-REP-015) demonstrated the targeted performance. The project concluded on 20 December 2024.
