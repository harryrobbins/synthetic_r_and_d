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

Dr Zofia Brankovic, Principal Engineer, holds a doctorate in cryptographic protocols and has twelve years' experience in applied cryptography and secure computation. Dr Elias Thorne, Principal Engineer, holds a doctorate in trusted systems and has eleven years' experience in confidential computing and hardware security. Their curricula vitae are in section 7.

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

The company undertook one project in the period.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** Information security: applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and the measurement of information leakage in optimisation workloads. The project also touched combinatorial optimisation under restricted information, which was a means of testing the security results rather than a separate objective.

**Baseline.** At the start of the project, the published state of the art for computing over data held by mutually distrusting parties fell into three families. Generic secret-sharing and garbled-circuit frameworks provide strong confidentiality but evaluate every pairwise comparison inside the secure protocol. Property-preserving encryption (deterministic and order-preserving schemes) scales but leaks equality and order, which published inference attacks exploit. Trusted-broker designs work but require a third party that carriers will not accept. The company's own benchmark of a leading open-source MPC framework (TLV-BM-001) took 41 minutes to evaluate shipment compatibility for three parties with 500 shipments each, and scaling is quadratic. No published protocol delivered a consolidation plan for several thousand shipments per party within a daily planning window while bounding what each party learns.

**Advance sought.** A protocol and reference implementation allowing three to eight competing carriers, each holding up to 5,000 shipments per planning window, to compute a joint load-consolidation plan in under 20 minutes, with each party learning only its own assignments and a quantified, bounded leakage profile, secure against a malicious participant with abort. The advance lay in the combination of leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment and low-overhead active-security checking, which together were expected to move the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** It was not known whether coarse spatio-temporal bucketing with padding could prune compatibility evaluations by at least 100 times while keeping leakage within a bound that could be stated formally, since padding and pruning pull in opposite directions. It was not known whether a local-search solver, whose memory accesses depend on the data, could run inside an enclave without exposing adjacency structure through access patterns, or whether the cost of hiding that structure would remain within a practical multiple of plaintext runtime. It was not known whether active-security checking could be added for under twice the semi-honest cost, nor whether plan quality under these constraints would stay within 5% of an unconstrained optimum. A competent professional could not deduce these outcomes from published literature.

**How and when the uncertainties were resolved.** Between January and December 2024 the company ran fourteen controlled experiments, logged as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing (March to April) failed the leakage test; adaptive hierarchical buckets with padding (May to June) pruned by 140 times within the target bound. Enclave solver variants (June to September) moved from a 310-fold slowdown to 3.4-fold with a 3.8% plan-quality gap against plaintext. Active-security checking (September to October) was reduced from 6.2 times to 1.7 times overhead. Integrated benchmarks in November and December achieved 19 minutes 40 seconds for eight parties with 5,000 shipments each, and the final specification TLV-DES-009 was signed off on 13 December 2024.
