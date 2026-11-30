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

All qualifying expenditure relates to the single project below.

### 3.6 Project

#### Project 1: CAIRN, replicated clinical-state layer for intermittently connected hospital sites

**Main field of science or technology.** Computer science, specifically distributed systems (replication, consistency models and fault tolerance). Within that area, the project addresses invariant-preserving convergent replication under network partition.

**Baseline.** As at 1 November 2024 there were two publicly known families of technique. Strongly consistent replicated stores (Raft and Paxos derivatives, plus Spanner-style commit-wait systems) keep invariants such as "a bed is held by one patient", but they halt writes at any site that cannot reach a quorum. Convergent replicated data types (state-based and delta-state CRDTs, with causal broadcast) accept writes everywhere and converge, yet cannot by themselves enforce a global uniqueness or capacity limit. Published work on escrow and bounded counters addresses numeric budgets, not the exclusive assignment of named resources. Published hybrid logical clocks assume skew on the order of 100 ms to 1 s. We found no published design that kept a clinical triage queue and a named-bed allocation both available through multi-hour partitions, and invariant-safe on rejoin, on ward devices with clock skew above 4 s.

**Advance sought.** The company sought a replication layer in which every hospital site stays writable through a partition lasting up to six hours. It must never allocate one bed to two patients, never lose or downgrade a clinical escalation, and converge within 2 s (median) and 10 s (99th percentile) of a link returning. It must do this for 2,000 concurrent patient records across 40 sites, with state growth capped at 10 MB per site per day. The advance is a transferable design for exclusive-resource allocation over convergent state, together with a proof of its safety properties.

**Uncertainties.** (1) Whether exclusive allocation of named beds could be made tolerant of partitions by using pre-allocated reservation ranges, while keeping utilisation above 90% of the bed pool. Published escrow schemes did not cover named, heterogeneous resources. (2) Whether delta-state CRDT metadata could be garbage-collected safely when sites are down for hours and causal stability cannot be established. Initial prototypes grew state at 38 MB per site per day. (3) Whether hybrid logical clocks could give a usable causal ordering with ward-device skew of up to ±4.2 s without breaking the escalation-monotonicity invariant. (4) Whether anti-entropy reconciliation could meet the 10 s rejoin target on constrained hospital links, such as the 2 Mbit/s uplinks at some community sites.

**How and when the uncertainties were resolved.** Work ran from 4 November 2024 to 3 October 2025. Uncertainty 1 was settled on 21 February 2025 with a two-level reservation scheme (site quota ranges with lease-based recall). It was model-checked in TLA+ (2.1 billion states, no violation) and then run for 400 fault-injection hours, which recorded zero double allocations after the fix, compared with 0.7% of runs before it. Uncertainty 2 was settled on 27 March 2025 with a garbage collector that needs no causal-stability proof, using epoch fences; growth fell to 6.4 MB per site per day. Uncertainty 3 was settled on 16 May 2025 by limiting clock influence to a skew-tolerant tie-break only. Uncertainty 4 was settled on 18 July 2025 with Merkle-range anti-entropy; 99th percentile rejoin was 7.8 s at 40 sites.
