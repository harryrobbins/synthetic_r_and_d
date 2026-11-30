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
