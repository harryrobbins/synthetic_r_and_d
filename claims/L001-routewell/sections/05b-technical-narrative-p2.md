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
