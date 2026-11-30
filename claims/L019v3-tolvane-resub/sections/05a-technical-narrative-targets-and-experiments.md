## 5. Technical Narrative

### 5.1 Summary

This is one project, CONCORD, in information security, run from 8 January to 13 December 2024.

| Item | Value |
|---|---|
| Problem | Joint load consolidation across competing carriers with no carrier, operator or third party seeing another carrier's shipments |
| Target | 3 to 8 parties, 5,000 shipments each, under 20 min |
| Leakage allowed | Padded count per coarse spatio-temporal bucket only |
| Adversary | Semi-honest, then malicious with abort |
| Plan quality | Within 5% of plaintext optimum (vehicle km saved) |
| Result | 19 min 40 s at 8 parties; 4.1% gap; leakage within bound; all injected deviations detected |
| Experiments | 14 (E-01 to E-14) |
| Evidence | TLV-JIRA-CNC-1, TLV-BM-001 to 012, TLV-ATK-001 to 004, TLV-DES-001 to 009, TLV-REV-001 to 002 |

### 5.2 Task definition

Each of n carriers holds shipments with an origin, destination, collection window, delivery window, volume, weight, handling class and reserve rate. The goal is to assign shipments to vehicles across all carriers so that total vehicle km is minimised, subject to compatibility and rate floors. A pairwise compatibility test checks detour tolerance, overlapping windows, capacity, handling class and rate floor. Once optimised, the circuit has about 3,100 gates, down from 4,900.

On security, each party learns only the shipments assigned to its own vehicles, and the operator learns only agreed aggregates. A party that deviates learns nothing extra and is detected. TLV-DES-001 fixes the leakage function as padded bucket counts and nothing finer.

### 5.3 Baseline measurements

| Approach | Measured | Why it fails | Ref |
|---|---|---|---|
| Generic MPC, 3 parties x 500 | 41 min (63 min before circuit tuning) | Quadratic. 5,000 each: over 60 h | TLV-BM-001, 002 |
| Deterministic geocell encryption | Database speed | 71% of delivery locations recovered within 1 km | TLV-ATK-001 |
| Order-preserving time windows | Database speed | A further 9 points of recovery | TLV-ATK-002 |
| Plain solver in enclave | 1.4x plaintext | 54% of shipment adjacency recovered from page-access trace | TLV-ATK-003 |
| Trusted third-party broker | n/a | Rejected by design partners | n/a |

Runtime sits about 200x away from the target, and no published construction covers this solver workload at this scale.

### 5.4 Uncertainties

| ID | Question | Why not deducible |
|---|---|---|
| U1 | Can bucketing and padding prune at least 100x within a formally stated leakage bound? | Padding adds work, pruning removes it. Trade-off for realistic lane distributions not published |
| U2 | Can a data-dependent local-search solver run in an enclave without access-pattern leakage at practical overhead? | Generic ORAM suggested several hundred times |
| U3 | Can active security be added for under 2x? | Cut-and-choose and authenticated sharing not analysed with padded dummy records |
| U4 | Does plan quality stay within 5% of plaintext optimum? | Oblivious solver and coarse pruning remove information the optimiser normally uses |

### 5.5 Method

Each experiment had its hypothesis and pass criterion written into a TLV-JIRA-CNC-1 child ticket before it ran. Benchmark data were fixed: a simulated generator, calibrated to anonymised lane and volume distributions from design partners A, B and C, produced up to 8 simulated carriers. The replay dataset was used only for attack experiments. Adversarial scenarios had a simulated malicious party deviate from the protocol. Plan quality was measured against a plaintext solver run on the same shipments. Security was assessed through a simulation-paradigm argument, automated leakage measurement and attack experiments. The team used a licensed formal-verification toolchain, HSM emulation and a protocol fuzzer, running on rented confidential VMs and GPU instances.

### 5.6 Experiment log

| ID | Dates (2024) | Hypothesis | Result | U |
|---|---|---|---|---|
| E-01 | 8 Jan to 8 Mar | Circuit optimisation can close the gap on generic MPC | 63 to 41 min. Gate count 4,900 to 3,100. Error 0.2%. Gap remains 100x+ | U1 |
| E-02 | 29 Jan to 7 Mar | Deterministic and order-preserving encryption leak too much | 71% plus 9 points recovery | U1 |
| E-03 | 4 to 14 Mar | Plain enclave solver is unsafe | 54% adjacency recovered | U2 |
| E-04 | 18 Mar to 12 Apr | Fixed grid buckets give pruning inside the bound | 38x pruning. Bucket-count density leaks. Advantage above bound | U1 |
| E-05 | 15 Apr to 10 May | Uniform padding restores bound | Bound met. Padding x4. Net pruning 9.5x | U1 |
| E-06 | 13 May to 28 Jun | Adaptive hierarchical buckets reach 100x within bound | 140x, within bound. 3 parties x 5,000 in 83 min | U1 |
| E-07 | 1 to 19 Jul | Direct enclave port, pruned data | 1.4x. 54% adjacency recovered. Unsafe | U2 |
| E-08 | 22 Jul to 9 Aug | Path-ORAM wrapped solver stops the attack at acceptable cost | Attack fails. 310x slower | U2 |
| E-09 | 12 to 30 Aug | Oblivious sorting-network neighbourhood evaluation cuts cost | 11x. Attack fails on all traces. Target about 4x | U2 |
| E-10 | 2 to 12 Sep | Fixed data-independent move schedule | 3.4x. Quality gap 9.1% | U4 |
| E-11 | 13 to 20 Sep | Adaptive batches, driven only by padded improvement count | 3.9x. Gap 3.8%. No added leakage (TLV-DES-006) | U2, U4 |
| E-12 | 23 Sep to 11 Oct | Cut-and-choose on pruning stage | All deviations detected. 6.2x on that stage | U3 |
| E-13 | 14 Oct to 1 Nov | Authenticated sharing with batched checks | 1.7x. Dummy-record tags prevent substitution | U3 |
| E-14 | 18 Nov to 13 Dec | Integrated system meets all targets | See 5.7 | all |

### 5.7 Detail on the pivotal experiments

**Pruning and leakage (E-04 to E-06).** E-04 gave 38x pruning with cells of a fixed grid crossed with two-hour windows. However, comparing counts across planning windows let a partner infer when a large customer's shipments moved, so the adversary's advantage went above the specification bound (TLV-BM-003). E-05 padded every bucket to maximum occupancy. That brought leakage within bound, but evaluations rose x4, so net pruning fell to 9.5x (TLV-BM-004); the formal model of the trade-off is in TLV-DES-004. E-06 moved to a quadtree-style structure, where refinement depth is picked jointly from padded coarse counts. Each refinement decision is a secret-shared threshold comparison per cell, over a fixed number of rounds. Three parameter-search rounds were run, partly on rented GPU instances, and the result was 140x within bound (TLV-BM-005).

**Enclave solver (E-07 to E-11).** E-08 profiling showed that most of the 310x came from neighbourhood evaluation, which touches many small records per move. E-09 swapped random access for oblivious sorting-network passes and batched oblivious compare-and-swap, reaching 11x. E-10 made control flow data-independent: 3.4x, but with a 9.1% quality gap against a 5% target. E-11 adapts the schedule in coarse batches, using only the padded count of improvements found in the previous batch. That count was added to the leakage specification as a documented output (TLV-DES-006), and the result was 3.9x with a 3.8% gap (TLV-BM-008).

**Active security (E-12 to E-13).** E-12 found that verifying dummy shipments multiplied the opened circuits, at 6.2x. E-13 used information-theoretic MACs on shares with one batched check per stage, plus a bespoke tag for padding dummies, so that a real shipment cannot be swapped for a dummy. That came to 1.7x (TLV-BM-010).

**Independent review, 28 October to 15 November.** Halden Assurance Ltd reviewed the protocol specification and implementation (TLV-REV-001). The timing of the dummy-shipment generator was found to depend on the number of real shipments held. It was rewritten to run in constant time, and the review was repeated on the fix (TLV-REV-002).

**E-14, integrated results.**

| Parties | Shipments each | Runtime | Quality gap | Leakage in bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Every injected deviation was detected in the adversarial reruns on the integrated system, and each produced an abort with no further disclosure. Attack notebooks ATK-001 to ATK-004 were re-executed on the final traces, and nothing beyond the permitted output was recovered. Dr Brankovic and Dr Thorne signed off the final specification, TLV-DES-009, on 13 December 2024, after review by Rhys Ormerod.
