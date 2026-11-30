> SYNTHETIC TEST DATA – FICTIONAL COMPANY – PREPARED FOR HMRC HACKATHON – NOT A REAL TAX CLAIM

## 1. Cover Sheet and Claim Summary

**Claim reference:** RWS/24/CW-0931
**Claimant:** Routewell Systems Ltd (company number ZZ797755; UTR 9999992722)
**Accounting period:** 1 January 2024 to 31 December 2024
**Scheme:** SME R&D relief (loss-making company, payable credit)
**Date of filing:** 28 September 2025
**Prepared by:** Claimwise Innovation Ltd, on behalf of the company

### Introduction

Thornbridge-based Routewell Systems Ltd writes software for logistics operators: regional hauliers, parcel networks and third-party warehouses. In 2024 the firm set out on a daring R&D programme to create a proprietary AI platform of its own design, one that plans vehicle routes and drives warehouse robots together, in real time, and is pitched as a genuine step forward in the field. The claim describes that programme and the spending that went into it.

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

The agent, Claimwise Innovation Ltd, is paid on a contingent basis: 25% of whatever relief is obtained. Where the credit is to be paid, the company's bank details are those recorded in section 3.

### Contents of this pack

The pack runs, in order, to seven parts: the cover sheet and claim summary; the Claim Notification Form; the Additional Information Form; company background; the technical narrative covering Project 1 and Project 2; the costs and relief computation; and the appendices (competent professional, evidence index, timesheet extract, supplier list and declaration).

### Statement

The directors of Routewell Systems Ltd believe that everything in this pack is correct and complete. The company holds the contemporaneous records listed in section 7 and will produce them for HMRC on request.

---

## 2. Claim Notification Form

Routewell Systems Ltd does not need to file a Claim Notification Form, because it has already made an R&D claim within the last three years. It claimed relief for each of the three accounting periods before this one: the period ended 31 December 2021 (submitted 14 October 2022, SME scheme, accepted), the period ended 31 December 2022 (submitted 3 November 2023, SME scheme, accepted) and the period ended 31 December 2023 (submitted 9 December 2024, SME scheme, accepted).

The company has never been a first-time claimant. R&D has been carried on without interruption since 2019, and the projects in this claim extend the platform that already exists. The details a notification would normally give, namely the nature of the projects, the competent professional and the connected parties, are covered in sections 3 and 4 instead.

Claimwise Innovation Ltd acts as agent for this claim, with contact details in section 3.3. Should HMRC still want a notification, the agent will provide one by whatever date HMRC sets.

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

---

## 4. Company Background

### 4.1 History and business

Alison Greaves, a former operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had built dispatch systems for a parcel carrier, incorporated Routewell Systems Ltd on 12 June 2017. They wanted to put the kind of optimisation tooling that only the largest national networks had within reach of mid-sized hauliers and warehouse operators. The first product, a cloud route planner, came out in 2018. By the end of 2024 the company had 41 customers across the UK, from family-run haulage firms to a third-party logistics provider with six distribution centres.

In 2024 the company sold a subscription platform with three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year ended 31 December 2024 was £3,510,000, and 71% of it was recurring subscription revenue, with the balance coming from implementation and integration work. The company made a trading loss of £534,000 before R&D relief. That loss is down to a decision to keep a large engineering team ahead of revenue, and to the investment in the proprietary AI capabilities this claim describes.

### 4.2 Ownership and group structure

The company is owned as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

Nobody holds more than 50% of the share capital or voting rights, and at 24% the investor sits below the 25% line for a partner enterprise. Routewell has no subsidiaries, belongs to no group, and has no linked or partner enterprises under the SME definition. At period end it had 22 employees, turnover of £3,510,000 and gross assets below the SME ceiling, so it is a small enterprise.

### 4.3 Funding

Equity and subscription revenue have paid for the company's activity. A £1.8 million equity round led by Thornbridge Growth Partners LP closed in March 2022. The projects in this claim received no grant funding and were not subsidised. Customers took part in pilot deployments for both projects but did not commission the underlying technology. The company keeps the intellectual property in all the software it developed, and customers paid ordinary subscription fees for production use, not for the research.

### 4.4 Staff and organisation

At 31 December 2024 the company had 22 staff, organised as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

Nine engineers and scientists have their time included in the claim. Tobias Hallworth, the Chief Technology Officer, sets the technical direction and reviews the architecture of both projects. Priya Venkataraman, Principal Engineer, leads the design of the distributed re-optimisation engine and the orchestration layer, and is the competent professional for the claim. Four machine learning engineers also worked on the projects: Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore. Mr Okafor and Ms Adeyemi concentrated on plan representation and solver tuning for Project 1, while Mr Rhys and Ms Brightmore worked on the forecasting service and robot adapters for Project 2. Two data scientists, Dr Elena Marchetti and Dr Jonas Weil, complete the list. Dr Marchetti built the partition-trace models for Project 1 and Dr Weil led the forecasting experiments for Project 2. Stuart Lindqvist, Senior Software Engineer, built the latency test rig and the vendor adapters.

The other two engineers worked on maintenance and customer-specific configuration, so their time is left out of the claim, as are the customer success, sales, finance and administrative staff.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge. Within it is a 40 m² robotics test bay holding three small mobile robots on loan from vendors, plus shelving and a charging station. Because of the test bay, the orchestration layer could be run against real vendor controllers before any pilot. Development uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package licensed from a third-party supplier, and a commercial mixed-integer solver library. Two data providers licensed the traffic and road-network datasets used in testing.

### 4.6 Engineering practice and record keeping

Engineering runs in two-week sprints tracked in the company's issue system. The two projects in this claim use the project keys RW-P1 and RW-P2. Design reviews are written up as numbered design documents (RW-DES series), test results as numbered reports (RW-REP series), and code sits in a version-controlled monorepo. Every week staff complete timesheets that assign their time either to a project key or to a non-R&D code such as support, customer configuration or internal administration. Each month the Finance Director reviews and approves those timesheets. Section 7 contains the extract for one quarter.

### 4.7 Previous R&D claims

The company has claimed SME R&D relief for the three previous accounting periods. Those claims concerned earlier generations of the route planner and the first release of the forecasting module. This claim's work builds on those modules without duplicating them: neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Commercial context

Logistics operators are dealing with tighter delivery windows and rising labour costs. The company's 2023 customer survey found that 64% of customers lost route efficiency when vehicles drove through areas of poor mobile coverage. It also found that warehouse customers running robots from more than one supplier could not treat them as a single pool. In October 2023 the board resolved to develop the platform in these two directions, to widen the market and to differentiate from competitors (minutes RW-BM-031). Section 5 describes the technical work that followed.

---

## 5. Technical Narrative

### 5.1 Introduction and overview

Over 2024 Routewell Systems Ltd ran an ambitious, leading-edge R&D programme aimed at the next generation of its proprietary AI logistics platform. Two bespoke technical advances came out of it. One is a decentralised route re-optimisation engine that keeps a fleet coherent when vehicles lose their connection. The other is an orchestration layer that puts robots from several vendors under a single provably bounded control plane, guided by live demand forecasts. At the start of the year, neither was available to the company's customers or described in the literature.

Priya Venkataraman, Principal Engineer, is the competent professional for both projects (her CV is in section 7). The projects ran side by side from January to December 2024. They shared the data-science team and the test infrastructure, but each had its own technical objectives. Each is covered below in the same order: baseline, advance sought, uncertainties, work carried out in date order, outcomes and boundaries. Evidence references (RW-DES design documents, RW-REP test reports, RW-JIRA issue keys and RW-LB engineering notebooks) are to documents listed in section 7.

### 5.2 Project 1: Resilient distributed re-optimisation of delivery routes

#### 5.2.1 Background and baseline

A delivery plan allocates stops to vehicles, puts them in order, and keeps within delivery time windows, vehicle capacity and driver hours. Finding a good plan is a well-studied combinatorial optimisation problem. The company's route planner, built in 2018 and improved every year since, worked out plans centrally each morning and re-solved on the server whenever a dispatcher or customer changed something.

That design depends on connectivity, and that is its weak point. In rural areas and urban canyons vehicles often lose signal for two to fifteen minutes. While they are dark they cannot receive a revised plan, and the vehicles still connected know nothing about how far the offline ones have got. The company's analysis of 2023 telemetry from 38 customers (RW-DES-003) found that after a disruption, such as a road closure or a failed delivery, the central system needed eleven minutes on average to produce a plan every vehicle had accepted.

The engineering team surveyed the field before starting. Distributed constraint optimisation literature describes agents negotiating assignments, but those methods assume reliable delivery and offer no time-window or capacity guarantees. Conflict-free replicated data types (CRDTs) converge without coordination for simple structures like counters and sets, yet the published designs do not reach ordered sequences that carry arithmetic constraints. Open-source routing engines are built for a single process. The commercial fleet-management products the company's customers use plan only through a central service. The survey (RW-DES-004) concluded that no available design addressed the problem. The team knew distributed systems and it knew routing, but neither in combination.

#### 5.2.2 The advance sought

The aim was for each vehicle node to hold a complete copy of its sub-fleet's plan and re-optimise locally, proposing stop swaps with its neighbours. Once nodes reconnected they would converge on a single plan in which each stop was served exactly once and every time-window and capacity constraint held. Targets were a local re-solve of under two seconds on the tablets drivers carry (a four-core mobile processor with 4 GB of memory), fleets of up to 300 vehicles, and convergence within five seconds of reconnection.

The company saw this as a significant advance in distributed systems applied to logistics. It would extend consistent plan management to nodes that cannot be assumed to be online, and it would carry correctness guarantees for a constrained combinatorial state.

#### 5.2.3 Technical uncertainties

At the outset, neither the literature nor the team's own experience could settle four questions. The first was merge feasibility: whether two plans, each changed independently by partitioned nodes, could be merged by a deterministic rule that kept capacity and time windows intact, and whether any such rule existed for general plans. Swaps between vehicles do not commute, so two nodes each moving a different stop onto the same third vehicle might together exceed its capacity even though each change was valid on its own. The second was local solve time: whether a re-solve over a neighbourhood of a few dozen stops could finish in two seconds on the target tablets, given that exact methods grow exponentially and heuristics might not reliably find feasible plans. The third was state size: whether the metadata needed to detect and reconcile concurrent changes could fit in the tablet's memory and cross a degraded link in a few kilobytes. The fourth was time and budget: whether the work, given its scale, could be finished in a single year within the board's budget.

#### 5.2.4 Methodology

The team took an experimental route. A simulation harness would replay recorded partition traces, each one a sequence of connect and disconnect events along with the plan changes every node made, and run candidate merge strategies against them. Each candidate would be scored on constraint violations after merge, solve time on reference tablets, and bytes exchanged on reconnection. The harness and the traces were a necessary part of the work in their own right, because no public benchmark existed for partitioned vehicle routing.

#### 5.2.5 Work carried out

**January to February 2024: harness and traces.** Dr Marchetti and Mr Okafor built a discrete-event simulation harness (RW-JIRA-P1-12 to P1-31) and pulled 1,140 partition traces out of the 2023 customer telemetry. They removed personal driver identifiers from the traces and split them into training and held-out sets. Ms Venkataraman set the evaluation measures (RW-DES-009), and Mr Hallworth reviewed the architecture on 19 February 2024.

**March 2024: first merge strategy (last-writer-wins by stop).** The simplest option gave each stop to whichever vehicle had most recently claimed it, using hybrid logical clocks. It converged, but on the held-out traces 17.4% of merges broke vehicle capacity and 6.1% broke at least one time window (RW-REP-003). The cause was built in: the strategy looked at stops one at a time, whereas the constraints apply to whole routes.

**April 2024: second strategy (route-level ownership).** The next design gave each route one owner, with other nodes free to propose swaps for the owner to accept. Capacity violations disappeared while the network was split. But when the owner was offline, proposals sat in a queue indefinitely and plans stalled. Handing ownership over on a timeout let two nodes become owner at the same moment, which produced duplicate stops in 3.8% of merges (RW-DES-011, RW-REP-004). The team concluded that ownership on its own could not give both availability and correctness.

**May 2024: third strategy (constraint-aware merge).** Ms Venkataraman suggested treating concurrent changes as a set of candidate swaps, applying them in a canonical order fixed by a deterministic priority function, and re-checking the constraints after each one. Any swap that would break a constraint is dropped and re-proposed at the next local re-solve. Since every node runs the same rule over the same changes, they all arrive at the same plan. A Rust prototype was built (RW-JIRA-P1-58 to P1-77). It produced no violations and no duplicate or dropped stops on the training traces. On the held-out traces, though, 0.9% of merges still ended with a plan whose service level was lower than either side's plan before the merge, because of the dropped swaps (RW-REP-005).

**June 2024: tie-break and priority tuning.** The team tested eleven versions of the priority function, covering delay-weighted, slack-weighted and distance-weighted rules, and measured the effect on plan quality (RW-DES-014). The slack-weighted rule with a stable tie-break on vehicle identifier cut quality regressions to 0.2%, and it was adopted. Ms Venkataraman wrote the convergence argument, and Dr Marchetti tested it at random across 2.1 million merge orderings.

**July 2024: local solve time and plan representation.** On the reference tablet a local re-solve first took 6.4 seconds over neighbourhoods of 40 stops. Mr Okafor and Ms Adeyemi compared a mixed-integer formulation (too slow), a Python large-neighbourhood search (4.1 seconds) and a Rust version of the same search using a compact array-based plan representation (1.3 seconds). That compact representation also brought the merge state under 3 kB per vehicle, which resolved the state-size question (RW-REP-006).

**August 2024: robustness testing.** Fault-injection runs introduced duplicated, delayed and reordered messages, along with clock skew of up to 90 seconds. Two defects came to light and were fixed. In one, clock skew changed the canonical order. In the other, a vehicle that rejoined after a long absence brought back a stop that had already been served (RW-JIRA-P1-102, P1-109).

**September 2024: field trials.** The engine went live on two customer networks, a 64-vehicle parcel operation and a 112-vehicle haulage fleet, first in shadow mode and then for real. Over 31 operating days it handled 906 partition events. Plans converged on reconnection in a median of 2.7 seconds, with no duplicate or dropped stops, and the average time to a consistent plan after a disruption dropped from eleven minutes to 38 seconds (RW-REP-007 to RW-REP-009).

**October to December 2024: hardening and close-out.** The engine was scaled to 300-vehicle fleets in simulation, which closed the remaining scale uncertainty (RW-REP-010). Edge cases with mixed vehicle types and driver breaks were fixed in November. The upgrade path was tested and the algorithm documented (RW-DES-017). The experimental phase finished on 13 December 2024.

#### 5.2.6 Outcomes

The technical objectives were met. The merge rule converges and preserves constraints on every trace tested. The median local re-solve on reference hardware takes 1.3 seconds, and state per vehicle is under 3 kB. The company treats the merge rule and the plan representation as proprietary know-how and has not published either.

#### 5.2.7 Boundaries of the project

The project began on 8 January 2024 with the approved brief (RW-DES-002) and the first harness commits, and ended on 13 December 2024 when the final field-trial report was accepted. Work that followed, covering commercial roll-out, customer onboarding, the driver tablet interface and the billing side of the new capability, was routine product development and is excluded from the claim.

---

### 5.3 Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets

#### 5.3.1 Background and baseline

More and more warehouses run robots from several vendors at once, such as one supplier's goods-to-person shuttles alongside another's autonomous pallet robots. Every vendor brings its own fleet manager, protocol, safety interlocks and way of handling an unacknowledged command. Operators schedule the fleets from static task lists, which can leave a picker waiting for a robot that cannot be sent out because another vendor's machines are blocking the aisle.

In 2023 the company wrote a first, basic connector between its warehouse module and one vendor's controller. It sent task lists and received completions, with no timing guarantees whatsoever. Measurements the company took across three customer warehouses (RW-DES-019) put command-to-acknowledgement latency at a 95th percentile of 410 ms, with a worst case above four seconds caused by retries. Pickers waited 38 seconds on average for a robot per task. The existing forecasting module produced overnight demand forecasts, but they were used only to set a static slotting plan each morning.

The team looked at the alternatives. Open-source robotics middleware offers publish-subscribe messaging, but no end-to-end latency bound across mixed endpoints. Academic multi-robot task allocation work usually assumes one homogeneous fleet under a single controller. Vendor integration kits only cover that vendor's own robots. Nothing available gave a verified latency bound across vendors while also using a live demand signal.

#### 5.3.2 The advance sought

The company wanted an orchestration layer that would (a) offer a common task and status abstraction over at least three vendors' controllers, (b) hold the 95th percentile command-to-acknowledgement latency below 120 ms and the worst case below 500 ms, without bypassing any vendor's safety interlock, and (c) use an intraday demand forecast at fifteen-minute resolution to position robots and stock so that picker waiting time fell by at least 30%. It regarded the combination as a technological advance in software engineering for logistics, since no comparable cross-vendor layer existed.

#### 5.3.3 Technical uncertainties

The first uncertainty was whether one abstraction could hold the latency bound across three vendors while keeping every vendor's safety handshake. The vendors behave differently: one needs an acknowledgement before it accepts the next command, another batches commands, and the third retries silently. Nobody knew whether any scheduler could meet the bound given those habits. The second was whether intraday order-arrival forecasts would be accurate enough to be useful for pre-positioning, since wrong forecasts would send robots to the wrong zones and cause aisle congestion that lengthened waits. The third was co-location: whether the scheduler and the forecasting service could share the on-site edge servers without forecasting load upsetting scheduler timing. The fourth was time and budget, meaning whether the project, with its hardware dependencies, could be finished within the year and the board's budget.

#### 5.3.4 Methodology

Three tracks were planned: a latency test rig using simulated and physical controllers; a forecasting evaluation on three years of order history from six customer warehouses, comparing candidate models on rolling-origin error at fifteen-minute resolution; and an integrated pilot. Each stage would end with a track-level decision, and design decisions would go into numbered documents.

#### 5.3.5 Work carried out

**February 2024: rig and first adapters.** Mr Lindqvist built a latency rig that could emulate the three vendors' controllers, with injected jitter, loss and retries (RW-JIRA-P2-04 to P2-19, RW-REP-002). Mr Rhys wrote the first adapters for two controllers. The physical robots in the test bay were used to check the emulators.

**March 2024: first scheduler (FIFO with timeouts).** A simple first-in, first-out dispatcher reached a 95th percentile of 262 ms in the rig. Under injected retries its worst case went past 3 seconds, however, because one vendor's silent retries blocked the queue (RW-REP-011). Head-of-line blocking was the cause, and a plain queue could not meet the bound.

**April to May 2024: forecasting evaluation begins and scheduler redesign.** Dr Weil and Ms Brightmore prepared the order history, took out the periods distorted by stock-outs, and began comparing a seasonal baseline, gradient-boosted trees, a recurrent neural network and a hybrid. In parallel Ms Venkataraman redesigned the scheduler. Commands would be queued per vendor and per zone with deadlines, and each vendor's retry behaviour would be captured in a profile. An early prototype missed the bound for one vendor in 6% of cases, because it could not tell a lost acknowledgement from a slow one (RW-DES-020).

**June 2024: deadline-aware queue with vendor-specific back-off.** Mr Lindqvist added an adapter-level timer that tracks each vendor's acknowledgement semantics, plus back-off rules that never break a handshake. On the rig, the 95th percentile came out at 87 ms and the worst case at 340 ms across 5.2 million commands (RW-REP-012). An external functional-safety consultant reviewed the work and confirmed that no interlock was bypassed (RW-REP-013). The consultant's fee is part of the contracted-out costs.

**July to August 2024: forecast selection.** On rolling-origin tests the weighted error was 24% for the seasonal baseline, 17% for boosted trees, 16% for the recurrent network and 13% for the hybrid of boosted trees with a recurrent residual (RW-DES-022). Error was worst, though, in the first fifteen minutes after a promotional launch. The team added a feature drawn from customers' order-intake queues, which brought error in those intervals down from 31% to 19%. The hybrid was chosen.

**September 2024: co-location.** The forecasting service and scheduler went onto one representative edge server together. At first, scheduler jitter rose to 190 ms at the 95th percentile whenever a forecasting run began. Pinning the scheduler to dedicated cores and capping the forecasting process brought that to 94 ms (RW-REP-014).

**October to November 2024: pilot.** The orchestrator went into a customer warehouse with robots from two vendors. Across 38 shift-days it handled 412,000 commands, with a 95th percentile latency of 101 ms and a worst case of 410 ms. Pre-positioning started in week three, and average picker waiting time fell from 38 seconds to 24 seconds, a 37% cut (RW-REP-015). On 6 November an aisle congestion incident happened because two robots were pre-positioned into the same zone, and a congestion penalty term was added to the pre-positioning rule as a result.

**December 2024: close-out.** The adapter for the third vendor was finished, and the layer was tested on the rig with all three vendors (RW-REP-016). The final report was accepted on 20 December 2024.

#### 5.3.6 Outcomes

The orchestration layer hit the targeted latency for the vendors tested, and the pre-positioning method delivered the targeted cut in waiting time during the pilot. The deadline-aware queue with vendor profiles and the forecast-driven pre-positioning rule belong to the company as proprietary technology.

#### 5.3.7 Boundaries of the project

The project started on 5 February 2024, when the brief was approved (RW-DES-018), and ended on 20 December 2024. User-interface work, customer-specific configuration and the commercial packaging of the module are excluded.

### 5.4 Competent professional statement

Priya Venkataraman has reviewed this technical narrative. In her view, as a competent professional with the experience set out in section 7, the work described sought an advance in science or technology. The uncertainties were technological, and a competent professional in the field could not readily have resolved them using publicly available knowledge. The work was undertaken to resolve them. She oversaw the work on both projects from the start of the period to the end.

### 5.5 Summary

Both projects express the company's drive to deliver proprietary, cutting-edge AI to its customers. Project 1 delivered a consistent, decentralised route re-optimisation capability, and Project 2 delivered a cross-vendor orchestration layer with verified timing guarantees and forecast-driven control. Together they are the foundation of the company's next-generation platform and show technical achievement in distributed systems and software engineering.

---

## 6. Costs and Relief Computation

### 6.1 Basis of preparation

This claim covers the costs incurred in the accounting period 1 January 2024 to 31 December 2024 on the two projects set out in section 5. The amounts come from payroll records, the purchase ledger and management accounts, and they have been reconciled to the statutory accounts for the period. Routewell is an SME claiming under the SME scheme as a loss-making company.

### 6.2 Staff costs

Staff costs are gross salary, employer's Class 1 National Insurance and employer pension contributions for the nine people who worked directly on the projects. No bonuses were paid in the period, and benefits in kind and recruitment fees are left out. The schedule follows.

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

Every employee's total cost is multiplied by the share of the year spent on qualifying R&D. The company pays pension at 5% of salary for all staff.

#### Apportionment method

Staff log their time weekly against the Jira project keys (RW-P1 and RW-P2) and non-R&D codes. The Finance Director totalled each person's R&D-coded hours for the year. Where a person's year was not stable, the percentage claimed was rounded to the nearest 5%, after the result had been discussed with the team leader. The percentages follow the shape of each role. The CTO's year was mostly management, commercial and fundraising work, and around 30% of it went on architecture review and technical decisions for the two projects. The Principal Engineer led both projects and spent 80% of her time on them. The two data scientists spent 70% and 60%, with Dr Marchetti taking the larger share because she worked almost entirely on the partition traces and plan models. The three ML engineers at 30%, 40% and 30% also gave time to customer configuration and the existing forecasting module. The fourth ML engineer (60%) and the senior software engineer (60%) built the adapters, the rig and the Rust solver.

Taking 1,800 working hours as the year for a full-time employee, the R&D hours come to:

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

The Project 1 column is the hours coded to RW-P1 and the Project 2 column the hours coded to RW-P2. Section 7 has the timesheet extract for one quarter.

### 6.3 Externally provided workers

Calderfield Talent Solutions Ltd, an unconnected staffing agency, supplied two contract machine learning engineers under a contract for services, and the company directed and controlled their work. Invoiced charges for the period totalled £24,769. Under the EPW rules, the qualifying amount is 65% of the payments for the workers' services, which is £16,100. The workers were engaged on the plan representation and the forecasting experiments. Section 7 gives the invoice references.

### 6.4 Contracted-out R&D

Two pieces of R&D were contracted out to unconnected UK organisations. In each case the company decided what work was done and holds the resulting rights. One was a distributed-systems research group at a UK university, which reviewed the merge-rule convergence argument, ran model checks and invoiced in two stages. The other was an independent functional-safety consultancy, which reviewed the vendor-adapter design and the latency evidence for Project 2. Total invoiced was £48,308, and the qualifying amount is £31,400 (65%).

### 6.5 Consumables, software and data and cloud computing

**Consumables (£3,800).** Batteries and charging modules for the loan robots, replacement wheels, shelving trial parts, and a batch of protective cases and cabling for the ruggedised tablets used in field trials. All were used up in the robotics test bay and the vehicle trials.

**Software (£13,900).** Per-seat licences for the discrete-event simulation package and the mixed-integer solver library, used directly on the two projects, plus an annual licence for a latency-analysis tool used on the rig. The licences cover the engineers named in the claim.

**Data licences and cloud computing (£37,000).** Cloud compute for simulation runs and the forecasting experiments came to £24,600. Licences for two road-network and traffic datasets used in the partition models came to £12,400. Only development and test environments are included, and production hosting for the subscription service is excluded.

### 6.6 Costs by project

Costs were split between the projects using staff time-coding and the purpose of each non-staff cost:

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

Routewell is a small, loss-making enterprise claiming under the SME scheme. For information only, the stated R&D intensity is 12.7%: qualifying expenditure of £512,342 as a share of total relevant expenditure of £4,044,000. The rate of credit for an SME on the loss-making basis is 10%, so the intensity figure has no effect on the claim.

### 6.9 Relief computation

| Step | Amount |
|---|---:|
| Total qualifying expenditure | £512,342 |
| Additional deduction (86% of qualifying expenditure) | £440,614 |
| Trading loss before R&D relief | £534,000 |
| Surrenderable loss (qualifying expenditure plus additional deduction) | £952,956 |
| Credit rate | 10% |
| **Payable R&D tax credit claimed** | **£95,296** |

The whole of the surrenderable loss, £952,956, is surrendered. That figure is below the loss left after the additional deduction (£974,614).

### 6.10 Fee

Claimwise Innovation Ltd is paid 25% of the relief obtained, and only once the credit has been received. That fee is not part of the claim.

---

## 7. Appendices

### 7.1 Competent professional

**Priya Venkataraman, Principal Engineer.** Priya gained an MEng in Computer Science at the University of the Fenlands in 2008 and has since spent fourteen years designing distributed and real-time systems.

| Period | Employer and role |
|---|---|
| 2019 to date | Routewell Systems Ltd, Principal Engineer. Lead architect of the route planner and the warehouse module; led both claimed projects. |
| 2014 to 2019 | Meridian Telematics Ltd, Senior Software Engineer then Technical Lead. Led a team of eight building fleet telemetry ingestion and a replicated vehicle-state store handling 60,000 vehicles. |
| 2010 to 2014 | Northgate Network Systems, Software Engineer. Embedded and network software for rail signalling communications. |

Two conference papers she has written cover state replication in unreliable networks, and she is a chartered engineer. Priya took no part in preparing the cost schedules.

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

The thirteen weeks from 1 April to 30 June 2024 are shown below, at 455 hours per full-time employee once leave and public holidays are excluded:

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

The Finance Director approved the source, RW-TS-2024-Q2, on 8 July 2024.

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

The two subcontractor invoices add up to £48,308. The amount claimed is 65% of that, £31,400.

### 7.5 Director's declaration

Alison Greaves, Chief Executive Officer and director of Routewell Systems Ltd, declares that she has read the claim in this document. To the best of her knowledge and belief the facts stated are true and complete. The costs claimed were incurred by the company in the period ended 31 December 2024 on the projects described.

Signed: Alison Greaves
Date: 26 September 2025
