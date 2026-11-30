## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Tolvane Systems Ltd |
| Company number | ZZ562799 |
| Corporation tax UTR | 9999988457 |
| Registered office | Unit 4, Marlowe Court, Estbridge Business Quarter, Estbridge ZZ31 4TR |
| Date of incorporation | 9 June 2011 |
| Accounting period | 1 January 2024 to 31 December 2024 |
| VAT registration | GB 999 562 799 |
| PAYE reference | 999/ZZ56279 |
| SIC code | 62090 (other information technology service activities) |
| Bank sort code and account for refunds | 00-00-56, account ending 2799 |
| Scheme claimed | SME research and development relief (profit-making company) |
| Staff headcount at period end | 137 |
| Claim notification | Not required (claim made within the previous three years) |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Hollis Treadgold |
| Role | Finance Manager |
| Telephone | 01632 960 562 |
| Email | finance@tolvane-systems.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Kittering R&D Advisory Ltd |
| Responsible partner | Philippa Strand CTA |
| Agent reference | KRD/TLV/2025-01 |
| Telephone | 01632 960 877 |
| Fee basis | Contingent, 10% of relief obtained |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Marguerite Dunnock |
| Position | Finance Director and board member |
| Responsibility | Senior officer for this claim, with oversight of the company's R&D governance and tax compliance |

### 3.5 Competent professionals

Two Principal Engineers qualify as competent professionals here. Dr Zofia Brankovic holds a doctorate in cryptographic protocols and has spent twelve years on applied cryptography and secure computation. Dr Elias Thorne holds a doctorate in trusted systems and has spent eleven years on confidential computing and hardware security. Both CVs appear in section 7.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £1,400,136 |
| Externally provided workers | £0 |
| Contracted-out R&D (subcontractors) | £25,900 |
| Consumables | £2,300 |
| Software | £85,500 |
| Data licences and cloud computing | £50,900 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,564,736** |


### 3.7 Projects

In the period the company ran a single project.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** The field is information security. Within it sit applied cryptography (secure multi-party computation), confidential computing in trusted execution environments and the measurement of information leakage in optimisation workloads. Combinatorial optimisation under restricted information was touched on too, but served only to test the security results and was not a goal of its own.

**Baseline.** Before the project began, the published approaches to computing over data held by mutually distrusting parties fell into three groups. Generic secret-sharing and garbled-circuit frameworks keep inputs confidential, but they carry out every pairwise comparison inside the protocol. Property-preserving encryption (deterministic and order-preserving schemes) scales, yet it leaks equality and order, and published inference attacks use that leak. Trusted-broker designs function, but carriers would not accept a third party holding the data. On the company's own benchmark, TLV-BM-001, a leading open-source MPC framework needed 41 minutes to evaluate shipment compatibility for three parties with 500 shipments each, with cost rising quadratically. No published protocol could build a consolidation plan for several thousand shipments per party within a daily planning window while bounding what each party learns.

**Advance sought.** A protocol and reference implementation was the goal: three to eight competing carriers, each with up to 5,000 shipments per planning window, would compute a joint load-consolidation plan in under 20 minutes. Every party would see only its own assignments plus a quantified, bounded leakage profile, and the protocol would resist a malicious participant with abort. The expected advance came from pairing leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment and low-overhead active-security checking. The team expected that combination to move the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** At the outset, several things were unresolved. It was unclear whether bucketing spatially and temporally with padding could prune compatibility checks by at least 100 times while keeping leakage within a bound that could be stated formally, because padding and pruning pull against each other. It was also unclear whether a local-search solver, with memory accesses that depend on the data, could run in an enclave without exposing adjacency through its access patterns, and whether hiding that structure would cost only a practical multiple of plaintext runtime. Two further questions were open: whether active-security checking could be added for under twice the semi-honest cost, and whether plan quality under these constraints would stay within 5% of an unconstrained optimum. None of these outcomes could be deduced by a competent professional from published literature.

**How and when the uncertainties were resolved.** The company carried out fourteen controlled experiments between January and December 2024, recorded as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing, tried from March to April, did not pass the leakage test. Adaptive hierarchical buckets with padding, from May to June, pruned 140 times inside the target bound. The enclave solver variants, worked on from June to September, cut a 310-fold slowdown to 3.4-fold, leaving a 3.8% plan-quality gap against plaintext. Active-security checking went from 6.2 times to 1.7 times overhead between September and October. In November and December the integrated benchmarks reached 19 minutes 40 seconds for eight parties with 5,000 shipments each, and TLV-DES-009, the final specification, was signed off on 13 December 2024.