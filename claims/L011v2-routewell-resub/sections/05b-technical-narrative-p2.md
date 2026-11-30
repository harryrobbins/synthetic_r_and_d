### 5.4 Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

#### 5.4.1 Baseline

The baseline for Project 2 was the state of the art in warehouse control software as the period began. Nothing readily available offered a shared, bounded-latency control layer over robots from several vendors combined with forecast-driven control. Fleet managers supplied by vendors and open-source middleware existed, but they lacked the capability needed. Routewell's earlier connector gave no timing guarantees: its 95th percentile command latency was 410 ms and pickers waited 38 seconds per task (RW-DES-019).

The baseline was therefore a clear gap in industry-leading products.

#### 5.4.2 Advance sought

The company aimed for an appreciable advance in warehouse orchestration. The project set out to build a novel, industry-leading orchestration layer offering a common abstraction across vendors, a 95th percentile command latency under 120 ms, and demand forecasts to pre-position robots. The work ran end to end across vendor adapters, scheduling, forecasting, edge deployment and pilot operation.

#### 5.4.3 Uncertainties

Significant scientific and technological uncertainty ran through the project, including:

1. whether one abstraction could keep the latency bound while still respecting the safety behaviour of each vendor's controller;
2. whether intraday forecasts would be accurate enough to drive pre-positioning without creating congestion;
3. whether the scheduler and forecasting service could share edge servers.

A competent professional could not readily have resolved these, so they demanded sustained investigation across every engineering workstream of the platform.

#### 5.4.4 Methodology

The company took a systematic approach along three tracks: a latency test rig, a forecasting evaluation and an integrated pilot (RW-DES-018). Results were reviewed at set points, and design decisions were logged in numbered design documents. Every member of the engineering team contributed across the platform's workstreams, as section 5.3 explains.

#### 5.4.5 Work undertaken

**February 2024.** Routewell established the project (RW-DES-018) and built a latency rig and the first adapters (RW-JIRA-P2-04 to P2-19, RW-REP-002).

**March 2024.** An initial scheduler was assessed and failed to hold the latency bound once retries were included (RW-REP-011).

**April to May 2024.** The forecasting evaluation got under way and the scheduler was redesigned (RW-DES-020).

**June 2024.** A deadline-aware queue using vendor-specific back-off was adopted. On the rig, the 95th percentile latency reached 87 ms, and an independent safety review confirmed that no vendor interlock had been bypassed (RW-REP-012, RW-REP-013).

**July to August 2024.** Forecasting models were compared and a hybrid option was chosen (RW-DES-022).

**September 2024.** It was settled that the scheduler and forecasting service could run together on one edge server (RW-REP-014).

**October to November 2024.** A pilot ran in a customer warehouse. The 95th percentile latency came in at 101 ms, and picker waiting time dropped from 38 seconds to 24 seconds (RW-REP-015).

**December 2024.** Adapters for all three vendors were finished and tested (RW-REP-016). The project closed on 20 December 2024.

#### 5.4.6 Outcome

The project met its objectives. The result is a novel, industry-leading orchestration capability and a core part of the company's platform.

#### 5.4.7 Boundaries

Project 2 ran from 5 February 2024 to 20 December 2024. Commercial packaging and other later activity fall outside the project.

### 5.5 Assessment against the DSIT Guidelines

**Advance.** Each project aimed for an appreciable advance in the overall knowledge or capability of its field, not just in the company's own products. Routewell aimed for an appreciable advance in logistics distributed systems and in warehouse orchestration software, and the work was novel and industry-leading.

**Uncertainty.** Each project met significant scientific and technological uncertainty that a competent professional in the field could not readily resolve. No ready solution existed. Sections 5.2.3 and 5.4.3 describe the uncertainties.

**Competent professional.** Priya Venkataraman oversaw the work on both projects. She has confirmed that the work aimed at an advance, that a competent professional could not readily have resolved the uncertainties, and that the work was carried out to resolve them.

**Systematic approach.** The work followed a systematic cycle of hypothesis, prototype, test and review, with design decisions and test reports documented.

**Scope.** Both projects ran across the whole platform and every engineering workstream. Qualifying activity covers the direct work plus the work that feeds directly into it, as section 5.3 sets out.

### 5.6 Summary

Routewell Systems Ltd aimed for an appreciable advance in logistics software through a sustained R&D programme across its end-to-end platform. The programme resolved significant technological uncertainty in distributed route re-optimisation and warehouse orchestration. The work was novel and industry-leading, and no ready solution existed. The costs in section 6 capture the engineering function's contribution to the programme across all workstreams.
