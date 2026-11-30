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

The claim covers one project, **CAIRN** (Clinical Availability and Inter-site Replicated Node state). CAIRN is a replication and consistency layer. It keeps emergency-department triage queues and bed allocations correct across hospital sites when the links between those sites fail, degrade, or come back after hours of partition. The main field is distributed systems. The work took place in the United Kingdom, partly at the company's Calderwick offices and partly in staff home offices in England, between 4 November 2024 and 3 October 2025.

### Cost categories

Staff costs of £428,790 are for ten employees whose time on CAIRN was apportioned from Jira and Tempo time records. The remaining £202,200 of other qualifying expenditure is made up of externally provided workers (£86,900), a university subcontract for formal verification (£13,100), test hardware (£600), software licences for fault injection and trace analysis (£18,900), and cloud computing and data licences for the multi-region test estate (£82,700). Section 06 gives the full schedules.

### Basis of the claim

Tideline sells a software-as-a-service platform for clinical triage and patient flow to NHS acute trusts. CAIRN tackles a technological problem that the platform could not solve with published techniques: keeping a shared, safety-critical state consistent across sites that lose connectivity, without letting two sites commit the same bed or lose a clinical escalation. Sections 03 and 05 set out the advance sought, the uncertainties, and how each was resolved. The company has made a claim in each of the previous three years, so a claim notification form was not required (section 02).

---

## 2. Claim Notification

No claim notification form was needed for this accounting period.

Tideline Clinical Systems Ltd claimed R&D relief in each of the three accounting periods before this one, the years ending 31 October 2022, 31 October 2023 and 31 October 2024. That places it within the exemption for claimants who have claimed in the previous three years, so the six-month notification deadline does not apply.

| Accounting period | Claim made | Filed |
|---|---|---|
| 1 Nov 2021 to 31 Oct 2022 | Yes (SME scheme) | 14 June 2023 |
| 1 Nov 2022 to 31 Oct 2023 | Yes (SME scheme) | 29 May 2024 |
| 1 Nov 2023 to 31 Oct 2024 | Yes (SME scheme) | 18 September 2025 |

The company has not changed its accounting reference date. The corporation tax return for the period to 31 October 2025 was filed on 29 September 2026 with the R&D claim included. The additional information form was submitted through the Orrin Technical Claims Ltd agent account on 1 October 2026.

This is the company's first claim under the merged scheme; earlier claims were made under the small and medium-sized enterprise scheme. The switch follows from the period beginning after 1 April 2024. It does not reflect any change in what the company does.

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

**Main field of science or technology.** Computer science, specifically distributed systems (replication, consistency models and fault tolerance). Within that area, the project addresses invariant-preserving convergent replication under network partition.

**Baseline.** As at 1 November 2024 there were two publicly known families of technique. Strongly consistent replicated stores (Raft and Paxos derivatives, plus Spanner-style commit-wait systems) keep invariants such as "a bed is held by one patient", but they halt writes at any site that cannot reach a quorum. Convergent replicated data types (state-based and delta-state CRDTs, with causal broadcast) accept writes everywhere and converge, yet cannot by themselves enforce a global uniqueness or capacity limit. Published work on escrow and bounded counters addresses numeric budgets, not the exclusive assignment of named resources. Published hybrid logical clocks assume skew on the order of 100 ms to 1 s. We found no published design that kept a clinical triage queue and a named-bed allocation both available through multi-hour partitions, and invariant-safe on rejoin, on ward devices with clock skew above 4 s.

**Advance sought.** The company sought a replication layer in which every hospital site stays writable through a partition lasting up to six hours. It must never allocate one bed to two patients, never lose or downgrade a clinical escalation, and converge within 2 s (median) and 10 s (99th percentile) of a link returning. It must do this for 2,000 concurrent patient records across 40 sites, with state growth capped at 10 MB per site per day. The advance is a transferable design for exclusive-resource allocation over convergent state, together with a proof of its safety properties.

**Uncertainties.** (1) Whether exclusive allocation of named beds could be made tolerant of partitions by using pre-allocated reservation ranges, while keeping utilisation above 90% of the bed pool. Published escrow schemes did not cover named, heterogeneous resources. (2) Whether delta-state CRDT metadata could be garbage-collected safely when sites are down for hours and causal stability cannot be established. Initial prototypes grew state at 38 MB per site per day. (3) Whether hybrid logical clocks could give a usable causal ordering with ward-device skew of up to ±4.2 s without breaking the escalation-monotonicity invariant. (4) Whether anti-entropy reconciliation could meet the 10 s rejoin target on constrained hospital links, such as the 2 Mbit/s uplinks at some community sites.

**How and when the uncertainties were resolved.** Work ran from 4 November 2024 to 3 October 2025. Uncertainty 1 was settled on 21 February 2025 with a two-level reservation scheme (site quota ranges with lease-based recall). It was model-checked in TLA+ (2.1 billion states, no violation) and then run for 400 fault-injection hours, which recorded zero double allocations after the fix, compared with 0.7% of runs before it. Uncertainty 2 was settled on 27 March 2025 with a garbage collector that needs no causal-stability proof, using epoch fences; growth fell to 6.4 MB per site per day. Uncertainty 3 was settled on 16 May 2025 by limiting clock influence to a skew-tolerant tie-break only. Uncertainty 4 was settled on 18 July 2025 with Merkle-range anti-entropy; 99th percentile rejoin was 7.8 s at 40 sites.

---

## 4. Company Background

### 4.1 The company

Tideline Clinical Systems Ltd was incorporated on 12 March 2017. It sells a software-as-a-service platform, Tideline Flow, to NHS acute trusts and to two private hospital groups. Flow has three modules: emergency-department triage queueing, inpatient bed management, and discharge planning. The company is based in Calderwick and had 37 employees on 31 October 2025, along with a small number of externally provided workers. Turnover for the period was £5,100,000, and trading profit before R&D was £249,000.

### 4.2 Ownership and funding

The founders (Alasdair Thorne and Dr Imogen Falk) own 41% of the company. Harbourgate Growth Partners LLP, a minority venture investor with no board control, holds 33%. An employee share ownership vehicle holds 18%, and seven private investors hold 8%. No shareholder has more than 50% of the votes, and the company is not part of a group. It has no linked or partner enterprises for the purposes of the relief. CAIRN received no grant funding, and no part of its cost was subsidised.

### 4.3 Customers and the technical context

Tideline Flow runs in two UK cloud regions. At every customer site, a small on-premises "ward node" (a hardened mini-PC or virtual machine inside the hospital network) serves ward tablets and wall displays. Until the period of this claim, the ward node acted only as a read cache. When the hospital's wide-area link failed, ward staff could view the last known state but could not safely change it. Three customers reported partitions lasting between 25 minutes and 5 hours during 2024. The causes were link failure, trust network maintenance, and a ransomware containment event at a neighbouring organisation that forced the trust to isolate network segments. Customers told us that paper fallback during these events led to reconciliation errors afterwards.

CAIRN was commissioned internally on 4 November 2024 to turn the ward node into a writable replica that stays safe when disconnected. The rest of the platform, including the user interface, reporting, integrations with patient administration systems, and customer onboarding, was delivered as ordinary product development in the same period and does not form part of this claim.

### 4.4 Technical organisation

Engineering is split into four teams: Platform, Clinical Applications, Integrations and Quality. A small cross-team group reporting to the CTO, Dr Imogen Falk, ran CAIRN. Dr Hannah Whitcombe (Principal Engineer, PhD in distributed computing, formerly a research associate at a UK university working on replicated data types) was the technical lead and the competent professional for the project. Rafael Imrie (Principal Engineer) led the storage layer and the garbage-collection work. Anselm Brook and Priya Venkataraman (Senior Software Engineers) worked on the replication protocol and the anti-entropy transport respectively. Tobias Renner (DevOps Engineer) built and operated the multi-region fault-injection estate. Mirela Costa (QA Engineer) owned the invariant checkers and the soak-test regime. Gareth Lindqvist (Product Manager) maintained the requirements and the clinical safety case input. Callum Aird and Neve Oduya (Software Engineers) implemented components under direction.

### 4.5 Staff and facilities

The R&D group worked from the Calderwick office, on a dedicated test floor with eight desks, a rack of twelve edge devices used as ward-node stand-ins, and a managed network switch that emulated link loss, and also worked remotely. The test estate used rented cloud capacity in three regions (two UK and one European) to emulate forty sites. All work on source code, models and test data took place in the United Kingdom, and the university subcontractor is a UK institution. No overseas contractor was used. The generated clinical event corpus used for load generation was licensed from a UK data provider and contains no identifiable patient data. Real patient data was never loaded into the test estate.

### 4.6 Governance of R&D

Technical decisions on CAIRN were recorded as numbered design notes (TCS-ENG series) and reviewed at a weekly technical forum chaired by Dr Falk. Each forum decision was logged in Jira (project key CAIR), with a link to the design note and test run. Time was recorded daily in Tempo against Jira issues, and the Finance Manager reviewed the R&D coding monthly. The Clinical Safety Officer, a registered clinician engaged part-time, reviewed the invariants against the hazard log. That officer did not take part in the technical work and is not included in the claim.

### 4.7 Claims history

The company has claimed R&D relief since the year ended 31 October 2022 (section 2). Its earlier projects covered natural-language triage note classification and a queue-prediction model. Those projects are unrelated to CAIRN and are not continued in this claim.

---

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

---

### 5.6 Chronological work log (continued)

**Phase D: clock skew and escalation monotonicity (31 March to 16 May 2025).**
The lease and epoch machinery still ordered concurrent escalations by hybrid logical clock (HLC) timestamp. On 1 April a fault-injection campaign with clock steps of up to ±4.2 s (calibrated to values logged from three customer ward nodes, TCS-ENG-018) produced 11 anomalies in 1,500 runs. In these, a lower-priority update was ordered after an escalation and hid it in the displayed queue (TCS-RUN-301 to 318). This breached I2 in the user-visible projection, even though the underlying log kept both events.
Ms Costa extended the invariant checker to examine the projection as well as the log (7 April). Dr Whitcombe and Mr Brook then separated out what time was actually needed for. Escalation is a join over a priority lattice and needs no clock. Only the display tie-break between equal priorities, and lease expiry, need time. The design (TCS-ENG-021, 22 April) therefore removed timestamps from the merge function altogether. It kept an HLC for audit and tie-break only, and sized lease safety margins on the measured skew bound plus a configurable step allowance. This was model-checked with a clock-step action added to the specification (TCS-TLA-008, 2 May, 1.4 billion states).
A second round of 3,000 injected runs from 5 to 14 May recorded no I2 violation. On 16 May the dispatcher was shown to hold I1 and I2 under steps of ±8 s, which is 1.9 times the largest skew measured (TCS-RUN-340 to 372).
Exit for U3: 16 May 2025.

**Phase E: anti-entropy on constrained links (19 May to 18 July 2025).**
With correctness established, the open question was I3 on slow links. The first transport, a full state exchange on reconnect, took 41 s to converge on the 2 Mbit/s community-site profile after a six-hour partition (TCS-RUN-401, 21 May). Shipping deltas alone took 19 s (TCS-RUN-409, 28 May), because the epoch fence from Phase C forced state transfer for some peers.
Ms Venkataraman evaluated three approaches: delta-interval acknowledgement, Bloom-filter set reconciliation, and Merkle-range anti-entropy over the sorted resource-key space. Bloom reconciliation had false-positive behaviour that left occasional divergences for a further round (TCS-RUN-423, 12 June; 4% of runs needed a second round). Merkle ranges with 64-way fan-out and range hashes cached per epoch converged in a single exchange.
The first Merkle implementation was slow on a 12-device rig, because rehashing dominated. Mr Imrie introduced incremental range hashing, updated on write (TCS-ENG-026, 26 June). At 40 simulated sites, with 2,000 patient records on the 2 Mbit/s profile, median convergence was 1.6 s and 99th percentile 7.8 s (TCS-RUN-455 to 497, 14 to 18 July). A 168-hour soak with random partitions of 0.5 to 6 hours recorded no invariant violations.
Exit for U4: 18 July 2025.

**Phase F: integration soak, scale and boundary tests (21 July to 3 October 2025).**
The final phase tested the combined system and the remaining question of whether the four mechanisms interacted. The interaction risk was real. Epoch fences (Phase C) and leases (Phase B) both depend on a notion of site connectedness, and an earlier implementation had them reading from different sources. A combined model checked on 5 August (TCS-TLA-011, 3.3 billion states on three sites, six beds and one sub-lease) found a deadlock in which a recall was blocked permanently behind a fence (counter-example length 37). Mr Brook corrected the dependency on 12 August, and the re-run was clean.
Four scale tests followed: 2,000 patient records on 40 sites (TCS-RUN-510, 25 August); site churn, with 20% of sites restarted at random (TCS-RUN-522); a network-wide partition into five islands; and a 30-day soak (31 August to 30 September, TCS-RUN-530 to 580) in which 4,800 partitions of up to six hours were injected. Results: zero I1 or I2 violations; median ward-node write latency 38 ms and 99th percentile 121 ms; state growth 6.1 MB per site per day at steady load; median convergence 1.7 s and 99th percentile 8.2 s.
The university subcontractor (Northmere University, Distributed Systems Laboratory) independently re-derived the safety argument of the lease protocol as a mechanised proof, between 15 June and 12 September 2025 (TCS-UNI-001). The report of 12 September confirmed the safety property, with one added assumption (monotonic epoch persistence across restarts). That assumption was added to the ward-node service on 19 September.
R&D ended on 3 October 2025, when the protocol specification, proofs and reference implementation were frozen and handed to the product team for integration into Tideline Flow (TCS-ENG-031, release note).

### 5.7 Experimental and analytical methods

The main methods were: (a) formal specification and exhaustive model checking in TLA+ with the TLC checker, with configurations sized by the number of sites, beds and in-flight leases; (b) Jepsen-style randomised fault injection with a bespoke history checker for I1 to I3; (c) discrete-event simulation of bed demand from anonymised arrival aggregates, to quantify utilisation; (d) benchmarking of write latency and convergence on twelve physical edge devices and up to forty virtual sites; and (e) a mechanised proof by the university subcontractor. Each design decision depended on results from at least one of (a) to (d).

### 5.8 Dead ends and failed approaches

Four approaches failed, and the knowledge they produced fed into the final design: static partitioning of the bed pool (utilisation 69%); first-writer-wins by timestamp (0.7% double allocation); bounded history garbage collection (violated I2); and Bloom-filter reconciliation (4% of runs needed extra rounds). We ran each as an experiment with recorded results, and they form part of the evidence.

### 5.9 Outcome and boundaries

The project met each of its targets. I1 and I2 held in every injected run after the Phase B and D fixes. Metadata growth fell from 38 to 6.1 MB per site per day. 99th percentile convergence was 8.2 s, and 99th percentile write latency was 121 ms. The remaining work (the clinical safety case, customer rollout, onboarding and monitoring dashboards) is ordinary product delivery and has been excluded from the claim.

**Start.** 4 November 2024, when the literature review began and the first scientific question (whether exclusive allocation could be partition-tolerant) was framed. Requirements gathering with customers in summer 2024 is excluded.
**End.** 3 October 2025, when the design was frozen and handed over. Integration testing within the product, penetration testing, accessibility review, load testing for customer tenancy, and rollout planning after that date are excluded.

### 5.10 Work excluded from the claim

The following work was carried out in the same period and is not claimed: the Tideline Flow user interface refresh; the new HL7 FHIR integration with two patient administration systems; the customer-facing reporting module; SOC 2 audit evidence preparation; and routine production incident response for the existing platform. Staff apportionments in section 6 relate to CAIRN only.

### 5.11 Competent professional statement

The competent professional for CAIRN was Dr Hannah Whitcombe, Principal Engineer. She holds a PhD in distributed computing, has published on replicated data types in peer-reviewed venues, and has eleven years' experience designing replicated stores. Dr Imogen Falk, Chief Technology Officer, reviewed and endorsed the technical content. Each is suitably qualified and experienced in the field, has a track record in replicated and fault-tolerant systems, and was aware, through the Phase A literature review, of the state of overall knowledge and capability at the start of the project. In Dr Whitcombe's judgement, and ours, a competent professional working in the field could not have readily deduced from public sources a design meeting I1 to I3 together on the target hardware. The uncertainties described above could not have been resolved without the experimental programme that was carried out.

### 5.12 Evidence available

Design notes TCS-ENG-001 to 031; TLA+ specifications TCS-TLA-001 to 011 with model-checker logs; run records TCS-RUN-003 to 580 with seeds and parameters; Jira project CAIR; Tempo exports; and the university proof report TCS-UNI-001. The evidence index is in section 7.

---

## 6. Costs

### 6.1 Basis of preparation

Costs cover the accounting period 1 November 2024 to 31 October 2025. They are taken from payroll records, the accounts payable ledger and the Tempo time export for that period, and relate to CAIRN only. The Finance Manager checked the staff and other costs, and Orrin Technical Claims Ltd reviewed them. The claim is made under the merged R&D expenditure credit scheme, and the company does not claim as a contractor to another person.

### 6.2 Staff costs

Staff costs comprise gross salary, employer secondary Class 1 national insurance, and employer pension contributions. Salary is the amount paid in the period for each employee's full-time-equivalent employment, and the same employees appear in the evidence appendix. Each employee recorded time daily in Tempo against Jira issues. Only issues in project key CAIR counted as R&D time. The percentage is the share of recorded hours in the period charged to CAIR issues, out of total recorded working hours (annualised on 1,650 hours).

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

**Externally provided workers (£86,900).** Two individuals were supplied through Fernwick Contract Engineering Ltd (Rust and Go engineers working under the direction of Mr Imrie and Mr Brook; £54,400). One site-reliability contractor was supplied through Basalt Reliability Partners Ltd (fault-injection estate; £32,500). The amounts are the qualifying proportion of the invoices after the 65% restriction, for work done in the United Kingdom, and relate to hours charged to CAIR issues.

**Contracted-out R&D (£13,100).** Northmere University, Distributed Systems Laboratory: mechanised proof of the lease protocol and epoch-fence safety (TCS-UNI-001). Tideline commissioned and directed the work. The university is unconnected to the company, and the amount is the qualifying proportion.

**Consumables (£600).** Memory cards, power supplies and cabling for the twelve physical edge devices used as ward-node stand-ins.

**Software (£18,900).** Licences used directly for the experiments: the ChaosHarbor fault-injection platform (£11,400, a twelve-month licence from 1 January 2025) and TraceLens distributed-trace analysis (£7,500, ninety-seat-hours tier). Both were bought for the project and are not used by the production platform.

**Data licences and cloud computing (£82,700).** Multi-region test clusters (compute and network egress for the fault-injection estate, £61,200), and a licence for a generated de-identified clinical event corpus used to generate load (£21,500). Production hosting is excluded. The cloud spend is the qualifying proportion of test-account billing, identified by the project tag (project=cairn-test).

### 6.4 Evidence of apportionment

Section 7.3 contains the Tempo export extract. Recorded CAIR hours for the period were: S01 660; S02 990; S03 495; S04 495; S05 825; S06 1,155; S07 1,485; S08 495; S09 1,155; S10 495. Each is the claimed percentage applied to 1,650 working hours.

### 6.5 Scheme, R&D intensity and relief

The claim is made under the merged scheme, and the expenditure credit is 20% of qualifying expenditure.

| Item | Figure |
|---|---:|
| Qualifying expenditure | £630,990 |
| Expenditure credit at 20% | £126,198 |
| Corporation tax on the credit at 25% | £31,550 |
| Net benefit | £94,648 |

The credit is set against the company's corporation tax liability for the period, with any excess paid in cash.

R&D intensity as stated is 13.0%: qualifying expenditure of £630,990 divided by total relevant expenditure of £4,851,000. The intensity test applies only to the enhanced intensive support scheme. The company does not claim under that scheme, and the figure is given for completeness. Turnover is £5,100,000 and trading profit before R&D is £249,000.

### 6.6 Consistency

Every figure in this section agrees with section 3. No cost is claimed more than once, and costs claimed in earlier periods are not included.

---

## 7. Appendices

### 7.1 Competent professional curricula vitae

**Dr Hannah Whitcombe, Principal Engineer (S09).** PhD in computer science (distributed computing), University of Northmere, 2013, with a thesis on convergent replication under partial failure. Research associate in the Distributed Systems Laboratory at Northmere University from 2013 to 2016, working on delta-state replicated data types; author of three peer-reviewed papers on replicated data types and anti-entropy. Senior engineer at a UK telecommunications-network vendor from 2016 to 2020, building a replicated configuration store for carrier-grade equipment. Joined Tideline in March 2020. Technical lead of CAIRN. Eleven years' experience in replicated systems.

**Dr Imogen Falk, Chief Technology Officer and co-founder (S01).** PhD in computer science (formal methods for safety-critical software), 2010. Eighteen years' experience in health informatics systems and distributed architectures, previously principal architect at a UK health-software supplier. Chairs the technical forum, reviews design notes, and approves release of research results to the product team.

**Rafael Imrie, Principal Engineer (S10).** MEng, with thirteen years' experience in storage engines and embedded databases. Led the storage and garbage-collection workstream.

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

The Tempo export below shows hours charged to Jira project CAIR, by quarter of the accounting period (Q1 November to January, Q2 February to April, Q3 May to July, Q4 August to October).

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

I, Alasdair Thorne, Chief Executive Officer and director of Tideline Clinical Systems Ltd, confirm that to the best of my knowledge and belief the information in this claim and the additional information form is correct and complete. The expenditure claimed was incurred in the accounting period 1 November 2024 to 31 October 2025, relates to research and development carried out in the United Kingdom, and has not been claimed in any other period or under any other scheme.

Signed: Alasdair Thorne
Date: 30 September 2026
