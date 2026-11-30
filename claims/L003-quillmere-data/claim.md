> SYNTHETIC TEST DATA – FICTIONAL COMPANY – PREPARED FOR HMRC HACKATHON – NOT A REAL TAX CLAIM

## 1. Cover Sheet and Claim Summary

**Claimant:** Quillmere Data Ltd
**Company number:** ZZ287631
**Corporation tax UTR:** 9999944925
**Registered office:** Unit 4, Marlowe Court, Eastgate Quay, Harrowmere ZZ31 4LT
**Accounting period:** 1 July 2024 to 30 June 2025
**Relief scheme:** Merged scheme for research and development expenditure credit (loss-making company)
**Company status:** Small company, loss-making before relief, 43 employees at period end
**Agent:** Brightwater Relief Partners Ltd (claims executive: Kieran Salt)
**Fee basis:** Contingent fee of 25% of relief obtained
**Senior officer:** Rosalind Achterberg, Chief Executive Officer
**Date of this claim pack:** 16 May 2026

### Claim at a glance

| Item | Figure |
|---|---|
| Total qualifying expenditure (as claimed) | £977,700 |
| Total relevant expenditure (as stated) | £3,891,000 |
| R&D intensity (as stated) | 25.1% |
| Expenditure credit (20% of qualifying expenditure) | £195,540 |
| Net benefit after notional corporation tax | £158,387 |

### Project claimed

Quillmere Data Ltd carried out one research and development project in the period, described in full in section 05.

1. **KEYSTONE.** A novel secure multi-tenant streaming database capability in the field of information security: query-time cryptographic access enforcement over encrypted streaming data, with bounded information leakage, online key rotation and a tamper-evident audit trail.

### Cost categories

Staff costs of £690,600 comprise thirteen employees whose time was apportioned to the project. Other qualifying expenditure of £287,100 comprises externally provided workers (£129,400), a contracted-out review (£1,200), consumables (£500), software (£54,600) and data licences and cloud computing (£101,400). Full schedules are in section 06.

### Basis of the claim

Quillmere Data Ltd sought to achieve an appreciable advance in overall knowledge and capability in the field of information security as applied to data platforms. The company's industry-leading work addressed a problem for which no readily available solution existed. The work was carried out in the United Kingdom under the direction of competent professionals. The company is a first-time claimant under the merged scheme but has claimed R&D relief in earlier periods. The advance sought, the uncertainties encountered and the systematic approach followed are set out in the Additional Information Form (section 03) and the technical narrative (section 05).

### Declaration

The claim is made by the company. The figures have been prepared from the company's payroll records, purchase ledger and time records. The director's declaration is set out in section 07.

---

## 2. Claim Notification

A claim notification form was not required for this claim. The company has made a claim for research and development relief in an accounting period that began within the three years before the start of the period of this claim, and so is not within the requirement to notify HMRC in advance of making a claim. The company's last claim was made for the accounting period ended 30 June 2023.

| Item | Detail |
|---|---|
| Company | Quillmere Data Ltd |
| Accounting period of claim | 1 July 2024 to 30 June 2025 |
| Most recent previous claim period | 1 July 2022 to 30 June 2023 |
| Notification required | No |
| Reason | Claim made within three years of an earlier claim |
| Date of claim | 16 May 2026 |
| Period end to claim date | Within two years of the end of the period |

The company has confirmed that no notification was filed for this period, and none is outstanding. The claim is made within the time limit for amendments to the company tax return for the period, which is 24 months from the end of the accounting period, that is, by 30 June 2027.

Brightwater Relief Partners Ltd acts for the company under a standard authority (64-8) dated 2 March 2026. The agent has checked the company's claim history before filing and is satisfied that the company is not required to notify.

---

## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Quillmere Data Ltd |
| Company number | ZZ287631 |
| Corporation tax UTR | 9999944925 |
| Registered office | Unit 4, Marlowe Court, Eastgate Quay, Harrowmere ZZ31 4LT |
| Date of incorporation | 9 March 2016 |
| SIC code | 62020 (information technology consultancy activities) |
| Accounting period | 1 July 2024 to 30 June 2025 |
| VAT registration | GB 999 287 631 |
| PAYE reference | 999/ZZ28763 |
| Bank sort code and account for repayments | 00-00-28, account ending 7631 |
| Scheme claimed | Merged scheme |
| Staff headcount at period end | 43 |
| Claim notification | Not required |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Terence Boyle |
| Role | Finance Manager |
| Telephone | 01632 960 281 |
| Email | finance@quillmere-data.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Brightwater Relief Partners Ltd |
| Contact | Kieran Salt, Claims Executive |
| Agent reference | BRP/QDS/2026-0516 |
| Telephone | 01632 960 905 |
| Date of authority | 2 March 2026 |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Rosalind Achterberg |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for this claim |

### 3.5 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £690,600 |
| Externally provided workers | £129,400 |
| Contracted-out R&D (subcontractors) | £1,200 |
| Consumables | £500 |
| Software | £54,600 |
| Data licences and cloud computing | £101,400 |
| Other | £0 |
| **Total qualifying expenditure** | **£977,700** |

### 3.6 Other information

| Field | Entry |
|---|---|
| Turnover for the period | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Total relevant expenditure (as stated) | £3,891,000 |
| R&D intensity (as stated) | 25.1% |
| Number of projects | 1 |
| Grants or subsidies received for the project | None |

### 3.7 Projects

#### Project 1: KEYSTONE

**Main field of science or technology.** Information security (cryptographic access control and data protection in distributed streaming data platforms).

**Baseline.** At the start of the project the state of the art in streaming data platforms was encryption of data in transit and at rest using envelope encryption with a cloud key management service, together with access control enforced in the query layer. Under these arrangements the query engine operates on plaintext, so that any compromise of the engine reveals the data of every tenant. Searchable and property-preserving encryption schemes existed in the academic literature, but were understood to leak information under frequency and inference attacks, and no readily available solution existed that could support windowed grouping and joins over encrypted data at streaming speeds. Existing platforms did not offer online rotation of tenant keys within a running state store, or a verifiable audit trail that survived partition rebalancing.

**Advance sought.** The company sought to achieve an appreciable advance in overall knowledge and capability in the field of information security by creating a novel industry-leading streaming database capability in which tenant data remains encrypted inside the query engine and its state stores. The advance sought was the ability to execute windowed aggregation and join operations over encrypted keys, with information leakage that is quantified and bounded, at not less than 60% of plaintext throughput; to rotate tenant keys online with 99th percentile latency below 500 milliseconds; and to maintain a tamper-evident audit log that remains verifiable across partition rebalancing. The advance is an advance in the field of information security and not merely an advance for the company.

**Uncertainties.** It was not known at the outset whether leakage from deterministic grouping tags could be bounded to a level resistant to inference attack while keeping joins across adjacent windows possible. It was not known whether tag derivation could be made efficient enough to reach the throughput target. It was uncertain whether keys could be rotated online in a log-structured state store without stalling processing or leaving segments that could not be decrypted after failure. It was uncertain whether a hash-chained audit log could be made verifiable across rebalancing of partition ownership. A competent professional in the field could not readily have determined in advance whether the combined capability was achievable. These uncertainties could not be resolved by reference to the published literature or to any available product.

**How and when the uncertainties were resolved.** The uncertainties were resolved by a systematic programme of design, prototyping, adversarial testing and measurement between 1 July 2024 and 27 June 2025. Between July and September 2024 the company evaluated static and per-window deterministic tags against an inference-attack harness (QDS-BM-01). Between October 2024 and January 2025 it developed bridge tokens and vectorised tag derivation, reaching 64% of plaintext throughput (QDS-BM-03, 29 January 2025). Between January and March 2025 it designed and tested online key rotation driven by compaction, meeting the latency target (QDS-BM-05, 28 March 2025). Between April and June 2025 it developed and verified the audit log across 500 rebalancing events (QDS-BM-07, 12 June 2025). The advance was achieved and the uncertainties resolved by 27 June 2025.

---

## 4. Company Background

### 4.1 The company

Quillmere Data Ltd ("Quillmere" or "the company") was incorporated in England on 9 March 2016 by two founders, Rosalind Achterberg and Daniel Aldous-Reeve, both of whom are still directors. The company designs and sells TidalLog, a streaming database and data platform for regulated organisations. TidalLog ingests event streams, maintains continuously updated materialised views and supports standard SQL queries over live and historical data. Customers are principally financial services firms, health data processors and public sector bodies, who deploy TidalLog on their own Kubernetes clusters or consume it as a managed service.

The company is based in a leased office and engineering floor in Harrowmere. It has no overseas subsidiaries and all of the research and development described in this claim was carried out in the United Kingdom. At the end of the period the company employed 43 people, of whom 29 worked in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

The company's shares are held by the two founders (together 61%), a venture investor (27%) and an employee share scheme (12%). The company is a small company for the purposes of the research and development relief provisions.

The company is under common ownership with Quillmere Platform Services Ltd ("QPS"), a company that operates the shared production hosting estate, provides facilities and management services across the two companies and employs the company's customer support function. QPS is not engaged in research and development and no costs of QPS are included in the qualifying expenditure. Quillmere Data Ltd was charged £954,000 by QPS in the period for hosting, facilities and management services, as shown in the management accounts.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has been loss-making since its Series A round in 2021 as it has invested in the product. The company expects the capabilities developed in KEYSTONE to support its move towards larger regulated customers who require demonstrable tenant isolation.

### 4.4 Funding

The company has been funded by equity investment. It received no grant funding and no subsidised financing in the period, and the project has not been the subject of any customer-funded development contract. The company has not received any state aid for the activities claimed.

### 4.5 Staff and organisation

The engineering function is led by Daniel Aldous-Reeve, Chief Technology Officer. Beneath him sits a security and cryptography group of three principal engineers, Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall, who set the technical direction of KEYSTONE. A fourth principal engineer, Sunita Marchetti, leads the storage and state-store team and contributed to the key rotation work. Two senior software engineers (Elena Bradwell and Rhys Kettering) and a software engineer (Joseph Abara) developed the prototypes. Mei-Ling Forsythe, an ML engineer, built the adversarial inference harness, supported by Oliver Nwosu, a data scientist, who carried out the statistical analysis of leakage. Nadia Okonkwo-Hale, a QA engineer, designed the fault-injection tests, and Gareth Pyment, a DevOps engineer, built and operated the test clusters. Hannah Prestwick, a product manager, defined the threat model with customers and maintained the requirements.

Competent professionals for the project were Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart. Their curricula vitae are in section 07.

### 4.6 Facilities

Research and development was carried out at the company's Harrowmere engineering floor, which houses a dedicated test laboratory with eight physical servers on an isolated network. Larger experiments were run in rented cloud environments, created for each test and torn down afterwards. The isolated network was used for fault-injection and for key ceremony tests, in which hardware security tokens were used to authorise key operations.

### 4.7 Previous claims and quality management

The company has previously claimed relief for its work on the storage engine (period ended 30 June 2022) and on query planning (period ended 30 June 2023). KEYSTONE is a separate project that began on 1 July 2024. The company's engineering work is managed through a ticketing system in which each ticket is assigned to a project code; the code QDS-KEY is used for all KEYSTONE work. Time is recorded weekly against project codes in the same system. Design decisions are recorded in numbered architecture decision records (QDS-ADR) and measurement results in numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

TidalLog competes in a market where several vendors offer streaming databases. The company's industry-leading position in security is a significant part of its proposition to regulated customers. The company's board approved the KEYSTONE project on 24 June 2024 on the basis that the technical work was uncertain and that the benefits would be realised only if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability are separate from the project and are not part of this claim.

---

## 5. Technical Narrative

### 5.1 Introduction

This section describes the research and development carried out by Quillmere Data Ltd in the accounting period from 1 July 2024 to 30 June 2025. The company carried out a single project, KEYSTONE, in the field of information security. The project sought to achieve an appreciable advance in overall knowledge and capability in the field of information security as applied to streaming data platforms. The work was novel, industry-leading and technically uncertain, and no readily available solution existed.

The project was approved by the board on 24 June 2024 and began on 1 July 2024. The core research phase ended on 27 June 2025, when the validated designs were handed to the product engineering team. All work described here was carried out in the United Kingdom by the company's employees and by externally provided workers working under the company's direction.

### 5.2 Competent professionals

The project was directed by Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers. Both are competent professionals in the field of information security and distributed systems. Dr Sorensen-Pike holds a doctorate in applied cryptography and has twelve years of experience in secure data systems. Mr Lindqvist-Hart has fifteen years of experience in distributed database engineering and security architecture. They were responsible for defining the technical objectives, assessing the results of each iteration and deciding whether each uncertainty had been resolved. Their curricula vitae are in section 07.

### 5.3 The field and the baseline

The field of the project is information security, and in particular cryptographic data protection in distributed streaming data platforms. The baseline knowledge and capability in the field at the start of the project is described below.

Streaming databases at the start of the project protected tenant data in two ways. Data was encrypted in transit and at rest using envelope encryption with keys held in a cloud key management service. Access to data was enforced in the query layer by row-level and column-level policies. These approaches were well known and generally available. Under them, however, the query engine and its state stores handled plaintext. The consequence was that a compromise of an engine process exposed the data of every tenant on that node. No readily available solution existed to remove the engine from the trusted computing base.

The academic literature described searchable, deterministic and order-revealing encryption schemes. These were known to leak information, and published attacks demonstrated recovery of plaintext values from frequency and ordering patterns. The literature did not address streaming windows, state stores, or rebalancing of partitions. No product on the market offered encrypted windowed aggregation and joins at streaming speeds, and the company's searches of the literature and of vendor documentation did not identify any.

Trusted execution environments were considered and were not suitable. The company's customers deploy on their own infrastructure, which frequently does not provide the necessary hardware, and the performance of enclave-based systems under streaming workloads was not known to meet the project's requirements.

### 5.4 The advance sought

The advance sought was a novel and industry-leading capability: a streaming database in which tenant data remains encrypted within the query engine and its state, with quantified and bounded leakage, and with practical performance. The company sought to achieve an appreciable advance in overall knowledge and capability in the field, in three respects.

First, the company sought a method to execute windowed grouping and joins over encrypted keys at not less than 60% of plaintext throughput, with leakage bounded to a level that resisted inference attack. Second, the company sought a method for online rotation of tenant keys in a log-structured state store that held 99th percentile processing latency below 500 milliseconds during rotation, and which could not leave any segment undecryptable after failure. Third, the company sought a tamper-evident audit log that remained verifiable when partition ownership changed.

The advance is an advance in the field of information security. It is not an advance of the company's own products alone. The knowledge gained about the leakage of windowed tags and the behaviour of compaction-driven re-encryption was new and was not readily deducible by a competent professional.

### 5.5 The technological uncertainties

The following technological uncertainties were identified at the start of the project and were not resolved until the work described below was complete.

**Uncertainty 1: bounded leakage of grouping tags.** It was not known whether deterministic tags used as grouping keys could be designed so that frequency and inference attacks could not recover plaintext values, while still allowing joins between adjacent windows. A competent professional could not readily determine this from the literature.

**Uncertainty 2: throughput of tag derivation.** It was not known whether tag derivation, which is required for every record, could be made efficient enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was uncertain whether tenant keys could be rotated in a running log-structured state store without stalling processing, and without leaving segments that could not be decrypted after a crash during rotation.

**Uncertainty 4: verifiable audit across rebalancing.** It was uncertain whether a hash-chained audit log could be made continuously verifiable when partition ownership moved between nodes.

These uncertainties were technological, not commercial. They concerned whether a system could be built, not whether it could be sold.

### 5.6 Methodology

The company adopted a systematic methodology throughout the project. For each uncertainty a hypothesis was formulated, a design was prepared and recorded in an architecture decision record, a prototype was built, and the prototype was tested against measurable criteria. Results were recorded in numbered benchmark reports, reviewed by the competent professionals, and used to decide whether to proceed, to revise the design or to abandon an approach. The use of a systematic approach ensured that the work was properly directed at resolving the uncertainties.

Adversarial testing was central. The company built a harness of learned and statistical inference attacks, and used it to measure the leakage of each candidate design against synthetic datasets with realistic skew. Performance was measured on isolated clusters using repeatable workloads. Fault injection was used to test the resilience of key rotation and audit verification. Each iteration was assessed against its criteria before the next was begun.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The project began on 1 July 2024 with a kick-off meeting and definition of the threat model, which was documented by the product manager and approved by the competent professionals (QDS-ADR-01, 3 July 2024). The team then began work on Uncertainty 1.

During July and August 2024 the team developed a first design in which grouping keys were replaced with deterministic tags derived by a keyed pseudo-random function. A prototype was integrated into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer built the first version of the inference-attack harness, and the data scientist prepared synthetic datasets with realistic skew.

The first iteration was tested on 29 August 2024 (QDS-BM-01). The attack harness recovered the large majority of the most frequent values from the static tags. This iteration was therefore unsuccessful, and the design was abandoned. A second iteration, in which tags were salted per window, was tested in the same report. It reduced recovery to a level close to chance, but it prevented joins across windows because tags from different windows could not be compared.

The team then convened a design review on 11 September 2024 at which the competent professionals concluded that neither design resolved Uncertainty 1. An independent review of the leakage model was commissioned from a UK cryptography consultant, who spent one day reviewing the model and attack harness on 12 September 2024. The review confirmed the approach to measuring leakage and recommended extending the attack models. By 30 September 2024 the harness had been extended and the team had defined the next design direction.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

In October 2024 the team designed bridge tokens, which are derived at window close and allow tags from adjacent windows to be compared without exposing equivalence across non-adjacent windows (QDS-ADR-06, 9 October 2024). The design was prototyped in November 2024 (QDS-KEY-160 to QDS-KEY-188).

Testing on 14 November 2024 (QDS-BM-02) showed that recovery by the attack harness fell to a low level, and the leakage was bounded to adjacent window pairs. Join throughput, however, was 38% of plaintext, below the 60% target. Uncertainty 1 was therefore partly resolved, and Uncertainty 2 became the focus.

Between December 2024 and January 2025 the team investigated vectorised derivation of tags using hardware-accelerated primitives, batching of derivation across records, and caching of tags for hot keys. Several approaches were tried and measured. Caching improved throughput on skewed workloads but was found to alter the leakage profile, and the team therefore reconfigured the cache so that cached entries expired with the window. The combination of batching and window-scoped caching was tested on 29 January 2025 (QDS-BM-03). Throughput reached 64% of plaintext and the leakage bound was unchanged. Uncertainties 1 and 2 were resolved.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

The team turned to Uncertainty 3 in early February 2025. The first design (QDS-ADR-11, 4 February 2025) re-encrypted segments in the state store in a background thread when a tenant key was rotated. The prototype was tested on 20 February 2025 (QDS-BM-04). During rotation, 99th percentile latency rose to more than four seconds because re-encryption competed with compaction for input and output bandwidth. This iteration did not meet the target and was abandoned.

The team then redesigned the approach so that re-encryption was carried out as part of compaction and was rate limited, with a per-segment manifest recording the key version (QDS-ADR-13, 27 February 2025). The prototype was tested on 28 March 2025 (QDS-BM-05). The 99th percentile latency remained below 380 milliseconds during rotation. Fault injection, in which processes were killed during rotation 1,200 times, left no segment undecryptable. Uncertainty 3 was resolved.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

From April 2025 the team worked on Uncertainty 4. A hash-chained audit log was prototyped for each partition, with periodic Merkle checkpoints. The first design was found, on review of results on 6 May 2025 (QDS-ADR-17), to break chain continuity when partition ownership moved between nodes. The team then designed signed checkpoint hand-over records, in which the outgoing owner signs a final checkpoint that the incoming owner uses as the root of its chain. The design was verified across 500 rebalancing events in a test cluster, including rebalances during key rotation, and verification succeeded for every event (QDS-BM-07, 12 June 2025). Uncertainty 4 was resolved.

In the final weeks of June 2025 the team completed integration testing of the three capabilities together, repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025), and prepared the hand-over document. The project's research phase ended on 27 June 2025.

---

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

---

## 6. Costs

### 6.1 Basis of preparation

This section sets out the qualifying expenditure claimed for the accounting period from 1 July 2024 to 30 June 2025. The figures are taken from the company's payroll records, purchase ledger, supplier invoices and time records, and have been reconciled to the management accounts. Employer's National Insurance is calculated on the 2024-25 and 2025-26 rates as applicable to each payroll month, and employer's pension contributions are the contributions paid to the company's workplace scheme. All costs claimed relate to the KEYSTONE project, and no cost is claimed twice.

### 6.2 Staff costs

The table lists each employee whose time was apportioned to KEYSTONE. The total is salary plus employer's National Insurance plus employer's pension contribution. The R&D percentage is the proportion of the employee's working time spent on KEYSTONE, and the claimed amount is the total multiplied by that percentage.

| Ref | Name | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |
|---|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Daniel Aldous-Reeve | CTO | £108,000 | £15,450 | £5,400 | £128,850 | 20% | £25,770 |
| S02 | Nadia Okonkwo-Hale | QA Engineer | £53,000 | £7,200 | £2,650 | £62,850 | 50% | £31,425 |
| S03 | Callum Threlfall | Principal Engineer | £91,000 | £12,900 | £4,550 | £108,450 | 60% | £65,070 |
| S04 | Mei-Ling Forsythe | ML Engineer | £79,500 | £11,175 | £3,975 | £94,650 | 90% | £85,185 |
| S05 | Joseph Abara | Software Engineer | £62,500 | £8,625 | £3,125 | £74,250 | 30% | £22,275 |
| S06 | Sunita Marchetti | Principal Engineer | £88,500 | £12,525 | £4,425 | £105,450 | 60% | £63,270 |
| S07 | Gareth Pyment | DevOps Engineer | £70,500 | £9,825 | £3,525 | £83,850 | 70% | £58,695 |
| S08 | Tobias Lindqvist-Hart | Principal Engineer | £96,000 | £13,650 | £4,800 | £114,450 | 70% | £80,115 |
| S09 | Elena Bradwell | Senior Software Engineer | £81,500 | £11,475 | £4,075 | £97,050 | 30% | £29,115 |
| S10 | Rhys Kettering | Senior Software Engineer | £72,000 | £10,050 | £3,600 | £85,650 | 50% | £42,825 |
| S11 | Dr Anika Sorensen-Pike | Principal Engineer | £99,000 | £14,100 | £4,950 | £118,050 | 80% | £94,440 |
| S12 | Oliver Nwosu | Data Scientist | £67,000 | £9,300 | £3,350 | £79,650 | 60% | £47,790 |
| S13 | Hannah Prestwick | Product Manager | £75,000 | £10,500 | £3,750 | £89,250 | 50% | £44,625 |
| **Total staff** | | | | | | | | **£690,600** |


### 6.3 Other qualifying expenditure

| Category | Description | Claimed |
|---|---|---:|
| Externally provided workers | Cryptography and statistical testing contractors, supplied by Calderwood Technical Resources Ltd | £84,000 |
| Externally provided workers | Test engineers, supplied by Ashgrove Staffing Ltd | £45,400 |
| Contracted-out R&D | One-day independent review of the leakage model and attack harness, Fenwick Applied Cryptography (unconnected sole trader), 12 September 2024 | £1,200 |
| Consumables | Hardware security tokens and smart-card readers used in key ceremony tests | £500 |
| Software | Protocol fuzzing suite licence | £18,400 |
| Software | Performance profiling licence | £9,200 |
| Software | Static code analysis licence | £12,600 |
| Software | Statistical modelling licences | £14,400 |
| Data licences and cloud computing | Cloud compute for experimental clusters | £78,900 |
| Data licences and cloud computing | Licensed synthetic and reference datasets | £14,500 |
| Data licences and cloud computing | Cloud storage and data transfer for experiments | £8,000 |
| Other | None | £0 |

### 6.4 Summary of qualifying expenditure

| Category | Claimed |
|---|---:|
| Staff costs | £690,600 |
| Externally provided workers | £129,400 |
| Contracted-out R&D (subcontractors) | £1,200 |
| Consumables | £500 |
| Software | £54,600 |
| Data licences and cloud computing | £101,400 |
| Other | £0 |
| **Total qualifying expenditure** | **£977,700** |

### 6.5 Apportionment of staff time

Staff time was apportioned to KEYSTONE using weekly time records held in the company's ticketing system, in which each engineer records time against project codes. For each employee the percentage represents the proportion of the working year spent on KEYSTONE. The percentages for the principal engineers range from 60% to 80%, reflecting their leadership of the design and prototyping work. The ML engineer spent 90% of the period on the inference-attack harness. The CTO spent 20% of his time on technical direction and review, and the product manager 50% on the threat model and measurable criteria. A sample timesheet extract is in section 07.

Time spent on maintenance of existing releases, production support, recruitment, management and general administration is excluded from the percentages.

### 6.6 Externally provided workers

The company engaged contractors through two UK agencies. Contractors worked under the direction of the company's principal engineers and used the company's systems. The costs claimed are the amounts invoiced for the workers' time spent on KEYSTONE. Both agencies are UK companies unconnected to the company, and the company has confirmed that the workers are not directly engaged by it. The amount claimed is the amount paid.

### 6.7 Subcontracted research

One subcontract was placed with an unconnected UK sole trader, Fenwick Applied Cryptography, for a one-day review of the leakage model. The claimed figure is £1,200. The work was in the United Kingdom and the company directed the content of the review.

### 6.8 Consumables, software, data and cloud

Consumables are limited to hardware security tokens and smart-card readers used in the key ceremony tests, which were consumed in the project. Software costs are for licences used in the experiments and in the analysis of results. Data licences and cloud computing costs are the costs of the cloud environments created for experiments and of the licensed datasets, drawn from the supplier invoices listed in section 07. Cloud environments used for production hosting are not claimed.

### 6.9 Relief computation

The company is a small, loss-making company and the claim is made under the merged scheme.

| Item | Figure |
|---|---:|
| Qualifying expenditure | £977,700 |
| Total relevant expenditure (as stated) | £3,891,000 |
| R&D intensity (qualifying expenditure ÷ total relevant expenditure) | 25.1% |
| ERIS threshold | 30% |
| Scheme applicable | Merged scheme |
| Expenditure credit at 20% | £195,540 |
| Notional corporation tax at 19% | £37,153 |
| Net benefit | £158,387 |

Total relevant expenditure of £3,891,000 is the company's total expenditure for the period as shown in its management accounts. It comprises payroll, contractor and supplier costs of £2,937,000, and £954,000 charged by Quillmere Platform Services Ltd for hosting, facilities and management services. As the intensity of 25.1% is below the 30% threshold, enhanced relief for R&D intensive companies is not claimed.

The company's turnover for the period was £2,600,000 and its trading loss before R&D relief was £332,000. The expenditure credit is used to discharge the company's liabilities and any balance is paid, and the benefit shown is after notional corporation tax.

### 6.10 Exclusions

The company has excluded the cost of production hosting, customer support, sales and marketing, the time of non-engineering staff, and all engineering time not spent on KEYSTONE. Costs incurred after the hand-over on 27 June 2025 are excluded.

### 6.11 Fees

Brightwater Relief Partners Ltd is paid a contingent fee of 25% of the relief obtained. The fee is not included in the qualifying expenditure.

---

## 7. Appendices

### 7.1 Curriculum vitae: Dr Anika Sorensen-Pike (competent professional)

**Role:** Principal Engineer (security and cryptography)
**Education:** DPhil in applied cryptography (UK university); MEng in computer science.
**Experience:** Twelve years in secure data systems. Four years as a research engineer at a cloud database vendor working on encrypted indexes; three years as a security architect at a financial data provider; joined the company in 2019.
**Relevant publications and work:** Five peer-reviewed papers on searchable encryption and leakage analysis; co-author of an internal threat modelling standard for multi-tenant data platforms.
**Role in KEYSTONE:** Technical lead for the grouping-tag and leakage work; reviewed all benchmark reports; co-signed the competent professional statement.

### 7.2 Curriculum vitae: Tobias Lindqvist-Hart (competent professional)

**Role:** Principal Engineer (distributed systems)
**Education:** MSc in distributed computing; BSc in mathematics.
**Experience:** Fifteen years in distributed database engineering, including nine years on log-structured storage engines and replication. Joined the company in 2018 and leads the design of state management.
**Role in KEYSTONE:** Technical lead for key rotation and the audit log; reviewed the rotation and rebalancing test results; co-signed the competent professional statement.

### 7.3 Evidence index

| ID | Date | Description |
|---|---|---|
| QDS-BOARD-24 | 24 June 2024 | Board minute approving the KEYSTONE project |
| QDS-ADR-01 | 3 July 2024 | Threat model and project objectives |
| QDS-KEY-112 to 131 | July to August 2024 | Tickets: deterministic tag prototype and attack harness |
| QDS-BM-01 | 29 August 2024 | Benchmark: static and per-window tags against inference attack |
| QDS-REV-01 | 12 September 2024 | Independent review note: leakage model |
| QDS-ADR-06 | 9 October 2024 | Bridge token design |
| QDS-KEY-160 to 188 | October to November 2024 | Tickets: bridge token prototype |
| QDS-BM-02 | 14 November 2024 | Benchmark: bridge tokens, leakage and join throughput |
| QDS-BM-03 | 29 January 2025 | Benchmark: batched derivation and window-scoped caching |
| QDS-ADR-11 | 4 February 2025 | Background re-encryption design |
| QDS-BM-04 | 20 February 2025 | Benchmark: rotation latency, background design |
| QDS-ADR-13 | 27 February 2025 | Compaction-driven rotation design |
| QDS-BM-05 | 28 March 2025 | Benchmark: rotation latency and fault injection |
| QDS-ADR-17 | 6 May 2025 | Audit log continuity review |
| QDS-BM-07 | 12 June 2025 | Verification across 500 rebalancing events |
| QDS-BM-08 | 24 June 2025 | Integrated leakage and throughput measurement |
| QDS-HO-01 | 27 June 2025 | Hand-over document to product engineering |
| QDS-TS-2024-25 | 1 July 2024 to 30 June 2025 | Weekly time records, project code QDS-KEY |

### 7.4 Timesheet extract, March 2025

The extract shows the standard working month of 160 hours and the hours recorded against QDS-KEY for each employee. The percentages are those used in the claim.

| Ref | Name | Available hours | R&D hours | R&D % |
|---|---|---:|---:|---:|
| S01 | Daniel Aldous-Reeve | 160 | 32 | 20% |
| S02 | Nadia Okonkwo-Hale | 160 | 80 | 50% |
| S03 | Callum Threlfall | 160 | 96 | 60% |
| S04 | Mei-Ling Forsythe | 160 | 144 | 90% |
| S05 | Joseph Abara | 160 | 48 | 30% |
| S06 | Sunita Marchetti | 160 | 96 | 60% |
| S07 | Gareth Pyment | 160 | 112 | 70% |
| S08 | Tobias Lindqvist-Hart | 160 | 112 | 70% |
| S09 | Elena Bradwell | 160 | 48 | 30% |
| S10 | Rhys Kettering | 160 | 80 | 50% |
| S11 | Dr Anika Sorensen-Pike | 160 | 128 | 80% |
| S12 | Oliver Nwosu | 160 | 96 | 60% |
| S13 | Hannah Prestwick | 160 | 80 | 50% |


### 7.5 Supplier and invoice list

| Supplier | Invoice ref | Date | Description | Amount |
|---|---|---|---|---:|
| Calderwood Technical Resources Ltd | CTR-4471 | 30 September 2024 | Contract cryptography and statistics testers, Q1 | £21,000 |
| Calderwood Technical Resources Ltd | CTR-4602 | 31 December 2024 | As above, Q2 | £21,000 |
| Calderwood Technical Resources Ltd | CTR-4733 | 31 March 2025 | As above, Q3 | £21,000 |
| Calderwood Technical Resources Ltd | CTR-4890 | 27 June 2025 | As above, Q4 | £21,000 |
| Ashgrove Staffing Ltd | ASH-2216 | 31 December 2024 | Test engineers, July to December 2024 | £22,700 |
| Ashgrove Staffing Ltd | ASH-2341 | 27 June 2025 | Test engineers, January to June 2025 | £22,700 |
| Fenwick Applied Cryptography | FAC-009 | 13 September 2024 | One-day leakage model review | £1,200 |
| Hardware token supplier | HT-1173 | 2 October 2024 | Security tokens and readers | £500 |
| Fuzzing suite vendor | FZ-2024-08 | 1 August 2024 | Annual licence | £18,400 |
| Profiling vendor | PR-5530 | 15 July 2024 | Annual licence | £9,200 |
| Code analysis vendor | CA-0871 | 1 September 2024 | Annual licence | £12,600 |
| Statistics software vendor | ST-3305 | 1 October 2024 | Licences | £14,400 |
| Cloud provider | Monthly invoices | July 2024 to June 2025 | Experimental clusters (compute) | £78,900 |
| Dataset licensor | DL-212 | 5 August 2024 | Synthetic and reference datasets | £14,500 |
| Cloud provider | Monthly invoices | July 2024 to June 2025 | Storage and transfer for experiments | £8,000 |

### 7.6 Director's declaration

I, Rosalind Achterberg, Chief Executive Officer and director of Quillmere Data Ltd, declare that the information in this claim is, to the best of my knowledge and belief, correct and complete. The costs claimed relate to research and development carried out by the company in the United Kingdom during the accounting period from 1 July 2024 to 30 June 2025, and the company has not claimed any cost more than once.

Signed: Rosalind Achterberg
Date: 16 May 2026
