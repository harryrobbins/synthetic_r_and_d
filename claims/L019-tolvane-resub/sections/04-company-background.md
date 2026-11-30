## 4. Company Background

### 4.1 Business

Tolvane Systems Ltd. Incorporated 9 June 2011. Logistics software.

| Product | Function |
|---|---|
| Tolvane Dispatch | Cloud route planning and dispatch |
| Tolvane Forecast | Demand forecasting for contract logistics |
| Tolvane Dock | Warehouse robotics control |

About 60 customers (UK and Ireland hauliers and 3PLs). Turnover 2024: £12,620,000, about 78% subscription. Headcount 137.

Customer request that led to CONCORD: share spare vehicle capacity between carriers on the same lanes. Empty running on UK return legs is often put at 25 to 33% of vehicle km. Carriers will not share shipment books in clear with a competitor or with the platform. Hence a protocol where nobody sees anyone else's data.

### 4.2 Ownership

| Holder | Share |
|---|---:|
| Aldous Penhale-Wray (founder, CEO) | 48% |
| Hargreave Rowe Growth Partners LP | 31% |
| Employees (EMI scheme and direct) | 21% |

No subsidiaries. No group. The fund has no other holding in freight software and is not a linked or partner enterprise. SME status: medium (137 staff, turnover £12.62m, balance sheet total under the ceiling).

### 4.3 Funding

Self-funded. No grants or public funding for CONCORD. 2021 equity round funded general growth. Trading profit before R&D relief: £302,000.

### 4.4 Team

Engineering about 90 people in five groups: platform, optimisation and ML, product engineering, QA, security engineering.

CONCORD team: 30 permanent staff (schedule in section 6) plus 4 externally provided workers.

| Group | Role in CONCORD |
|---|---|
| Principal engineers | Protocol design, enclave design, security argument |
| ML engineers, data scientists | Simulated shipment generator, plaintext reference solver, plan-quality metrics |
| Software and DevOps engineers | Multi-party harness, confidential-computing clusters, benchmark infrastructure |
| QA engineers | Adversarial tests, leakage measurement tooling |
| Product managers | Technical owners of leakage spec and plan-quality metric |
| CTO (Rhys Ormerod) | Threat model, weekly technical review, sign-off |
| Externally provided workers (4) | Supplied by Brindlemoor Technical Resourcing Ltd. Worked in the company's team and process under principal-engineer direction. Section 5.8 |

Design partners A, B, C (carriers): anonymised lane and volume distributions; reviewed leakage spec. No funding, no rights in output.

### 4.5 Facilities

- Hardware lab at Marlowe Court: attestation-capable servers, secure-element dev boards, timing and fault bench.
- Rented cloud: confidential VMs, GPU instances.
- Specialist licences: formal verification, HSM emulation, protocol fuzzing.

### 4.6 Earlier R&D

Claims in earlier years for the Dispatch optimisation engine and a Forecast model. CONCORD is separate. It shares one geometry library with them and is the company's first secure-computation work.
