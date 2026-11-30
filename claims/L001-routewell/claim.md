> SYNTHETIC TEST DATA – FICTIONAL COMPANY – PREPARED FOR HMRC HACKATHON – NOT A REAL TAX CLAIM

## 1. Cover Sheet and Claim Summary

**Claim reference:** RWS/24/CW-0931
**Claimant:** Routewell Systems Ltd (company number ZZ797755; UTR 9999992722)
**Accounting period:** 1 January 2024 to 31 December 2024
**Scheme:** SME R&D relief (loss-making company, payable credit)
**Date of filing:** 28 September 2025
**Prepared by:** Claimwise Innovation Ltd, on behalf of the company

### Introduction

Routewell Systems Ltd is a Thornbridge-based software company that builds logistics technology for regional hauliers, parcel networks and third-party warehouse operators. During 2024 the company pursued a bold, cutting-edge programme of research and development to deliver a bespoke, proprietary AI platform that coordinates vehicle routing and warehouse robotics in real time. This claim sets out that programme and the qualifying expenditure that supported it.

### Summary of the claim

| Item | Detail |
|---|---|
| Number of qualifying projects | 2 |
| Project 1 | Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes (field: distributed systems) |
| Project 2 | Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning (field: software engineering) |
| Total qualifying expenditure | £512,342 |
| Turnover for the period | £3,510,000 |
| Trading loss before R&D relief | £534,000 |
| Additional deduction (86%) | £440,614 |
| Surrenderable loss | £952,956 |
| Payable R&D tax credit claimed | **£95,296** |
| R&D intensity (as stated) | 12.7% (qualifying expenditure of £512,342 over total relevant expenditure of £4,044,000) |

### Costs by category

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

### Fee arrangement

Claimwise Innovation Ltd acts on a contingent basis. Its fee is 25% of the relief obtained. The company's bank details for the payment of the credit are those recorded in section 3.

### Contents of this pack

1. Cover sheet and claim summary
2. Claim Notification Form
3. Additional Information Form
4. Company background
5. Technical narrative (Project 1 and Project 2)
6. Costs and relief computation
7. Appendices: competent professional, evidence index, timesheet extract, supplier list and declaration

### Statement

The directors of Routewell Systems Ltd believe the information in this pack to be correct and complete. The company has kept the contemporaneous records referred to in section 7 and will make them available to HMRC on request.

---

## 2. Claim Notification Form

A Claim Notification Form is not required for this claim. Routewell Systems Ltd has claimed R&D tax relief in each of the three accounting periods preceding the period of this claim, and a claim has therefore been made within the previous three years. The relevant earlier claims were:

- the accounting period ended 31 December 2021, submitted on 14 October 2022 (SME scheme, accepted);
- the accounting period ended 31 December 2022, submitted on 3 November 2023 (SME scheme, accepted);
- the accounting period ended 31 December 2023, submitted on 9 December 2024 (SME scheme, accepted).

The company is not a first-time claimant. Its R&D function has operated continuously since 2019 and the projects in this claim extend the company's existing platform. The information that would otherwise be provided by notification, namely the nature of the projects, the competent professional and the company's connected parties, is provided in sections 3 and 4.

The company's agent for this claim is Claimwise Innovation Ltd. The agent's contact details are in section 3.3. Should HMRC consider that a notification is nevertheless needed, the agent will supply the information within the time HMRC specifies.

---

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

Priya Venkataraman, Principal Engineer, is the competent professional for both projects. She holds an MEng in computer science, has fourteen years of experience building distributed and real-time systems in the logistics and telecommunications sectors, and has led the company's platform architecture since 2019. Her curriculum vitae is in section 7.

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

**Main field of science or technology.** Distributed systems (computer science: consistency, coordination and real-time optimisation across partially connected nodes, applied to vehicle routing).

**Baseline.** At the start of 2024 the company's own route planner solved each day's plan centrally and pushed it to driver tablets. Published literature and open-source frameworks described distributed optimisation and replicated data types, but the company's review of academic papers, open-source libraries and the commercial fleet-management products used by its customers found nothing that could re-optimise a live delivery plan while individual vehicles, each holding a local copy of the plan, were offline for periods of several minutes. Commercial products re-planned only through a central server. The baseline against which the advance is measured is therefore a central solver with manual dispatcher intervention when connectivity was lost, which in the company's 2023 operating data left routes stale for an average of eleven minutes after a disruption.

**Advance sought.** A bespoke, proprietary mechanism allowing a fleet of up to 300 vehicles to continue re-optimising routes as conditions changed, with every vehicle node able to propose swaps of stops and with deterministic convergence on a single consistent plan when connectivity returned. The company sought to keep the local re-solve time below two seconds on the tablets carried by drivers and to guarantee that no stop would be served twice or dropped after a merge. The advance sought was a capability for consistent decentralised re-planning under time-window and capacity constraints that did not exist in the field of distributed systems as applied to logistics.

**Uncertainties.** It was not known whether swap proposals made independently by partitioned nodes could be merged without violating time-window and vehicle-capacity constraints, or whether a conflict-free merge rule existed at all for plans carrying these constraints. It was uncertain whether a local re-solve could meet the two-second bound on the low-power tablets in use, given that the underlying problem is combinatorial. It was uncertain whether the state needed for merging could be held within the memory available on the device. It was also uncertain whether the whole could be achieved within the time and budget available to the company.

**How and when the uncertainties were resolved.** Between January and June 2024 the team built a simulation harness and tested three merge strategies against recorded partition traces from customer fleets. Two strategies failed on capacity violations (design reviews RW-DES-011 and RW-DES-014). A constraint-aware merge with a deterministic tie-break was prototyped in May 2024, and a compact plan representation resolved the memory question in July 2024. The merge met the conflict and latency targets in field trials on two customer networks in September 2024 (test reports RW-REP-007 to RW-REP-009). Remaining edge cases were closed in November and the work concluded on 13 December 2024.

#### Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

**Main field of science or technology.** Software engineering (real-time control software, heterogeneous systems integration and applied machine learning for demand forecasting).

**Baseline.** Warehouse operators at the company's customers ran each robot vendor's own fleet manager. Vendor products offered no common timing guarantee, and the open-source robotics middleware the company examined provided message passing without bounds on end-to-end command latency across vendors. Demand forecasts, where used, were computed overnight and applied as static slotting plans. The baseline was therefore a set of vendor-specific controllers coordinated by the operator, with static daily plans, in which the company's own measurements showed pickers waiting on average 38 seconds per task for a robot to arrive.

**Advance sought.** A cutting-edge orchestration layer that issues tasks to robots of different vendors through a common abstraction, with a verified upper bound on command-to-acknowledgement latency, and that uses a short-horizon demand forecast to pre-position robots and stock during the shift. The company aimed at a 95th percentile command latency below 120 ms and a measurable reduction in picker waiting time. Achieving both within one proprietary software layer, across vendors whose controllers had never been designed to interoperate, would be a technological advance in warehouse control software.

**Uncertainties.** It was not known whether a single abstraction could preserve each vendor's safety interlocks while holding the latency bound, because vendor controllers differ in their handshake and retry behaviour. It was uncertain whether intraday forecasts of order arrivals would be accurate enough, at fifteen-minute granularity, to drive pre-positioning without causing congestion in aisles. It was uncertain whether a deadline-aware scheduler could run alongside the forecasting service on the on-site edge servers. It was also uncertain whether the project could be delivered within the time and budget available.

**How and when the uncertainties were resolved.** From February 2024 the team built adapters for three vendor controllers and a latency test rig (RW-REP-002). Early adapters breached the bound under retries; a deadline-aware queue with vendor-specific back-off was adopted in June 2024. Forecasting models were compared between April and August 2024 (RW-DES-022) and a gradient-boosted hybrid was selected. A pilot at a customer warehouse in October and November 2024 met the latency target and reduced picker waiting time (RW-REP-015). Work ended on 20 December 2024.

---

## 4. Company Background

### 4.1 History and business

Routewell Systems Ltd was incorporated on 12 June 2017 by Alison Greaves, a former operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had previously built dispatch systems for a parcel carrier. The company set out to give mid-sized hauliers and warehouse operators the kind of optimisation tooling previously available only to the largest national networks. Its first product, a cloud route planner, was released in 2018. By the end of 2024 the company served 41 customers across the UK, ranging from family-run haulage firms to a third-party logistics provider operating six distribution centres.

The company's commercial offer in 2024 was a subscription platform in three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year ended 31 December 2024 was £3,510,000, of which 71% was recurring subscription revenue and the remainder implementation and integration services. The company made a trading loss of £534,000 before R&D relief. The loss reflects the company's decision to maintain a large engineering team ahead of revenue and its investment in the proprietary AI capabilities described in this claim.

### 4.2 Ownership and group structure

The company is owned as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

No shareholder holds more than 50% of the share capital or voting rights, and the investor's holding of 24% is below the 25% threshold for a partner enterprise. The company has no subsidiaries and is not part of a group. It has no linked or partner enterprises for the purposes of the SME definition. At the end of the period the company employed 22 people, had turnover of £3,510,000 and gross assets below the SME ceiling, and it qualifies as a small enterprise.

### 4.3 Funding

The company has been funded by equity and by subscription revenue. A £1.8 million equity round, led by Thornbridge Growth Partners LP, closed in March 2022. No grant funding was received for the projects in this claim and no part of the work was subsidised. Customers contributed to pilot deployments in both projects but did not commission the underlying technology: the company retained the intellectual property in all software developed, and customers paid ordinary subscription fees for production use, not for the research.

### 4.4 Staff and organisation

At 31 December 2024 the company had 22 staff, organised as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

The nine engineers and scientists whose time is included in the claim are:

- Tobias Hallworth, Chief Technology Officer, who sets the technical direction and reviews the architecture of both projects.
- Priya Venkataraman, Principal Engineer, who leads the design of the distributed re-optimisation engine and the orchestration layer. She is the competent professional for the claim.
- Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore, machine learning engineers. Mr Okafor and Ms Adeyemi worked mainly on the plan-representation and solver tuning for Project 1; Mr Rhys and Ms Brightmore on the forecasting service and robot adapters for Project 2.
- Dr Elena Marchetti and Dr Jonas Weil, data scientists. Dr Marchetti built the partition-trace models for Project 1 and Dr Weil led the forecasting experiments for Project 2.
- Stuart Lindqvist, Senior Software Engineer, who built the latency test rig and the vendor adapters.

The remaining two engineers worked on the company's maintenance and customer-specific configuration and their time is not included in the claim. Customer success, sales, finance and administrative staff are excluded.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge, which includes a robotics test bay of 40 m² equipped with three small mobile robots on loan from vendors, a section of shelving and a charging station. The test bay allowed the company to exercise the orchestration layer against real vendor controllers before pilots. Development work uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package licensed from a third-party supplier, and a commercial mixed-integer solver library. Datasets for traffic and road-network testing were licensed from two data providers.

### 4.6 Engineering practice and record keeping

Engineering work is planned in two-week sprints tracked in the company's issue system, with project keys RW-P1 and RW-P2 used for the two projects in this claim. Design reviews are recorded in numbered design documents (RW-DES series), test results in numbered reports (RW-REP series) and code in a version-controlled monorepo. Staff complete weekly timesheets, which allocate time to project keys or to non-R&D codes such as support, customer configuration and internal administration. The Finance Director reviews and approves timesheets monthly. The extract in section 7 shows the coding for one quarter.

### 4.7 Previous R&D claims

The company has claimed SME R&D relief for the three previous accounting periods. Those claims related to the earlier generations of the route planner and the first release of the forecasting module. The work in this claim builds on those modules but is distinct from them: neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Commercial context

Logistics operators face tightening delivery windows and rising labour costs. In its 2023 customer survey the company found that 64% of customers lost route efficiency when vehicles drove through areas of poor mobile coverage, and that warehouse customers with robots from more than one supplier were unable to run them as a single pool. The company's board resolved in October 2023 (minutes RW-BM-031) to develop its platform in these two directions, to widen the market it could serve and to differentiate the platform from competitors. The technical work that followed is described in section 5.

---

## 5. Technical Narrative

### 5.1 Introduction and overview

In 2024 Routewell Systems Ltd undertook an ambitious programme of cutting-edge research and development to build the next generation of its proprietary AI logistics platform. The programme delivered two bespoke technical advances: a decentralised route re-optimisation engine that keeps a fleet coherent when vehicles lose connectivity, and an orchestration layer that unifies robots from different vendors under one provably bounded control plane, steered by live demand forecasts. Both go well beyond what was available to the company's customers or documented in the literature at the start of the year.

The company's competent professional for both projects is Priya Venkataraman, Principal Engineer (curriculum vitae in section 7). The two projects ran in parallel from January to December 2024, sharing the company's data-science team and its test infrastructure but pursuing distinct technical objectives. The projects are described in turn below. For each the report sets out the baseline, the advance sought, the technical uncertainties, the work carried out in date order, the outcomes, and the boundaries of the work. Evidence references (RW-DES design documents, RW-REP test reports, RW-JIRA issue keys, RW-LB engineering notebooks) are to documents listed in section 7.

### 5.2 Project 1: Resilient distributed re-optimisation of delivery routes

#### 5.2.1 Background and baseline

A delivery plan assigns stops to vehicles, orders them, and respects delivery time windows, vehicle capacity and driver hours. Producing a good plan is a well-studied combinatorial optimisation problem, and the company's existing route planner, built in 2018 and improved in each year since, produced plans centrally each morning and re-solved on the server whenever a dispatcher or customer changed the situation.

The weakness of this architecture is dependence on connectivity. In rural and urban-canyon areas vehicles regularly lose signal for between two and fifteen minutes. During that time they cannot receive a revised plan, and the vehicles that remain connected have no knowledge of the offline vehicles' progress. The company's analysis of 2023 telemetry from 38 customers (RW-DES-003) found that after a disruption such as a road closure or a failed delivery, the central system took on average eleven minutes to produce a plan that all vehicles had accepted.

Before starting, the engineering team surveyed the state of the art. The literature on distributed constraint optimisation describes algorithms for agents negotiating assignments, but these assume reliable message delivery and do not carry time-window or capacity guarantees. Conflict-free replicated data types (CRDTs) give convergence without coordination for simple structures such as counters and sets, but the published designs do not extend to ordered sequences subject to arithmetic constraints. Open-source routing engines solve single-process problems. The commercial fleet-management products used by the company's customers re-planned only through a central service. The survey, recorded in RW-DES-004, concluded that no available design addressed the problem. The team had in-house experience of distributed systems and of routing, but not of the combination.

#### 5.2.2 The advance sought

The objective was to enable every vehicle node to hold a full copy of its sub-fleet's plan and to re-optimise locally, proposing swaps of stops with neighbouring vehicles, such that when nodes reconnected they converged on one plan in which every stop was served exactly once and every time-window and capacity constraint held. The target performance was a local re-solve in under two seconds on the tablet hardware carried by drivers (a four-core mobile processor with 4 GB of memory), fleets of up to 300 vehicles, and convergence within five seconds of reconnection.

The company regarded this as a significant advance in distributed systems applied to logistics: a way to extend consistent plan management to nodes that cannot be assumed to be connected, with correctness guarantees for a constrained combinatorial state.

#### 5.2.3 Technical uncertainties

At the outset the team could not determine, from the available literature or from its own experience, the following:

1. **Merge feasibility.** Whether two plans, each modified independently by partitioned nodes, could be merged by a deterministic rule without breaking capacity or time-window constraints, and whether such a rule existed for general plans. Swapping stops between vehicles is not commutative: two nodes each moving a different stop onto the same third vehicle might jointly exceed its capacity even though each change alone was valid.
2. **Local solve time.** Whether a local re-solve over a neighbourhood of a few dozen stops could be completed in two seconds on the target tablets. Exact methods scale exponentially, and heuristics might not find feasible plans reliably.
3. **State size.** Whether the metadata needed to detect and reconcile concurrent changes could be held in the tablet's memory and transmitted over a degraded link in a few kilobytes.
4. **Time and budget.** Whether, given the scale of the challenge, the work could be delivered within a single year and the budget the board had allocated.

#### 5.2.4 Methodology

The team adopted an experimental approach. A simulation harness would replay recorded partition traces, each trace a sequence of connect and disconnect events with the plan changes made by each node, against candidate merge strategies. Candidates would be judged on three measures: constraint violations after merge, solve time on reference tablets, and bytes exchanged on reconnection. The harness and the traces were themselves a necessary part of the work, as no public benchmark existed for partitioned vehicle routing.

#### 5.2.5 Work carried out

**January to February 2024: harness and traces.** Dr Marchetti and Mr Okafor built a discrete-event simulation harness (RW-JIRA-P1-12 to P1-31) and extracted 1,140 partition traces from 2023 customer telemetry. The traces were cleaned to remove personal driver identifiers and divided into training and held-out sets. Ms Venkataraman specified the evaluation measures (RW-DES-009). Mr Hallworth reviewed the architecture on 19 February 2024.

**March 2024: first merge strategy (last-writer-wins by stop).** The simplest approach assigned each stop to whichever vehicle last claimed it, using hybrid logical clocks. The strategy converged but, on the held-out traces, 17.4% of merges violated vehicle capacity and 6.1% broke at least one time window (RW-REP-003). The failure was inherent: the strategy considered each stop independently, whereas the constraints are properties of whole routes.

**April 2024: second strategy (route-level ownership).** A second design gave each route a single owner and allowed other nodes to propose swaps for the owner to accept. This eliminated capacity violations during connectivity but, when the owner was offline, the proposals queued indefinitely and plans stalled. Where ownership was transferred by timeout, two nodes could take ownership simultaneously, producing duplicate stops in 3.8% of merges (RW-DES-011, RW-REP-004). The team concluded that ownership by itself could not provide both availability and correctness.

**May 2024: third strategy (constraint-aware merge).** Ms Venkataraman proposed a merge that treats the concurrent changes as a set of candidate swaps and applies them in a canonical order determined by a deterministic priority function, re-checking constraints after each application and discarding any swap that would violate a constraint. The discarded swaps are re-proposed on the next local re-solve. Because every node applies the same rule to the same set of changes, all nodes reach the same plan. A prototype was built in Rust (RW-JIRA-P1-58 to P1-77). On the training traces it produced no constraint violations and no duplicate or dropped stops. On the held-out traces, however, it left a residual 0.9% of merges in which discarding swaps led to a plan with a lower service level than either side's pre-merge plan (RW-REP-005).

**June 2024: tie-break and priority tuning.** The team varied the priority function across eleven formulations, including delay-weighted, slack-weighted and distance-weighted rules, and measured the effect on plan quality (RW-DES-014). A slack-weighted rule with a stable tie-break on vehicle identifier reduced quality regressions to 0.2% and was adopted. A formal argument of convergence was written by Ms Venkataraman, and Dr Marchetti checked it by randomised testing of 2.1 million merge orderings.

**July 2024: local solve time and plan representation.** Local re-solve on the reference tablet initially took 6.4 seconds on neighbourhoods of 40 stops. Mr Okafor and Ms Adeyemi tried a mixed-integer formulation (too slow), a large-neighbourhood search implemented in Python (4.1 seconds) and a Rust implementation of the same search with a compact array-based plan representation (1.3 seconds). The compact representation also reduced the state needed for merging to under 3 kB per vehicle, resolving the state-size question (RW-REP-006).

**August 2024: robustness testing.** The system was subjected to fault-injection runs, including duplicated, delayed and reordered messages and clock skew of up to 90 seconds. Two defects were found and corrected: a case in which clock skew changed the canonical order, and a case in which a vehicle that rejoined after a long absence reintroduced a stop that had been served (RW-JIRA-P1-102, P1-109).

**September 2024: field trials.** The engine was deployed to two customer networks, a 64-vehicle parcel operation and a 112-vehicle haulage fleet, in shadow mode and then live. Across 31 operating days the system handled 906 partition events. Plans converged on reconnection in a median of 2.7 seconds, with no duplicate or dropped stops, and the average time to a consistent plan after a disruption fell from eleven minutes to 38 seconds (RW-REP-007 to RW-REP-009).

**October to December 2024: hardening and close-out.** The engine was extended to fleets of 300 vehicles in simulation and the remaining uncertainty about scale was closed (RW-REP-010). Edge cases involving mixed vehicle types and driver breaks were resolved in November. The team tested the upgrade path and documented the algorithm (RW-DES-017). The experimental phase concluded on 13 December 2024.

#### 5.2.6 Outcomes

The project reached its technical objectives. The merge rule is convergent and constraint-preserving on all traces tested; local re-solve takes 1.3 seconds at the median on reference hardware; state per vehicle is under 3 kB. The company regards the merge rule and the plan representation as proprietary know-how and has not published them.

#### 5.2.7 Boundaries of the project

The project began on 8 January 2024 with the approved project brief (RW-DES-002) and the first harness commits. It ended on 13 December 2024 when the final field-trial report was accepted. Subsequent work on commercial roll-out, customer onboarding, the driver tablet interface and the billing implications of the new capability was carried out as routine product development and is excluded from the claim.

---

### 5.3 Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets

#### 5.3.1 Background and baseline

Warehouse automation is increasingly delivered by several vendors on one site: for example one supplier's goods-to-person shuttles and another's autonomous mobile robots for pallets. Each vendor supplies a fleet manager with its own protocol, its own safety interlocks and its own behaviour when a command is not acknowledged. Operators coordinate the fleets with static task lists, so that a picker may wait for a robot that cannot be dispatched, because another vendor's robots occupy the aisle.

In 2023 the company implemented a first, basic connector between its warehouse module and one vendor's controller, which sent task lists and received completions. It had no timing guarantees. The company's measurements across three customer warehouses (RW-DES-019) showed command-to-acknowledgement latency with a 95th percentile of 410 ms and a worst case above four seconds, caused by retries, and pickers waiting on average 38 seconds for a robot per task. Demand forecasts, produced overnight by the company's existing forecasting module, were used only to set a static slotting plan each morning.

The team reviewed available alternatives: open-source robotics middleware, which provides publish-subscribe messaging without end-to-end latency bounds across heterogeneous endpoints; academic work on multi-robot task allocation, which generally assumes a homogeneous fleet under a single controller; and the vendors' own integration kits, which are limited to their own robots. No solution was available that provided a verified latency bound across vendors while also exploiting a live demand signal.

#### 5.3.2 The advance sought

The company sought to build an orchestration layer that would (a) present a common task and status abstraction over at least three vendors' controllers, (b) enforce a 95th percentile command-to-acknowledgement latency below 120 ms and a worst case below 500 ms, without bypassing any vendor safety interlock, and (c) use an intraday demand forecast at fifteen-minute resolution to pre-position robots and stock so as to cut picker waiting time by at least 30%. The company considered the combination a technological advance in software engineering for logistics, as no comparable cross-vendor layer was available.

#### 5.3.3 Technical uncertainties

1. **Latency with preserved safety.** Whether a single abstraction could hold the latency bound across three vendors while preserving every vendor's safety handshakes. The vendors differ: one requires an acknowledgement before the next command, another batches commands, the third retries silently. It was unknown whether any scheduler could meet the bound given those behaviours.
2. **Forecast accuracy and use.** Whether intraday forecasts of order arrivals would reach an accuracy useful for pre-positioning. If forecasts were wrong, robots would be sent to the wrong zones and could cause aisle congestion that increased waiting times.
3. **Co-location.** Whether the scheduler and the forecasting service could share the on-site edge servers without the forecasting load disturbing scheduler timing.
4. **Time and budget.** Whether the project as a whole, with its hardware dependencies, could be delivered within the year and the budget set by the board.

#### 5.3.4 Methodology

The team planned three tracks: a latency test rig with simulated and physical controllers; a forecasting evaluation on three years of order history from six customer warehouses, in which candidate models would be compared on rolling-origin error at fifteen-minute resolution; and an integrated pilot. A track-level decision would be taken after each stage, and design decisions would be recorded in numbered documents.

#### 5.3.5 Work carried out

**February 2024: rig and first adapters.** Mr Lindqvist built a latency rig capable of emulating the three vendors' controllers with injected jitter, loss and retries (RW-JIRA-P2-04 to P2-19, RW-REP-002). Mr Rhys wrote first adapters for two controllers. The test bay's physical robots were used to validate the emulators.

**March 2024: first scheduler (FIFO with timeouts).** A simple first-in first-out dispatcher produced a 95th percentile latency of 262 ms in the rig, but under injected retries the worst case exceeded 3 seconds, because one vendor's silent retries blocked the queue (RW-REP-011). This showed that head-of-line blocking was the cause and that a simple queue could not meet the bound.

**April to May 2024: forecasting evaluation begins and scheduler redesign.** Dr Weil and Ms Brightmore prepared the order history, removed periods distorted by stock-outs and began comparing a seasonal baseline, gradient-boosted trees, a recurrent neural network and a hybrid. Meanwhile Ms Venkataraman redesigned the scheduler so that commands are queued per vendor and per zone with deadlines, and so that retry behaviour is encoded in a per-vendor profile. A prototype missed the bound for one vendor in 6% of cases because it could not distinguish a lost acknowledgement from a slow one (RW-DES-020).

**June 2024: deadline-aware queue with vendor-specific back-off.** Mr Lindqvist implemented an adapter-level timer that distinguishes the vendors' acknowledgement semantics, together with back-off rules that never violate a handshake. On the rig the 95th percentile was 87 ms and the worst case 340 ms across 5.2 million commands (RW-REP-012). Safety review by an external functional-safety consultant confirmed that no interlock was bypassed (RW-REP-013; the consultant's fee forms part of the contracted-out costs).

**July to August 2024: forecast selection.** On rolling-origin tests the seasonal baseline had a weighted error of 24%, boosted trees 17%, the recurrent network 16% and the hybrid of boosted trees with a recurrent residual 13% (RW-DES-022). However, forecast error was highest in the first fifteen minutes after a promotional campaign launch. The team added a feature from customers' order-intake queues, which reduced the error in those intervals from 31% to 19%. The hybrid was selected.

**September 2024: co-location.** The forecasting service and scheduler were deployed together on a representative edge server. Initial tests showed scheduler jitter increase to 190 ms at the 95th percentile when a forecasting run started. Pinning the scheduler to dedicated cores and limiting the forecasting process resolved this to 94 ms (RW-REP-014).

**October to November 2024: pilot.** The orchestrator was installed in a customer warehouse with robots from two vendors. In 38 shift-days it handled 412,000 commands with a 95th percentile latency of 101 ms and a worst case of 410 ms. Pre-positioning was introduced in week three. Average picker waiting time fell from 38 seconds to 24 seconds, a 37% reduction (RW-REP-015). An aisle congestion incident on 6 November, caused by two robots being pre-positioned to the same zone, led to a congestion penalty term added to the pre-positioning rule.

**December 2024: close-out.** The third vendor's adapter was completed and the layer was tested in the rig with all three vendors (RW-REP-016). The final report was accepted on 20 December 2024.

#### 5.3.6 Outcomes

The orchestration layer achieved the targeted latency across the vendors tested, and the pre-positioning method delivered the targeted reduction in waiting time in the pilot. The deadline-aware queue with vendor profiles and the forecast-driven pre-positioning rule are proprietary to the company.

#### 5.3.7 Boundaries of the project

The project started on 5 February 2024, when the project brief was approved (RW-DES-018). It ended on 20 December 2024. User-interface work, customer-specific configuration and the commercial packaging of the module are excluded.

### 5.4 Competent professional statement

Priya Venkataraman has reviewed this technical narrative. She confirms that, as a competent professional with the experience set out in section 7, she believes that the work described above sought an advance in science or technology; that the uncertainties described were technological and could not be readily resolved by a competent professional working in the field using publicly available knowledge; and that the work described was undertaken to resolve those uncertainties. She oversaw the work on both projects from the start of the period to its conclusion.

### 5.5 Summary

Both projects embodied the company's drive to deliver proprietary, cutting-edge AI to its customers. Project 1 produced a consistent, decentralised route re-optimisation capability. Project 2 produced a cross-vendor orchestration layer with verified timing guarantees and forecast-driven control. Together they form the foundation of the company's next-generation platform, and demonstrate technical achievement in distributed systems and software engineering.

---

## 6. Costs and Relief Computation

### 6.1 Basis of preparation

The costs in this claim are those incurred in the accounting period 1 January 2024 to 31 December 2024 on the two projects described in section 5. All amounts are taken from the company's payroll records, its purchase ledger and its management accounts, as reconciled to the statutory accounts for the period. The company is an SME and claims under the SME scheme as a loss-making company.

### 6.2 Staff costs

Staff costs comprise gross salary, employer's Class 1 National Insurance contributions and employer pension contributions for the nine employees who worked directly on the projects. Bonuses were not paid in the period. Benefits in kind and recruitment fees are not included. The schedule is:

| Ref | Name | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |
|---|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Tobias Hallworth | CTO | £107,500 | £13,579 | £5,375 | £126,454 | 30% | £37,936 |
| S02 | Priya Venkataraman | Principal Engineer | £94,000 | £11,716 | £4,700 | £110,416 | 80% | £88,333 |
| S03 | Daniel Okafor | ML Engineer | £62,500 | £7,369 | £3,125 | £72,994 | 30% | £21,898 |
| S04 | Dr Elena Marchetti | Data Scientist | £73,000 | £8,818 | £3,650 | £85,468 | 70% | £59,828 |
| S05 | Callum Rhys | ML Engineer | £72,000 | £8,680 | £3,600 | £84,280 | 40% | £33,712 |
| S06 | Ngozi Adeyemi | ML Engineer | £64,000 | £7,576 | £3,200 | £74,776 | 30% | £22,433 |
| S07 | Stuart Lindqvist | Senior Software Engineer | £66,500 | £7,921 | £3,325 | £77,746 | 60% | £46,648 |
| S08 | Hannah Brightmore | ML Engineer | £67,000 | £7,990 | £3,350 | £78,340 | 60% | £47,004 |
| S09 | Dr Jonas Weil | Data Scientist | £74,500 | £9,025 | £3,725 | £87,250 | 60% | £52,350 |
| **Total staff** | | | | | | | | **£410,142** |

Each employee's total cost is multiplied by the proportion of the year they spent on qualifying R&D. The company contributes pension at 5% of salary for all staff.

#### Apportionment method

Staff record time weekly against Jira project keys (RW-P1 and RW-P2) and non-R&D codes. For each individual the Finance Director totalled the R&D-coded hours for the year and, for the percentage claimed, rounded to the nearest 5% where the person's year was not stable, after discussing the result with the team leader. The percentages reflect the shape of each role. The CTO's time is largely management, commercial and fundraising activity, and about 30% of his year went on architecture review and technical decisions on the two projects. The Principal Engineer, the lead of both projects, spent 80% of her time on them. The data scientists spent 70% and 60% respectively, the larger share by Dr Marchetti who worked almost wholly on the partition traces and plan models. The three ML engineers whose percentages are 30%, 40% and 30% also supported customer configuration and the existing forecasting module, and the fourth ML engineer (60%) and the senior software engineer (60%) built adapters, the rig and the Rust solver.

On an assumed 1,800 working hours per full-time employee, the hours attributed to R&D are:

| Ref | Name | Annual hours | R&D % | R&D hours | Project 1 hours | Project 2 hours |
|---|---|---:|---:|---:|---:|---:|
| S01 | Tobias Hallworth | 1,800 | 30% | 540 | 162 | 378 |
| S02 | Priya Venkataraman | 1,800 | 80% | 1,440 | 648 | 792 |
| S03 | Daniel Okafor | 1,800 | 30% | 540 | 270 | 270 |
| S04 | Dr Elena Marchetti | 1,800 | 70% | 1,260 | 567 | 693 |
| S05 | Callum Rhys | 1,800 | 40% | 720 | 144 | 576 |
| S06 | Ngozi Adeyemi | 1,800 | 30% | 540 | 243 | 297 |
| S07 | Stuart Lindqvist | 1,800 | 60% | 1,080 | 378 | 702 |
| S08 | Hannah Brightmore | 1,800 | 60% | 1,080 | 324 | 756 |
| S09 | Dr Jonas Weil | 1,800 | 60% | 1,080 | 432 | 648 |
| **Total** | | 16,200 | | **8,280** | **3,168** | **5,112** |

Project 1 hours are the hours coded to RW-P1 and Project 2 hours those coded to RW-P2. The extract from the timesheets for one quarter is in section 7.

### 6.3 Externally provided workers

Two contract machine learning engineers were supplied by Calderfield Talent Solutions Ltd, an unconnected staffing agency, under a contract for services in which the company directed and controlled the work. Total invoiced charges for the period were £24,769, of which the qualifying amount is £16,100 (65% of the payments for the workers' services, restricted in accordance with the EPW rules). The workers were engaged on the plan representation and the forecasting experiments. Invoice references are in section 7.

### 6.4 Contracted-out R&D

The company contracted out two pieces of R&D to unconnected UK organisations, in each case as the decision-maker on what work was done and with the company holding the resulting rights:

- an independent distributed-systems research group at a UK university, which reviewed the merge-rule convergence argument and ran model checks, invoiced in two stages;
- an independent functional-safety consultancy, which reviewed the vendor-adapter design and the latency evidence for Project 2.

Total invoiced was £48,308, of which the qualifying amount is £31,400 (65%).

### 6.5 Consumables, software and data and cloud computing

**Consumables (£3,800).** Items consumed in the robotics test bay and the vehicle trials: batteries and charging modules for the loan robots, replacement wheels, shelving trial parts and a batch of ruggedised tablets' protective cases and cabling used in the field trials.

**Software (£13,900).** The discrete-event simulation package and the mixed-integer solver library licences used directly on the two projects, together with an annual licence for a latency-analysis tool used in the rig. The licences are held on a per-seat basis for the engineers named in the claim.

**Data licences and cloud computing (£37,000).** Cloud compute for simulation runs and the forecasting experiments (£24,600), and licences for two road-network and traffic datasets used for the partition models (£12,400). Only development and test environments are included. Production hosting of the company's subscription service is excluded.

### 6.6 Costs by project

The costs were allocated to projects according to the time-coding of staff and the purpose of each non-staff cost:

| Category | Project 1 | Project 2 | Total |
|---|---:|---:|---:|
| Staff costs | £157,207 | £252,935 | £410,142 |
| Externally provided workers | £6,100 | £10,000 | £16,100 |
| Contracted-out R&D | £12,000 | £19,400 | £31,400 |
| Consumables | £600 | £3,200 | £3,800 |
| Software | £3,826 | £10,074 | £13,900 |
| Data licences and cloud computing | £12,400 | £24,600 | £37,000 |
| **Total** | **£192,133** | **£320,209** | **£512,342** |

### 6.7 Total qualifying expenditure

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

### 6.8 R&D intensity and scheme

The company is a small enterprise and a loss-making company, and claims under the SME scheme. R&D intensity as stated for information is 12.7%, being qualifying expenditure of £512,342 as a percentage of total relevant expenditure of £4,044,000. As the company is an SME claiming on the loss-making basis, the rate of credit is 10% and the intensity figure does not alter the claim.

### 6.9 Relief computation

| Step | Amount |
|---|---:|
| Total qualifying expenditure | £512,342 |
| Additional deduction (86% of qualifying expenditure) | £440,614 |
| Trading loss before R&D relief | £534,000 |
| Surrenderable loss (qualifying expenditure plus additional deduction) | £952,956 |
| Credit rate | 10% |
| **Payable R&D tax credit claimed** | **£95,296** |

The surrenderable loss of £952,956 is lower than the loss available after the additional deduction (£974,614), and the whole of it is surrendered.

### 6.10 Fee

Claimwise Innovation Ltd's fee is 25% of the relief obtained, payable only on receipt of the credit. The fee is not included in the claim.

---

## 7. Appendices

### 7.1 Competent professional

**Priya Venkataraman, Principal Engineer.** MEng, Computer Science, University of the Fenlands (2008). Fourteen years' experience in the design of distributed and real-time systems.

| Period | Employer and role |
|---|---|
| 2019 to date | Routewell Systems Ltd, Principal Engineer. Lead architect of the route planner and the warehouse module; led both claimed projects. |
| 2014 to 2019 | Meridian Telematics Ltd, Senior Software Engineer then Technical Lead. Led a team of eight building fleet telemetry ingestion and a replicated vehicle-state store handling 60,000 vehicles. |
| 2010 to 2014 | Northgate Network Systems, Software Engineer. Embedded and network software for rail signalling communications. |

She has two conference papers on state replication in unreliable networks and is a chartered engineer. She had no involvement in the preparation of the cost schedules.

### 7.2 Evidence index

| ID | Date | Description |
|---|---|---|
| RW-BM-031 | 17 October 2023 | Board minutes approving the 2024 platform programme and budget |
| RW-DES-002 | 4 January 2024 | Project 1 brief and success measures |
| RW-DES-003 | 12 January 2024 | Analysis of 2023 partition telemetry |
| RW-DES-004 | 26 January 2024 | Literature and product survey, distributed re-planning |
| RW-DES-009 | 16 February 2024 | Evaluation measures and harness specification |
| RW-REP-003 | 28 March 2024 | Results of the last-writer-wins merge |
| RW-REP-004 | 26 April 2024 | Results of route-ownership merge |
| RW-DES-011 | 30 April 2024 | Design review, ownership design |
| RW-REP-005 | 31 May 2024 | Constraint-aware merge, first results |
| RW-DES-014 | 21 June 2024 | Priority function study and convergence argument |
| RW-REP-006 | 19 July 2024 | Local solve time and state size |
| RW-REP-007 to RW-REP-009 | 2 to 30 September 2024 | Field-trial reports, two customer networks |
| RW-REP-010 | 22 October 2024 | Scale test, 300 vehicles |
| RW-DES-017 | 9 December 2024 | Algorithm documentation |
| RW-DES-018 | 2 February 2024 | Project 2 brief and success measures |
| RW-DES-019 | 14 February 2024 | Analysis of existing latency and waiting time |
| RW-REP-002 | 28 February 2024 | Latency test rig specification and calibration |
| RW-REP-011 | 22 March 2024 | FIFO dispatcher results |
| RW-DES-020 | 17 May 2024 | Scheduler redesign |
| RW-REP-012 | 28 June 2024 | Deadline-aware queue results |
| RW-REP-013 | 12 July 2024 | Functional-safety review |
| RW-DES-022 | 30 August 2024 | Forecast model comparison |
| RW-REP-014 | 27 September 2024 | Co-location tests |
| RW-REP-015 | 5 December 2024 | Pilot report |
| RW-REP-016 | 18 December 2024 | Three-vendor rig test |
| RW-LB-001 to RW-LB-014 | January to December 2024 | Engineering notebooks |
| RW-JIRA-P1, RW-JIRA-P2 | January to December 2024 | Issue-tracker exports for the project keys |
| RW-TS-2024-Q1 to Q4 | 2024 | Weekly timesheets |

### 7.3 Timesheet extract: second quarter 2024

Hours for the thirteen weeks from 1 April to 30 June 2024 (455 hours per full-time employee, with leave and public holidays removed):

| Ref | Name | Total hours | Project 1 | Project 2 | Non-R&D |
|---|---|---:|---:|---:|---:|
| S01 | Tobias Hallworth | 455 | 41 | 95 | 319 |
| S02 | Priya Venkataraman | 455 | 164 | 200 | 91 |
| S03 | Daniel Okafor | 455 | 68 | 68 | 319 |
| S04 | Dr Elena Marchetti | 455 | 143 | 175 | 137 |
| S05 | Callum Rhys | 455 | 36 | 146 | 273 |
| S06 | Ngozi Adeyemi | 455 | 61 | 75 | 319 |
| S07 | Stuart Lindqvist | 455 | 96 | 177 | 182 |
| S08 | Hannah Brightmore | 455 | 82 | 191 | 182 |
| S09 | Dr Jonas Weil | 455 | 109 | 164 | 182 |

The extract is taken from RW-TS-2024-Q2 as approved by the Finance Director on 8 July 2024.

### 7.4 Supplier and invoice list

| Supplier | Description | Reference | Amount invoiced |
|---|---|---|---:|
| Calderfield Talent Solutions Ltd | Two contract ML engineers (externally provided workers) | RW-INV-EPW-01 to 09 | £24,769 |
| Fenmoor University, Distributed Systems Research Group | Convergence review and model checking, Project 1 | RW-INV-SUB-01, 02 | £18,462 |
| Hallbrook Assurance Ltd | Functional-safety review, Project 2 | RW-INV-SUB-03 to 05 | £29,846 |
| Quayfield Robotics Supplies | Batteries, wheels and trial parts | RW-INV-CON-01 to 06 | £3,800 |
| Simforge Software Ltd | Discrete-event simulation licences | RW-INV-SW-01 | £7,900 |
| Optima-Soft Ltd | Solver library licences | RW-INV-SW-02 | £4,800 |
| Latencia Tools Ltd | Latency-analysis licence | RW-INV-SW-03 | £1,200 |
| Nimbus Cloud Services (development and test accounts only) | Cloud compute | RW-INV-CL-01 to 12 | £24,600 |
| Roadgrid Data Ltd and Trafficwise Data Ltd | Road-network and traffic datasets | RW-INV-CL-13, 14 | £12,400 |

The two subcontractor invoice totals add to £48,308, of which 65% (£31,400) is the amount claimed.

### 7.5 Director's declaration

I, Alison Greaves, Chief Executive Officer and director of Routewell Systems Ltd, declare that I have read the claim set out in this document, that the facts stated are, to the best of my knowledge and belief, true and complete, and that the costs claimed were incurred by the company in the accounting period ended 31 December 2024 on the projects described.

Signed: Alison Greaves
Date: 26 September 2025
