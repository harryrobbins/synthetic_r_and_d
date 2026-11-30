### 5.4 Project 2: Bounded-latency orchestration of mixed-vendor warehouse robot fleets with forecast-driven task pre-positioning

#### 5.4.1 Baseline

The baseline for Project 2 was the state of the art in warehouse control software at the start of the period. No readily available solution existed that provided a common, bounded-latency control layer across robots from several vendors together with forecast-driven control. Vendor-specific fleet managers and open-source middleware were available, but they did not offer the required capability. The company's own earlier connector had no timing guarantees, with a 95th percentile command latency of 410 ms and picker waiting time of 38 seconds per task (RW-DES-019).

The baseline therefore represented a clear gap in industry-leading products.

#### 5.4.2 Advance sought

The company sought to achieve an appreciable advance in warehouse orchestration. The project sought to deliver a novel, industry-leading orchestration layer providing a common abstraction across vendors, a 95th percentile command latency below 120 ms, and the use of demand forecasts to pre-position robots. The advance was pursued across the platform end to end: vendor adapters, scheduling, forecasting, edge deployment and pilot operation.

#### 5.4.3 Uncertainties

Significant scientific and technological uncertainty existed throughout the project, including:

1. whether a single abstraction could hold the latency bound while preserving the safety behaviour of each vendor's controller;
2. whether intraday forecasts would be accurate enough to drive pre-positioning without causing congestion;
3. whether the scheduler and forecasting service could be co-located on edge servers.

These uncertainties could not be readily resolved by a competent professional, and required sustained investigation across all engineering workstreams of the platform.

#### 5.4.4 Methodology

The company adopted a systematic approach in three tracks: a latency test rig, a forecasting evaluation and an integrated pilot (RW-DES-018). Results were reviewed at defined points and design decisions were recorded in numbered design documents. All members of the engineering team contributed across the platform's workstreams, as described in section 5.3.

#### 5.4.5 Work undertaken

**February 2024.** The project was established (RW-DES-018) and a latency rig and first adapters were built (RW-JIRA-P2-04 to P2-19, RW-REP-002).

**March 2024.** A first scheduler was evaluated and found not to meet the latency bound under retries (RW-REP-011).

**April to May 2024.** The forecasting evaluation began and the scheduler was redesigned (RW-DES-020).

**June 2024.** A deadline-aware queue with vendor-specific back-off was adopted. The 95th percentile latency on the rig was 87 ms, and an independent safety review found that no vendor interlock was bypassed (RW-REP-012, RW-REP-013).

**July to August 2024.** Forecasting models were compared and a hybrid model was selected (RW-DES-022).

**September 2024.** Co-location of the scheduler and forecasting service on an edge server was resolved (RW-REP-014).

**October to November 2024.** A pilot was conducted in a customer warehouse. The 95th percentile latency was 101 ms and picker waiting time fell from 38 seconds to 24 seconds (RW-REP-015).

**December 2024.** Adapters for all three vendors were completed and tested (RW-REP-016). The project concluded on 20 December 2024.

#### 5.4.6 Outcome

The project achieved its objectives. The outcome is a novel, industry-leading orchestration capability that forms a core part of the company's platform.

#### 5.4.7 Boundaries

Project 2 began on 5 February 2024 and ended on 20 December 2024. Activities after that date, including commercial packaging, are outside the project.

### 5.5 Assessment against the DSIT Guidelines

**Advance.** Each project sought an appreciable advance in the overall knowledge or capability of its field, as distinct from an advance in the company's own products. The company sought to achieve an appreciable advance in distributed systems for logistics and in warehouse orchestration software, and the work was novel and industry-leading.

**Uncertainty.** Each project faced significant scientific and technological uncertainty that could not be readily resolved by a competent professional working in the field. No readily available solution existed. The uncertainties are described in sections 5.2.3 and 5.4.3.

**Competent professional.** Priya Venkataraman oversaw the work on both projects. She has confirmed that the work sought an advance, that the uncertainties could not readily be resolved by a competent professional, and that the work was undertaken to resolve them.

**Systematic approach.** The work was undertaken through a systematic programme of hypothesis, prototype, test and review, with documented design decisions and test reports.

**Scope.** The projects were pursued across the platform end to end and across all engineering workstreams. The qualifying activity includes the direct work and the work contributing directly to it, as described in section 5.3.

### 5.6 Summary

Routewell Systems Ltd sought to achieve an appreciable advance in logistics software through a sustained programme of R&D across its end-to-end platform. The programme resolved significant technological uncertainty in distributed route re-optimisation and in warehouse orchestration. The work was novel and industry-leading, and no readily available solution existed. The costs claimed in section 6 reflect the contribution of the engineering function, across all workstreams, to the programme.
