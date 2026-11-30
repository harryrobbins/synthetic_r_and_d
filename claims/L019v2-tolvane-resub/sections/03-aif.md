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

- Dr Zofia Brankovic, Principal Engineer. DPhil in cryptographic protocols; 12 years in applied secure computation.
- Dr Elias Thorne, Principal Engineer. PhD in trusted systems; 11 years in confidential computing and hardware security.

Their CVs are in section 7.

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

**Main field of science or technology.** Information security. This covers applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and the measurement of information leakage in optimisation workloads. The test workload was combinatorial optimisation under restricted information. It was the vehicle for the work, not a separate objective.

**Baseline.** Three earlier approaches were considered, each measured in-house.
- Generic MPC (secret sharing, garbled circuits) took 41 min for 3 parties x 500 shipments (TLV-BM-001). The cost grows quadratically; extrapolated to 5,000 shipments each, it comes to over 60 hours.
- Deterministic and order-preserving encryption ran quickly, but an inference attack recovered 71% of delivery locations to within 1 km (TLV-ATK-001).
- A plain enclave solver ran at 1.4x plaintext runtime, but a page-trace attack reconstructed 54% of shipment adjacency (TLV-ATK-003).

No protocol in the published literature achieved several thousand shipments per party, planning-window runtime, bounded leakage and malicious-party detection together.

**Advance sought.** A reference protocol and implementation for 3 to 8 carriers, with up to 5,000 shipments each.
- Runtime under 20 min.
- Leakage restricted to a padded bucket-count function.
- Malicious-party detection with abort, at an overhead under 2x semi-honest.
- Plan quality within 5% of the plaintext optimum (vehicle km).

The target is roughly 200x faster than the generic baseline, with none of the leakage associated with property-preserving encryption.

**Uncertainties.**
- U1. Can bucketing combined with padding prune at least 100x while keeping leakage inside a formally stated bound? The two pull against each other.
- U2. Can a data-dependent local-search solver run inside an enclave without access-pattern leakage, at a practical overhead? The literature pointed to several hundred times (generic ORAM).
- U3. Can active security be added at under 2x, given how it interacts with dummy padding?
- U4. Does plan quality remain within 5% of the plaintext optimum under these constraints?

None of these could be deduced from published sources.

**How and when the uncertainties were resolved.** There were fourteen experiments, E-01 to E-14, run between January and December 2024. The points at which each uncertainty was resolved:
- U1: a fixed grid failed the leakage test (April); uniform padding delivered only 9.5x net pruning (May); adaptive hierarchical buckets reached 140x within the bound (28 June, TLV-BM-005).
- U2 and U4: Path-ORAM at 310x (August); oblivious neighbourhood evaluation at 11x (August); a fixed schedule at 3.4x, but with a 9.1% quality gap (September); adaptive batches at 3.9x with a 3.8% gap (20 September, TLV-BM-008).
- U3: cut-and-choose at 6.2x (October); batched MAC checks at 1.7x (1 November, TLV-BM-010).

The integrated result, recorded on 13 December 2024, was 8 parties x 5,000 shipments in 19 min 40 s (TLV-BM-012). Four externally provided workers contributed to E-01 to E-14 under the principal engineers' direction; see section 5.8.
