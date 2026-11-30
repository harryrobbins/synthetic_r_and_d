### 5.11 Outcomes

The advance was achieved. Tenant data stays encrypted inside the query engine and its state stores. Windowed grouping and joins ran over encrypted keys at 64% of plaintext throughput, with leakage bounded to adjacent window pairs. Online key rotation kept 99th percentile latency below 380 milliseconds and left no undecryptable segments after 1,200 injected failures, and the tamper-evident audit log remained verifiable across 500 rebalancing events. The results are new knowledge in information security. The company's own systematic work produced them, and neither the literature, nor any commercially available product, nor a competent professional working without experimentation could have.

### 5.12 Why the work was not readily deducible

At the outset, a competent professional weighing the published literature and the products available could not have known whether the capability was achievable. The work was a genuine attempt to resolve scientific or technological uncertainty. Several plausible approaches failed along the way. The static tag design leaked heavily, the salted design prevented joins, the first rotation design stalled processing, and the first audit design lost continuity at rebalance. Each failure supplied new knowledge that informed the next iteration.

### 5.13 Activities directly contributing to the project

The following activities directly contributed to the project and are included in the claim:

- **Design and prototyping.** The principal engineers, senior software engineers and software engineer designed the architecture and built prototypes of tags, bridge tokens, compaction-driven re-encryption and the audit log. Section 06 shows how their time was apportioned to the project.
- **Adversarial testing and analysis.** The ML engineer and data scientist built and ran the inference-attack harness and analysed leakage, supported by externally provided workers with cryptography experience on the harness and statistical testing.
- **Test infrastructure.** The DevOps engineer provisioned and ran the test clusters, and the QA engineer designed and ran the fault-injection tests. Cloud compute and storage for the experiments, and licensed synthetic datasets, are claimed as data licences and cloud computing.
- **Direction and requirements.** The Chief Technology Officer gave technical direction and review. The product manager defined and maintained the threat model and the measurable criteria used to assess each iteration.
- **Software and tools.** Protocol fuzzing, performance profiling, code analysis and statistical modelling software was used in the experiments and is claimed as software.
- **Consumables.** Hardware security tokens and smart-card readers used in key ceremony tests are claimed as consumables.

### 5.14 Boundaries of the project

The project opened on 1 July 2024 with the agreement of the threat model and the start of the first design work. It closed on 27 June 2025, when the validated designs and measurement results were handed to product engineering. Anything after the hand-over, including productisation, documentation, customer onboarding, pricing and packaging the capability within TidalLog releases, is outside the claim. The company has claimed nothing for its production hosting estate, its support function, or its sales and marketing.

Routine work, including maintaining existing engine releases, was carried out by the same engineers outside KEYSTONE, and the time apportionment excludes it. Directors' time on general management is excluded as well.

### 5.15 Competent professional statement

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart confirm that they directed the project. In their professional judgement it sought an appreciable advance in overall knowledge and capability in information security. At the outset nobody could know whether the capability was achievable, and a competent professional working in the field could not readily have deduced the result. The systematic programme recorded in the architecture decision records and benchmark reports listed in section 07 resolved the uncertainties described above. The company's work was novel and industry-leading, and no readily available solution existed.

### 5.16 Evidence

The supporting evidence is listed in section 07: architecture decision records QDS-ADR-01 to QDS-ADR-22, benchmark reports QDS-BM-01 to QDS-BM-08, the ticket history for project code QDS-KEY, the weekly time records, and the invoices from externally provided workers and suppliers. The company holds the evidence and can provide it on request.

### 5.17 Summary

The company carried out a novel, industry-leading information security project that aimed for an appreciable advance in overall knowledge and capability. Under the direction of competent professionals and using a systematic approach, it resolved technological uncertainties that a competent professional could not readily have resolved. No readily available solution existed. Section 06 sets out the costs claimed, which directly relate to the project.
