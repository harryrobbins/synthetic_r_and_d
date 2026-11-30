## 5. Technical Narrative

### 5.1 Summary

Project CONCORD ran from 8 January to 13 December 2024 as a single project in information security.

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

Each of n carriers holds shipments, each described by origin, destination, collection window, delivery window, volume, weight, handling class and reserve rate. The task is to find the assignment of shipments to vehicles across carriers that minimises total vehicle km, subject to compatibility and rate floors.

A compatibility test runs per pair: detour within tolerance, overlapping windows, capacity, handling class and rate floor. As a circuit it comes to about 3,100 gates after optimisation (4,900 before).

Security requirement: each party learns only the shipments assigned to its own vehicles, and the operator learns only the agreed aggregates. A deviating party learns nothing extra and is detected. The leakage function is fixed in TLV-DES-001 and consists of padded bucket counts and nothing finer.

### 5.3 Baseline measurements

| Approach | Measured | Why it fails | Ref |
|---|---|---|---|
| Generic MPC, 3 parties x 500 | 41 min (63 min before circuit tuning) | Quadratic. 5,000 each: over 60 h | TLV-BM-001, 002 |
| Deterministic geocell encryption | Database speed | 71% of delivery locations recovered within 1 km | TLV-ATK-001 |
| Order-preserving time windows | Database speed | A further 9 points of recovery | TLV-ATK-002 |
| Plain solver in enclave | 1.4x plaintext | 54% of shipment adjacency recovered from page-access trace | TLV-ATK-003 |
| Trusted third-party broker | n/a | Rejected by design partners | n/a |

The gap to target is about 200x on runtime. No published construction exists for this solver workload at this scale.

### 5.4 Uncertainties

| ID | Question | Why not deducible |
|---|---|---|
| U1 | Can bucketing and padding prune at least 100x within a formally stated leakage bound? | Padding adds work, pruning removes it. Trade-off for realistic lane distributions not published |
| U2 | Can a data-dependent local-search solver run in an enclave without access-pattern leakage at practical overhead? | Generic ORAM suggested several hundred times |
| U3 | Can active security be added for under 2x? | Cut-and-choose and authenticated sharing not analysed with padded dummy records |
| U4 | Does plan quality stay within 5% of plaintext optimum? | Oblivious solver and coarse pruning remove information the optimiser normally uses |

### 5.5 Method

- The hypothesis and pass criterion for each experiment were written in TLV-JIRA-CNC-1 child tickets before running.
- Benchmark data are fixed. A simulated generator, calibrated to anonymised lane and volume distributions from design partners A, B and C, produces up to 8 simulated carriers.
- The replay dataset was used only for attack experiments.
- Adversarial scenarios: a simulated malicious party deviates from the protocol.
- Plan quality is measured against a plaintext solver on the same shipments.
- Security was assessed by a simulation-paradigm argument, automated leakage measurement and attack experiments.
- Tools: a licensed formal-verification toolchain, HSM emulation and a protocol fuzzer, run on rented confidential VMs and GPU instances.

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

**E-04 to E-06, pruning and leakage.**
- E-04: cells of a fixed grid crossed with two-hour windows gave 38x pruning. Comparing counts across planning windows let a partner infer when a large customer's shipments moved, so the adversary's advantage sat above the specification bound (TLV-BM-003).
- E-05: every bucket was padded to maximum occupancy. Leakage came within the bound, but evaluations rose x4, leaving net pruning at 9.5x (TLV-BM-004). The trade-off is modelled formally in TLV-DES-004.
- E-06: a quadtree-style structure in which refinement depth is chosen jointly from padded coarse counts. Each refinement decision is a secret-shared threshold comparison per cell, run over a fixed number of rounds. Three parameter-search rounds were run, partly on rented GPU instances. The result was 140x within bound (TLV-BM-005).

**E-07 to E-11, enclave solver.**
- E-08 profiling: most of the 310x came from neighbourhood evaluation, which touches many small records per move.
- E-09: random access was replaced by oblivious sorting-network passes and batched oblivious compare-and-swap, giving 11x.
- E-10: control flow was made data-independent. This gave 3.4x, but with a quality gap of 9.1% (target 5%).
- E-11: the schedule adapts in coarse batches. The only information it uses is the padded count of improvements found in the previous batch, which was added to the leakage specification as a documented output (TLV-DES-006). The result was 3.9x with a gap of 3.8% (TLV-BM-008).

**E-12 to E-13, active security.**
- E-12: verifying the dummy shipments multiplied the opened circuits, giving 6.2x.
- E-13: information-theoretic MACs on shares, with one batched check per stage and a bespoke tag for padding dummies so that a real shipment cannot be swapped for a dummy. The result was 1.7x (TLV-BM-010).

**Independent review, 28 October to 15 November.** Halden Assurance Ltd reviewed the protocol specification and implementation (TLV-REV-001). The finding was that the timing of the dummy-shipment generator depended on the number of real shipments held. It was rewritten to run in constant time, and the review was repeated on the fix (TLV-REV-002).

**E-14, integrated results.**

| Parties | Shipments each | Runtime | Quality gap | Leakage in bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Adversarial scenarios were rerun on the integrated system: every injected deviation was detected, and each produced an abort with no further disclosure. Attack notebooks ATK-001 to ATK-004 were re-executed on the final traces, and nothing beyond the permitted output was recovered. Final specification TLV-DES-009 was signed off on 13 December 2024 by Dr Brankovic and Dr Thorne, after review by Rhys Ormerod.
