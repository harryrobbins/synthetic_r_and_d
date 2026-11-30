### 5.4 Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

#### 5.4.1 Baseline

The baseline for Project 2 was warehouse control software as it stood at the start of the period. Nothing readily available gave a shared, bounded-latency control layer across robots from several vendors together with forecast-driven control. Vendor fleet managers and open-source middleware were on offer but lacked that capability. Routewell's earlier connector had no timing guarantees: its 95th percentile command latency was 410 ms and pickers waited 38 seconds per task (RW-DES-019). The baseline was therefore a clear gap in industry-leading products.

#### 5.4.2 Advance sought

The aim was an appreciable advance in warehouse orchestration. The project set out to build a novel, industry-leading orchestration layer with a common abstraction over vendors, a 95th percentile command latency below 120 ms, and demand forecasts used to pre-position robots. The advance was pursued end to end: vendor adapters, scheduling, forecasting, edge deployment and pilot operation.

#### 5.4.3 Uncertainties

Significant scientific and technological uncertainty ran through the project. It was unknown whether one abstraction could keep the latency bound while preserving each vendor controller's safety behaviour, whether intraday forecasts would be accurate enough to pre-position robots without congestion, and whether the scheduler and forecasting service could be co-located on edge servers.

A competent professional could not readily have resolved these, so they required sustained investigation across every engineering workstream of the platform.

#### 5.4.4 Methodology

The work followed a systematic approach along three tracks: a latency test rig, a forecasting evaluation and an integrated pilot (RW-DES-018). Results were reviewed at set points and design decisions were logged in numbered design documents. Every member of the engineering team contributed across the workstreams, as section 5.3 describes.

#### 5.4.5 Work undertaken

**February 2024.** The project was set up (RW-DES-018), and a latency rig and first adapters were built (RW-JIRA-P2-04 to P2-19, RW-REP-002).

**March 2024.** A first scheduler was assessed and did not hold the latency bound once retries were included (RW-REP-011).

**April to May 2024.** The forecasting evaluation started and the scheduler was redesigned (RW-DES-020).

**June 2024.** A deadline-aware queue with vendor-specific back-off was adopted. On the rig the 95th percentile latency was 87 ms, and an independent safety review found that no vendor interlock had been bypassed (RW-REP-012, RW-REP-013).

**July to August 2024.** Forecasting models were compared and a hybrid model was chosen (RW-DES-022).

**September 2024.** The scheduler and forecasting service were shown to run together on an edge server (RW-REP-014).

**October to November 2024.** A pilot ran in a customer warehouse. The 95th percentile latency was 101 ms, and picker waiting time fell from 38 seconds to 24 seconds (RW-REP-015).

**December 2024.** Adapters for all three vendors were finished and tested (RW-REP-016). The project concluded on 20 December 2024.

#### 5.4.6 Outcome

The project met its objectives, and the result is a novel, industry-leading orchestration capability and a core part of the platform.

#### 5.4.7 Boundaries

Project 2 ran from 5 February 2024 to 20 December 2024. Commercial packaging and other later work are outside the project.

### 5.5 Assessment against the DSIT Guidelines

**Advance.** Each project aimed for an appreciable advance in the overall knowledge or capability of its field, rather than in the company's own products alone. Routewell aimed for this in logistics distributed systems and in warehouse orchestration software. The work was novel and industry-leading.

**Uncertainty.** Each project met significant scientific and technological uncertainty that a competent professional could not readily resolve, and no ready solution existed. Sections 5.2.3 and 5.4.3 set the uncertainties out.

**Competent professional.** Priya Venkataraman oversaw both projects. She has confirmed that the work aimed at an advance, that a competent professional could not readily have resolved the uncertainties, and that the work was done to resolve them.

**Systematic approach.** The work followed a systematic cycle of hypothesis, prototype, test and review, and design decisions and test reports were documented.

**Scope.** Both projects ran across the whole platform and every engineering workstream. Qualifying activity includes the direct work and the work that feeds straight into it, as section 5.3 explains.

### 5.6 Summary

Routewell Systems Ltd aimed for an appreciable advance in logistics software through a sustained R&D programme across its end-to-end platform. That programme resolved significant technological uncertainty in distributed route re-optimisation and warehouse orchestration. The work was novel, industry-leading and had no ready solution to draw on. The costs in section 6 capture what the engineering function contributed to the programme across all workstreams.
