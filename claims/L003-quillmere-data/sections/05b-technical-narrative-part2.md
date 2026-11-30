### 5.11 Outcomes

The project achieved the advance it sought. The company achieved a streaming database capability in which tenant data remains encrypted inside the query engine and its state stores. Windowed grouping and joins were executed over encrypted keys at 64% of plaintext throughput, with leakage bounded to adjacent window pairs. Online key rotation was demonstrated with 99th percentile latency below 380 milliseconds and no undecryptable segments after 1,200 injected failures. A tamper-evident audit log remained verifiable across 500 rebalancing events.

The results are new knowledge in the field of information security. They were obtained by the company's own systematic work and could not have been obtained from the literature, from any commercially available product or by any competent professional without experimentation.

### 5.12 Why the work was not readily deducible

A competent professional in the field, having regard to the published literature and to the products available, could not have known at the outset whether the capability was achievable. The work was therefore a genuine effort to resolve scientific or technological uncertainty. The team's results show that several plausible approaches did not work. The static tag design leaked heavily. The salted design prevented joins. The first rotation design stalled processing. The first audit design lost continuity at rebalance. Each failure was a source of new knowledge and informed the next iteration.

### 5.13 Activities directly contributing to the project

The following activities directly contributed to the project and are included in the claim.

**Design and prototyping.** The principal engineers, senior software engineers and software engineer designed the architecture and built the prototypes of tags, bridge tokens, compaction-driven re-encryption and the audit log. Their time was apportioned to the project as shown in section 06.

**Adversarial testing and analysis.** The ML engineer and data scientist built and operated the inference-attack harness and analysed the leakage. Externally provided workers with cryptography experience supported the harness work and statistical testing.

**Test infrastructure.** The DevOps engineer provisioned and operated test clusters, and the QA engineer designed and ran fault-injection tests. Cloud compute and storage for the experiments, and licensed synthetic datasets, are claimed as data licences and cloud computing.

**Direction and requirements.** The Chief Technology Officer provided technical direction and review. The product manager defined and maintained the threat model and the measurable criteria used to assess each iteration.

**Software and tools.** Protocol fuzzing, performance profiling, code analysis and statistical modelling software was used in the experiments, and is claimed as software.

**Consumables.** Hardware security tokens and smart-card readers used in key ceremony tests are claimed as consumables.

### 5.14 Boundaries of the project

The project started on 1 July 2024, when the threat model was agreed and the first design work began. The project ended on 27 June 2025, when the validated designs and the measurement results were handed to the product engineering team. Work after the hand-over, including productisation, documentation, customer onboarding, pricing and the packaging of the capability within TidalLog releases, is not claimed. The company did not claim any part of the cost of its production hosting estate, its support function or its sales and marketing activities.

Routine activities, including the maintenance of existing engine releases, were carried out by the same engineers outside the KEYSTONE project and are excluded by the apportionment of their time. Directors' time spent on general management is excluded.

### 5.15 Competent professional statement

We, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, confirm that we directed the project. In our professional judgement the project sought to achieve an appreciable advance in overall knowledge and capability in the field of information security. At the outset, we could not know whether the capability was achievable, and a competent professional working in the field could not readily have deduced the outcome. The uncertainties described above were resolved by the systematic programme of work recorded in the architecture decision records and benchmark reports listed in section 07. The company's work was novel and industry-leading and no readily available solution existed.

### 5.16 Evidence

The evidence in support of the project is listed in section 07 and includes the architecture decision records (QDS-ADR-01 to QDS-ADR-22), the benchmark reports (QDS-BM-01 to QDS-BM-08), the ticket history for project code QDS-KEY, the weekly time records and the invoices of externally provided workers and suppliers. The evidence is held by the company and can be provided on request.

### 5.17 Summary

Quillmere Data Ltd carried out a novel and industry-leading project in the field of information security that sought to achieve an appreciable advance in overall knowledge and capability. The project resolved technological uncertainties that a competent professional could not readily have resolved, using a systematic approach and under the direction of competent professionals. No readily available solution existed. The costs claimed are those that directly relate to the project, and are set out in section 06.
