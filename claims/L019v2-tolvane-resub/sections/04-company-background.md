## 4. Company Background

### 4.1 Business

Tolvane Systems Ltd was incorporated on 9 June 2011 and makes logistics software.

| Product | Function |
|---|---|
| Tolvane Dispatch | Cloud route planning and dispatch |
| Tolvane Forecast | Demand forecasting for contract logistics |
| Tolvane Dock | Warehouse robotics control |

The company has about 60 customers, UK and Irish hauliers and 3PLs. Turnover for 2024 was £12,620,000, about 78% of it subscription. Headcount is 137.

CONCORD began with a customer request to share spare vehicle capacity between carriers on the same lanes. Empty running on UK return legs is often put at 25 to 33% of vehicle km. Carriers will not share their shipment books in clear with a competitor or with the platform, so the answer was a protocol in which nobody sees anyone else's data.

### 4.2 Ownership

| Holder | Share |
|---|---:|
| Aldous Penhale-Wray (founder, CEO) | 48% |
| Hargreave Rowe Growth Partners LP | 31% |
| Employees (EMI scheme and direct) | 21% |

The company has no subsidiaries and is not part of a group. The fund holds no other interest in freight software and is neither a linked nor a partner enterprise. For SME purposes the company is medium-sized: 137 staff, turnover £12.62m, and a balance sheet total under the ceiling.

### 4.3 Funding

CONCORD was self-funded, with no grants or public money. A 2021 equity round paid for general growth. Trading profit before R&D relief was £302,000.

### 4.4 Team

Engineering has about 90 people across five groups: platform, optimisation and ML, product engineering, QA and security engineering.

The CONCORD team comprises 30 permanent staff (schedule in section 6) and 4 externally provided workers.

| Group | Role in CONCORD |
|---|---|
| Principal engineers | Protocol design, enclave design, security argument |
| ML engineers, data scientists | Simulated shipment generator, plaintext reference solver, plan-quality metrics |
| Software and DevOps engineers | Multi-party harness, confidential-computing clusters, benchmark infrastructure |
| QA engineers | Adversarial tests, leakage measurement tooling |
| Product managers | Technical owners of leakage spec and plan-quality metric |
| CTO (Rhys Ormerod) | Threat model, weekly technical review, sign-off |
| Externally provided workers (4) | Supplied by Brindlemoor Technical Resourcing Ltd. Worked in the company's team and process under principal-engineer direction. Section 5.8 |

Design partners A, B and C, all carriers, supplied anonymised lane and volume distributions and reviewed the leakage specification. They receive no funding and have no rights in the output.

### 4.5 Facilities

- Hardware lab at Marlowe Court: attestation-capable servers, secure-element development boards, and a timing and fault bench.
- Rented cloud capacity: confidential VMs and GPU instances.
- Specialist licences for formal verification, HSM emulation and protocol fuzzing.

### 4.6 Earlier R&D

Earlier years' claims covered the Dispatch optimisation engine and a Forecast model. CONCORD is a separate project. It shares one geometry library with those, and it is the company's first secure-computation work.
