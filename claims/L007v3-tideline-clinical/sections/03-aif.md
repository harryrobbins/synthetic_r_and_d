## 3. Additional Information Form

### 3.1 Company

| Field | Entry |
|---|---|
| Company name | Tideline Clinical Systems Ltd |
| Company registration number | ZZ973775 |
| Corporation tax UTR | 9999917201 |
| Registered address | Unit 4, Harbour Row Technology Quarter, Calderwick ZZ31 4TL |
| SIC code | 62090 (other information technology service activities) |
| Accounting period | 1 November 2024 to 31 October 2025 |
| Headcount | 37 |
| Turnover | £5,100,000 |
| Scheme | Merged scheme |
| Claim notification | Not required (claimed in previous three years) |

### 3.2 Contact for the claim

| Field | Entry |
|---|---|
| Name | Julian Marsh |
| Role | Finance Manager |
| Email | j.marsh@tideline-clinical.example |
| Telephone | 01000 555 0142 |

### 3.3 Agent

| Field | Entry |
|---|---|
| Agent | Orrin Technical Claims Ltd |
| Type | Specialist R&D adviser |
| Contact | Meredith Oakes, Senior Technical Consultant |
| Fee arrangement | Contingent, 10% of relief obtained |
| Repayment bank account | Company account, sort code 00-00-41, account ending 7730 |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Alasdair Thorne |
| Role | Chief Executive Officer and director |
| Declaration signed | 30 September 2026 |

### 3.5 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £428,790 |
| Externally provided workers | £86,900 |
| Contracted-out R&D (subcontractors) | £13,100 |
| Consumables | £600 |
| Software | £18,900 |
| Data licences and cloud computing | £82,700 |
| Other | £0 |
| **Total qualifying expenditure** | **£630,990** |

Every pound of qualifying expenditure is attributed to the single project below.

### 3.6 Project

#### Project 1: CAIRN, replicated clinical-state layer for intermittently connected hospital sites

**Main field of science or technology.** The field is computer science, more narrowly distributed systems: replication, consistency models and fault tolerance. The project's own focus within it is invariant-preserving convergent replication under network partition.

**Baseline.** On 1 November 2024 there were two families of published technique in this area. Strongly consistent replicated stores (Raft and Paxos derivatives, and Spanner-style commit-wait systems) keep invariants such as "a bed is held by one patient", but a site that cannot reach a quorum stops accepting writes. Convergent replicated data types (state-based and delta-state CRDTs, with causal broadcast) accept writes everywhere and converge, but on their own cannot enforce a global uniqueness or capacity constraint. The published work on escrow and bounded counters deals with numeric budgets, not with exclusive assignment of named resources. Published hybrid logical clocks assume skew of roughly 100 ms to 1 s. We found no published design that keeps a clinical triage queue and a named-bed allocation both available through multi-hour partitions and invariant-safe on rejoin, on ward devices whose clock skew exceeds 4 s.

**Advance sought.** The company wanted a replication layer in which each hospital site stays writable through a partition of up to six hours. It must never allocate one bed to two patients and never lose or downgrade a clinical escalation. It must converge within 2 s (median) and 10 s (99th percentile) once the link returns, for 2,000 concurrent patient records across 40 sites, with state growth held to 10 MB per site per day. The advance is a transferable design for exclusive-resource allocation over convergent state, together with proof of its safety properties.

**Uncertainties.** (1) Whether exclusive allocation of named beds could be made partition-tolerant using pre-allocated reservation ranges while keeping utilisation above 90% of the bed pool. Published escrow schemes did not address named, heterogeneous resources. (2) Whether delta-state CRDT metadata could be garbage-collected safely when sites are down for hours and causal stability cannot be established; early prototypes grew state at 38 MB per site per day. (3) Whether hybrid logical clocks could give a usable causal ordering with ward-device skew up to ±4.2 s without violating the escalation-monotonicity invariant. (4) Whether anti-entropy reconciliation could meet the 10 s rejoin target on constrained hospital links, such as the 2 Mbit/s uplink at some community sites.

**How and when the uncertainties were resolved.** Work ran from 4 November 2024 to 3 October 2025. Uncertainty 1 was resolved on 21 February 2025 by a two-level reservation scheme (site quota ranges with lease-based recall). It was model-checked in TLA+ (2.1 billion states, no violation), then run for 400 fault-injection hours; after the fix there were zero double allocations, against 0.7% of runs before it. Uncertainty 2 was resolved on 27 March 2025 with a causal-stability-free garbage collector using epoch fences, which reduced growth to 6.4 MB per site per day. Uncertainty 3 was resolved on 16 May 2025 by letting clock influence reach only a skew-tolerant tie-break. Uncertainty 4 was resolved on 18 July 2025 with Merkle-range anti-entropy, giving a 99th percentile rejoin of 7.8 s at 40 sites.
