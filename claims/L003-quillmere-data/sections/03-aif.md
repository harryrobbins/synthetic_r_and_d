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
