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

In the period, Quillmere Data Ltd ran a single R&D project, which section 05 covers in detail.

1. **KEYSTONE.** A new, secure, multi-tenant streaming database feature in information security: cryptographic access enforcement at query time over encrypted streaming data, with leakage kept within bounds, online key rotation and a tamper-evident audit trail.

### Cost categories

The staff figure of £690,600 covers thirteen people, with each person's time apportioned to the project. The other qualifying expenditure, £287,100, is made up of externally provided workers (£129,400), a contracted-out review (£1,200), consumables (£500), software (£54,600) and data licences and cloud computing (£101,400). Section 06 contains the complete schedules.

### Basis of the claim

The aim of Quillmere Data Ltd was to reach a meaningful step forward in general knowledge and ability within information security as it applies to data platforms. Its industry-leading effort tackled a difficulty that had no ready-made answer. Competent professionals led the work, which took place in the UK. This is the company's first claim under the merged scheme, though it has claimed R&D relief in previous periods. Section 03 (the Additional Information Form) and section 05 (the technical narrative) explain the advance pursued, the uncertainties met and the methodical approach taken.

### Declaration

The company submits this claim itself. Its figures were drawn from payroll records, the purchase ledger and time records. Section 07 holds the director's declaration.

---

## 2. Claim Notification

No notification form was needed for this claim. The company's earlier R&D claim was for an accounting period that began within the three years before the start of this claim period, so the claim falls outside the requirement to notify HMRC before claiming. Its most recent claim covered the accounting period ended 30 June 2023.

| Item | Detail |
|---|---|
| Company | Quillmere Data Ltd |
| Accounting period of claim | 1 July 2024 to 30 June 2025 |
| Most recent previous claim period | 1 July 2022 to 30 June 2023 |
| Notification required | No |
| Reason | Claim made within three years of an earlier claim |
| Date of claim | 16 May 2026 |
| Period end to claim date | Within two years of the end of the period |

The company confirms that no notification was submitted for this period and none is pending. The claim is inside the window for amending the company tax return for the period, which runs 24 months from the period end, so the deadline is 30 June 2027.

Under a standard authority (64-8) dated 2 March 2026, Brightwater Relief Partners Ltd acts for the company. Before filing, the agent reviewed the company's claim history and concluded that no notification is required.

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

**Main field of science or technology.** Information security: cryptographic access control and data protection in distributed streaming data platforms.

**Baseline.** When the project began, streaming data platforms protected data by encrypting it in transit and at rest with envelope encryption, backed by a cloud key management service, and enforced access control in the query layer. In that setup the query engine works on plaintext, so compromising the engine exposes every tenant's data. Searchable and property-preserving encryption schemes appeared in academic work, yet they were thought to leak under frequency and inference attacks, and no ready-made product could handle windowed grouping and joins over encrypted data at streaming speed. Existing platforms also lacked online rotation of tenant keys inside a running state store and a verifiable audit trail that held up through partition rebalancing.

**Advance sought.** The company aimed for a meaningful advance in general knowledge and ability in information security, by building a new, leading-edge streaming database feature in which tenant data stays encrypted inside the query engine and its state stores. The goal was to run windowed aggregation and join operations over encrypted keys, with information leakage measured and kept within bounds, at no less than 60% of plaintext throughput; to rotate tenant keys online with a 99th percentile latency under 500 milliseconds; and to keep a tamper-evident audit log verifiable through partition rebalancing. The advance lies in information security rather than being a gain for the company alone.

**Uncertainties.** At the outset it was unclear whether leakage from deterministic grouping tags could be held to a level that resists inference attack while still allowing joins between neighbouring windows. It was also unknown whether tag derivation could be made quick enough to hit the throughput target. Whether keys could be rotated online in a log-structured state store, without stalling processing or leaving segments undecryptable after a failure, was uncertain, as was whether a hash-chained audit log could stay verifiable when partition ownership changed. A competent professional could not easily have predicted in advance whether the combined capability could be achieved. The published literature and no available product could settle these questions.

**How and when the uncertainties were resolved.** A methodical programme of design, prototyping, adversarial testing and measurement, running from 1 July 2024 to 27 June 2025, resolved the uncertainties. From July to September 2024 the company compared static and per-window deterministic tags against an inference-attack harness (QDS-BM-01). From October 2024 to January 2025 it built bridge tokens and vectorised tag derivation, reaching 64% of plaintext throughput (QDS-BM-03, 29 January 2025). From January to March 2025 it designed and tested online key rotation driven by compaction, which met the latency target (QDS-BM-05, 28 March 2025). From April to June 2025 it developed and checked the audit log across 500 rebalancing events (QDS-BM-07, 12 June 2025). The advance was reached and the uncertainties were settled by 27 June 2025.

---

## 4. Company Background

### 4.1 The company

Quillmere Data Ltd ("Quillmere" or "the company") was set up in England on 9 March 2016 by two founders, Rosalind Achterberg and Daniel Aldous-Reeve, who both remain directors. The firm builds and sells TidalLog, a streaming database and data platform aimed at regulated organisations. TidalLog takes in event streams, keeps continuously refreshed materialised views and handles standard SQL queries across live and historical data. Its customers are mainly financial services firms, health data processors and public sector bodies, which either run TidalLog on their own Kubernetes clusters or use it as a managed service.

The company operates from a leased office and engineering floor in Harrowmere. It has no overseas subsidiaries, and all the R&D covered by this claim took place in the UK. By period end, the company had 43 staff, 29 of them in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

Shares are owned by the two founders (61% together), a venture investor (27%) and an employee share scheme (12%). For R&D relief purposes the company counts as a small company.

Quillmere Platform Services Ltd ("QPS") shares common ownership with the company. QPS runs the shared production hosting estate, supplies facilities and management services to both companies, and employs the company's customer support staff. QPS does no R&D, and none of its costs are in the qualifying expenditure. In the period, QPS charged Quillmere Data Ltd £954,000 for hosting, facilities and management services, per the management accounts.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has run at a loss since its Series A round in 2021 while investing in the product. It expects KEYSTONE's capabilities to help it move up to larger regulated customers who need clear proof of tenant isolation.

### 4.4 Funding

Equity investment has funded the company. In the period it received no grants and no subsidised finance, and no customer-funded development contract covered the project. It has received no state aid for the activities claimed.

### 4.5 Staff and organisation

Daniel Aldous-Reeve, Chief Technology Officer, leads engineering. Under him, a security and cryptography group of three principal engineers, Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall, set KEYSTONE's technical direction. Sunita Marchetti, another principal engineer, heads the storage and state-store team and worked on key rotation. Elena Bradwell and Rhys Kettering (senior software engineers) and Joseph Abara (software engineer) built the prototypes. Mei-Ling Forsythe, an ML engineer, created the adversarial inference harness, with Oliver Nwosu, a data scientist, analysing leakage statistically. Nadia Okonkwo-Hale, a QA engineer, wrote the fault-injection tests, and Gareth Pyment, a DevOps engineer, set up and ran the test clusters. Hannah Prestwick, product manager, worked with customers to define the threat model and kept the requirements current.

The competent professionals for the project were Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart. Section 07 includes their CVs.

### 4.6 Facilities

R&D took place at the Harrowmere engineering floor, which includes a dedicated test lab with eight physical servers on an isolated network. Bigger experiments ran in rented cloud environments, set up for each test and then taken down. The isolated network supported fault injection and key ceremony tests, where hardware security tokens authorised key operations.

### 4.7 Previous claims and quality management

The company claimed relief before for its storage engine work (period ended 30 June 2022) and for query planning (period ended 30 June 2023). KEYSTONE is a distinct project starting 1 July 2024. Engineering work runs through a ticketing system, with each ticket tied to a project code; all KEYSTONE work uses QDS-KEY. Time is logged weekly against project codes in the same system. Design choices go into numbered architecture decision records (QDS-ADR), and measurement results go into numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

TidalLog faces several streaming database vendors. The company's leading position in security is central to what it offers regulated customers. On 24 June 2024 the board approved KEYSTONE, on the basis that the technical work was uncertain and the benefits would come only if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability sit outside the project and are not claimed.

---

## 5. Technical Narrative

### 5.1 Introduction

This section describes the research and development carried out by Quillmere Data Ltd in the accounting period from 1 July 2024 to 30 June 2025. The company carried out a single project, KEYSTONE, in the field of information security. The project aimed for an appreciable advance in overall knowledge and capability in information security as applied to streaming data platforms. The work was new, industry-leading and technically uncertain, and no ready solution existed.

The board approved the project on 24 June 2024, and it began on 1 July 2024. The core research phase closed on 27 June 2025, when the validated designs went to the product engineering team. Company employees and externally provided workers, operating under the company's direction, carried out all of the work in the United Kingdom.

### 5.2 Competent professionals

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers, directed the project. Each is a competent professional in information security and distributed systems. Dr Sorensen-Pike has a doctorate in applied cryptography and twelve years in secure data systems. Mr Lindqvist-Hart has fifteen years in distributed database engineering and security architecture. They set the technical objectives, judged each iteration's results and decided whether each uncertainty had been resolved. Section 07 contains their CVs.

### 5.3 The field and the baseline

The project sits in information security, specifically cryptographic data protection in distributed streaming data platforms. What the field could do at the project's start is set out below.

At the start of the project, streaming databases guarded tenant data in two ways. Envelope encryption, with keys kept in a cloud key management service, protected data in transit and at rest. Row-level and column-level policies in the query layer controlled access. Both approaches were well known and widely available. However, the query engine and state stores still processed plaintext, so compromising one engine process exposed every tenant on that node. No ready-made solution took the engine out of the trusted computing base.

Academic work covered searchable, deterministic and order-revealing encryption. These schemes were known to leak, and published attacks recovered plaintext values from frequency and ordering patterns. The literature said nothing about streaming windows, state stores or partition rebalancing. No product offered encrypted windowed aggregation and joins at streaming speed, and the company's searches of the literature and vendor documentation turned up none.

The company also looked at trusted execution environments and rejected them. Customers run on their own infrastructure, which often lacks the required hardware, and the performance of enclave-based systems under streaming load was unknown and not known to meet the project's needs.

### 5.4 The advance sought

The company aimed for a new, leading-edge capability: a streaming database in which tenant data stays encrypted inside the query engine and its state. Leakage would be measured and limited, and performance would be practical. The company hoped to make an appreciable advance in overall knowledge and capability in the field, along three lines.

First, the company looked for a way to run windowed grouping and joins over encrypted keys at no less than 60% of plaintext throughput, with leakage held to a level that resists inference attack. Second, it sought a method for online tenant key rotation in a log-structured state store, keeping 99th percentile processing latency under 500 milliseconds during rotation and never leaving a segment undecryptable after failure. Third, it wanted a tamper-evident audit log that could still be verified when partition ownership changed.

This is an advance in information security, not only in the company's own products. What the team learned about leakage from windowed tags, and about re-encryption driven by compaction, was new, and a competent professional could not readily have worked it out.

### 5.5 The technological uncertainties

Four technological uncertainties were recognised at the outset and stayed open until the work below was finished.

**Uncertainty 1: bounded leakage of grouping tags.** Nobody knew whether deterministic grouping tags could be built so that frequency and inference attacks failed to recover plaintext, and still permit joins between neighbouring windows. Working from the literature, a competent professional could not readily tell.

**Uncertainty 2: throughput of tag derivation.** Tag derivation has to run for every record. It was unclear whether it could be sped up enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was unsure whether tenant keys could be rotated inside a running log-structured state store without halting processing, and without leaving segments that a crash during rotation made undecryptable.

**Uncertainty 4: verifiable audit across rebalancing.** It was unclear whether a hash-chained audit log could stay continuously verifiable as partition ownership moved between nodes.

These were technical questions, not commercial ones: whether a system could be built, not whether it could be sold.

### 5.6 Methodology

Throughout, the company followed a systematic method. For every uncertainty, it stated a hypothesis, wrote a design into an architecture decision record, built a prototype and tested that prototype against measurable criteria. The competent professionals reviewed results recorded in numbered benchmark reports, and those results decided whether to continue, revise the design or drop the approach. This structure kept the work aimed at resolving the uncertainties.

Adversarial testing sat at the heart of the work. A harness of learned and statistical inference attacks measured each candidate design's leakage on synthetic datasets with realistic skew. Throughput was measured on isolated clusters running repeatable workloads, and fault injection checked whether key rotation and audit verification held up under failure. A candidate was judged against its criteria before the next one started.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The project opened on 1 July 2024 with a kick-off meeting. The product manager wrote up the threat model, and the competent professionals approved it (QDS-ADR-01, 3 July 2024). The team then moved to Uncertainty 1.

In July and August 2024, the team's first design swapped grouping keys for deterministic tags produced by a keyed pseudo-random function. The prototype went into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer wrote the first inference-attack harness, and the data scientist built synthetic datasets with realistic skew.

Testing of the first iteration took place on 29 August 2024 (QDS-BM-01). The attack harness recovered most of the commonest values from the static tags, so the design failed and was dropped. The same report tested a second iteration, where tags were salted per window. Recovery fell to around chance, but tags from different windows could no longer be compared, so cross-window joins were blocked.

A design review on 11 September 2024 found that neither design settled Uncertainty 1, according to the competent professionals. A UK cryptography consultant was then commissioned to review the leakage model independently, spending one day on the model and attack harness on 12 September 2024. The review backed the way leakage was measured and advised adding attack models. By 30 September 2024 the harness had grown and the team had chosen its next design path.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

October 2024 brought the bridge token design: tokens generated when a window closes, letting tags from neighbouring windows be matched without revealing matches across windows further apart (QDS-ADR-06, 9 October 2024). A prototype followed in November 2024 (QDS-KEY-160 to QDS-KEY-188).

Tests on 14 November 2024 (QDS-BM-02) found the attack harness's recovery rate had dropped to a low level, with leakage limited to adjacent window pairs. Join throughput, though, reached only 38% of plaintext, short of the 60% target. Uncertainty 1 was thus partly settled, and Uncertainty 2 took centre stage.

From December 2024 through January 2025 the team explored vectorised tag derivation on hardware-accelerated primitives, batching derivation across records, and caching tags for frequently used keys. Each approach was tried and measured. Caching sped up skewed workloads but changed the leakage profile, so the team changed the cache so entries expired with their window. Batching combined with window-scoped caching was tested on 29 January 2025 (QDS-BM-03): throughput hit 64% of plaintext while the leakage bound stayed the same. Uncertainties 1 and 2 were then settled.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

Early February 2025 saw the team take up Uncertainty 3. Under the first design (QDS-ADR-11, 4 February 2025), segments were re-encrypted in a background thread whenever a tenant key rotated. Testing the prototype on 20 February 2025 (QDS-BM-04) showed 99th percentile latency climbing above four seconds during rotation, as re-encryption and compaction fought over I/O bandwidth. Missing the target, the iteration was dropped.

The redesign (QDS-ADR-13, 27 February 2025) moved re-encryption into compaction, rate-limited it, and added a per-segment manifest to record the key version. Tested on 28 March 2025 (QDS-BM-05), the prototype kept 99th percentile latency under 380 milliseconds during rotation. Fault injection killed processes 1,200 times during rotation, and no segment was left undecryptable. Uncertainty 3 was settled.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

Work on Uncertainty 4 began in April 2025. Each partition got a prototype hash-chained audit log with periodic Merkle checkpoints. Reviewing results on 6 May 2025 (QDS-ADR-17) showed that the first design lost chain continuity whenever partition ownership changed hands. The fix was signed checkpoint hand-over records: the outgoing owner signs a final checkpoint, which the incoming owner adopts as its chain's root. In a test cluster, the design was checked across 500 rebalancing events, some of them during key rotation, and every one verified (QDS-BM-07, 12 June 2025). Uncertainty 4 was settled.

In late June 2025 the team tested all three capabilities together and repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025). It also wrote the hand-over document. The research phase closed on 27 June 2025.

---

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

---

## 6. Costs

### 6.1 Basis of preparation

Section 06 covers the qualifying expenditure for the accounting period 1 July 2024 to 30 June 2025. Figures come from payroll records, the purchase ledger, supplier invoices and time records, reconciled to the management accounts. Employer's National Insurance follows the 2024-25 and 2025-26 rates that applied to each payroll month, and employer's pension figures are contributions made to the company's workplace scheme. Every cost claimed belongs to KEYSTONE, and none is claimed twice.

### 6.2 Staff costs

Each employee whose time went to KEYSTONE appears in the table. Their total is salary, employer's National Insurance and employer's pension added together. The R&D percentage shows what share of their working time went to KEYSTONE, and the claimed figure equals the total times that share.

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

Apportionment came from weekly time records in the ticketing system, where engineers log time against project codes. Each percentage is the share of the working year that the employee spent on KEYSTONE. Principal engineers sit between 60% and 80%, which reflects their leading role in design and prototyping. The ML engineer put 90% of the period into the inference-attack harness. The CTO gave 20% of his time to technical direction and review, and the product manager gave 50% to the threat model and measurable criteria. Section 07 includes a sample timesheet extract.

Upkeep of current releases, production support, recruitment, management and general admin are left out of these percentages.

### 6.6 Externally provided workers

Contract workers came through two UK agencies. They took direction from the company's principal engineers and worked on the company's systems. The claim covers what was invoiced for the workers' time on KEYSTONE. Neither agency is connected to the company, and the company has confirmed it does not directly engage the workers. What is claimed is the sum paid.

### 6.7 Subcontracted research

A single subcontract went to Fenwick Applied Cryptography, an unconnected UK sole trader, for a one-day review of the leakage model. The claim is £1,200. The review took place in the UK, and the company set what it covered.

### 6.8 Consumables, software, data and cloud

Consumables cover only the hardware security tokens and smart-card readers used in key ceremony tests, which were used up in the project. Software costs are licences used for experiments and for analysing results. Data licences and cloud computing costs are the charges for experimental cloud environments and licensed datasets, taken from the supplier invoices in section 07. Cloud environments that run production hosting are not claimed.

### 6.9 Relief computation

The company is small and loss-making, and claims under the merged scheme.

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

The £3,891,000 total relevant expenditure is the company's full spending for the period, per its management accounts. That figure is made up of £2,937,000 in payroll, contractor and supplier costs plus the £954,000 Quillmere Platform Services Ltd charged for hosting, facilities and management. Because the 25.1% intensity sits under the 30% threshold, the company does not claim the enhanced relief for R&D-intensive companies.

Turnover for the period came to £2,600,000, and the trading loss before R&D relief was £332,000. The expenditure credit goes first to settling the company's liabilities, with any remainder paid out. The benefit figure is shown net of notional corporation tax.

### 6.10 Exclusions

The company has left out production hosting, customer support, sales and marketing, non-engineering staff time, and any engineering time not spent on KEYSTONE. Costs after the 27 June 2025 hand-over are left out too.

### 6.11 Fees

Brightwater Relief Partners Ltd earns a contingent fee of 25% of the relief obtained. That fee is kept out of qualifying expenditure.

---

## 7. Appendices

### 7.1 Curriculum vitae: Dr Anika Sorensen-Pike (competent professional)

**Role:** Principal Engineer (security and cryptography)
**Education:** DPhil in applied cryptography (UK university) and MEng in computer science.
**Experience:** Twelve years working on secure data systems: four years as a research engineer at a cloud database vendor on encrypted indexes, three years as a security architect at a financial data provider, and joined the company in 2019.
**Relevant publications and work:** Five peer-reviewed papers covering searchable encryption and leakage analysis, and co-author of an internal threat modelling standard for multi-tenant data platforms.
**Role in KEYSTONE:** Led the technical work on grouping tags and leakage, reviewed every benchmark report, and co-signed the competent professional statement.

### 7.2 Curriculum vitae: Tobias Lindqvist-Hart (competent professional)

**Role:** Principal Engineer (distributed systems)
**Education:** MSc in distributed computing and BSc in mathematics.
**Experience:** Fifteen years of distributed database engineering, nine of them on log-structured storage engines and replication. Joined the company in 2018 and now leads state management design.
**Role in KEYSTONE:** Led the technical side of key rotation and the audit log, reviewed the rotation and rebalancing test results, and co-signed the competent professional statement.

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

The extract uses a standard 160-hour working month and lists each employee's QDS-KEY hours. The percentages match those in the claim.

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

I, Rosalind Achterberg, Chief Executive Officer and director of Quillmere Data Ltd, declare that, to the best of my knowledge and belief, the information in this claim is correct and complete. The costs claimed are for R&D the company carried out in the UK during the accounting period 1 July 2024 to 30 June 2025, and no cost has been claimed more than once.

Signed: Rosalind Achterberg
Date: 16 May 2026
