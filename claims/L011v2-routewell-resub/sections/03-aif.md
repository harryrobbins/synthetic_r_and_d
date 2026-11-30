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

Priya Venkataraman, Principal Engineer, acts as competent professional for both projects. Her qualifications include an MEng in computer science, and she has fourteen years of experience with distributed and real-time systems in logistics and telecommunications. Her CV appears in section 7.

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

**Main field of science or technology.** Distributed systems, covering the full engineering of the company's platform for consistent, real-time coordination of vehicle routing across partly connected nodes.

**Baseline.** The baseline was the state of the art in logistics distributed systems as the period began. Nothing readily available allowed vehicle nodes to re-optimise a delivery plan while disconnected and then reconcile it consistently afterwards. The platform the company ran at the start of the period depended on a central solver, and neither the commercial nor the open-source alternatives offered the capability required. This amounts to a clear gap in the industry-leading products on the market, and the project aimed to go beyond it. Every engineering workstream feeding the platform was assessed against this baseline.

**Advance sought.** The company aimed for an appreciable advance in what distributed route optimisation can do. The goal was a novel, industry-leading mechanism for decentralised re-planning, delivering consistent convergence of vehicle plans once connections were restored, local solve times fit for in-vehicle hardware, and support for fleets of up to 300 vehicles. This is an advance in the field's overall body of knowledge and capability, not merely in the company's own products, and the whole of the platform's engineering effort was directed at it.

**Uncertainties.** Throughout the project there was significant scientific and technological uncertainty. Nobody could say in advance whether merging independently changed plans deterministically would keep capacity and time-window limits intact. Nor was it clear whether a local re-solve could hit the performance target on in-vehicle hardware, or whether the required state would fit in device memory. A competent professional working in the field could not readily have settled these questions, so the end-to-end platform needed sustained investigation across every engineering workstream.

**How and when the uncertainties were resolved.** Between January and December 2024 the uncertainties were worked through in a systematic programme of design, prototyping and testing. Three merge strategies were assessed (RW-DES-011, RW-DES-014); a constraint-aware merge was prototyped in May 2024; and local solve time and memory were tackled by July 2024 (RW-REP-006). Field trials in September 2024 (RW-REP-007 to RW-REP-009) showed the targeted performance. The final documentation (RW-DES-017) was produced and the project closed on 13 December 2024.

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering, covering the full engineering of the platform's orchestration, control and forecasting software for warehouse automation.

**Baseline.** As the period opened, the state of the art in warehouse control software was the baseline. No ready solution offered a shared, bounded-latency control layer spanning robots from several vendors, combined with forecast-driven control. Fleet managers from individual vendors and open-source middleware existed, but neither supplied the capability needed. The baseline is therefore a clear gap in industry-leading products, and every engineering workstream feeding the platform was measured against it.

**Advance sought.** The company aimed for an appreciable advance in warehouse orchestration software. The target was a novel, industry-leading orchestration layer with a common abstraction over vendors, a verified bound on command latency, and short-horizon demand forecasts used to pre-position robots. This is an advance in the field's overall state rather than in one product, and it drew on the platform's whole engineering effort, from adapters and scheduling through to forecasting and deployment.

**Uncertainties.** Significant scientific and technological uncertainty ran through the whole project. It was unclear whether one abstraction could keep to the latency bound and still respect the safety behaviour of each vendor's controller. It was also unclear whether intraday forecasts would be accurate enough to pre-position robots without creating congestion, and whether the scheduler and forecasting service could share an edge server. A competent professional could not readily have resolved these, which called for sustained investigation across all engineering workstreams.

**How and when the uncertainties were resolved.** Design, prototyping and testing ran systematically from February to December 2024 to settle these questions. A latency rig was built (RW-REP-002), a deadline-aware queue went in during June 2024 (RW-REP-012), forecasting models were compared (RW-DES-022), and co-location was settled in September 2024 (RW-REP-014). A customer pilot run in October and November 2024 (RW-REP-015) showed the targeted performance. The project finished on 20 December 2024.
