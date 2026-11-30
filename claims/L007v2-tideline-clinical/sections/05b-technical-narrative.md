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
