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

Priya Venkataraman, a Principal Engineer, is the competent professional for both projects. Her background is an MEng in computer science and fourteen years working on distributed and real-time systems in logistics and telecoms. Section 7 includes her CV.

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

**Main field of science or technology.** The field is distributed systems. It covers the full engineering of the company's platform, which coordinates vehicle routing in real time across nodes that are only partly connected.

**Baseline.** The state of the art in logistics distributed systems at the start of the period set the baseline. Nothing readily available let a delivery plan be re-optimised by vehicle nodes while disconnected and then reconciled consistently. The platform relied on a central solver, and the commercial and open-source options lacked the required capability, which left a clear gap in the products the sector could buy. The project set out to close that gap, and every engineering workstream on the platform was judged against this baseline.

**Advance sought.** The company aimed for an appreciable advance in what distributed route optimisation can do: a novel, industry-leading mechanism for decentralised re-planning. It needed plans to converge consistently on reconnection, local solve times suitable for in-vehicle hardware, and support for fleets of up to 300 vehicles. The advance is meant at the level of the field's overall knowledge and capability, not only the company's products, and the whole platform engineering effort was pointed at it.

**Uncertainties.** Throughout the project there was significant scientific and technological uncertainty. Three questions stood out: whether a deterministic merge of independently modified plans could preserve capacity and time-window constraints; whether a local re-solve could meet the performance target on in-vehicle hardware; and whether the required state could be held within device memory. A competent professional working in the field could not readily have answered them, so the end-to-end platform needed sustained investigation across all engineering workstreams.

**How and when the uncertainties were resolved.** Design, prototyping and testing between January and December 2024 resolved the uncertainties. Three merge strategies were evaluated (RW-DES-011, RW-DES-014), a constraint-aware merge was prototyped in May 2024, and local solve time and memory were addressed by July 2024 (RW-REP-006). Field trials in September 2024 (RW-REP-007 to RW-REP-009) showed the targeted performance, and the project closed on 13 December 2024 with the final documentation (RW-DES-017).

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering, covering the full engineering of the platform's orchestration, control and forecasting software for warehouse automation.

**Baseline.** Warehouse control software was the baseline at the start of the period. No ready-made product gave a shared, bounded-latency control layer across robots from several vendors, and none combined that with forecast-driven control. Vendor fleet managers and open-source middleware existed but lacked the capability. The baseline is a clear gap in industry-leading products, and each engineering workstream was assessed against it.

**Advance sought.** The company aimed for an appreciable advance in warehouse orchestration software. It wanted a novel, industry-leading orchestration layer, with a common abstraction over vendors, a verified bound on command latency, and short-horizon demand forecasts that pre-position robots. The advance sought is one for the field as a whole, not just for the company's products, and the platform's entire engineering effort, from adapters and scheduling through to forecasting and deployment, was aimed at it.

**Uncertainties.** Significant scientific and technological uncertainty ran through the project. It was not known whether one abstraction could hold the latency bound and still respect each vendor's controller safety behaviour; whether intraday forecasts could be accurate enough to pre-position robots without congestion; or whether the scheduler and forecasting service could share an edge server. A competent professional could not readily have resolved these, and they needed sustained investigation across all workstreams.

**How and when the uncertainties were resolved.** From February to December 2024, design, prototyping and testing addressed these questions in a systematic way. A latency rig was built (RW-REP-002), a deadline-aware queue was adopted in June 2024 (RW-REP-012), forecasting models were compared (RW-DES-022) and co-location was settled in September 2024 (RW-REP-014). A customer pilot in October and November 2024 (RW-REP-015) showed the targeted performance, and the project ended on 20 December 2024.
