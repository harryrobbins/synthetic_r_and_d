### 5.11 Outcomes

The project delivered what it set out to. Tenant data now stays encrypted inside the query engine and its state stores. Windowed grouping and joins ran over encrypted keys at 64% of plaintext throughput, with leakage limited to adjacent window pairs. Online key rotation showed 99th percentile latency under 380 milliseconds and left no undecryptable segments across 1,200 injected failures. The tamper-evident audit log stayed verifiable through 500 rebalancing events.

These results add new knowledge to information security. The company produced them through its own methodical work. The literature, off-the-shelf products or any competent professional, without experiments, could not have produced them.

### 5.12 Why the work was not readily deducible

Looking at the published literature and the products on the market, a competent professional in the field could not have known at the start whether the capability could be achieved. The effort was therefore a real attempt to resolve scientific or technological uncertainty. The team's results show that several reasonable approaches failed. The static tags leaked badly. The salted design blocked joins. The first rotation design stalled processing. The first audit design lost continuity at rebalance. Every failure added new knowledge that shaped the next iteration.

### 5.13 Activities directly contributing to the project

The following activities directly contributed to the project and are included in the claim.

**Design and prototyping.** Principal engineers, senior software engineers and the software engineer shaped the architecture and built prototypes for tags, bridge tokens, compaction-driven re-encryption and the audit log. Section 06 shows how their time was apportioned to the project.

**Adversarial testing and analysis.** The ML engineer and data scientist developed and ran the inference-attack harness and examined leakage. Contract workers with cryptography backgrounds helped with the harness and the statistical tests.

**Test infrastructure.** The DevOps engineer set up and ran the test clusters, while the QA engineer wrote and executed the fault-injection tests. Cloud compute and storage for experiments, plus licensed synthetic datasets, appear as data licences and cloud computing.

**Direction and requirements.** The Chief Technology Officer gave technical direction and reviewed the work. The product manager set and kept up the threat model and the measurable criteria used to judge each iteration.

**Software and tools.** Protocol fuzzing, performance profiling, code analysis and statistical modelling tools supported the experiments and are claimed as software.

**Consumables.** The hardware security tokens and smart-card readers used in key ceremony tests count as consumables.

### 5.14 Boundaries of the project

The project began on 1 July 2024, when the threat model was agreed and first design work started. It ended on 27 June 2025, when the validated designs and measurement results went to product engineering. Post-hand-over work, such as productisation, documentation, customer onboarding, pricing and packaging the capability into TidalLog releases, is not claimed. Nothing from the production hosting estate, the support function or sales and marketing is claimed either.

Routine work, such as upkeep of existing engine releases, was done by the same engineers outside KEYSTONE and is excluded through the time apportionment. Directors' time on general management is also excluded.

### 5.15 Competent professional statement

As the two people who directed the project, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart confirm this. In our professional view, the project aimed for an appreciable advance in overall knowledge and capability in information security. When it started, we had no way of knowing whether the capability was achievable, and a competent professional in the field could not readily have worked out the result. The systematic programme recorded in the architecture decision records and benchmark reports listed in section 07 settled the uncertainties above. The company's work was new and industry-leading, and no ready solution existed.

### 5.16 Evidence

Section 07 lists the supporting evidence. It covers architecture decision records (QDS-ADR-01 to QDS-ADR-22), benchmark reports (QDS-BM-01 to QDS-BM-08), the ticket history under project code QDS-KEY, the weekly time records, and invoices from contract workers and suppliers. The company holds this evidence and will provide it on request.

### 5.17 Summary

Quillmere Data Ltd ran a new, industry-leading information security project aimed at an appreciable advance in overall knowledge and capability. Using a systematic method under competent professionals' direction, it settled technological uncertainties that a competent professional could not readily have settled. No ready solution existed. Section 06 sets out the costs claimed, which relate directly to the project.
