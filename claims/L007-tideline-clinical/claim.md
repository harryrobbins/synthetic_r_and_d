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

One project: **CAIRN** (Clinical Availability and Inter-site Replicated Node state). CAIRN is a replication and consistency layer that keeps emergency-department triage queues and bed allocations correct across hospital sites when the links between those sites fail, degrade or return after hours of partition. The main field is distributed systems. The work was carried out in the United Kingdom, from the company's offices in Calderwick and from the staff's home offices in England, between 4 November 2024 and 3 October 2025.

### Cost categories

Staff costs of £428,790 are ten employees apportioned to CAIRN from Jira and Tempo time records. Other qualifying expenditure of £202,200 comprises externally provided workers (£86,900), a university subcontract for formal verification (£13,100), test hardware (£600), software licences for fault injection and trace analysis (£18,900) and cloud computing and data licences used for the multi-region test estate (£82,700). Full schedules are in section 06.

### Basis of the claim

Tideline sells a software-as-a-service platform for clinical triage and patient flow to NHS acute trusts. CAIRN addresses a technological problem the platform could not solve with published techniques: keeping a shared, safety-critical state consistent across sites that lose connectivity, without letting two sites commit the same bed or lose a clinical escalation. The advance sought, the uncertainties and the way each was resolved are set out in sections 03 and 05. The claim is made by a company that has claimed in each of the previous three years, so a claim notification form was not required (section 02).

---

## 2. Claim Notification

A claim notification form was not required for this accounting period.

Tideline Clinical Systems Ltd made R&D relief claims in each of its three most recent accounting periods before the period of this claim: the years ended 31 October 2022, 31 October 2023 and 31 October 2024. The company therefore falls within the exemption for claimants who have claimed in the previous three years, and the six-month notification deadline does not apply.

| Accounting period | Claim made | Filed |
|---|---|---|
| 1 Nov 2021 to 31 Oct 2022 | Yes (SME scheme) | 14 June 2023 |
| 1 Nov 2022 to 31 Oct 2023 | Yes (SME scheme) | 29 May 2024 |
| 1 Nov 2023 to 31 Oct 2024 | Yes (SME scheme) | 18 September 2025 |

The company has not changed its accounting reference date. The corporation tax return for the period to 31 October 2025 was filed on 29 September 2026 with the R&D claim included and the additional information form submitted through the Orrin Technical Claims Ltd agent account on 1 October 2026.

This is the first claim for the company under the merged scheme. The previous claims were made under the small and medium-sized enterprise scheme. The change of scheme follows from the period beginning after 1 April 2024 and is not a change in the company's activities.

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

All qualifying expenditure relates to the single project below.

### 3.6 Project

#### Project 1: CAIRN, replicated clinical-state layer for intermittently connected hospital sites

**Main field of science or technology.** Computer science: distributed systems (replication, consistency models, fault tolerance). Within that, the project works on invariant-preserving convergent replication under network partition.

**Baseline.** At 1 November 2024 two families of technique were publicly known. Strongly consistent replicated stores (Raft and Paxos derivatives, and Spanner-style commit-wait systems) preserve invariants such as "a bed is held by one patient" but stop accepting writes at a site that cannot reach a quorum. Convergent replicated data types (state-based and delta-state CRDTs, with causal broadcast) accept writes everywhere and converge, but cannot on their own enforce a global uniqueness or capacity constraint; published work on escrow and bounded counters covers numeric budgets, not exclusive assignment of named resources. Published hybrid logical clocks assume skew of the order of 100 ms to 1 s. We found no published design that kept a clinical triage queue and a named-bed allocation both available during multi-hour partitions and invariant-safe on rejoin, on ward devices with clock skew above 4 s.

**Advance sought.** A replication layer in which each hospital site stays writable through a partition of up to six hours, never allocates one bed to two patients, never loses or down-grades a clinical escalation, and converges within 2 s (median) and 10 s (99th percentile) of the link returning, at 2,000 concurrent patient records across 40 sites, with state growth bounded to 10 MB per site per day. The advance is a transferable design for exclusive-resource allocation over convergent state, with proof of its safety properties.

**Uncertainties.** (1) Whether exclusive allocation of named beds could be made partition-tolerant using pre-allocated reservation ranges while keeping utilisation above 90% of the bed pool; published escrow schemes did not address named, heterogeneous resources. (2) Whether delta-state CRDT metadata could be garbage-collected safely when sites are down for hours and causal stability cannot be established; initial prototypes grew state at 38 MB per site per day. (3) Whether hybrid logical clocks could provide a usable causal ordering with ward-device skew up to ±4.2 s without violating the escalation-monotonicity invariant. (4) Whether anti-entropy reconciliation could meet the 10 s rejoin target on constrained hospital links (2 Mbit/s uplink at some community sites).

**How and when the uncertainties were resolved.** Work ran from 4 November 2024 to 3 October 2025. Uncertainty 1 was resolved on 21 February 2025 by a two-level reservation scheme (site quota ranges with lease-based recall), model-checked in TLA+ (2.1 billion states, no violation) and then run for 400 fault-injection hours with zero double allocations after the fix, against 0.7% of runs before it. Uncertainty 2 was resolved on 27 March 2025 with a causal-stability-free garbage collector using epoch fences, reducing growth to 6.4 MB per site per day. Uncertainty 3 was resolved on 16 May 2025 by bounding clock influence to a skew-tolerant tie-break only. Uncertainty 4 was resolved on 18 July 2025 with Merkle-range anti-entropy; 99th percentile rejoin was 7.8 s at 40 sites.

---

## 4. Company Background

### 4.1 The company

Tideline Clinical Systems Ltd was incorporated on 12 March 2017 and sells a software-as-a-service platform, Tideline Flow, to NHS acute trusts and two private hospital groups. Flow has three modules: emergency-department triage queueing, inpatient bed management and discharge-planning. The company is headquartered in Calderwick and had 37 employees on 31 October 2025, plus a small number of externally provided workers. Turnover for the period was £5,100,000 and trading profit before R&D was £249,000.

### 4.2 Ownership and funding

The company is owned 41% by its founders (Alasdair Thorne and Dr Imogen Falk), 33% by Harbourgate Growth Partners LLP (a minority venture investor holding no board control), 18% by an employee share ownership vehicle and 8% by seven private investors. No shareholder holds more than 50% of the votes and the company is not part of a group. It has no linked or partner enterprises for the purposes of the relief. It has not received grant funding for CAIRN, and no part of the project cost was subsidised.

### 4.3 Customers and the technical context

Tideline Flow is hosted in two UK cloud regions. Every customer site also runs a small on-premises "ward node" (a hardened mini-PC or virtual machine inside the hospital network) that serves ward tablets and wall displays. Until the period of this claim the ward node was a read cache: when the hospital's wide-area link failed, ward staff could view the last known state but could not safely change it. Three customers reported partitions of between 25 minutes and 5 hours during 2024 (link failure, trust network maintenance, and a ransomware containment event at a neighbouring organisation that forced the trust to isolate segments). The company's customers told us that paper fallback during these events created reconciliation errors afterwards.

CAIRN was commissioned internally on 4 November 2024 to turn the ward node into a writable replica that remains safe when disconnected. The rest of the platform (user interface, reporting, integrations with patient administration systems, customer onboarding) was delivered as ordinary product development in the same period and is not part of this claim.

### 4.4 Technical organisation

Engineering is organised in four teams: Platform, Clinical Applications, Integrations and Quality. CAIRN was run by a small cross-team group reporting to the CTO, Dr Imogen Falk. Dr Hannah Whitcombe (Principal Engineer, PhD in distributed computing, previously a research associate at a UK university working on replicated data types) was the technical lead and the competent professional for the project. Rafael Imrie (Principal Engineer) led the storage layer and the garbage-collection work. Anselm Brook and Priya Venkataraman (Senior Software Engineers) worked on the replication protocol and the anti-entropy transport respectively. Tobias Renner (DevOps Engineer) built and operated the multi-region fault-injection estate. Mirela Costa (QA Engineer) owned the invariant checkers and the soak-test regime. Gareth Lindqvist (Product Manager) maintained the requirements and the clinical safety case input, and Callum Aird and Neve Oduya (Software Engineers) implemented components under direction.

### 4.5 Staff and facilities

The R&D group worked in the Calderwick office on a dedicated test floor (eight desks, a rack of twelve edge devices used as ward-node stand-ins, and a managed network switch used to emulate link loss) and remotely. The test estate also used rented cloud capacity in three regions (two UK and one European) to emulate forty sites. All work on source code, models and test data took place in the United Kingdom; the university subcontractor is a UK institution. No overseas contractor was used. The generated clinical event corpus used for load generation was licensed from a UK data provider and contains no identifiable patient data. Real patient data was never loaded into the test estate.

### 4.6 Governance of R&D

Technical decisions on CAIRN were recorded as numbered design notes (TCS-ENG series) and reviewed at a weekly technical forum chaired by Dr Falk. Each forum decision was logged in Jira (project key CAIR) with a link to the design note and test run. Time was recorded daily in Tempo against Jira issues; the Finance Manager reviewed the R&D coding monthly. The Clinical Safety Officer (a registered clinician engaged part-time) reviewed the invariants against the hazard log but did not take part in the technical work and is not included in the claim.

### 4.7 Claims history

The company has claimed R&D relief since the year ended 31 October 2022 (section 2). Earlier projects concerned natural-language triage note classification and a queue-prediction model. They are unrelated to CAIRN and are not continued in this claim.

---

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

---

### 5.6 Chronological work log (continued)

**Phase D: clock skew and escalation monotonicity (31 March to 16 May 2025).**
The lease and epoch machinery still ordered concurrent escalations by hybrid logical clock (HLC) timestamp. On 1 April a fault-injection campaign with clock steps of up to ±4.2 s (calibrated to values logged from three customer ward nodes, TCS-ENG-018) produced 11 anomalies in 1,500 runs in which a lower-priority update was ordered after an escalation and masked it in the displayed queue (TCS-RUN-301 to 318). This breached I2 in the user-visible projection, although the underlying log retained both events.
Ms Costa extended the invariant checker to examine the projection as well as the log (7 April). Dr Whitcombe and Mr Brook then separated what time is used for. Escalation is a join over a priority lattice, which needs no clock; only the display tie-break between equal priorities and the lease expiry need time. The design (TCS-ENG-021, 22 April) therefore removed timestamps from the merge function altogether, kept an HLC for audit and tie-break only, and sized lease safety margins on the measured skew bound plus a configurable step allowance. This was model checked with a clock-step action added to the specification (TCS-TLA-008, 2 May, 1.4 billion states).
A second round of 3,000 injected runs from 5 to 14 May recorded no I2 violation, and on 16 May the dispatcher was demonstrated to hold I1 and I2 under steps of ±8 s, which is 1.9 times the largest skew measured (TCS-RUN-340 to 372).
Exit for U3: 16 May 2025.

**Phase E: anti-entropy on constrained links (19 May to 18 July 2025).**
With correctness established, the open question was I3 on slow links. The first transport (full state exchange on reconnect) took 41 s to converge at the 2 Mbit/s community-site profile after a six-hour partition (TCS-RUN-401, 21 May). Delta shipping alone was 19 s (TCS-RUN-409, 28 May) because the epoch fence from Phase C forced state transfer for some peers.
Ms Venkataraman evaluated three approaches: delta-interval acknowledgement, Bloom-filter set reconciliation and Merkle-range anti-entropy over the sorted resource-key space. Bloom reconciliation had false-positive behaviour that left occasional divergences for a further round (TCS-RUN-423, 12 June, 4% of runs needed a second round). Merkle ranges with 64-way fan-out and range hashes cached per epoch converged in a single exchange.
The first Merkle implementation was slow on a 12-device rig because rehashing dominated; Mr Imrie introduced incremental range hashing updated on write (TCS-ENG-026, 26 June). At 40 simulated sites, 2,000 patient records and the 2 Mbit/s profile the median convergence was 1.6 s and the 99th percentile 7.8 s (TCS-RUN-455 to 497, 14 to 18 July). A 168-hour soak with random partitions of 0.5 to 6 hours recorded no invariant violations.
Exit for U4: 18 July 2025.

**Phase F: integration soak, scale and boundary tests (21 July to 3 October 2025).**
The final phase tested the combined system and the residual question of whether the four mechanisms interacted. The interaction risk was real: epoch fences (Phase C) and leases (Phase B) both depend on a notion of site connectedness, and an earlier implementation had them read different sources. A combined model was checked on 5 August (TCS-TLA-011, 3.3 billion states on three sites, six beds, one sub-lease) and found one deadlock in which a recall was permanently blocked behind a fence (counter-example length 37). Mr Brook corrected the dependency on 12 August; the re-run was clean.
Four scale tests followed: 2,000 patient records on 40 sites (TCS-RUN-510, 25 August); site churn with 20% of sites restarted at random (TCS-RUN-522); a network-wide partition into five islands; and a 30-day soak (31 August to 30 September, TCS-RUN-530 to 580) in which 4,800 partitions of up to six hours were injected. Results: zero I1 or I2 violations; median write latency 38 ms and 99th percentile 121 ms at the ward node; state growth 6.1 MB per site per day at the steady load; median convergence 1.7 s and 99th percentile 8.2 s.
The university subcontractor (Northmere University, Distributed Systems Laboratory) independently re-derived the safety argument of the lease protocol in a mechanised proof between 15 June and 12 September 2025 (TCS-UNI-001). The report on 12 September confirmed the safety property with one added assumption (monotonic epoch persistence across restarts), which was added to the ward-node service on 19 September.
R&D ended on 3 October 2025, when the protocol specification, proofs and the reference implementation were frozen and passed to the product team for integration into Tideline Flow (TCS-ENG-031, release note).

### 5.7 Experimental and analytical methods

The main methods were: (a) formal specification and exhaustive model checking in TLA+ with the TLC checker, with configurations sized by the number of sites, beds and in-flight leases; (b) Jepsen-style randomised fault injection with a bespoke history checker for I1 to I3; (c) discrete-event simulation of bed demand from anonymised arrival aggregates, to quantify utilisation; (d) benchmarking of write latency and convergence on twelve physical edge devices and up to forty virtual sites; (e) a mechanised proof by the university subcontractor. Each design decision depended on results from at least one of (a) to (d).

### 5.8 Dead ends and failed approaches

Four approaches did not work and produced knowledge used in the final design: static partitioning of the bed pool (utilisation 69%); first-writer-wins by timestamp (0.7% double allocation); bounded history garbage collection (violated I2); and Bloom-filter reconciliation (4% of runs needed extra rounds). These were run as experiments with recorded results and are part of the evidence.

### 5.9 Outcome and boundaries

The project achieved each of its targets: I1 and I2 held in every injected run after the Phase B and D fixes; metadata growth fell from 38 to 6.1 MB per site per day; 99th percentile convergence was 8.2 s; write latency was 121 ms at the 99th percentile. The remaining work (clinical safety case, customer rollout, onboarding, and monitoring dashboards) is ordinary product delivery and has been excluded from the claim.

**Start.** 4 November 2024, when the literature review began and the first scientific question (could exclusive allocation be partition-tolerant) was framed. Earlier requirements gathering with customers in the summer of 2024 is excluded.
**End.** 3 October 2025, when the design was frozen and handed over. Integration testing within the product, penetration testing, accessibility review, load testing for customer tenancy, and rollout planning after that date are excluded.

### 5.10 Work excluded from the claim

The following were carried out in the same period and are not claimed: the Tideline Flow user interface refresh; the new HL7 FHIR integration with two patient administration systems; the customer-facing reporting module; SOC 2 audit evidence preparation; and routine production incident response for the existing platform. Staff apportionments in section 6 are on CAIRN only.

### 5.11 Competent professional statement

The competent professional for CAIRN was Dr Hannah Whitcombe, Principal Engineer. She holds a PhD in distributed computing, has published on replicated data types in peer-reviewed venues, and has eleven years' experience of designing replicated stores. Dr Imogen Falk, Chief Technology Officer, reviewed and endorsed the technical content. Each is suitably qualified and experienced in the field; each has a track record in replicated and fault-tolerant systems; and each was aware, through the review of literature in Phase A, of the state of overall knowledge and capability at the start of the project. In Dr Whitcombe's judgement, and ours, a competent professional working in the field could not have readily deduced from public sources a design meeting I1 to I3 together on the target hardware, and the uncertainties described above were not resolvable without the experimental programme that was carried out.

### 5.12 Evidence available

Design notes TCS-ENG-001 to 031; TLA+ specifications TCS-TLA-001 to 011 with model-checker logs; run records TCS-RUN-003 to 580 with seeds and parameters; Jira project CAIR; Tempo exports; the university proof report TCS-UNI-001. The evidence index is in section 7.

---

## 6. Costs

### 6.1 Basis of preparation

Costs are for the accounting period 1 November 2024 to 31 October 2025 and are taken from the payroll records, accounts payable ledger and the Tempo time export for the period. They relate to CAIRN only. Staff and other costs have been checked by the Finance Manager and reviewed by Orrin Technical Claims Ltd. The scheme is the merged R&D expenditure credit scheme and the company does not claim as a contractor to another person.

### 6.2 Staff costs

Staff costs comprise gross salary, employer secondary Class 1 national insurance and employer pension contributions. Salary is the amount paid in the period for the employee's full-time-equivalent employment, and the same employees are shown in the evidence appendix. Each employee recorded time daily in Tempo against Jira issues. Issues in project key CAIR, and issues under that key only, were treated as R&D time. The percentage is the proportion of recorded hours in the period charged to CAIR issues over total recorded working hours (annualised on 1,650 hours).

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

Roles. The CTO set technical direction, chaired the weekly forum and reviewed each design note. The DevOps Engineer built and ran the fault-injection estate. The Product Manager maintained the CAIRN requirement set and the invariant definitions (I1 to I3), and wrote the acceptance criteria for each experiment. The QA Engineer built the history checker and ran the soak tests. The remaining engineers designed and implemented the protocol and storage.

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

**Externally provided workers (£86,900).** Two individuals supplied through Fernwick Contract Engineering Ltd (Rust and Go engineers working under the direction of Mr Imrie and Mr Brook; £54,400) and one site-reliability contractor supplied through Basalt Reliability Partners Ltd (fault-injection estate; £32,500). The amounts are the qualifying proportion of the invoices after the 65% restriction, for work done in the United Kingdom, and relate to hours charged to CAIR issues.

**Contracted-out R&D (£13,100).** Northmere University, Distributed Systems Laboratory: mechanised proof of the lease protocol and epoch-fence safety (TCS-UNI-001). The work was commissioned and directed by Tideline, the university is unconnected to the company, and the amount is the qualifying proportion.

**Consumables (£600).** Memory cards, power supplies and cabling for the twelve physical edge devices used as ward-node stand-ins.

**Software (£18,900).** Licences used directly for the experiments: ChaosHarbor fault-injection platform (£11,400, a twelve-month licence from 1 January 2025) and TraceLens distributed-trace analysis (£7,500, ninety-seat-hours tier). Both were bought for the project and are not used by the production platform.

**Data licences and cloud computing (£82,700).** Multi-region test clusters (compute and network egress for the fault-injection estate, £61,200) and a licence for a generated de-identified clinical event corpus used to generate load (£21,500). Production hosting is excluded. The cloud spend is the qualifying proportion of the test-account billing, using the project tag (project=cairn-test).

### 6.4 Evidence of apportionment

Section 7.3 contains the extract of the Tempo export. Recorded CAIR hours for the period were: S01 660; S02 990; S03 495; S04 495; S05 825; S06 1,155; S07 1,485; S08 495; S09 1,155; S10 495. Each is the percentage claimed applied to 1,650 working hours.

### 6.5 Scheme, R&D intensity and relief

The claim is made under the merged scheme. The expenditure credit is 20% of qualifying expenditure.

| Item | Figure |
|---|---:|
| Qualifying expenditure | £630,990 |
| Expenditure credit at 20% | £126,198 |
| Corporation tax on the credit at 25% | £31,550 |
| Net benefit | £94,648 |

The credit is set against the company's corporation tax liability for the period, with any excess paid in cash.

R&D intensity as stated is 13.0%: qualifying expenditure of £630,990 divided by total relevant expenditure of £4,851,000. The intensity test is relevant only to the enhanced intensive support scheme; the company does not claim under that scheme and the figure is provided for completeness. Turnover is £5,100,000 and trading profit before R&D is £249,000.

### 6.6 Consistency

All figures in this section agree to section 3. No cost is claimed more than once, and costs claimed in earlier periods have not been included.

---

## 7. Appendices

### 7.1 Competent professional curricula vitae

**Dr Hannah Whitcombe, Principal Engineer (S09).** PhD in computer science (distributed computing), University of Northmere, 2013, thesis on convergent replication under partial failure. Research associate in the Distributed Systems Laboratory, Northmere University, 2013 to 2016, working on delta-state replicated data types; three peer-reviewed papers on replicated data types and anti-entropy. Senior engineer, a UK telecommunications-network vendor, 2016 to 2020 (replicated configuration store for carrier-grade equipment). Joined Tideline in March 2020. Technical lead of CAIRN. Eleven years' experience in replicated systems.

**Dr Imogen Falk, Chief Technology Officer and co-founder (S01).** PhD in computer science (formal methods for safety-critical software), 2010. Eighteen years' experience in health informatics systems and distributed architectures; previously principal architect at a UK health-software supplier. Chairs the technical forum, reviews design notes and approves release of research results to the product team.

**Rafael Imrie, Principal Engineer (S10).** MEng, thirteen years' experience in storage engines and embedded databases. Led the storage and garbage-collection workstream.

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

Tempo export, hours charged to Jira project CAIR, by quarter of the accounting period (Q1 November to January, Q2 February to April, Q3 May to July, Q4 August to October).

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

I, Alasdair Thorne, Chief Executive Officer and director of Tideline Clinical Systems Ltd, declare that the information in this claim and the additional information form is, to the best of my knowledge and belief, correct and complete. The expenditure claimed was incurred in the accounting period 1 November 2024 to 31 October 2025, relates to research and development carried out in the United Kingdom, and has not been claimed in any other period or under any other scheme.

Signed: Alasdair Thorne
Date: 30 September 2026
