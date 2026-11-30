## 5. Technical Narrative

### 5.1 Overview

In 2024 Routewell Systems Ltd aimed for an appreciable advance in logistics software. Its end-to-end platform combines route optimisation, demand forecasting and warehouse robotics control. Throughout the period the engineering function worked on the platform as a whole. The R&D programme in this section takes in every engineering workstream that contributed to the platform's two central technical goals: resilient distributed re-optimisation of routes (Project 1) and bounded-latency orchestration of mixed-vendor robot fleets (Project 2).

The work was novel and industry-leading. Neither objective had a readily available solution. The competent professional, Priya Venkataraman, Principal Engineer, has confirmed that a competent professional in the field could not readily have resolved the uncertainties. Between January and December 2024, the nine named scientists and engineers of the engineering team carried out a sustained investigation across the platform.

Each project is covered under the same headings: baseline, advance sought, uncertainties, work undertaken, outcome and boundaries. Evidence references are to the documents listed in section 7.

### 5.2 Project 1: Resilient distributed re-optimisation of delivery routes across intermittently connected edge nodes

#### 5.2.1 Baseline

At the start of the period, the baseline for Project 1 was the state of the art in logistics distributed systems. Nothing readily available let vehicle nodes re-optimise a delivery plan while disconnected and reconcile it consistently on reconnection. The company's own planner used a central solver, the commercial fleet-management products customers used re-planned only through a central service, and academic and open-source approaches gave no guarantees for plans with time-window and capacity constraints. The survey is in RW-DES-004 and the 2023 telemetry analysis in RW-DES-003.

Routes stayed stale for eleven minutes on average after a disruption in 2023, so the baseline was a clear gap in what the industry could do.

#### 5.2.2 Advance sought

The aim was an appreciable advance in distributed route optimisation. The project set out to produce a novel capability for decentralised re-planning, in which plans converge consistently on reconnection, local solves are quick enough for in-vehicle hardware (two seconds on the reference tablet), and fleets of up to 300 vehicles are supported. The scope of the advance was industry-leading, and it was pursued end to end, covering the plan representation, merge mechanism, solver, simulation tooling, data pipelines and deployment path.

#### 5.2.3 Uncertainties

Significant scientific and technological uncertainty ran through the project. It was unknown whether independently modified plans could be merged deterministically while preserving capacity and time-window constraints, whether a local re-solve could finish inside the target time on in-vehicle hardware, and whether the state needed to reconcile plans could fit in device memory and be sent over degraded links.

A competent professional in the field could not readily have resolved these. Sustained, systematic investigation across every engineering workstream was required.

#### 5.2.4 Methodology

The approach was hypothesis, prototype, test and review, applied systematically. A simulation harness replayed recorded partition traces against candidate designs, and results were checked against defined success measures (RW-DES-009). Everyone on the engineering team took part. The Chief Technology Officer gave technical leadership across all workstreams; the Principal Engineer led the design; the machine learning engineers and data scientists contributed modelling, solver tuning and data pipelines; and the Senior Software Engineer contributed tooling and test infrastructure.

#### 5.2.5 Work undertaken

**January to February 2024.** Routewell set up the project (RW-DES-002), built the simulation harness, and extracted partition traces from customer telemetry (RW-JIRA-P1-12 to P1-31). The architecture was reviewed on 19 February 2024.

**March 2024.** The first merge strategy was tested and rejected, because it failed to meet the required constraint guarantees (RW-REP-003).

**April 2024.** A second approach, based on route ownership, was tested. It could not provide both availability and correctness (RW-REP-004, RW-DES-011).

**May 2024.** A third strategy, a constraint-aware merge, was prototyped (RW-JIRA-P1-58 to P1-77) and tested against training and held-out traces (RW-REP-005).

**June 2024.** The priority function was sharpened and a convergence argument was written up (RW-DES-014).

**July 2024.** Work on local solve time and the plan representation cut the local re-solve to roughly 1.3 seconds and the per-vehicle state to under 3 kB (RW-REP-006).

**August 2024.** Fault-injection testing was carried out and the defects it found were fixed (RW-JIRA-P1-102, P1-109).

**September 2024.** Field trials ran on two customer networks (RW-REP-007 to RW-REP-009). Time to a consistent plan after a disruption fell from eleven minutes to 38 seconds.

**October to December 2024.** Simulation scaled the solution to 300 vehicles (RW-REP-010), the remaining edge cases were closed and the algorithm was documented (RW-DES-017). The project ended on 13 December 2024.

#### 5.2.6 Outcome

The project met its objectives. The outcome is a novel, industry-leading capability for decentralised route re-optimisation, now a core part of the platform.

#### 5.2.7 Boundaries

Project 1 ran from 8 January 2024 to 13 December 2024. Commercial roll-out and customer onboarding came after that date and sit outside the project.

### 5.3 The platform and the engineering workstreams

The engineering function is built around one end-to-end platform. The company's position is that the engineering team's 2024 work on the platform, taken as a whole, was part of its R&D programme, because every workstream helped to resolve the uncertainties above. Those workstreams were:

- **Architecture and technical leadership.** The Chief Technology Officer led every engineering workstream, reviewing designs and setting priorities so that each one served the projects' objectives.
- **Core platform engineering.** The Principal Engineer and the Senior Software Engineer built the core components (the plan representation, the scheduler and the test infrastructure) that both projects depend on.
- **Data and modelling.** The data scientists built the models and analyses that both projects rely on, including the partition models and the demand forecasts.
- **Machine learning engineering.** The machine learning engineers produced the solver tuning, the forecasting service and the data pipelines, and helped bring the results into the platform.
- **Integration and deployment.** Integration, deployment and testing across customer environments were handled by the team, so the new capabilities worked end to end.

Each workstream was needed to deliver the advance sought, so staff costs are apportioned to the projects on that basis in section 6. The 2024 engineering effort was aimed at that advance, and that is why the share of staff time attributed to the projects has been restated in this amended claim.
