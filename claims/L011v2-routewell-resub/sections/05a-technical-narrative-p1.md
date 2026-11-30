## 5. Technical Narrative

### 5.1 Overview

During 2024 Routewell Systems Ltd aimed for an appreciable advance in logistics software. The end-to-end platform combines route optimisation, demand forecasting and warehouse robotics control. The engineering function worked on the platform as one whole across the period, and the R&D programme described here spans every engineering workstream feeding its two core technical goals: resilient distributed re-optimisation of routes (Project 1) and bounded-latency orchestration of mixed-vendor robot fleets (Project 2).

The work was novel and industry-leading. Neither objective had a readily available solution, and the competent professional, Priya Venkataraman, Principal Engineer, has confirmed that the uncertainties met could not be readily resolved by a competent professional in the field. Nine named scientists and engineers made up the engineering team, which carried out sustained investigation across the platform from January to December 2024.

This section is laid out as follows. For each project it covers the baseline, the advance sought, the uncertainties, the work done, the outcome and the project boundaries. Evidence references point to the documents listed in section 7.

### 5.2 Project 1: Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes

#### 5.2.1 Baseline

At the start of the period, the baseline for Project 1 was the state of the art in logistics distributed systems. Nothing readily available let vehicle nodes re-optimise a delivery plan locally while offline and reconcile it consistently once reconnected. Routewell's own planner relied on a central solver. The fleet-management products customers used re-planned only through a central service, and academic and open-source work offered no guarantees for plans carrying time-window and capacity constraints. The survey of the field is recorded in RW-DES-004, and the analysis of 2023 telemetry in RW-DES-003.

In 2023, routes stayed stale for an average of eleven minutes after a disruption. The baseline was therefore a clear gap in what the industry could do.

#### 5.2.2 Advance sought

The company aimed for an appreciable advance in distributed route optimisation. The project set out to produce a novel capability for decentralised re-planning, with plans converging consistently on reconnection, local solve times fit for in-vehicle hardware (two seconds on the reference tablet), and support for fleets of up to 300 vehicles. The advance was industry-leading in scope and pursued end to end: plan representation, the merge mechanism, the solver, simulation tooling, data pipelines and the deployment path were all built to deliver it.

#### 5.2.3 Uncertainties

Significant scientific and technological uncertainty ran throughout the project, including:

1. whether plans modified independently could be merged deterministically without breaking capacity and time-window constraints;
2. whether a local re-solve could finish inside the target time on in-vehicle hardware;
3. whether the state needed to reconcile plans could fit in device memory and be sent over poor links.

A competent professional in the field could not readily have resolved these uncertainties. They needed sustained, systematic investigation across every engineering workstream on the platform.

#### 5.2.4 Methodology

The company followed a systematic cycle of hypothesis, prototype, test and review. A simulation harness replayed recorded partition traces against candidate designs, and the results were checked against set success measures (RW-DES-009). Every member of the engineering team contributed to the investigation. The Chief Technology Officer gave technical leadership across all workstreams, the Principal Engineer led the design, the machine learning engineers and data scientists worked on modelling, solver tuning and data pipelines, and the Senior Software Engineer worked on tooling and test infrastructure.

#### 5.2.5 Work undertaken

**January to February 2024.** Routewell set up the project (RW-DES-002), built the simulation harness and pulled partition traces out of customer telemetry (RW-JIRA-P1-12 to P1-31). The architecture was reviewed on 19 February 2024.

**March 2024.** The first merge strategy was assessed and did not meet the required constraint guarantees (RW-REP-003).

**April 2024.** A second approach, built on route ownership, was assessed and failed to deliver both availability and correctness (RW-REP-004, RW-DES-011).

**May 2024.** A third strategy, a constraint-aware merge, was prototyped (RW-JIRA-P1-58 to P1-77) and run against training and held-out traces (RW-REP-005).

**June 2024.** The priority function was tightened and a convergence argument written up (RW-DES-014).

**July 2024.** Work on local solve time and the plan representation brought the local re-solve down to about 1.3 seconds and the per-vehicle state under 3 kB (RW-REP-006).

**August 2024.** Fault-injection testing took place and the defects it surfaced were fixed (RW-JIRA-P1-102, P1-109).

**September 2024.** Two customer networks hosted field trials (RW-REP-007 to RW-REP-009). Time to a consistent plan after a disruption dropped from eleven minutes to 38 seconds.

**October to December 2024.** The solution was scaled to 300 vehicles in simulation (RW-REP-010), the last edge cases were cleared and the algorithm was written up (RW-DES-017). The project ended on 13 December 2024.

#### 5.2.6 Outcome

The project met its objectives. The result is a novel, industry-leading capability for decentralised route re-optimisation and a core part of the company's platform.

#### 5.2.7 Boundaries

Project 1 ran from 8 January 2024 to 13 December 2024. Commercial roll-out and customer onboarding, which came later, fall outside the project.

### 5.3 The platform and the engineering workstreams

The engineering function is built around one end-to-end platform. The company holds that the engineering team's 2024 work on the platform, considered as a whole, formed part of its R&D programme, since every workstream helped resolve the uncertainties above. The workstreams were:

- **Architecture and technical leadership.** The Chief Technology Officer led all engineering workstreams, reviewing designs and setting priorities so that every workstream served the projects' objectives.
- **Core platform engineering.** The Principal Engineer and the Senior Software Engineer built the core platform parts, namely the plan representation, the scheduler and the test infrastructure, all central to both projects.
- **Data and modelling.** The data scientists built the models and analyses both projects rely on, including the partition models and demand forecasts.
- **Machine learning engineering.** The machine learning engineers produced the solver tuning, the forecasting service and the data pipelines, and helped fold the results into the platform.
- **Integration and deployment.** Integration, deployment and testing across customer environments were handled by the team, so that the new capabilities worked end to end.

Every one of these workstreams was needed to deliver the advance sought, and staff costs have been apportioned to the projects on that basis in section 6. Because the 2024 engineering effort was aimed at that advance, the share of staff time attributed to the projects has been restated in this amended claim.
