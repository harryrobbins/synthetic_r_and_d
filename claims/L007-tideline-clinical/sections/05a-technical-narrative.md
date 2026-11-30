## 5. Technical Narrative

### 5.1 Summary

CAIRN is a replicated clinical-state layer. Each of up to 40 hospital sites runs a ward node holding the triage queue (patients, priority, escalation events) and the bed map (bed identity, assignment, hold state). Nodes accept writes while disconnected and reconcile on reconnection. Three invariants must hold at all times, including after reconciliation:

- **I1 (exclusive bed).** A bed is assigned to at most one patient.
- **I2 (escalation monotonicity).** A clinical priority escalation, once recorded at any site, is never lost or reduced by a merge.
- **I3 (bounded convergence).** Once all links have been restored, all nodes converge to identical state within 10 s at the 99th percentile.

Targets: partition tolerance of six hours; median convergence under 2 s; 2,000 concurrent patient records; 40 sites; state growth at most 10 MB per site per day; write latency at the ward node below 150 ms at the 99th percentile.

### 5.2 Baseline and why published techniques were insufficient

We reviewed the literature and open implementations between 4 and 22 November 2024 (TCS-ENG-001). Three candidate approaches were considered.

**Strongly consistent replication.** Raft-based and Paxos-based stores guarantee I1 through a single logical leader, but a site that cannot reach a majority cannot write. For a ward node during a six-hour partition this is the failure we are trying to remove. Spanner-style commit-wait designs require bounded clock error (single-digit milliseconds) and trusted time sources, which hospital edge devices do not have.

**Convergent replicated data types.** State-based and delta-state CRDTs satisfy I2 straightforwardly (a max-register over an ordered priority lattice) and I3 in principle. They cannot guarantee I1. Two partitioned sites that each assign bed 14 to a different patient produce a state that merges cleanly into a conflict: the merge is well defined but violates the invariant. Published remedies (escrow, bounded counters, reservations) deal with interchangeable numeric quantities. Beds are named, are not interchangeable (isolation, telemetry, paediatric), and are acquired and released by different sites.

**Hybrid approaches.** Systems that combine CRDTs with coordination on demand ("coordination avoidance" analyses, invariant-confluence conditions) tell us that I1 is not invariant-confluent and therefore requires coordination, but offer no construction that bounds the amount of coordination, nor one tolerant of multi-hour loss of the coordinator. Hybrid logical clocks are widely used but are analysed for skew of up to about one second.

A competent professional could have assembled a Raft cluster or an off-the-shelf CRDT library in days. Neither meets the target, and the literature gave no readily deducible design for the combination. Our conclusion on 22 November 2024 was that the problem was open for exclusive named resources with unbounded coordinator absence and tens-of-seconds clock skew.

### 5.3 The advance sought

We sought a design, implementation and proof sketch showing that:

1. exclusive assignment of named resources can be made available during partition by delegating bounded, recallable authority over subsets of the resource pool to sites;
2. the delegation scheme keeps utilisation of the pool above 90% under realistic arrival patterns, so that the extra availability is not bought by leaving beds unused;
3. delta-state metadata can be garbage-collected without a quorum-wide stability proof;
4. clock-derived ordering can be restricted to the places where it is safe to be wrong.

The result is of use beyond our product: any system allocating named exclusive resources (theatre slots, ambulance crews, ventilators) across intermittently connected sites faces the same trade.

### 5.4 Uncertainties

**U1: partition-tolerant exclusive allocation of named beds.** It was not known whether a reservation or lease scheme could keep I1 while allowing local allocation for up to six hours. Static partitioning of the bed pool would give I1 trivially but could strand beds; our simulation of arrival data from two customer sites (anonymised aggregates) showed static partitioning would leave 31% of beds unusable at the busiest site during a four-hour partition. The question was whether dynamic delegation with recall could hold utilisation above 90%.

**U2: metadata growth.** Delta-state CRDTs retain tombstones and causal contexts until causal stability is known, which needs acknowledgement from every replica. During a partition stability cannot advance. Whether safe collection was possible without stability was unknown.

**U3: clock skew.** Ward devices lacked reliable time sources. Measured skew in the estate ranged to ±4.2 s with step corrections. Whether a hybrid logical clock could be used for event ordering without compromising I2 was uncertain.

**U4: rejoin bandwidth.** Reconciliation after a six-hour partition must transfer all divergent state over links as slow as 2 Mbit/s. Whether state-based anti-entropy could meet I3 on those links was unknown.

### 5.5 Method

Work followed a loop of: design note, TLA+ specification of the protocol, model checking of small configurations, implementation in Rust (replication core) and Go (transport and ward-node services), fault-injection experiments, analysis, and revision. Fault injection used a Jepsen-style harness we extended to inject partitions, clock steps, node crash-restart, message duplication and reordering, and link throttling. Invariant checkers ran continuously on a history recorder. Each experiment was recorded as a numbered run (TCS-RUN-xxx) with parameters, seed and result, so that failures were reproducible.

### 5.6 Chronological work log

**Phase A: literature review and formal model (4 November to 20 December 2024).**
Dr Whitcombe and Mr Imrie completed the review (TCS-ENG-001, 22 November 2024). On 26 November the team wrote the first TLA+ specification of the ward-node protocol with one resource type and three sites (TCS-TLA-001). Model checking found the expected violation of I1 under a pure CRDT merge in 14 steps (TCS-RUN-003, 29 November), confirming the problem is real in the abstract. On 6 December we specified a static-quota variant, which preserved I1 and failed utilisation. On 13 December the simulator (a discrete-event simulation fed by anonymised arrival aggregates) showed utilisation 69% under a four-hour partition. Exit: static partitioning rejected (TCS-ENG-004, 20 December).

**Phase B: first prototype and fault injection (6 January to 21 February 2025).**
Implementation of a delta-state OR-map replica in Rust began on 6 January (CAIR-112 to CAIR-131). Mr Renner built the three-region fault-injection estate by 24 January (TCS-ENG-007). On 28 January the first 50 hours of fault injection with a naive "first-writer-wins by timestamp" assignment rule produced double allocation in 0.7% of runs (TCS-RUN-041 to 057), always when a clock step coincided with a partition heal. This was the critical failure that shaped later work.
On 3 February Dr Whitcombe proposed a two-level scheme: each bed has a home site that holds authority; other sites obtain time-bound leases on subsets of beds from the home authority before the partition, and may sub-lease. On rejoin, leases that expired or were recalled are reconciled by an epoch-numbered tie-break at the home site. On 7 February she and Mr Brook refined this into a lease with a safety margin sized on the worst measured skew rather than on the nominal lease period (TCS-ENG-011).
The first version of the lease logic kept utilisation at 84% but failed I1 in one run in 2,400 when a lease recall crossed a sub-lease (TCS-RUN-118, 14 February). The fix, ordering recall behind an epoch fence, was model checked on 19 February: 2.1 billion states explored on a three-site, eight-bed, two-sub-lease configuration, no violation (TCS-TLA-004). Fault-injection soak of 400 hours between 14 and 21 February recorded zero double allocations in 31,000 partition-heal cycles and utilisation of 91.4% at the busiest simulated site (TCS-RUN-130 to 209).
Exit for U1: 21 February 2025.

**Phase C: metadata growth (24 February to 27 March 2025).**
During the 400-hour soak the replica state at each site grew at 38 MB per day because tombstones and causal contexts could not be dropped (TCS-RUN-212, 24 February). Standard causal-stability garbage collection requires acknowledgements from all replicas and is blocked during a partition. We considered three alternatives: bounded history with forced resynchronisation, interval-tree compaction, and epoch fences that make collected metadata unreachable. Mr Imrie prototyped each; bounded history violated I2 in 3 of 900 runs because a late escalation referred to collected context (TCS-RUN-231, 6 March). Interval compaction reduced growth to 21 MB per day only (TCS-RUN-244, 11 March).
The epoch-fence design (TCS-ENG-015, 14 March) assigns each site an epoch advanced when it has been connected to a majority of home authorities; metadata older than two epochs of the slowest site is replaced by a snapshot digest, and any peer returning with a context older than the fence receives a state transfer rather than a delta. This design was model checked on 21 March (TCS-TLA-006, 880 million states). Growth fell to 6.4 MB per site per day in the 72-hour measurement completed 27 March (TCS-RUN-267).
Exit for U2: 27 March 2025.
