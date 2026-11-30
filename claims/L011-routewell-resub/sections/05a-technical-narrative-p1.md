## 5. Technical Narrative

### 5.1 Overview

Routewell Systems Ltd sought to achieve an appreciable advance in the field of logistics software during 2024. The company's end-to-end platform brings together route optimisation, demand forecasting and warehouse robotics control. Its engineering function worked on the platform as a whole throughout the period, and the programme of R&D described in this section covers all engineering workstreams contributing to the platform's two core technical objectives: resilient distributed re-optimisation of routes (Project 1) and bounded-latency orchestration of mixed-vendor robot fleets (Project 2).

The work was novel and industry-leading. No readily available solution existed for either objective, and the company's competent professional, Priya Venkataraman, Principal Engineer, has confirmed that the uncertainties encountered could not be readily resolved by a competent professional working in the field. The company's engineering team, comprising nine named scientists and engineers, was engaged in a sustained programme of investigation across the platform from January to December 2024.

The structure of this section is as follows. For each project the section describes the baseline, the advance sought, the uncertainties, the work undertaken, the outcome and the project boundaries. Evidence references are to the documents listed in section 7.

### 5.2 Project 1: Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes

#### 5.2.1 Baseline

The baseline for Project 1 was the state of the art in distributed systems for logistics at the start of the period. No readily available solution existed that allowed a delivery plan to be re-optimised locally by vehicle nodes while disconnected and reconciled consistently on reconnection. The company's own route planner used a central solver. Commercial fleet-management products used by customers re-planned only through a central service, and academic and open-source approaches did not provide guarantees for plans with time-window and capacity constraints. The company's survey of the field is recorded in RW-DES-004 and its analysis of 2023 telemetry in RW-DES-003.

In 2023 routes remained stale for an average of eleven minutes after a disruption. The baseline therefore represented a clear gap in the capability available to the industry.

#### 5.2.2 Advance sought

The company sought to achieve an appreciable advance in distributed route optimisation. The project sought to deliver a novel capability for decentralised re-planning, with consistent convergence of plans on reconnection, local solve times suitable for in-vehicle hardware (two seconds on the reference tablet) and support for fleets of up to 300 vehicles. The advance sought was industry-leading in its scope, and it was pursued across the platform end to end: the plan representation, the merge mechanism, the solver, the simulation tooling, the data pipelines and the deployment path were all developed to deliver it.

#### 5.2.3 Uncertainties

Significant scientific and technological uncertainty existed throughout the project, including:

1. whether independently modified plans could be merged deterministically while preserving capacity and time-window constraints;
2. whether a local re-solve could be completed within the target time on in-vehicle hardware;
3. whether the state necessary to reconcile plans could be held within device memory and transmitted over degraded links.

These uncertainties could not be readily resolved by a competent professional in the field. They required sustained systematic investigation across all engineering workstreams of the platform.

#### 5.2.4 Methodology

The company adopted a systematic approach of hypothesis, prototype, test and review. A simulation harness replayed recorded partition traces against candidate designs, and results were reviewed against defined success measures (RW-DES-009). All members of the engineering team contributed to the platform's investigation, including the Chief Technology Officer, who provided technical leadership across all engineering workstreams; the Principal Engineer, who led the design; the machine learning engineers and data scientists, who contributed to modelling, solver tuning and data pipelines; and the Senior Software Engineer, who contributed to tooling and test infrastructure.

#### 5.2.5 Work undertaken

**January to February 2024.** The company established the project (RW-DES-002), built the simulation harness and extracted partition traces from customer telemetry (RW-JIRA-P1-12 to P1-31). Architecture was reviewed on 19 February 2024.

**March 2024.** A first merge strategy was evaluated and found not to meet the required constraint guarantees (RW-REP-003).

**April 2024.** A second strategy, based on route ownership, was evaluated and found not to provide both availability and correctness (RW-REP-004, RW-DES-011).

**May 2024.** A third, constraint-aware merge strategy was prototyped (RW-JIRA-P1-58 to P1-77) and tested on training and held-out traces (RW-REP-005).

**June 2024.** The priority function was refined and a convergence argument was produced (RW-DES-014).

**July 2024.** Local solve time and plan representation were improved, bringing the local re-solve to approximately 1.3 seconds and the per-vehicle state to under 3 kB (RW-REP-006).

**August 2024.** Fault-injection testing was undertaken and defects identified were corrected (RW-JIRA-P1-102, P1-109).

**September 2024.** Field trials were conducted on two customer networks (RW-REP-007 to RW-REP-009). The time to a consistent plan after a disruption fell from eleven minutes to 38 seconds.

**October to December 2024.** The solution was scaled to 300 vehicles in simulation (RW-REP-010), remaining edge cases were resolved and the algorithm was documented (RW-DES-017). The project concluded on 13 December 2024.

#### 5.2.6 Outcome

The project achieved its objectives. The outcome is a novel, industry-leading capability for decentralised route re-optimisation, forming a core part of the company's platform.

#### 5.2.7 Boundaries

Project 1 began on 8 January 2024 and ended on 13 December 2024. Activities after that date, including commercial roll-out and customer onboarding, are outside the project.

### 5.3 The platform and the engineering workstreams

The company's engineering function is organised around a single, end-to-end platform. The company considers that the work of the engineering team in 2024 on the platform, taken as a whole, formed part of its programme of R&D, because each workstream contributed to resolving the uncertainties identified above. The workstreams were:

- **Architecture and technical leadership.** The Chief Technology Officer provided technical leadership across all engineering workstreams, reviewing designs and setting priorities, so that all workstreams contributed to the projects' objectives.
- **Core platform engineering.** The Principal Engineer and the Senior Software Engineer developed the core platform components, including the plan representation, the scheduler and the test infrastructure, which are fundamental to both projects.
- **Data and modelling.** The data scientists developed the models and analyses on which both projects depend, including the partition models and the demand forecasts.
- **Machine learning engineering.** The machine learning engineers developed the solver tuning, the forecasting service and the data pipelines, and supported the integration of the results into the platform.
- **Integration and deployment.** The team's work on integration, deployment and test across customer environments ensured that the novel capabilities operated end to end.

Each of these workstreams was necessary to the delivery of the advance sought, and the company's staff costs have been apportioned to the projects on that basis in section 6. The company's engineering activity on the platform in 2024 was directed at the advance sought, which is why the proportion of staff time attributed to the projects has been restated in this amended claim.
