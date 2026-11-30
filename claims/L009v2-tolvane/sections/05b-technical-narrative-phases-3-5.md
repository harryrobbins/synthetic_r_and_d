#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

Since pruning delivered most of the reduction, the time still left lay in the optimisation phase, which worked on the pruned candidate set. The team looked at running that phase inside an enclave, under U2.

*Iteration 3.1, direct port (1 July to 19 July).* A standard local-search consolidation solver was moved into a confidential virtual machine with remote attestation. It ran 1.4 times slower than plaintext. Repeating the Phase 1 page-granularity attack on the pruned data (TLV-ATK-003, extended) reconstructed 54% of shipment adjacency. As expected, the design was unsafe.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* Every solver data structure was wrapped in a Path-ORAM implementation. The attack no longer worked, but runtime came out 310 times slower than plaintext (TLV-BM-007), well beyond target. Profiling traced most of the cost to the solver's neighbourhood evaluation, which touched many small records on every move. The pessimism in the literature about this workload was therefore justified, and a structural change was required.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* The principal engineers, working with a contract enclave engineer who had provided the low-level memory-management work since June, swapped random access for oblivious sorting-network passes over the candidate set, and for batched oblivious compare-and-swap on moves. Overhead dropped to 11 times plaintext. The attack succeeded on none of the traces in the test set. The result was only partial, since the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* The team stripped out the data-dependent control flow from the search, so that the next move to try came from a fixed schedule rather than from the data. Overhead dropped to 3.4 times, yet plan quality suffered as well: the gap to the plaintext optimum widened to 9.1%, beyond the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* The schedule became adaptive in coarse batches. The only input used to pick each next batch was the padded count of improvements found in the batch before. That count was written into the leakage specification as a documented output, and TLV-DES-006 demonstrates that it reveals nothing beyond the bucket-count function. The plan-quality gap narrowed to 3.8% at 3.9 times overhead (TLV-BM-008). U2 and U4 were both resolved this way: the oblivious solver was feasible at a cost that kept the target in reach, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

Up to this point the protocol had only secured the semi-honest model. Phase 4 took on U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* A cut-and-choose construction was applied to the secret-shared bucket-assignment stage. It caught every injected deviation in the adversarial scenarios, but that stage ran at 6.2 times its semi-honest runtime, chiefly because checking dummy shipments multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* The team swapped cut-and-choose for information-theoretic MACs on the shares, with one batched check at the end of each stage. The padding dummies are public to the protocol's designers but secret to the parties, so they needed a bespoke authentication tag. That tag stopped a party from quietly substituting a real shipment for a dummy. Overhead dropped to 1.7 times (TLV-BM-010), and U3 was resolved positively.

*Independent review (28 October to 15 November).* The company hired an unconnected UK assurance firm to check the protocol specification and to look for side channels in the dummy-generation code. The reviewer found a timing difference in the dummy-shipment generator that varied with the number of real shipments held, which could have revealed occupancy to a network-level observer. The generator was rewritten to run in constant time, and the review was run again on the fix (TLV-REV-001 and TLV-REV-002).

Throughout this phase, the contract cryptographers and protocol engineers collaborated with the principal engineers on the security argument, which was set down as the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

The last phase brought together the pruning stage, the oblivious solver and the active-security checks, and measured the combined system against the targets.

The test matrix spanned three, five and eight parties, with 2,000 and 5,000 shipments per party in each configuration, run on a cluster of confidential virtual machines. Results are in TLV-BM-011 and TLV-BM-012:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Each of the three configurations met the 20-minute target, the 5% quality target and the leakage bound. The adversarial scenarios were run again on the integrated system: every injected deviation was caught, and the protocol aborted without revealing anything further. Attack notebooks TLV-ATK-001 to TLV-ATK-004 were executed again on the final traces, and none recovered more than the permitted output.

The results were pulled together in the final specification, TLV-DES-009. Mr Ormerod reviewed it, and Dr Brankovic and Dr Thorne signed it off on 13 December 2024, the day the project was closed.

### 5.8 Outcomes

The project delivered its advance. It showed that the three obstacles that make secure freight consolidation impractical (quadratic comparison cost, access-pattern leakage inside an enclave, and the cost of active security) can be brought down to a runtime under 20 minutes for up to eight carriers with 5,000 shipments each, with no leakage beyond the agreed bucket-count function. It also produced documented negative results, which count as knowledge in their own right. Fixed-grid bucketing cannot meet the leakage and pruning requirements together on realistic lane distributions. Generic oblivious RAM runs roughly two orders of magnitude too slow for this solver. Cut-and-choose is a poor fit for protocols with padded dummy records.

### 5.9 Boundaries of the project

The project started on 8 January 2024, when TLV-JIRA-CNC-1 was opened to cover the leakage specification and threat model. It finished on 13 December 2024, when the final specification was signed off. These activities lay outside the project and are excluded from the claim:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

None of this work started before 13 December 2024, and it is accounted for outside this claim.

### 5.10 Competent professional statement

Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers at the company, planned and oversaw the work described above. Dr Brankovic has a doctorate in cryptographic protocols and has worked in applied secure computation for twelve years. Dr Thorne has a doctorate in trusted systems and eleven years' experience in confidential computing. Each has read this narrative and states, in their professional judgement, that the uncertainties in section 5.5 could not readily have been deduced by a competent professional in information security, that the experiments described resolved them, and that the project delivered a genuine advance in cryptographic and confidential computing for multi-party optimisation. Section 7 holds their curricula vitae.