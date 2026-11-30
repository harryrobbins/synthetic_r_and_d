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
