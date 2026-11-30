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
