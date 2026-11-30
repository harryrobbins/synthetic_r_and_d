## 5. Technical Narrative

### 5.1 Summary

CAIRN is a replicated clinical-state layer. Each of up to 40 hospital sites runs a ward node that holds the triage queue (patients, priority, escalation events) and the bed map (bed identity, assignment, hold state). Nodes keep accepting writes while disconnected and reconcile when they reconnect. Three invariants must hold at all times, including after reconciliation:

- **I1 (exclusive bed).** No bed may be assigned to more than one patient at a time.
- **I2 (escalation monotonicity).** A clinical priority escalation, once recorded at any site, is never lost or lowered by a merge.
- **I3 (bounded convergence).** When all links are restored, all nodes converge to identical state within 10 s at the 99th percentile.

The targets are: partition tolerance of six hours; median convergence under 2 s; 2,000 concurrent patient records; 40 sites; state growth at most 10 MB per site per day; and write latency at the ward node below 150 ms at the 99th percentile.

### 5.2 Baseline and why published techniques were insufficient

Between 4 and 22 November 2024 we reviewed the literature and open implementations (TCS-ENG-001). We weighed three candidate approaches.

**Strongly consistent replication.** Raft-based and Paxos-based stores guarantee I1 through a single logical leader. However, a site that cannot reach a majority cannot write. For a ward node in a six-hour partition, that is exactly the failure we set out to remove. Spanner-style commit-wait designs need bounded clock error (single-digit milliseconds) and trusted time sources, which hospital edge devices lack.

**Convergent replicated data types.** State-based and delta-state CRDTs satisfy I2 directly (a max-register over an ordered priority lattice) and satisfy I3 in principle, but they cannot guarantee I1. Two partitioned sites that each assign bed 14 to a different patient produce a state that merges cleanly into a conflict. The merge is well defined, yet the result breaks the invariant. The published remedies (escrow, bounded counters, reservations) handle interchangeable numeric quantities. Beds are named, are not interchangeable (isolation, telemetry, paediatric), and are acquired and released by different sites.

**Hybrid approaches.** Systems that pair CRDTs with coordination on demand ("coordination avoidance" analyses and invariant-confluence conditions) show that I1 is not invariant-confluent and so needs coordination. Yet they offer no construction that bounds how much coordination is needed, and none that tolerates a coordinator being absent for multiple hours. Hybrid logical clocks are widely used, but the analyses assume skew of up to about one second.

A competent professional could have put together a Raft cluster or an off-the-shelf CRDT library in a matter of days. Neither meets the target, and the literature offered no design that could readily be worked out for the combination. On 22 November 2024 we concluded that the problem was open: exclusive named resources, unbounded coordinator absence, and clock skew in tens of seconds.

### 5.3 The advance sought

We set out to find a design, implementation and proof sketch showing that:

1. exclusive assignment of named resources can stay available during a partition, by delegating bounded, recallable authority over subsets of the resource pool to sites;
2. the delegation scheme keeps pool utilisation above 90% under realistic arrival patterns, so that the added availability is not paid for by leaving beds idle;
3. delta-state metadata can be garbage-collected without a quorum-wide stability proof;
4. clock-derived ordering can be confined to the places where it is safe to be wrong.

The result would be useful beyond our product. Any system that allocates named exclusive resources (theatre slots, ambulance crews, ventilators) across intermittently connected sites faces the same trade-off.

### 5.4 Uncertainties

**U1: partition-tolerant exclusive allocation of named beds.** It was unknown whether a reservation or lease scheme could preserve I1 while letting sites allocate locally for up to six hours. Statically partitioning the bed pool would guarantee I1 trivially, but could strand beds. Our simulation, fed with anonymised arrival data from two customer sites, showed that static partitioning would leave 31% of beds unusable at the busiest site during a four-hour partition. The open question was whether dynamic delegation with recall could keep utilisation above 90%.

**U2: metadata growth.** Delta-state CRDTs keep tombstones and causal contexts until causal stability is known, which requires acknowledgement from every replica. During a partition, stability cannot advance. It was unknown whether safe collection was possible without stability.

**U3: clock skew.** Ward devices lacked reliable time sources. Measured skew across the estate reached ±4.2 s, with step corrections. It was uncertain whether a hybrid logical clock could order events without compromising I2.

**U4: rejoin bandwidth.** After a six-hour partition, reconciliation must transfer all divergent state over links as slow as 2 Mbit/s. It was not known whether state-based anti-entropy could meet I3 on those links.

### 5.5 Method

We worked in a loop: design note, TLA+ specification of the protocol, model checking of small configurations, implementation in Rust (replication core) and Go (transport and ward-node services), fault-injection experiments, analysis, and revision. Fault injection used a Jepsen-style harness that we extended to inject partitions, clock steps, node crash-restarts, message duplication and reordering, and link throttling. Invariant checkers ran continuously against a history recorder. Each experiment was logged as a numbered run (TCS-RUN-xxx) with its parameters, seed and result, so that failures could be reproduced.

### 5.6 Chronological work log

**Phase A: literature review and formal model (4 November to 20 December 2024).**
Dr Whitcombe and Mr Imrie finished the review (TCS-ENG-001, 22 November 2024). On 26 November the team wrote the first TLA+ specification of the ward-node protocol, covering one resource type and three sites (TCS-TLA-001). Model checking found the expected I1 violation under a pure CRDT merge, in 14 steps (TCS-RUN-003, 29 November), which confirmed that the problem was real in the abstract. On 6 December we specified a static-quota variant. It preserved I1 but failed on utilisation. On 13 December the simulator (a discrete-event simulation fed by anonymised arrival aggregates) showed 69% utilisation under a four-hour partition. Exit: static partitioning rejected (TCS-ENG-004, 20 December).

**Phase B: first prototype and fault injection (6 January to 21 February 2025).**
Work on a delta-state OR-map replica in Rust started on 6 January (CAIR-112 to CAIR-131). Mr Renner had the three-region fault-injection estate built by 24 January (TCS-ENG-007). The first 50 hours of fault injection, on 28 January, used a naive "first-writer-wins by timestamp" assignment rule. It produced double allocation in 0.7% of runs (TCS-RUN-041 to 057), always when a clock step coincided with a partition heal. This was the critical failure that shaped the later work.
On 3 February Dr Whitcombe proposed a two-level scheme. Each bed has a home site that holds its authority. Other sites obtain time-bound leases on subsets of beds from the home authority before a partition, and may sub-lease them. On rejoin, leases that expired or were recalled are reconciled by an epoch-numbered tie-break at the home site. On 7 February she and Mr Brook refined this into a lease with a safety margin sized on the worst measured skew, not on the nominal lease period (TCS-ENG-011).
The first version of the lease logic kept utilisation at 84%, but failed I1 in one run in 2,400, when a lease recall crossed a sub-lease (TCS-RUN-118, 14 February). The fix, which orders recall behind an epoch fence, was model-checked on 19 February. The check explored 2.1 billion states on a three-site, eight-bed, two-sub-lease configuration and found no violation (TCS-TLA-004). A 400-hour fault-injection soak between 14 and 21 February recorded zero double allocations in 31,000 partition-heal cycles, and utilisation of 91.4% at the busiest simulated site (TCS-RUN-130 to 209).
Exit for U1: 21 February 2025.

**Phase C: metadata growth (24 February to 27 March 2025).**
During the 400-hour soak, replica state at each site grew at 38 MB per day, because tombstones and causal contexts could not be dropped (TCS-RUN-212, 24 February). Standard causal-stability garbage collection needs acknowledgements from all replicas and is blocked during a partition. We considered three alternatives: bounded history with forced resynchronisation, interval-tree compaction, and epoch fences that make collected metadata unreachable. Mr Imrie prototyped each one. Bounded history violated I2 in 3 of 900 runs, because a late escalation referred to collected context (TCS-RUN-231, 6 March). Interval compaction reduced growth to only 21 MB per day (TCS-RUN-244, 11 March).
The epoch-fence design (TCS-ENG-015, 14 March) advances each site's epoch when it has been connected to a majority of home authorities. Metadata older than two epochs behind the slowest site is replaced by a snapshot digest. Any peer that returns with a context older than the fence receives a state transfer rather than a delta. The design was model-checked on 21 March (TCS-TLA-006, 880 million states). Growth fell to 6.4 MB per site per day in the 72-hour measurement completed on 27 March (TCS-RUN-267).
Exit for U2: 27 March 2025.
