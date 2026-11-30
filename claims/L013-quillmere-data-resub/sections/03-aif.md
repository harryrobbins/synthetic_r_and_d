## 3. Additional Information Form (amended)

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Quillmere Data Ltd |
| Company number | ZZ287631 |
| Corporation tax UTR | 9999944925 |
| Registered office | Unit 4, Marlowe Court, Eastgate Quay, Harrowmere ZZ31 4LT |
| Date of incorporation | 9 March 2016 |
| SIC code | 62020 |
| Accounting period | 1 July 2024 to 30 June 2025 |
| VAT registration | GB 999 287 631 |
| PAYE reference | 999/ZZ28763 |
| Bank sort code and account for repayments | 00-00-28, account ending 7631 (unchanged from earlier claim) |
| Scheme claimed | ERIS |
| Staff headcount at period end | 43 |
| Claim notification | Not required |
| Supersedes | Claim filed 16 May 2026 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Terence Boyle |
| Role | Finance Manager |
| Telephone | 01632 960 281 |
| Email | finance@quillmere-data.example |

### 3.3 Agents

| Field | Entry |
|---|---|
| Agent for this amended claim | Mereworth Accountancy, Philippa Strand FCCA |
| Agent reference | MA/QDS/2026-08 |
| Telephone | 01632 960 744 |
| Date of authority | 14 July 2026 |
| Earlier agent | Brightwater Relief Partners Ltd, Kieran Salt (reference BRP/QDS/2026-0516) |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Rosalind Achterberg |
| Position | Chief Executive Officer and director |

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
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Total relevant expenditure | £2,937,000 |
| R&D intensity | 33.3% |
| Number of projects | 1 |
| Grants or subsidies for the project | None |

### 3.7 Projects

#### Project 1: KEYSTONE

**Main field of science or technology.** Information security: cryptographic access control and data protection in distributed streaming databases.

**Baseline.** Streaming databases normally protect tenant data with encryption in transit and at rest, using keys held in a cloud key management service, and enforce access in the query layer. The query engine and its state stores work on plaintext, so a compromised engine process exposes every tenant's data on that node. Published work on searchable and property-preserving encryption showed that such schemes leak information to frequency and ordering attacks, and we found no published or commercial system that supported windowed grouping and joins over encrypted keys at streaming speeds, online rotation of keys inside a running state store, or an audit trail that stayed verifiable when partitions moved between nodes. Trusted execution hardware was not available in most customer environments.

**Advance sought.** The company aimed to keep tenant data encrypted inside the query engine and its state stores. The specific targets were: windowed grouping and joins over encrypted keys at 60% or more of plaintext throughput, with leakage that is measured and bounded; online tenant key rotation with 99th percentile latency under 500 milliseconds; and a tamper-evident audit log that remains verifiable when partition ownership changes. Meeting these targets would extend what is known about how far encrypted processing can be taken in streaming systems, and not only the company's own product.

**Uncertainties.** The company did not know whether deterministic grouping tags could be designed so that inference attacks failed while joins between adjacent windows remained possible. It did not know whether tag derivation could be fast enough to reach 60% of plaintext throughput. It did not know whether keys could be rotated in a log-structured state store without stalling processing or leaving segments undecryptable after a crash. It did not know whether a hash-chained audit log could stay verifiable across partition rebalancing. These questions could not be answered from the literature or from available products, and were answered only by building and testing.

**How and when the uncertainties were resolved.** Work ran from 1 July 2024 to 27 June 2025. Between July and September 2024 static and per-window tags were built and tested against an inference-attack harness; both failed for different reasons (QDS-BM-01, 29 August 2024). Between October 2024 and January 2025 bridge tokens, batched derivation and window-scoped caching were developed and measured, reaching 64% of plaintext throughput (QDS-BM-03, 29 January 2025). Between January and March 2025 compaction-driven key rotation was designed after a first design failed, and met the latency target (QDS-BM-05, 28 March 2025). Between April and June 2025 the audit log was redesigned with signed hand-over checkpoints and verified across 500 rebalancing events (QDS-BM-07, 12 June 2025).
