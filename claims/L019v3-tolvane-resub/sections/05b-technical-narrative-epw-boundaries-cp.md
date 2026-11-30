### 5.8 Externally provided workers

Four individuals were supplied to the company by Brindlemoor Technical Resourcing Ltd (staff provider, PAYE reference 999/ZZ71204) under a staff-supply agreement (TLV-EPW-01). Each was UK-based and paid through the provider's UK payroll. Each worked under the day-to-day direction and control of a named principal engineer, inside the company's work-management system and review process, on the company's tooling and repositories. None had a separate project scope or deliverables of their own. Their time was booked against CONCORD tickets and certified weekly by the supervising principal engineer (TLV-EPW-02 to TLV-EPW-05).

| Ref | Worker | Role | Engagement | Amount claimed |
|---|---|---|---|---:|
| E01 | Callum Ferreday | Contract MPC protocol engineer | 15 January 2024 to 31 July 2024 | £68,400 |
| E02 | Isolde Marchetti | Contract applied cryptographer | 4 March 2024 to 25 October 2024 | £61,200 |
| E03 | Gethin Oakshott | Contract enclave and firmware engineer | 3 June 2024 to 22 November 2024 | £48,300 |
| E04 | Marit Solheim | Contract performance engineer | 2 September 2024 to 13 December 2024 | £38,000 |
| | **Total externally provided workers** | | | **£215,900** |


What each did, by experiment.

**E01, Callum Ferreday, contract MPC protocol engineer, 15 January to 31 July 2024. Supervisor: Dr Zofia Brankovic.** Ferreday built the three-node multi-party harness and the generic MPC baseline in two frameworks (E-01). Ferreday also implemented the circuit optimisations, which took the gate count from 4,900 to 3,100 and the runtime from 63 to 41 min, and the secret-shared bucket-assignment stage for E-04, E-05 and E-06, including the threshold comparison for refinement decisions. The E-06 parameter-search rounds were run on rented GPU instances. Outputs: TLV-BM-001, TLV-BM-002, TLV-BM-003, TLV-BM-004, TLV-BM-005 (co-author).

**E02, Isolde Marchetti, contract applied cryptographer, 4 March to 25 October 2024. Supervisor: Dr Zofia Brankovic.** Marchetti built the formal leakage model for the pruning and padding trade-off (TLV-DES-004), which informed the designs for E-05 and E-06. Marchetti also specified the padded-improvement-count output added after E-11 (TLV-DES-006), designed the dummy-record authentication tag used in E-13, and carried out the batched MAC-check analysis. Marchetti drafted the simulation-based security argument with Dr Brankovic, who finalised it as TLV-DES-008 on 12 November. Marchetti left on 25 October, before E-13 closed and before the independent review.

**E03, Gethin Oakshott, contract enclave and firmware engineer, 3 June to 22 November 2024. Supervisor: Dr Elias Thorne.** Oakshott built the enclave deployment and remote-attestation pipeline used from E-07 onward. Oakshott also implemented the Path-ORAM wrapper (E-08), the oblivious sorting-network passes and batched compare-and-swap (E-09), and the data-independent and adaptive-batch schedules (E-10, E-11). Oakshott wrote the controlled-channel attack harness for TLV-ATK-004. After the November review finding, Oakshott rewrote the dummy-shipment generator to run in constant time and supported the repeat review (TLV-REV-002).

**E04, Marit Solheim, contract performance engineer, 2 September to 13 December 2024. Supervisor: Dr Elias Thorne.** Solheim profiled the oblivious solver and removed hot spots in E-11, which contributed to the 3.9x result. Solheim also vectorised the MAC-check path in E-13, ran the integrated benchmark matrix for E-14 and produced TLV-BM-011 and TLV-BM-012, and tuned the confidential VM cluster configuration for the eight-party runs.

Coverage by experiment: E-01 (E01); E-04 to E-06 (E01, E02); E-07 to E-11 (E03, with E04 from September); E-12 and E-13 (E02, E03, E04); E-14 (E03, E04). The workers' time is not part of the staff schedule. Their cost is in the externally provided workers category in section 6.

### 5.9 Outcomes

The advance was achieved. Runtime came down from an extrapolated over 60 hours to under 20 min for 8 carriers at 5,000 shipments each. Leakage stayed inside the stated bound, active security came in at 1.7x, and plan quality stayed within 5%.

Some negative results are also recorded. Fixed-grid bucketing cannot meet leakage and pruning together on realistic lane distributions (E-04, E-05). Generic ORAM is about two orders of magnitude too slow for this solver (E-08). Cut-and-choose fits padded dummy records poorly (E-12).

### 5.10 Boundaries

The work starts on 8 January 2024 (TLV-JIRA-CNC-1) and ends on 13 December 2024 (TLV-DES-009 sign-off). Excluded from the claim are productisation in Tolvane Dispatch (tenant onboarding, UI, billing), integration with carrier transport management systems, operations, monitoring and support, commercial and contractual work with design partners, and marketing and sales. Preparatory requirements discussions with design partners in the second half of 2023 fall outside the period and are not claimed.

### 5.11 Competent professionals

Dr Zofia Brankovic (DPhil, cryptographic protocols, 12 years) and Dr Elias Thorne (PhD, trusted systems, 11 years) planned and oversaw the work and supervised the externally provided workers. Both confirm that U1 to U4 were not readily deducible by a competent professional in the field, that E-01 to E-14 resolved them, and that the project achieved an advance in information security for multi-party optimisation.
