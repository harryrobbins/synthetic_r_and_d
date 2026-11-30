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
