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
