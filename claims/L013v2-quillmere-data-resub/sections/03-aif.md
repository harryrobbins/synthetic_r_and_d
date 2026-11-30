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

**Baseline.** Streaming databases ordinarily guard tenant data by encrypting it in transit and at rest, with keys held in a cloud key management service, and they apply access rules in the query layer. The query engine and its state stores process plaintext, so a compromised engine process would reveal every tenant's data on that node. Published work on searchable and property-preserving encryption had shown that these schemes leak information through frequency and ordering attacks. We found no published or commercial system that handled windowed grouping and joins over encrypted keys at streaming speed, online rotation of keys inside a running state store, or an audit trail that stayed verifiable when partitions moved between nodes. Trusted execution hardware was unavailable in most customer environments.

**Advance sought.** The company set out to keep tenant data encrypted within the query engine and its state stores. Its targets were as follows: windowed grouping and joins over encrypted keys running at 60% or more of plaintext throughput, with leakage measured and bounded; online tenant key rotation whose 99th percentile latency stays under 500 milliseconds; and a tamper-evident audit log that can still be verified when partition ownership changes. Hitting these targets would push forward what is known about how far encrypted processing can go in streaming systems, beyond the company's own product alone.

**Uncertainties.** At the outset the company could not tell whether deterministic grouping tags could be built so that inference attacks failed while joins between neighbouring windows stayed possible. Nor could it say whether tag derivation could be quick enough to reach 60% of plaintext throughput, whether keys could be rotated in a log-structured state store without stalling processing or leaving segments undecryptable after a crash, or whether a hash-chained audit log would stay verifiable across partition rebalancing. The literature and available products offered no answer, so these questions could only be settled by building and testing.

**How and when the uncertainties were resolved.** The work ran from 1 July 2024 to 27 June 2025. Static and per-window tags were built and tested against an inference-attack harness between July and September 2024; both failed, for different reasons (QDS-BM-01, 29 August 2024). Bridge tokens, batched derivation and window-scoped caching were developed and measured from October 2024 to January 2025, reaching 64% of plaintext throughput (QDS-BM-03, 29 January 2025). Compaction-driven key rotation came after a first design had failed; it was designed between January and March 2025 and met the latency target (QDS-BM-05, 28 March 2025). The audit log was reworked with signed hand-over checkpoints between April and June 2025 and was verified across 500 rebalancing events (QDS-BM-07, 12 June 2025).
