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

Quillmere Data Ltd's one R&D project for the period is KEYSTONE, a new secure multi-tenant streaming database feature in information security. It provides cryptographic access enforcement at query time over encrypted streaming data, with leakage held within bounds, online key rotation and a tamper-evident audit trail. Section 05 describes it in full.

### Cost categories

Thirteen employees make up the staff costs of £690,600, each apportioned to the project by time. Other qualifying expenditure totals £287,100: externally provided workers (£129,400), a contracted-out review (£1,200), consumables (£500), software (£54,600), and data licences and cloud computing (£101,400). The full schedules are in section 06.

### Basis of the claim

Quillmere Data Ltd was after a real advance in general knowledge and capability in information security as it applies to data platforms. The work was industry-leading and tackled a problem for which there was no readily available answer. Competent professionals directed the work in the United Kingdom. This is the company's first claim under the merged scheme, although it has claimed R&D relief in earlier periods. For the advance, the uncertainties and the systematic approach, see the Additional Information Form in section 03 and the technical narrative in section 05.

### Declaration

The company makes this claim itself, using figures drawn from its payroll records, purchase ledger and time records. The director's declaration is in section 07.

---

## 2. Claim Notification

This claim does not need a claim notification form. The company's earlier R&D claim was for an accounting period that began within the three years before the start of this claim period, which takes the company outside the duty to notify HMRC before claiming. The last claim the company made covered the accounting period that ended 30 June 2023.

| Item | Detail |
|---|---|
| Company | Quillmere Data Ltd |
| Accounting period of claim | 1 July 2024 to 30 June 2025 |
| Most recent previous claim period | 1 July 2022 to 30 June 2023 |
| Notification required | No |
| Reason | Claim made within three years of an earlier claim |
| Date of claim | 16 May 2026 |
| Period end to claim date | Within two years of the end of the period |

No notification was filed for this period, and the company says none is outstanding. Amendments to the company tax return for the period can be made within 24 months of the period end, so the claim is in time up to 30 June 2027.

Brightwater Relief Partners Ltd is the company's agent under a standard authority (64-8) dated 2 March 2026. Before filing, the agent checked the claim history and is satisfied that no notification is required.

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

**Baseline.** Streaming data platforms at the start of the project encrypted data in transit and at rest using envelope encryption with a cloud key management service, and enforced access control in the query layer. The query engine, though, worked on plaintext, so compromising the engine exposed every tenant's data. Searchable and property-preserving schemes were described in the academic literature but were believed to leak under frequency and inference attacks. No ready-made solution could run windowed grouping and joins over encrypted data at streaming speeds, and existing platforms offered neither online rotation of tenant keys inside a running state store nor a verifiable audit trail that survived partition rebalancing.

**Advance sought.** The company wanted an appreciable advance in overall knowledge and capability in information security, through a new, industry-leading streaming database capability in which tenant data stays encrypted inside the query engine and its state stores. Specifically, it aimed to run windowed aggregation and join operations over encrypted keys, with leakage measured and bounded, at no less than 60% of plaintext throughput; to rotate tenant keys online with 99th percentile latency under 500 milliseconds; and to keep a tamper-evident audit log verifiable across partition rebalancing. The advance is in information security as a field, not merely for the company.

**Uncertainties.** Nobody knew at the outset whether leakage from deterministic grouping tags could be bounded to a level that resists inference attack while joins across adjacent windows stayed possible. Whether tag derivation could be made fast enough for the throughput target was also unknown, as was whether keys could be rotated online in a log-structured state store without stalling processing or leaving undecryptable segments after a failure. Whether a hash-chained audit log could be verified across rebalancing of partition ownership was uncertain too. A competent professional could not readily have said in advance whether the combined capability was achievable, and neither the published literature nor any available product could answer the question.

**How and when the uncertainties were resolved.** Between 1 July 2024 and 27 June 2025 the uncertainties were worked through by a systematic programme of design, prototyping, adversarial testing and measurement. From July to September 2024 static and per-window deterministic tags were evaluated against an inference-attack harness (QDS-BM-01). Bridge tokens and vectorised tag derivation followed between October 2024 and January 2025, reaching 64% of plaintext throughput (QDS-BM-03, 29 January 2025). Online key rotation driven by compaction was designed and tested between January and March 2025, meeting the latency target (QDS-BM-05, 28 March 2025). The audit log was developed and verified across 500 rebalancing events from April to June 2025 (QDS-BM-07, 12 June 2025). By 27 June 2025 the advance had been achieved and the uncertainties resolved.

---

## 4. Company Background

### 4.1 The company

Founded in England on 9 March 2016 by Rosalind Achterberg and Daniel Aldous-Reeve, who are still its directors, Quillmere Data Ltd ("Quillmere" or "the company") makes TidalLog, a streaming database and data platform for regulated organisations. It takes in event streams, keeps materialised views continuously up to date and answers standard SQL queries over both live and historical data. Most of its customers are financial services firms, health data processors and public sector bodies. They run TidalLog on their own Kubernetes clusters or take it as a managed service.

Based in a leased office and engineering floor in Harrowmere, the company has no overseas subsidiaries, and every bit of the R&D in this claim was done in the United Kingdom. The company had 43 people on its payroll at period end, 29 of them in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

The two founders hold 61% of the shares together, a venture investor holds 27% and an employee share scheme holds 12%. The company is a small company for the purposes of the R&D relief provisions.

The company shares common ownership with Quillmere Platform Services Ltd ("QPS"). QPS runs the shared production hosting estate, provides facilities and management services across both companies, and employs the company's customer support staff. It does no R&D, and none of its costs are in the qualifying expenditure. The management accounts show that QPS charged Quillmere Data Ltd £954,000 in the period for hosting, facilities and management services.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has been loss-making since its Series A round in 2021, as it has put money into the product. KEYSTONE's capabilities should help it move towards larger regulated customers that need demonstrable tenant isolation.

### 4.4 Funding

Equity investment is the company's source of funding. It received no grant funding and no subsidised financing in the period. The project was not the subject of any customer-funded development contract, and the company has not received state aid for the activities claimed.

### 4.5 Staff and organisation

Daniel Aldous-Reeve, the Chief Technology Officer, leads engineering. Reporting to him, three principal engineers form the security and cryptography group: Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall. They set the technical direction of KEYSTONE. Sunita Marchetti, a fourth principal engineer, runs the storage and state-store team and also contributed to the key rotation work. Elena Bradwell and Rhys Kettering, senior software engineers, and Joseph Abara, a software engineer, developed the prototypes.

On the testing side, Mei-Ling Forsythe, an ML engineer, built the adversarial inference harness, and Oliver Nwosu, a data scientist, carried out the statistical analysis of leakage. Nadia Okonkwo-Hale, a QA engineer, designed the fault-injection tests, and Gareth Pyment, a DevOps engineer, built and ran the test clusters. Hannah Prestwick, a product manager, worked with customers to define the threat model and kept the requirements up to date.

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart are the competent professionals for the project, and section 07 holds their curricula vitae.

### 4.6 Facilities

The Harrowmere engineering floor hosted the R&D, including a dedicated test laboratory with eight physical servers on an isolated network. Larger experiments ran in rented cloud environments that were created for each test and torn down afterwards. The isolated network served fault-injection work and key ceremony tests, in which hardware security tokens authorised key operations.

### 4.7 Previous claims and quality management

Earlier relief was claimed for work on the storage engine (period ended 30 June 2022) and on query planning (period ended 30 June 2023). KEYSTONE, which began on 1 July 2024, is a separate project. Engineering work is tracked in a ticketing system where each ticket belongs to a project code, and all KEYSTONE work sits under QDS-KEY. Time is recorded weekly against project codes in that system. Design decisions are logged in numbered architecture decision records (QDS-ADR), and measurement results in numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

Several vendors sell streaming databases in the TidalLog market, and the company's leading position in security is a major part of its pitch to regulated customers. On 24 June 2024 the board approved KEYSTONE. Its reasoning was that the technical work was uncertain and that the benefits would only be realised if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability are separate from the project and are not part of this claim.

---

## 5. Technical Narrative

### 5.1 Introduction

Quillmere Data Ltd's R&D in the accounting period 1 July 2024 to 30 June 2025 is described here. The company ran a single project, KEYSTONE, in information security. Its aim was an appreciable advance in overall knowledge and capability in information security as applied to streaming data platforms. The work was novel, industry-leading and technically uncertain, and there was no readily available solution.

Work started on 1 July 2024, about a week after the board approved the project on 24 June 2024. The core research phase ended on 27 June 2025, when the validated designs were handed to the product engineering team. Everything described here was carried out in the United Kingdom, by company employees and by externally provided workers who took direction from the company.

### 5.2 Competent professionals

The project was directed by two principal engineers, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, both competent professionals in information security and distributed systems. Dr Sorensen-Pike holds a doctorate in applied cryptography and has twelve years in secure data systems behind her. Mr Lindqvist-Hart brings fifteen years of distributed database engineering and security architecture. They defined the technical objectives, judged the results of each iteration and decided whether each uncertainty had been resolved. Their curricula vitae appear in section 07.

### 5.3 The field and the baseline

The project belongs to information security, and more narrowly to cryptographic data protection in distributed streaming data platforms. Below is what the field knew and could do at the start.

Streaming databases protected tenant data in two ways when the project began. Envelope encryption, with keys held in a cloud key management service, covered data in transit and at rest. Row-level and column-level policies in the query layer governed access. Both were well known and generally available. The catch was that the query engine and its state stores handled plaintext, so one compromised engine process exposed every tenant on its node. No ready-made solution removed the engine from the trusted computing base.

The academic literature described searchable, deterministic and order-revealing encryption schemes, which were known to leak, and published attacks recovered plaintext values from frequency and ordering patterns. Nothing in the literature covered streaming windows, state stores or partition rebalancing. No product on the market offered encrypted windowed aggregation and joins at streaming speed, and the company's searches of the literature and of vendor documentation found none.

Trusted execution environments were considered and set aside. Customers deploy on their own infrastructure, which often lacks the necessary hardware, and nobody knew whether enclave-based systems could meet the project's requirements under streaming workloads.

### 5.4 The advance sought

What the company wanted was a novel, industry-leading capability: a streaming database in which tenant data stays encrypted within the query engine and its state, with leakage quantified and bounded, and with practical performance. It hoped to make an appreciable advance in overall knowledge and capability in the field along three lines.

The first was a way to run windowed grouping and joins over encrypted keys at not less than 60% of plaintext throughput, with leakage bounded to a level that resisted inference attack. The second was online rotation of tenant keys in a log-structured state store, keeping 99th percentile processing latency below 500 milliseconds during rotation and never leaving a segment undecryptable after failure. The third was a tamper-evident audit log that stayed verifiable when partition ownership changed.

The advance is in the field of information security and is not merely an advance for the company's own products. The knowledge gained about leakage from windowed tags and about compaction-driven re-encryption was new, and a competent professional could not readily have deduced it.

### 5.5 The technological uncertainties

Four technological uncertainties were identified at the start and were not resolved until the work below was complete. They were technological, not commercial: the question was whether a system could be built, not whether it could be sold.

**Uncertainty 1: bounded leakage of grouping tags.** Deterministic tags used as grouping keys might or might not be designed so that frequency and inference attacks could not recover plaintext, while still allowing joins between adjacent windows. A competent professional could not readily tell from the literature.

**Uncertainty 2: throughput of tag derivation.** Tag derivation is needed for every record. It was not known whether it could be made efficient enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was uncertain whether tenant keys could be rotated in a running log-structured state store without stalling processing, and without leaving segments that could not be decrypted after a crash during rotation.

**Uncertainty 4: verifiable audit across rebalancing.** It was uncertain whether a hash-chained audit log could be made continuously verifiable when partition ownership moved between nodes.

### 5.6 Methodology

The company used a systematic method throughout. Each uncertainty got a hypothesis, a design recorded in an architecture decision record, a prototype, and a test against measurable criteria. Benchmark reports recorded the results, the competent professionals reviewed them, and each result decided whether to proceed, revise the design or abandon the approach. That discipline kept the work pointed at the uncertainties.

Adversarial testing was central. The company built a harness of learned and statistical inference attacks and used it to measure each candidate design's leakage on synthetic datasets with realistic skew. Performance was measured on isolated clusters with repeatable workloads. Fault injection tested how key rotation and audit verification held up under failure. Each iteration was assessed against its criteria before the next began.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The threat model was agreed at a kick-off meeting on 1 July 2024, documented by the product manager, and approved by the competent professionals (QDS-ADR-01, 3 July 2024). Work on Uncertainty 1 then began.

Through July and August 2024 the team built a first design, in which grouping keys were swapped for deterministic tags derived by a keyed pseudo-random function. The prototype was integrated into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer built the first inference-attack harness, and the data scientist prepared synthetic datasets with realistic skew. That first iteration was tested on 29 August 2024 (QDS-BM-01). The attack harness recovered the large majority of the most frequent values from the static tags, so the iteration failed and the design was abandoned. The same report tested a second iteration, with tags salted per window. Recovery dropped to close to chance, but tags from different windows could no longer be compared, which prevented joins across windows.

On 11 September 2024 a design review concluded that neither design resolved Uncertainty 1. A UK cryptography consultant was commissioned to review the leakage model independently, spending one day on the model and attack harness on 12 September 2024. The review confirmed the way leakage was measured and recommended extending the attack models. By 30 September 2024 the harness had been extended and the next design direction was defined.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

Bridge tokens were designed in October 2024. They are derived when a window closes, and they let tags from adjacent windows be compared without exposing equivalence across non-adjacent windows (QDS-ADR-06, 9 October 2024). A prototype was built in November 2024 (QDS-KEY-160 to QDS-KEY-188). Testing on 14 November 2024 (QDS-BM-02) found recovery by the attack harness had fallen to a low level and that leakage was bounded to adjacent window pairs. Join throughput, however, was 38% of plaintext, under the 60% target. Uncertainty 1 was therefore partly resolved, and Uncertainty 2 became the focus.

Between December 2024 and January 2025 the team looked at three things: vectorised derivation of tags using hardware-accelerated primitives, batching derivation across records, and caching tags for hot keys. Each was tried and measured. Caching helped throughput on skewed workloads but changed the leakage profile, so the cache was reconfigured to expire entries with their window. Batching combined with window-scoped caching was tested on 29 January 2025 (QDS-BM-03). Throughput reached 64% of plaintext, and the leakage bound did not change. Uncertainties 1 and 2 were resolved.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

In early February 2025 the team moved to Uncertainty 3. The first design (QDS-ADR-11, 4 February 2025) re-encrypted state-store segments in a background thread whenever a tenant key rotated. On testing on 20 February 2025 (QDS-BM-04), 99th percentile latency rose above four seconds during rotation, because re-encryption competed with compaction for input and output bandwidth. The iteration missed the target and was abandoned.

The team then redesigned the approach (QDS-ADR-13, 27 February 2025). Re-encryption became part of compaction and was rate limited, and a per-segment manifest recorded the key version. On 28 March 2025 the prototype was tested (QDS-BM-05). The 99th percentile latency stayed below 380 milliseconds during rotation. In fault injection, processes were killed during rotation 1,200 times, and no segment was left undecryptable. Uncertainty 3 was resolved.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

From April 2025 the team worked on Uncertainty 4, prototyping a hash-chained audit log for each partition with periodic Merkle checkpoints. On 6 May 2025 review of the results (QDS-ADR-17) showed that the first design broke chain continuity when partition ownership moved between nodes. The team then designed signed checkpoint hand-over records. The outgoing owner signs a final checkpoint, and the incoming owner uses it as the root of its own chain. The design was checked across 500 rebalancing events in a test cluster, including rebalances during key rotation, and verification succeeded for every event (QDS-BM-07, 12 June 2025). Uncertainty 4 was resolved.

In the last weeks of June 2025 the team ran integration tests on the three capabilities together, repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025), and prepared the hand-over document. The research phase ended on 27 June 2025.

---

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

---

## 6. Costs

### 6.1 Basis of preparation

This section gives the qualifying expenditure for the accounting period 1 July 2024 to 30 June 2025. Payroll records, the purchase ledger, supplier invoices and time records supply the figures, which were reconciled to the management accounts. Employer's National Insurance uses the 2024-25 and 2025-26 rates applicable to each payroll month, and employer's pension is what was paid into the company's workplace scheme. Every cost claimed relates to KEYSTONE, and no cost is claimed twice.

### 6.2 Staff costs

The table covers each employee whose time was apportioned to KEYSTONE. An employee's total is salary plus employer's National Insurance plus employer's pension contribution. The R&D percentage is the share of their working time spent on KEYSTONE, and the claimed amount is that share of the total.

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

Weekly time records in the ticketing system, where each engineer logs time against project codes, were used to apportion staff time to KEYSTONE. Each percentage is the proportion of the working year the employee spent on the project. Principal engineers range from 60% to 80%, reflecting their leadership of design and prototyping. The ML engineer spent 90% of the period on the inference-attack harness. The CTO spent 20% of his time on technical direction and review, and the product manager 50% on the threat model and measurable criteria. A sample timesheet extract is in section 07. Upkeep of existing releases, production support, recruitment, management and general administration are left out of the percentages.

### 6.6 Externally provided workers

Two UK agencies supplied the contractors. The contractors took direction from the company's principal engineers and used the company's systems. The claim is the amount invoiced for their time on KEYSTONE. Both agencies are UK companies with no connection to the company, which has confirmed it does not engage the workers directly. The amount claimed is the amount paid.

### 6.7 Subcontracted research

A one-day review of the leakage model was subcontracted to Fenwick Applied Cryptography, an unconnected UK sole trader, for £1,200. The review was carried out in the United Kingdom, and the company directed what it covered.

### 6.8 Consumables, software, data and cloud

The consumables are the hardware security tokens and smart-card readers used in the key ceremony tests, which were used up in the project. Software costs cover licences used in experiments and in analysing results. Data licences and cloud computing cover the experimental cloud environments and the licensed datasets, as recorded in the supplier invoices in section 07. Cloud environments used for production hosting are not claimed.

### 6.9 Relief computation

The company is small and loss-making, and the claim is made under the merged scheme.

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

Total relevant expenditure is £3,891,000, the company's full spending for the period according to its management accounts. Of that, £2,937,000 is payroll, contractor and supplier cost, and £954,000 was charged by Quillmere Platform Services Ltd for hosting, facilities and management services. The intensity of 25.1% sits below the 30% threshold, so enhanced relief for R&D intensive companies is not claimed.

The company's turnover for the period was £2,600,000, and its trading loss before R&D relief was £332,000. The expenditure credit first discharges the company's liabilities, and any balance is paid out. The benefit shown is after notional corporation tax.

### 6.10 Exclusions

Production hosting, customer support, sales and marketing, the time of non-engineering staff, and all engineering time not spent on KEYSTONE are excluded. Costs incurred after the hand-over on 27 June 2025 are excluded too.

### 6.11 Fees

Brightwater Relief Partners Ltd is paid a contingent fee of 25% of the relief obtained. The fee is kept out of qualifying expenditure.

---

## 7. Appendices

### 7.1 Curriculum vitae: Dr Anika Sorensen-Pike (competent professional)

**Role:** Principal Engineer (security and cryptography)
**Education:** Doctorate (DPhil) in applied cryptography from a UK university, plus an MEng in computer science.
**Experience:** Has spent twelve years on secure data systems. Spent four years as a research engineer on encrypted indexes at a cloud database vendor, then three years as a security architect at a financial data provider before joining the company in 2019.
**Relevant publications and work:** Has five peer-reviewed papers on searchable encryption and leakage analysis to her name, and helped write an internal threat modelling standard for multi-tenant data platforms.
**Role in KEYSTONE:** Led the grouping-tag and leakage strand, read every benchmark report, and co-signed the competent professional statement.

### 7.2 Curriculum vitae: Tobias Lindqvist-Hart (competent professional)

**Role:** Principal Engineer (distributed systems)
**Education:** Holds an MSc in distributed computing and a BSc in mathematics.
**Experience:** Brings fifteen years of distributed database work, nine of them spent on log-structured storage engines and replication. Has been with the company since 2018 and now designs its state management.
**Role in KEYSTONE:** Served as technical lead for key rotation and the audit log, checked the rotation and rebalancing results, and co-signed the competent professional statement.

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

Each employee's QDS-KEY hours are set against a standard month of 160 hours in this extract. The same percentages appear in the claim.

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

As Chief Executive Officer and a director of Quillmere Data Ltd, I, Rosalind Achterberg, state that, so far as I know and believe, everything in this claim is accurate and complete. The costs are for R&D the company performed in the UK in the accounting period 1 July 2024 to 30 June 2025, and no cost appears more than once in the claim.

Signed: Rosalind Achterberg
Date: 16 May 2026
