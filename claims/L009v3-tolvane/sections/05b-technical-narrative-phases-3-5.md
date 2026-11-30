#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

Most of the saving had come from pruning, so the time that remained was spent in optimisation over the pruned candidate set. The team explored running that stage in an enclave, the subject of U2.

*Iteration 3.1, direct port (1 July to 19 July).* The standard local-search solver was run as-is in a confidential virtual machine with remote attestation, which made it 1.4 times slower than plaintext. The page-granularity attack from Phase 1 was repeated on the pruned data (TLV-ATK-003, extended), and it recovered 54% of shipment adjacency. That confirmed the design was unsafe, as had been expected.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* The team wrapped all the solver's data structures in a Path-ORAM implementation. That stopped the attack, but runtime rose to 310 times plaintext (TLV-BM-007), far outside the target. Profiling pointed to the neighbourhood evaluation, which read many small records for each move, as the main source of cost. The literature's gloomy view of this workload had been right, and the design needed a structural change.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* With a contract enclave engineer who had handled the low-level memory management from June onwards, the principal engineers replaced random access with oblivious sorting-network passes over the candidate set and batched oblivious compare-and-swap for moves. That brought overhead to 11 times plaintext, and the attack failed on every trace in the test set. This was only a partial success, because the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* Data-dependent control flow was taken out of the search. The next move to try was now picked by a fixed schedule that ignored the data. Overhead fell to 3.4 times, but plan quality slipped, with the gap to the plaintext optimum reaching 9.1%, above the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* Adaptivity came back in coarse batches. Each new batch was chosen using only the padded count of improvements from the batch before. This count was added to the leakage specification as a documented output, and TLV-DES-006 shows that it discloses nothing beyond the bucket-count function. At 3.9 times overhead, the plan-quality gap shrank to 3.8% (TLV-BM-008). That resolved U2 and U4: the oblivious solver was viable at a cost that left the target reachable, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

So far the protocol protected only against semi-honest parties. Phase 4 was aimed at U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* Cut-and-choose was applied to the secret-shared bucket-assignment stage. Every injected deviation in the adversarial scenarios was detected, but the stage took 6.2 times its semi-honest runtime. Most of that came from checking dummy shipments, which multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* Cut-and-choose gave way to information-theoretic MACs on the shares, plus one batched check at the close of each stage. Padding dummies are known to the protocol's designers but hidden from the parties, so they needed a bespoke authentication tag; without one, a party could swap a real shipment in for a dummy unnoticed. Overhead fell to 1.7 times (TLV-BM-010), which resolved U3 positively.

*Independent review (28 October to 15 November).* An unconnected UK assurance firm was engaged to review the protocol specification and test the implementation for side channels in the dummy-generation code. Its reviewer identified a timing difference in the dummy-shipment generator, one that depended on how many real shipments a party held and so could have exposed occupancy to a network-level observer. The generator was rewritten to behave in constant time, and the review was repeated on the fix (TLV-REV-001 and TLV-REV-002).

The contract cryptographers and protocol engineers spent this phase working alongside the principal engineers on the security argument. The outcome is the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

In the final phase the pruning stage, the oblivious solver and the active-security checks were combined into one system and measured against the targets.

Tests ran on a cluster of confidential virtual machines across a matrix of three, five and eight parties, each at 2,000 and at 5,000 shipments per party. The results are recorded in TLV-BM-011 and TLV-BM-012, and are tabulated below:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Every one of the three configurations came in under the 20-minute target, inside the 5% quality target and within the leakage bound. When the adversarial scenarios were rerun on the integrated system, each injected deviation was detected and the protocol aborted without giving anything more away. The attack notebooks TLV-ATK-001 to TLV-ATK-004 were run again on the final traces, and none of them recovered more than the permitted output.

A summary of the results went into the final specification, TLV-DES-009. Mr Ormerod reviewed it, and Dr Brankovic and Dr Thorne gave their sign-off on 13 December 2024, which is also the date the project closed.

### 5.8 Outcomes

The advance was achieved. Three obstacles stand in the way of secure freight consolidation: quadratic comparison cost, access-pattern leakage inside an enclave, and the expense of active security. The project showed all three can be managed, reaching under 20 minutes for up to eight carriers with 5,000 shipments each, with leakage confined to the agreed bucket-count function. The negative results also count as knowledge. On realistic lane distributions, fixed-grid bucketing cannot meet both the leakage and pruning requirements. Generic oblivious RAM is about two orders of magnitude too slow for this solver. Cut-and-choose suits protocols with padded dummy records poorly.

### 5.9 Boundaries of the project

Project CONCORD opened on 8 January 2024, with TLV-JIRA-CNC-1 holding the leakage specification and threat model. The final specification was signed off on 13 December 2024, which closed the project. Excluded from the claim are the activities listed below, as being outside the project:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

Work on these began only after 13 December 2024, so it is accounted for outside this claim.

### 5.10 Competent professional statement

The work above was planned and supervised by Dr Zofia Brankovic and Dr Elias Thorne, principal engineers at the company. Dr Brankovic has twelve years in applied secure computation and a doctorate in cryptographic protocols. Dr Thorne has eleven years in confidential computing and a doctorate in trusted systems. Having reviewed this narrative, both confirm in their professional judgement that the uncertainties in section 5.5 were not readily deducible by a competent professional in information security, that the experiments resolved them, and that the project was a genuine advance in cryptographic and confidential computing for multi-party optimisation. Their CVs are in section 7.