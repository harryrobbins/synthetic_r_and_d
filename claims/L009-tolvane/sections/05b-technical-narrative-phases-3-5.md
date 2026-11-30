#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

With pruning achieving most of the reduction, the remaining time was in the optimisation phase, which operated on the pruned candidate set. The team investigated running that phase in an enclave under U2.

*Iteration 3.1, direct port (1 July to 19 July).* A standard local-search consolidation solver was ported to run in a confidential virtual machine with remote attestation. It ran 1.4 times slower than plaintext. The page-granularity attack from Phase 1, repeated on the pruned data (TLV-ATK-003, extended), reconstructed 54% of shipment adjacency. The design was unsafe, as expected.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* All solver data structures were wrapped in a Path-ORAM implementation. The attack failed, but runtime was 310 times slower than plaintext (TLV-BM-007), far beyond target. Profiling showed that most of the cost came from the solver's neighbourhood evaluation, which touched many small records per move. This confirmed that the literature's pessimism for this workload was justified and that a structural change was needed.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* The principal engineers, with a contract enclave engineer who supplied the low-level memory-management work in June onwards, replaced random access by oblivious sorting-network passes over the candidate set and batched oblivious compare-and-swap for moves. Overhead fell to 11 times plaintext. The attack succeeded on none of the traces in the test set. This was a partial result: the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* The team removed the data-dependent control flow from the search, replacing the choice of which move to try next with a fixed schedule independent of the data. Overhead fell to 3.4 times, but plan quality fell too: the gap to the plaintext optimum rose to 9.1%, outside the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* The schedule was made adaptive in coarse batches, where the only information used to choose the next batch was the padded count of improvements found in the previous one. This quantity was added to the leakage specification as a documented output, and TLV-DES-006 shows it adds no information beyond the bucket-count function. The plan-quality gap fell to 3.8% at an overhead of 3.9 times (TLV-BM-008). U2 and U4 were thereby resolved: the oblivious solver was feasible at a cost that left the target within reach, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

The protocol up to this point secured the semi-honest model. Phase 4 addressed U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* A cut-and-choose construction was applied to the secret-shared bucket-assignment stage. It detected all injected deviations in the adversarial scenarios but cost 6.2 times the semi-honest runtime for that stage, mainly because verifying dummy shipments multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* The team replaced cut-and-choose with information-theoretic MACs on the shares and a single batched check at the end of each stage. The padding dummies, which are public to the protocol's designers but secret to the parties, needed a bespoke authentication tag so that a party could not substitute a real shipment for a dummy undetected. Overhead fell to 1.7 times (TLV-BM-010). U3 was resolved in the positive.

*Independent review (28 October to 15 November).* The company commissioned an unconnected UK assurance firm to review the protocol specification and to examine the implementation for side channels on the dummy-generation code. The reviewer reported a timing difference in the dummy-shipment generator that depended on the number of real shipments held, which would have leaked occupancy to a network-level observer. The generator was rewritten to constant-time behaviour and the review was repeated on the fix (TLV-REV-001 and TLV-REV-002).

During this phase the contract cryptographers and protocol engineers worked with the principal engineers on the security argument, which was written up as the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

The final phase integrated the pruning stage, the oblivious solver and the active-security checks, and measured the combined system against the targets.

The test matrix covered three, five and eight parties, with 2,000 and 5,000 shipments per party in each configuration, on a cluster of confidential virtual machines. Results in TLV-BM-011 and TLV-BM-012:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

All three configurations met the 20-minute target, the 5% quality target and the leakage bound. The adversarial scenarios were rerun on the integrated system; every injected deviation was detected and the protocol aborted without disclosing further information. The attack notebooks TLV-ATK-001 to TLV-ATK-004 were re-executed on the final traces and none recovered more than the permitted output.

Results were summarised in the final specification TLV-DES-009, which was reviewed by Mr Ormerod and signed off by Dr Brankovic and Dr Thorne on 13 December 2024. The project was closed that day.

### 5.8 Outcomes

The project achieved its advance. It demonstrated that the three problems that make secure freight consolidation impractical, namely quadratic comparison cost, access-pattern leakage in an enclave and the cost of active security, can be reduced to a runtime of under 20 minutes for up to eight carriers with 5,000 shipments each, without leakage beyond the agreed bucket-count function. It also generated documented negative results that constitute knowledge in their own right: fixed-grid bucketing cannot satisfy the leakage and pruning requirements together on realistic lane distributions; generic oblivious RAM is roughly two orders of magnitude too slow for this solver; and the cut-and-choose construction is poorly suited to protocols with padded dummy records.

### 5.9 Boundaries of the project

The project began on 8 January 2024, when the leakage specification and threat model were opened as TLV-JIRA-CNC-1. It ended on 13 December 2024 with sign-off of the final specification. The following activities were outside the project and are excluded from the claim:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

Work on these began only after 13 December 2024 and is accounted for outside this claim.

### 5.10 Competent professional statement

The work described above was planned and overseen by Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers at the company. Dr Brankovic holds a doctorate in cryptographic protocols and has worked in applied secure computation for twelve years. Dr Thorne holds a doctorate in trusted systems and has eleven years' experience in confidential computing. Each of them has reviewed this narrative and confirms that, in their professional judgement, the uncertainties set out in section 5.5 were not readily deducible by a competent professional working in the field of information security, that they were resolved by the experiments described, and that the project achieved a genuine advance in the field of cryptographic and confidential computing for multi-party optimisation. Their curricula vitae are in section 7.
