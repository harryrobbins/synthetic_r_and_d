## 4. Company Background

### 4.1 Business

Tolvane Systems Ltd, incorporated 9 June 2011, builds logistics software.

| Product | Function |
|---|---|
| Tolvane Dispatch | Cloud route planning and dispatch |
| Tolvane Forecast | Demand forecasting for contract logistics |
| Tolvane Dock | Warehouse robotics control |

Around 60 customers, mostly UK and Irish hauliers and 3PLs, generated turnover of £12,620,000 in 2024, about 78% of it subscription. Headcount is 137.

CONCORD grew out of a customer need: carriers on the same lanes wanted to share spare vehicle capacity. Empty running on UK return legs is often put at 25 to 33% of vehicle km, but carriers will not share shipment books in clear with a competitor or the platform. The answer had to be a protocol that lets nobody see anyone else's data.

### 4.2 Ownership

| Holder | Share |
|---|---:|
| Aldous Penhale-Wray (founder, CEO) | 48% |
| Hargreave Rowe Growth Partners LP | 31% |
| Employees (EMI scheme and direct) | 21% |

There are no subsidiaries and no group. The fund has no other holding in freight software and is not a linked or partner enterprise. For SME purposes the company is medium-sized: 137 staff, turnover £12.62m, and a balance sheet total under the ceiling.

### 4.3 Funding

CONCORD was self-funded, with no grants or public funding. The 2021 equity round covered general growth. Trading profit before R&D relief was £302,000.

### 4.4 Team

Engineering comprises about 90 people in five groups: platform, optimisation and ML, product engineering, QA and security engineering. The CONCORD team was 30 permanent staff (schedule in section 6), plus 4 externally provided workers.

| Group | Role in CONCORD |
|---|---|
| Principal engineers | Protocol design, enclave design, security argument |
| ML engineers, data scientists | Simulated shipment generator, plaintext reference solver, plan-quality metrics |
| Software and DevOps engineers | Multi-party harness, confidential-computing clusters, benchmark infrastructure |
| QA engineers | Adversarial tests, leakage measurement tooling |
| Product managers | Technical owners of leakage spec and plan-quality metric |
| CTO (Rhys Ormerod) | Threat model, weekly technical review, sign-off |
| Externally provided workers (4) | Supplied by Brindlemoor Technical Resourcing Ltd. Worked in the company's team and process under principal-engineer direction. Section 5.8 |

Design partners A, B and C are carriers. They supplied anonymised lane and volume distributions and reviewed the leakage specification, but they receive no funding and hold no rights in the output.

### 4.5 Facilities

The hardware lab at Marlowe Court holds attestation-capable servers, secure-element development boards and a timing and fault bench. Compute is rented, in the form of confidential VMs and GPU instances. Specialist licences cover formal verification, HSM emulation and protocol fuzzing.

### 4.6 Earlier R&D

Earlier claims covered the Dispatch optimisation engine and a Forecast model. CONCORD is separate, although it shares one geometry library with them. It is the company's first secure-computation work.
