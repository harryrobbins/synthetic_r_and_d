> SYNTHETIC TEST DATA – FICTIONAL COMPANY – PREPARED FOR HMRC HACKATHON – NOT A REAL TAX CLAIM

## 1. Cover Sheet and Claim Summary

**Claimant:** Tideline Clinical Systems Ltd
**Company number:** ZZ973775
**Corporation tax UTR:** 9999917201
**Registered office:** Unit 4, Harbour Row Technology Quarter, Calderwick ZZ31 4TL
**VAT registration:** GB 999 4417 20
**PAYE reference:** 999/ZZ41720
**Accounting period:** 1 November 2024 to 31 October 2025
**Relief scheme:** Merged research and development expenditure credit scheme (merged scheme)
**Company status:** Small company, profitable before R&D, headcount 37
**Agent:** Orrin Technical Claims Ltd (specialist R&D adviser), contact Meredith Oakes, Senior Technical Consultant
**Senior officer:** Alasdair Thorne, Chief Executive Officer
**Date of claim pack:** 1 October 2026

### Claim at a glance

| Item | Figure |
|---|---|
| Total qualifying expenditure (as claimed) | £630,990 |
| Total relevant expenditure for the intensity measure | £4,851,000 |
| R&D intensity | 13.0% |
| Turnover | £5,100,000 |
| Trading profit before R&D | £249,000 |
| Expenditure credit (20% of qualifying expenditure) | £126,198 |
| Net benefit after corporation tax on the credit at 25% | £94,648 |

### Project claimed

Only one project is claimed: **CAIRN** (Clinical Availability and Inter-site Replicated Node state). It is a replication and consistency layer that keeps emergency-department triage queues and bed allocations correct across hospital sites, including when the links between sites fail, degrade, or return after hours of partition. Its main field is distributed systems. The work was carried out in the United Kingdom, from the Calderwick offices and from staff home offices in England, between 4 November 2024 and 3 October 2025.

### Cost categories

Staff costs are £428,790, covering ten employees whose time on CAIRN was apportioned from Jira and Tempo records. Other qualifying expenditure is £202,200, made up of externally provided workers (£86,900), a university subcontract for formal verification (£13,100), test hardware (£600), software licences for fault injection and trace analysis (£18,900), and cloud computing and data licences for the multi-region test estate (£82,700). Section 06 has the full schedules.

### Basis of the claim

Tideline provides a software-as-a-service platform for clinical triage and patient flow to NHS acute trusts. The platform ran into a problem that published techniques could not solve, and CAIRN was built to solve it: keeping shared, safety-critical state consistent across sites that lose connectivity, so that two sites never commit the same bed and no clinical escalation is lost. The advance sought, the uncertainties and the resolution of each are described in sections 03 and 05. Because the company has claimed in each of the previous three years, no claim notification form was required (section 02).

---

## 2. Claim Notification

A claim notification form was not required for this accounting period. The company claimed R&D relief in each of the three accounting periods before this one (years ended 31 October 2022, 31 October 2023 and 31 October 2024), so it sits within the exemption for claimants who have claimed in the previous three years and the six-month notification deadline does not apply.

| Accounting period | Claim made | Filed |
|---|---|---|
| 1 Nov 2021 to 31 Oct 2022 | Yes (SME scheme) | 14 June 2023 |
| 1 Nov 2022 to 31 Oct 2023 | Yes (SME scheme) | 29 May 2024 |
| 1 Nov 2023 to 31 Oct 2024 | Yes (SME scheme) | 18 September 2025 |

Tideline has not changed its accounting reference date. The corporation tax return for the period to 31 October 2025 went in on 29 September 2026 with the R&D claim included, and the additional information form followed through the Orrin Technical Claims Ltd agent account on 1 October 2026. This is the first claim under the merged scheme, having previously been made under the small and medium-sized enterprise scheme. That change follows from the period beginning after 1 April 2024 and reflects no change in the company's activities.

---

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

---

## 4. Company Background

### 4.1 The company

Tideline Clinical Systems Ltd was incorporated on 12 March 2017. Its product is Tideline Flow, a software-as-a-service platform sold to NHS acute trusts and to two private hospital groups, and it has three modules: emergency-department triage queueing, inpatient bed management and discharge planning. The company is headquartered in Calderwick. It had 37 employees on 31 October 2025, plus a small number of externally provided workers. For the period, turnover was £5,100,000 and trading profit before R&D was £249,000.

### 4.2 Ownership and funding

Founders Alasdair Thorne and Dr Imogen Falk together hold 41% of the company. Harbourgate Growth Partners LLP, a minority venture investor with no board control, holds 33%; an employee share ownership vehicle holds 18%; and seven private investors hold 8%. No shareholder has more than 50% of the votes, and the company is not part of a group. It has no linked or partner enterprises for the purposes of the relief. CAIRN received no grant funding and no part of its cost was subsidised.

### 4.3 Customers and the technical context

Tideline Flow is hosted in two UK cloud regions. Each customer site also runs a small on-premises "ward node", a hardened mini-PC or virtual machine inside the hospital network, which serves ward tablets and wall displays. Before this claim period the ward node was only a read cache. If the hospital's wide-area link failed, ward staff could look at the last known state but could not safely change anything. During 2024, three customers reported partitions of between 25 minutes and 5 hours, caused by link failure, trust network maintenance, and a ransomware containment event at a neighbouring organisation that forced the trust to isolate segments. The company's customers told us that paper fallback during these events produced reconciliation errors afterwards.

CAIRN was commissioned internally on 4 November 2024 to turn the ward node into a writable replica that stays safe when disconnected. Everything else in the platform (user interface, reporting, integrations with patient administration systems, customer onboarding) was ordinary product development in the same period and is not part of this claim.

### 4.4 Technical organisation

Engineering is organised into four teams: Platform, Clinical Applications, Integrations and Quality. CAIRN was run by a small cross-team group reporting to the CTO, Dr Imogen Falk. The technical lead and competent professional was Dr Hannah Whitcombe, a Principal Engineer with a PhD in distributed computing, who had previously been a research associate at a UK university working on replicated data types. Rafael Imrie (Principal Engineer) led the storage layer and garbage-collection work. Anselm Brook and Priya Venkataraman (Senior Software Engineers) worked on the replication protocol and the anti-entropy transport. Tobias Renner (DevOps Engineer) built and operated the multi-region fault-injection estate, and Mirela Costa (QA Engineer) owned the invariant checkers and the soak-test regime. Gareth Lindqvist (Product Manager) kept the requirements and the clinical safety case input up to date. Callum Aird and Neve Oduya (Software Engineers) implemented components under direction.

### 4.5 Staff and facilities

The R&D group used a dedicated test floor at the Calderwick office, with eight desks, a rack of twelve edge devices standing in for ward nodes, and a managed network switch that emulated link loss. Some staff also worked remotely. Rented cloud capacity in three regions (two UK, one European) emulated forty sites. Every piece of source code, model and test data was worked on in the United Kingdom, and the university subcontractor is a UK institution. No overseas contractor was involved. The clinical event corpus used for load generation was licensed from a UK data provider and holds no identifiable patient data, and real patient data was never loaded into the test estate.

### 4.6 Governance of R&D

Technical decisions on CAIRN were written up as numbered design notes (TCS-ENG series) and reviewed at a weekly technical forum chaired by Dr Falk. Every forum decision was logged in Jira (project key CAIR) with links to the design note and test run. Time was recorded daily in Tempo against Jira issues, and the Finance Manager reviewed the R&D coding each month. The Clinical Safety Officer, a registered clinician engaged part-time, checked the invariants against the hazard log. That officer took no part in the technical work and is not included in the claim.

### 4.7 Claims history

R&D relief has been claimed since the year ended 31 October 2022 (section 2). The earlier projects covered natural-language triage note classification and a queue-prediction model. They are unrelated to CAIRN and are not carried into this claim.

---

## 5. Technical Narrative

### 5.1 Summary

CAIRN is a replicated clinical-state layer. Up to 40 hospital sites each run a ward node, which holds the triage queue (patients, priority, escalation events) and the bed map (bed identity, assignment, hold state). Nodes accept writes while disconnected and reconcile once reconnected. Three invariants must hold at every moment, including after reconciliation. I1 (exclusive bed) requires that a bed is assigned to at most one patient. I2 (escalation monotonicity) requires that a clinical priority escalation, once recorded at any site, is never lost or reduced by a merge. I3 (bounded convergence) requires that once all links are restored, every node converges to identical state within 10 s at the 99th percentile. The targets are a partition tolerance of six hours, median convergence under 2 s, 2,000 concurrent patient records, 40 sites, state growth of at most 10 MB per site per day, and ward-node write latency below 150 ms at the 99th percentile.

### 5.2 Baseline and why published techniques were insufficient

Between 4 and 22 November 2024 we reviewed the literature and open implementations (TCS-ENG-001), and we looked at three candidate approaches. The first was strongly consistent replication. Raft-based and Paxos-based stores secure I1 through a single logical leader, but a site that cannot reach a majority cannot write. During a six-hour partition at a ward node, that is precisely the failure we were trying to remove. Spanner-style commit-wait designs need bounded clock error of single-digit milliseconds and trusted time sources, and hospital edge devices have neither.

The second was convergent replicated data types. State-based and delta-state CRDTs meet I2 directly, since a max-register over an ordered priority lattice does the job, and in principle they meet I3 too. They cannot secure I1, though. If two partitioned sites each assign bed 14 to a different patient, the states merge without error into a conflict. The merge is well defined but the result violates the invariant. Published remedies such as escrow, bounded counters and reservations are built for interchangeable numeric quantities. Beds are named and not interchangeable (isolation, telemetry, paediatric), and different sites acquire and release them.

The third was hybrid approaches, which pair CRDTs with coordination on demand. Coordination-avoidance analyses and invariant-confluence conditions show that I1 is not invariant-confluent and therefore needs coordination. However, they give no construction that bounds how much coordination is needed, and none that survives a coordinator being absent for many hours. Hybrid logical clocks are widely used, but the analyses behind them assume skew of up to about one second.

A competent professional could have assembled a Raft cluster or an off-the-shelf CRDT library within days, but neither meets the target, and the literature offered no readily deducible design for the combination. On 22 November 2024 we concluded that the problem was open for exclusive named resources, with unbounded coordinator absence and clock skew in tens of seconds.

### 5.3 The advance sought

We sought a design, implementation and proof sketch that would show four things. Exclusive assignment of named resources can remain available during a partition if bounded, recallable authority over subsets of the pool is delegated to sites. That delegation keeps pool utilisation above 90% under realistic arrival patterns, so the extra availability is not bought by leaving beds idle. Delta-state metadata can be garbage-collected without a quorum-wide stability proof. And clock-derived ordering can be confined to the places where it is safe to be wrong. The result would matter beyond our product. Any system allocating named exclusive resources, such as theatre slots, ambulance crews or ventilators, across intermittently connected sites faces the same trade-off.

### 5.4 Uncertainties

Four questions were open when the work began. The first, U1 (partition-tolerant exclusive allocation of named beds), was whether a reservation or lease scheme could keep I1 while letting sites allocate locally for up to six hours. Statically partitioning the pool would guarantee I1 trivially but could strand beds: our simulation, using anonymised arrival data from two customer sites, showed 31% of beds unusable at the busiest site during a four-hour partition. The real question was whether dynamic delegation with recall could hold utilisation above 90%.

U2 (metadata growth) concerned delta-state CRDTs, which keep tombstones and causal contexts until causal stability is known. That requires acknowledgement from every replica, and during a partition stability cannot advance. Whether metadata could be collected safely without stability was unknown. U3 (clock skew) arose because ward devices had no reliable time source; measured skew across the estate reached ±4.2 s with step corrections, and it was uncertain whether a hybrid logical clock could order events without compromising I2. U4 (rejoin bandwidth) was whether, after a six-hour partition that must transfer all divergent state over links as slow as 2 Mbit/s, state-based anti-entropy could still meet I3.

### 5.5 Method

The work followed a repeating cycle of design note, TLA+ specification of the protocol, model checking of small configurations, implementation in Rust (replication core) and Go (transport and ward-node services), fault-injection experiments, analysis and revision. Fault injection used a Jepsen-style harness that we extended to inject partitions, clock steps, node crash-restarts, message duplication and reordering, and link throttling. Invariant checkers ran continuously against a history recorder. Each experiment was logged as a numbered run (TCS-RUN-xxx) with its parameters, seed and result, so any failure could be reproduced.

### 5.6 Chronological work log

**Phase A: literature review and formal model (4 November to 20 December 2024).**
Dr Whitcombe and Mr Imrie completed the review (TCS-ENG-001, 22 November 2024). On 26 November the team wrote the first TLA+ specification of the ward-node protocol, with one resource type and three sites (TCS-TLA-001). Model checking found the expected I1 violation under a pure CRDT merge, after 14 steps (TCS-RUN-003, 29 November), which confirmed that the problem was real in the abstract. On 6 December we specified a static-quota variant; it preserved I1 but failed on utilisation. On 13 December the discrete-event simulation, fed with anonymised arrival aggregates, showed 69% utilisation under a four-hour partition. Exit: static partitioning rejected (TCS-ENG-004, 20 December).

**Phase B: first prototype and fault injection (6 January to 21 February 2025).**
A delta-state OR-map replica in Rust was begun on 6 January (CAIR-112 to CAIR-131). Mr Renner had the three-region fault-injection estate ready by 24 January (TCS-ENG-007). In the first 50 hours of fault injection, on 28 January, a naive "first-writer-wins by timestamp" assignment rule produced double allocation in 0.7% of runs (TCS-RUN-041 to 057). Every instance coincided with a clock step during a partition heal. This was the critical failure that shaped everything after it.
On 3 February Dr Whitcombe proposed a two-level scheme. Each bed has a home site that holds its authority. Before a partition, other sites take time-bound leases on subsets of beds from the home authority, and they may sub-lease. On rejoin, expired or recalled leases are reconciled by an epoch-numbered tie-break at the home site. On 7 February she and Mr Brook refined this into a lease whose safety margin is sized to the worst measured skew rather than the nominal lease period (TCS-ENG-011).
The first version of the lease logic kept utilisation at 84% but failed I1 in one run in 2,400, when a lease recall crossed a sub-lease (TCS-RUN-118, 14 February). The fix orders recall behind an epoch fence. It was model-checked on 19 February: 2.1 billion states on a three-site, eight-bed, two-sub-lease configuration, with no violation (TCS-TLA-004). A 400-hour soak between 14 and 21 February recorded zero double allocations in 31,000 partition-heal cycles, with utilisation of 91.4% at the busiest simulated site (TCS-RUN-130 to 209).
Exit for U1: 21 February 2025.

**Phase C: metadata growth (24 February to 27 March 2025).**
During the 400-hour soak, replica state grew at 38 MB per site per day, because tombstones and causal contexts could not be dropped (TCS-RUN-212, 24 February). Standard causal-stability collection needs acknowledgements from all replicas, which a partition blocks. Three alternatives were considered: bounded history with forced resynchronisation, interval-tree compaction, and epoch fences that make collected metadata unreachable. Mr Imrie prototyped each. Bounded history violated I2 in 3 of 900 runs, because a late escalation referred to collected context (TCS-RUN-231, 6 March). Interval compaction brought growth down to only 21 MB per day (TCS-RUN-244, 11 March).
The epoch-fence design (TCS-ENG-015, 14 March) advances a site's epoch when it has been connected to a majority of home authorities. Metadata more than two epochs older than the slowest site is replaced by a snapshot digest, and a peer returning with a context older than the fence gets a state transfer instead of a delta. The design was model-checked on 21 March (TCS-TLA-006, 880 million states). Growth fell to 6.4 MB per site per day in the 72-hour measurement completed on 27 March (TCS-RUN-267).
Exit for U2: 27 March 2025.

---

### 5.6 Chronological work log (continued)

**Phase D: clock skew and escalation monotonicity (31 March to 16 May 2025).**
Concurrent escalations were still being ordered by hybrid logical clock (HLC) timestamp, inside the lease and epoch machinery. On 1 April a fault-injection campaign used clock steps of up to ±4.2 s, calibrated to values logged from three customer ward nodes (TCS-ENG-018). It produced 11 anomalies in 1,500 runs, each one a lower-priority update ordered after an escalation and masking it in the displayed queue (TCS-RUN-301 to 318). That breached I2 in the user-visible projection, although the underlying log still held both events.
On 7 April Ms Costa extended the invariant checker to examine the projection as well as the log. Dr Whitcombe and Mr Brook then worked out what time was actually for. Escalation is a join over a priority lattice and does not need a clock; only the display tie-break between equal priorities and lease expiry need time. The design of 22 April (TCS-ENG-021) took timestamps out of the merge function altogether. The HLC was kept for audit and tie-break only, and lease safety margins were sized on the measured skew bound plus a configurable step allowance. A clock-step action was added to the specification and checked on 2 May (TCS-TLA-008, 1.4 billion states).
A second round of 3,000 injected runs from 5 to 14 May recorded no I2 violation. On 16 May the dispatcher was demonstrated to hold I1 and I2 under steps of ±8 s, which is 1.9 times the largest skew measured (TCS-RUN-340 to 372).
Exit for U3: 16 May 2025.

**Phase E: anti-entropy on constrained links (19 May to 18 July 2025).**
With correctness established, I3 on slow links was the open question. The first transport, a full state exchange on reconnect, needed 41 s to converge on the 2 Mbit/s community-site profile after a six-hour partition (TCS-RUN-401, 21 May). Shipping deltas alone needed 19 s (TCS-RUN-409, 28 May), since the epoch fence from Phase C forced state transfer for some peers. Ms Venkataraman then compared three approaches: delta-interval acknowledgement, Bloom-filter set reconciliation, and Merkle-range anti-entropy over the sorted resource-key space. Bloom reconciliation gave false positives that left occasional divergences for another round; 4% of runs needed a second round (TCS-RUN-423, 12 June). Merkle ranges with 64-way fan-out and range hashes cached per epoch converged in a single exchange.
The first Merkle implementation was slow on a 12-device rig because rehashing dominated, so Mr Imrie added incremental range hashing updated on write (TCS-ENG-026, 26 June). At 40 simulated sites, with 2,000 patient records on the 2 Mbit/s profile, median convergence was 1.6 s and 99th percentile was 7.8 s (TCS-RUN-455 to 497, 14 to 18 July). A 168-hour soak with random partitions of 0.5 to 6 hours recorded no invariant violations.
Exit for U4: 18 July 2025.

**Phase F: integration soak, scale and boundary tests (21 July to 3 October 2025).**
The last phase tested the combined system and whether the four mechanisms interacted. The risk was real: epoch fences (Phase C) and leases (Phase B) both depend on site connectedness, and an earlier build had them reading from different sources. A combined model checked on 5 August (TCS-TLA-011, 3.3 billion states on three sites, six beds and one sub-lease) found a deadlock in which a recall was permanently blocked behind a fence (counter-example length 37). Mr Brook corrected the dependency on 12 August, and the re-run was clean.
Four scale tests followed. They covered 2,000 patient records on 40 sites (TCS-RUN-510, 25 August); site churn, with 20% of sites restarted at random (TCS-RUN-522); a network-wide partition into five islands; and a 30-day soak from 31 August to 30 September (TCS-RUN-530 to 580), during which 4,800 partitions of up to six hours were injected. The results were zero I1 or I2 violations, median ward-node write latency of 38 ms and 99th percentile of 121 ms, state growth of 6.1 MB per site per day at steady load, and median convergence of 1.7 s with 99th percentile of 8.2 s.
The university subcontractor (Northmere University, Distributed Systems Laboratory) re-derived the safety argument of the lease protocol independently, as a mechanised proof, between 15 June and 12 September 2025 (TCS-UNI-001). Its report confirmed the safety property but added one assumption, monotonic epoch persistence across restarts, which went into the ward-node service on 19 September.
R&D ended on 3 October 2025. The protocol specification, proofs and reference implementation were frozen and passed to the product team for integration into Tideline Flow (TCS-ENG-031, release note).

### 5.7 Experimental and analytical methods

Five methods were used. (a) Formal specification and exhaustive model checking in TLA+ with the TLC checker, with configurations sized by sites, beds and in-flight leases. (b) Jepsen-style randomised fault injection, checked by a bespoke history checker for I1 to I3. (c) Discrete-event simulation of bed demand from anonymised arrival aggregates, to measure utilisation. (d) Benchmarking of write latency and convergence on twelve physical edge devices and up to forty virtual sites. (e) A mechanised proof by the university subcontractor. Every design decision rested on results from at least one of (a) to (d).

### 5.8 Dead ends and failed approaches

Four approaches failed, and what they taught us went into the final design. Static partitioning of the bed pool reached only 69% utilisation. First-writer-wins by timestamp produced 0.7% double allocation. Bounded-history garbage collection violated I2. Bloom-filter reconciliation needed extra rounds in 4% of runs. Each was run as an experiment with recorded results, and these results are part of the evidence.

### 5.9 Outcome and boundaries

The project met each of its targets. I1 and I2 held in every injected run after the Phase B and D fixes. Metadata growth fell from 38 to 6.1 MB per site per day, 99th percentile convergence was 8.2 s, and 99th percentile write latency was 121 ms. The clinical safety case, customer rollout, onboarding and monitoring dashboards remain ordinary product delivery and are excluded from the claim.

**Start.** 4 November 2024, when the literature review began and the first scientific question (whether exclusive allocation could be partition-tolerant) was framed. Requirements gathering with customers in summer 2024 is excluded.
**End.** 3 October 2025, when the design was frozen and handed over. Integration testing inside the product, penetration testing, accessibility review, load testing for customer tenancy, and rollout planning after that date are excluded.

### 5.10 Work excluded from the claim

Several pieces of work were done in the same period but are not claimed: the Tideline Flow user interface refresh, the new HL7 FHIR integration with two patient administration systems, the customer-facing reporting module, SOC 2 audit evidence preparation, and routine production incident response for the existing platform. Staff apportionments in section 6 relate to CAIRN only.

### 5.11 Competent professional statement

The competent professional for CAIRN was Dr Hannah Whitcombe, Principal Engineer, who holds a PhD in distributed computing, has published on replicated data types in peer-reviewed venues, and has eleven years' experience designing replicated stores. Dr Imogen Falk, Chief Technology Officer, reviewed and endorsed the technical content. Both are suitably qualified and experienced in the field, both have a track record in replicated and fault-tolerant systems, and both knew, through the Phase A literature review, the state of overall knowledge and capability at the start of the project. In Dr Whitcombe's judgement, and ours, a competent professional working in the field could not have readily deduced from public sources a design meeting I1 to I3 together on the target hardware. Nor could the uncertainties above have been resolved without the experimental programme that was carried out.

### 5.12 Evidence available

The evidence comprises design notes TCS-ENG-001 to 031; TLA+ specifications TCS-TLA-001 to 011 with model-checker logs; run records TCS-RUN-003 to 580 with seeds and parameters; Jira project CAIR; Tempo exports; and the university proof report TCS-UNI-001. Section 7 holds the evidence index.

---

## 6. Costs

### 6.1 Basis of preparation

The figures cover the accounting period 1 November 2024 to 31 October 2025, drawn from payroll records, the accounts payable ledger and the Tempo time export for that period, and they relate to CAIRN alone. The Finance Manager checked the staff and other costs, and Orrin Technical Claims Ltd reviewed them. The claim is made under the merged R&D expenditure credit scheme, and the company does not claim as a contractor to another person.

### 6.2 Staff costs

Staff costs are made up of gross salary, employer secondary Class 1 national insurance and employer pension contributions. Salary is the amount paid in the period for each employee's full-time-equivalent employment, and the same people appear in the evidence appendix. Everyone recorded time daily in Tempo against Jira issues, and only issues under project key CAIR were treated as R&D time. The percentage is the share of recorded hours in the period charged to CAIR issues, out of total recorded working hours, annualised on 1,650 hours.

| Ref | Name | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |
|---|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Dr Imogen Falk | CTO | £106,500 | £15,225 | £5,325 | £127,050 | 40% | £50,820 |
| S02 | Tobias Renner | DevOps Engineer | £65,500 | £9,075 | £3,275 | £77,850 | 60% | £46,710 |
| S03 | Priya Venkataraman | Senior Software Engineer | £68,500 | £9,525 | £3,425 | £81,450 | 30% | £24,435 |
| S04 | Callum Aird | Software Engineer | £53,500 | £7,275 | £2,675 | £63,450 | 30% | £19,035 |
| S05 | Neve Oduya | Software Engineer | £54,500 | £7,425 | £2,725 | £64,650 | 50% | £32,325 |
| S06 | Gareth Lindqvist | Product Manager | £73,500 | £10,275 | £3,675 | £87,450 | 70% | £61,215 |
| S07 | Mirela Costa | QA Engineer | £54,500 | £7,425 | £2,725 | £64,650 | 90% | £58,185 |
| S08 | Anselm Brook | Senior Software Engineer | £77,000 | £10,800 | £3,850 | £91,650 | 30% | £27,495 |
| S09 | Dr Hannah Whitcombe | Principal Engineer | £93,500 | £13,275 | £4,675 | £111,450 | 70% | £78,015 |
| S10 | Rafael Imrie | Principal Engineer | £85,500 | £12,075 | £4,275 | £101,850 | 30% | £30,555 |
| **Total staff** | | | | | | | | **£428,790** |

Roles. The CTO set technical direction, chaired the weekly forum and reviewed each design note. The DevOps Engineer built and ran the fault-injection estate. The Product Manager kept the CAIRN requirement set and the invariant definitions (I1 to I3) and wrote the acceptance criteria for each experiment. The QA Engineer built the history checker and ran the soak tests. The other engineers designed and implemented the protocol and storage.

### 6.3 Other qualifying expenditure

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

Externally provided workers account for £86,900. Fernwick Contract Engineering Ltd supplied two individuals (Rust and Go engineers working under the direction of Mr Imrie and Mr Brook; £54,400), and Basalt Reliability Partners Ltd supplied one site-reliability contractor for the fault-injection estate (£32,500). These are the qualifying proportions of the invoices after the 65% restriction, for work done in the United Kingdom and relating to hours charged to CAIR issues.

The £13,100 of contracted-out R&D is Northmere University's Distributed Systems Laboratory mechanised proof of the lease protocol and epoch-fence safety (TCS-UNI-001). Tideline commissioned and directed the work. The university has no connection with the company, and the amount is the qualifying proportion.

Consumables of £600 cover memory cards, power supplies and cabling for the twelve physical edge devices used as ward-node stand-ins.

Software of £18,900 is made up of licences used directly for the experiments: the ChaosHarbor fault-injection platform (£11,400, a twelve-month licence from 1 January 2025) and TraceLens distributed-trace analysis (£7,500, ninety-seat-hours tier). Both were bought for the project and are not used by the production platform.

Data licences and cloud computing of £82,700 comprise multi-region test clusters (compute and network egress for the fault-injection estate, £61,200) and a licence for a generated, de-identified clinical event corpus used to generate load (£21,500). Production hosting is excluded. The cloud figure is the qualifying share of test-account billing, identified by the project tag (project=cairn-test).

### 6.4 Evidence of apportionment

The Tempo export extract is in section 7.3. Recorded CAIR hours for the period were: S01 660; S02 990; S03 495; S04 495; S05 825; S06 1,155; S07 1,485; S08 495; S09 1,155; S10 495. Each is the claimed percentage applied to 1,650 working hours.

### 6.5 Scheme, R&D intensity and relief

The claim is made under the merged scheme, under which the expenditure credit is 20% of qualifying expenditure.

| Item | Figure |
|---|---:|
| Qualifying expenditure | £630,990 |
| Expenditure credit at 20% | £126,198 |
| Corporation tax on the credit at 25% | £31,550 |
| Net benefit | £94,648 |

The credit is set against the company's corporation tax liability for the period, and any excess is paid in cash. The stated R&D intensity is 13.0%, which is qualifying expenditure of £630,990 divided by total relevant expenditure of £4,851,000. That intensity test matters only for the enhanced intensive support scheme, which the company does not claim under; the figure is included for completeness. Turnover is £5,100,000 and trading profit before R&D is £249,000.

### 6.6 Consistency

Everything in this section agrees with section 3. No cost is claimed more than once, and costs from earlier periods are not included.

---

## 7. Appendices

### 7.1 Competent professional curricula vitae

**Dr Hannah Whitcombe, Principal Engineer (S09).** Holds a PhD in computer science (distributed computing) from the University of Northmere, awarded in 2013, with a thesis on convergent replication under partial failure. She was a research associate in the Northmere Distributed Systems Laboratory from 2013 to 2016, working on delta-state replicated data types, and has three peer-reviewed papers on replicated data types and anti-entropy. From 2016 to 2020 she was a senior engineer at a UK telecommunications-network vendor, building a replicated configuration store for carrier-grade equipment. She joined Tideline in March 2020 and is the technical lead of CAIRN, with eleven years' experience in replicated systems.

**Dr Imogen Falk, Chief Technology Officer and co-founder (S01).** PhD in computer science (formal methods for safety-critical software), 2010. Eighteen years' experience in health informatics and distributed architectures, most recently as principal architect at a UK health-software supplier. She chairs the technical forum, reviews design notes and approves the release of research results to the product team.

**Rafael Imrie, Principal Engineer (S10).** MEng, with thirteen years' experience in storage engines and embedded databases. He led the storage and garbage-collection workstream.

### 7.2 Evidence index

| Ref | Date | Description |
|---|---|---|
| TCS-ENG-001 | 22 Nov 2024 | Literature and open-source review: replicated stores for clinical state |
| TCS-TLA-001 | 26 Nov 2024 | First TLA+ specification of the ward-node protocol (one resource, three sites) |
| TCS-RUN-003 | 29 Nov 2024 | Model-checker trace showing I1 violation under pure CRDT merge (14 steps) |
| TCS-ENG-004 | 20 Dec 2024 | Decision record: static partitioning rejected (69% utilisation) |
| TCS-ENG-007 | 24 Jan 2025 | Design of three-region fault-injection estate |
| TCS-RUN-041 to 057 | 28 Jan 2025 | First fault-injection campaign, timestamp-based assignment (0.7% double allocation) |
| TCS-ENG-011 | 7 Feb 2025 | Lease and sub-lease design with skew-sized safety margin |
| TCS-RUN-118 | 14 Feb 2025 | Lease recall crossing sub-lease failure |
| TCS-TLA-004 | 19 Feb 2025 | Model-check log, 2.1 billion states, epoch fence |
| TCS-RUN-130 to 209 | 14 to 21 Feb 2025 | 400-hour soak, zero double allocations |
| TCS-RUN-212 | 24 Feb 2025 | Metadata growth measurement, 38 MB per site per day |
| TCS-RUN-231 | 6 Mar 2025 | Bounded-history GC experiment (I2 violations in 3 of 900 runs) |
| TCS-ENG-015 | 14 Mar 2025 | Epoch-fence garbage collection design |
| TCS-TLA-006 | 21 Mar 2025 | Model-check log, 880 million states |
| TCS-RUN-267 | 27 Mar 2025 | 72-hour growth measurement, 6.4 MB per site per day |
| TCS-ENG-018 | 1 Apr 2025 | Skew profile from three customer ward nodes |
| TCS-RUN-301 to 318 | 1 Apr 2025 | Clock-step campaign, 11 projection anomalies |
| TCS-ENG-021 | 22 Apr 2025 | Clock-free merge design |
| TCS-TLA-008 | 2 May 2025 | Model check with clock-step action, 1.4 billion states |
| TCS-RUN-340 to 372 | 5 to 16 May 2025 | Clock-step campaign at ±8 s, no I2 violation |
| TCS-RUN-401 | 21 May 2025 | Full-state exchange, 41 s convergence at 2 Mbit/s |
| TCS-RUN-423 | 12 Jun 2025 | Bloom-filter reconciliation evaluation |
| TCS-ENG-026 | 26 Jun 2025 | Incremental Merkle range hashing |
| TCS-RUN-455 to 497 | 14 to 18 Jul 2025 | Convergence at 40 sites, median 1.6 s and p99 7.8 s |
| TCS-TLA-011 | 5 Aug 2025 | Combined-mechanism model, deadlock counter-example |
| TCS-RUN-510 to 580 | 25 Aug to 30 Sep 2025 | Scale and 30-day soak |
| TCS-UNI-001 | 12 Sep 2025 | Northmere University proof report |
| TCS-ENG-031 | 3 Oct 2025 | Freeze and hand-over note |
| CAIR export | 31 Oct 2025 | Jira project CAIR issue export (CAIR-101 to CAIR-418) |

### 7.3 Timesheet extract

The table below is the Tempo export of hours charged to Jira project CAIR, split by quarter of the accounting period. Q1 runs November to January, Q2 February to April, Q3 May to July and Q4 August to October.

| Ref | Name | Q1 | Q2 | Q3 | Q4 | Total hours | R&D % |
|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Dr Imogen Falk | 158 | 178 | 178 | 146 | 660 | 40% |
| S02 | Tobias Renner | 238 | 267 | 267 | 218 | 990 | 60% |
| S03 | Priya Venkataraman | 119 | 134 | 134 | 108 | 495 | 30% |
| S04 | Callum Aird | 119 | 134 | 134 | 108 | 495 | 30% |
| S05 | Neve Oduya | 198 | 223 | 223 | 181 | 825 | 50% |
| S06 | Gareth Lindqvist | 277 | 312 | 312 | 254 | 1,155 | 70% |
| S07 | Mirela Costa | 356 | 401 | 401 | 327 | 1,485 | 90% |
| S08 | Anselm Brook | 119 | 134 | 134 | 108 | 495 | 30% |
| S09 | Dr Hannah Whitcombe | 277 | 312 | 312 | 254 | 1,155 | 70% |
| S10 | Rafael Imrie | 119 | 134 | 134 | 108 | 495 | 30% |

### 7.4 Invoice and supplier list

| Supplier | Description | Category | Claimed |
|---|---|---|---:|
| Fernwick Contract Engineering Ltd | Two Rust/Go engineers, 1 Dec 2024 to 30 Sep 2025 | Externally provided workers | £54,400 |
| Basalt Reliability Partners Ltd | Site-reliability contractor, fault-injection estate, 6 Jan to 30 Sep 2025 | Externally provided workers | £32,500 |
| Northmere University, Distributed Systems Laboratory | Mechanised proof, 15 Jun to 12 Sep 2025 (ref TCS-UNI-001) | Contracted-out R&D | £13,100 |
| Pinecrest Components Ltd | Edge-device memory cards, power supplies, cabling (PO 4471) | Consumables | £600 |
| ChaosHarbor Ltd | Fault-injection platform licence, 12 months from 1 Jan 2025 | Software | £11,400 |
| TraceLens Analytics Ltd | Distributed-trace analysis licence | Software | £7,500 |
| Cloud provider (project tag cairn-test) | Multi-region test clusters, compute and egress | Cloud computing | £61,200 |
| Medlake Data Services Ltd | Generated de-identified clinical event corpus licence | Data licences | £21,500 |
| **Total (excluding staff)** | | | **£202,200** |

### 7.5 Director's declaration

Alasdair Thorne, Chief Executive Officer and director of Tideline Clinical Systems Ltd, states that to the best of his knowledge and belief the information in this claim and the additional information form is correct and complete. He confirms that the expenditure was incurred in the accounting period 1 November 2024 to 31 October 2025, relates to research and development carried out in the United Kingdom, and has not been claimed in any other period or under any other scheme.

Signed: Alasdair Thorne
Date: 30 September 2026
