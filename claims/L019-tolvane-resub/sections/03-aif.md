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
| SIC code | 62090 |
| Bank sort code and account for refunds | 00-00-56, account ending 2799 (unchanged from the earlier claim) |
| Scheme claimed | SME research and development relief (profit-making company) |
| Headcount at period end | 137 |
| Claim notification | Not required |
| Claim type | Amended claim superseding the claim filed 23 September 2025 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Hollis Treadgold |
| Role | Finance Manager |
| Telephone | 01632 960 562 |
| Email | finance@tolvane-systems.example |

### 3.3 Agents

| Field | Current agent | Previous agent |
|---|---|---|
| Firm | Orrin Technical Claims Ltd | Kittering R&D Advisory Ltd |
| Responsible individual | Dan Ketteridge | Philippa Strand CTA |
| Agent reference | OTC/TLV/2025-02 | KRD/TLV/2025-01 |
| Telephone | 01632 960 340 | 01632 960 877 |
| Role | Amended claim, filed 25 November 2025 | Original claim, filed 23 September 2025 |
| Fee basis | Contingent, 12% of relief | Contingent, 10% of relief |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Marguerite Dunnock |
| Position | Finance Director and board member |
| Responsibility | Senior officer for this claim, with oversight of R&D governance and tax compliance |

### 3.5 Competent professionals

- Dr Zofia Brankovic, Principal Engineer. DPhil, cryptographic protocols. 12 years in applied secure computation.
- Dr Elias Thorne, Principal Engineer. PhD, trusted systems. 11 years in confidential computing and hardware security.

CVs in section 7.

### 3.6 Externally provided workers

| Field | Entry |
|---|---|
| Number of externally provided workers | 4 |
| Staff provider | Brindlemoor Technical Resourcing Ltd |
| Provider PAYE reference | 999/ZZ71204 |
| Worker location | UK (Estbridge office and UK home-working) |

### 3.7 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £1,400,136 |
| Externally provided workers | £215,900 |
| Contracted-out R&D (subcontractors) | £25,900 |
| Consumables | £2,300 |
| Software | £85,500 |
| Data licences and cloud computing | £50,900 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,780,636** |


### 3.8 Projects

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** Information security. Applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and measurement of information leakage in optimisation workloads. Combinatorial optimisation under restricted information was used as the test workload, not as a separate objective.

**Baseline.** Three families of prior approach, all measured in-house.
- Generic MPC (secret sharing, garbled circuits): 41 min for 3 parties x 500 shipments (TLV-BM-001). Quadratic. Extrapolated to 5,000 shipments each: over 60 hours.
- Deterministic and order-preserving encryption: fast, but inference attack recovered 71% of delivery locations to within 1 km (TLV-ATK-001).
- Plain enclave solver: 1.4x plaintext runtime, but page-trace attack reconstructed 54% of shipment adjacency (TLV-ATK-003).

No published protocol met all of: several thousand shipments per party, planning-window runtime, bounded leakage, malicious-party detection.

**Advance sought.** Reference protocol and implementation for 3 to 8 carriers, up to 5,000 shipments each.
- Runtime under 20 min.
- Leakage limited to a padded bucket-count function.
- Malicious-party detection with abort, overhead under 2x semi-honest.
- Plan quality within 5% of plaintext optimum (vehicle kilometres).

Target is about 200x faster than the generic baseline with none of the leakage of property-preserving encryption.

**Uncertainties.**
- U1. Can bucketing plus padding prune at least 100x while keeping leakage inside a formally stated bound? Padding and pruning conflict.
- U2. Can a data-dependent local-search solver run in an enclave without access-pattern leakage at a practical overhead? Literature suggested several hundred times (generic ORAM).
- U3. Can active security be added for under 2x, given interaction with dummy padding?
- U4. Does plan quality stay within 5% of plaintext optimum under these constraints?

None was deducible from published sources.

**How and when the uncertainties were resolved.** Fourteen experiments, E-01 to E-14, January to December 2024. Resolution points:
- U1: fixed grid failed leakage test (April); uniform padding gave 9.5x net pruning only (May); adaptive hierarchical buckets reached 140x within bound (28 June, TLV-BM-005).
- U2 and U4: Path-ORAM 310x (August); oblivious neighbourhood evaluation 11x (August); fixed schedule 3.4x but 9.1% quality gap (September); adaptive batches 3.9x with 3.8% gap (20 September, TLV-BM-008).
- U3: cut-and-choose 6.2x (October); batched MAC checks 1.7x (1 November, TLV-BM-010).

Integrated result 13 December 2024: 8 parties x 5,000 shipments in 19 min 40 s (TLV-BM-012). Four externally provided workers contributed to E-01 to E-14 under the direction of the principal engineers; see section 5.8.
