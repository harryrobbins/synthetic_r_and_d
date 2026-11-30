### 5.8 Externally provided workers

Brindlemoor Technical Resourcing Ltd (staff provider, PAYE reference 999/ZZ71204) supplied the company with four individuals under a staff-supply agreement (TLV-EPW-01). Each one worked under the day-to-day direction and control of a named principal engineer, inside the company's work-management system and review process, using the company's tooling and repositories. None had a separate project scope or deliverables of their own. Each was UK-based and paid through the provider's UK payroll. Their time was recorded against CONCORD tickets and certified weekly by the supervising principal engineer (TLV-EPW-02 to TLV-EPW-05).

| Ref | Worker | Role | Engagement | Amount claimed |
|---|---|---|---|---:|
| E01 | Callum Ferreday | Contract MPC protocol engineer | 15 January 2024 to 31 July 2024 | £68,400 |
| E02 | Isolde Marchetti | Contract applied cryptographer | 4 March 2024 to 25 October 2024 | £61,200 |
| E03 | Gethin Oakshott | Contract enclave and firmware engineer | 3 June 2024 to 22 November 2024 | £48,300 |
| E04 | Marit Solheim | Contract performance engineer | 2 September 2024 to 13 December 2024 | £38,000 |
| | **Total externally provided workers** | | | **£215,900** |


What each did, by experiment.

**E01, Callum Ferreday, contract MPC protocol engineer, 15 January to 31 July 2024. Supervisor: Dr Zofia Brankovic.**
- Built the three-node multi-party harness and the generic MPC baseline in two frameworks (E-01).
- Implemented the circuit optimisations: fixed-point distance approximation, taking the gate count from 4,900 to 3,100 and the runtime from 63 to 41 min.
- Implemented the secret-shared bucket-assignment stage for E-04, E-05 and E-06, including the secret-shared threshold comparison for refinement decisions.
- Ran the parameter-search rounds in E-06 on rented GPU instances.
- Outputs: TLV-BM-001, TLV-BM-002, TLV-BM-003, TLV-BM-004, TLV-BM-005 (co-author).

**E02, Isolde Marchetti, contract applied cryptographer, 4 March to 25 October 2024. Supervisor: Dr Zofia Brankovic.**
- Built the formal leakage model for the pruning and padding trade-off (TLV-DES-004), used to choose the design for E-05 and E-06.
- Specified the padded-improvement-count output added to the leakage specification after E-11 (TLV-DES-006).
- Designed the dummy-record authentication tag used in E-13 and carried out the batched MAC-check analysis.
- Drafted the simulation-based security argument with Dr Brankovic, who finalised it as TLV-DES-008 on 12 November.
- Left the project on 25 October, before the close of E-13 and the independent review.

**E03, Gethin Oakshott, contract enclave and firmware engineer, 3 June to 22 November 2024. Supervisor: Dr Elias Thorne.**
- Built the enclave deployment and remote-attestation pipeline used from E-07 onward.
- Implemented the Path-ORAM wrapper (E-08) and the oblivious sorting-network passes and batched compare-and-swap (E-09).
- Implemented the data-independent and adaptive-batch schedules (E-10, E-11).
- Wrote the controlled-channel attack harness for TLV-ATK-004.
- Rewrote the dummy-shipment generator to constant-time behaviour after the review finding (November) and supported the repeat review (TLV-REV-002).

**E04, Marit Solheim, contract performance engineer, 2 September to 13 December 2024. Supervisor: Dr Elias Thorne.**
- Profiled the oblivious solver and removed hot spots in E-11 (contributing to the 3.9x result).
- Vectorised the MAC-check path in E-13.
- Ran the integrated benchmark matrix (E-14) and produced TLV-BM-011 and TLV-BM-012.
- Tuned the confidential VM cluster configuration for the eight-party runs.

Experiment coverage: E-01 (E01), E-04 to E-06 (E01, E02), E-07 to E-11 (E03, and E04 from September), E-12 and E-13 (E02, E03, E04), E-14 (E03, E04). The workers' time is not included in the staff schedule. Their cost sits in the externally provided workers category, section 6.

### 5.9 Outcomes

The advance was achieved.
- Runtime fell from over 60 hours, extrapolated, to under 20 min for 8 carriers at 5,000 shipments each.
- Leakage stayed inside the stated bound.
- Active security came in at 1.7x.
- Plan quality stayed within 5%.

Negative results were also recorded. Fixed-grid bucketing cannot meet leakage and pruning together on realistic lane distributions (E-04, E-05). Generic ORAM is about two orders of magnitude too slow for this solver (E-08). Cut-and-choose is a poor fit for padded dummy records (E-12).

### 5.10 Boundaries

Start: 8 January 2024 (TLV-JIRA-CNC-1). End: 13 December 2024 (TLV-DES-009 sign-off).

Excluded:
- Productisation in Tolvane Dispatch: tenant onboarding, UI, billing.
- Integration with carrier transport management systems.
- Operations, monitoring, support.
- Commercial and contractual work with design partners.
- Marketing and sales.

Preparatory requirements discussions with design partners (second half of 2023) fall outside the period and are not claimed.

### 5.11 Competent professionals

Dr Zofia Brankovic (DPhil, cryptographic protocols, 12 years) and Dr Elias Thorne (PhD, trusted systems, 11 years). Both planned and oversaw the work and supervised the externally provided workers. Both confirm that U1 to U4 were not readily deducible by a competent professional in the field, that E-01 to E-14 resolved them, and that the project achieved an advance in information security for multi-party optimisation.
