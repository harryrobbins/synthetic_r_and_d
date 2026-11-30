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

Principal Engineer Dr Zofia Brankovic has a doctorate in cryptographic protocols and twelve years of work in applied cryptography and secure computation. Dr Elias Thorne, also a Principal Engineer, has a doctorate in trusted systems and eleven years of experience in confidential computing and hardware security. Section 7 contains both curricula vitae.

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

Only one project was carried out by the company in the period.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** Information security, covering applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and measuring information leakage in optimisation workloads. Combinatorial optimisation under restricted information also featured, but only as a way of testing the security results, not as an objective in its own right.

**Baseline.** When the project started, published work on computing over data held by mutually distrusting parties fell into three families. Generic secret-sharing and garbled-circuit frameworks give strong confidentiality but run every pairwise comparison inside the secure protocol. Property-preserving encryption, meaning deterministic and order-preserving schemes, scales well but leaks equality and order, and published inference attacks exploit that leakage. Trusted-broker designs work, but they need a third party that carriers will not accept. The company benchmarked a leading open-source MPC framework (TLV-BM-001): it took 41 minutes to assess shipment compatibility for three parties with 500 shipments each, and the cost grows quadratically. No published protocol produced a consolidation plan for several thousand shipments per party inside a daily planning window while limiting what each party learns.

**Advance sought.** The aim was a protocol and reference implementation that lets three to eight competing carriers, each holding up to 5,000 shipments per planning window, compute a joint load-consolidation plan in under 20 minutes. Each party would learn only its own assignments and a quantified, bounded leakage profile, and the design would stay secure against a malicious participant with abort. The novelty was the combination of leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment, and low-overhead active-security checking. Together, these were expected to shift the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** Nobody knew whether coarse spatio-temporal bucketing with padding could cut compatibility evaluations by at least 100 times while keeping leakage inside a formally stated bound, given that padding and pruning work against each other. Nobody knew whether a local-search solver, whose memory accesses vary with the data, could run in an enclave without revealing adjacency structure through those accesses, or whether hiding that structure would cost only a practical multiple of plaintext runtime. It was also unclear whether active-security checking could be added for less than twice the semi-honest cost, and whether plan quality under these constraints would stay within 5% of an unconstrained optimum. A competent professional could not work out these outcomes from the published literature.

**How and when the uncertainties were resolved.** From January to December 2024 the company ran fourteen controlled experiments, logged as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing (March to April) failed the leakage test. Adaptive hierarchical buckets with padding (May to June) pruned 140 times within the target bound. Enclave solver variants (June to September) went from a 310-fold slowdown to 3.4-fold, with a 3.8% plan-quality gap against plaintext. Active-security checking (September to October) fell from 6.2 times to 1.7 times overhead. Integrated benchmarks in November and December reached 19 minutes 40 seconds for eight parties with 5,000 shipments each, and the final specification TLV-DES-009 was signed off on 13 December 2024.