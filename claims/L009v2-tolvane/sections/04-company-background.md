## 4. Company Background

### 4.1 The business

Incorporated on 9 June 2011, Tolvane Systems Ltd builds software for road freight and warehousing. Its products are **Tolvane Dispatch**, a cloud route-planning and dispatch platform, **Tolvane Forecast**, a demand-forecasting service for contract logistics, and **Tolvane Dock**, a control layer for warehouse robotics. About sixty hauliers and third-party logistics providers in the UK and Ireland use the company's products, most under multi-year subscriptions. The period's revenue was £12,620,000, roughly 78% of it from subscriptions.

The company's technical approach treats optimisation as its core intellectual property, and keeps the data carriers are willing to put on the platform secure. As the customer base expanded, hauliers kept asking for a way to share spare vehicle capacity with other carriers on the same lanes. The idea has clear commercial appeal, since empty running on UK return legs is often put at between a quarter and a third of vehicle kilometres. It is also risky for the participants, as shipment books expose customer identities, delivery locations and negotiated rates. No customer would release such data to a competitor or to the platform operator in readable form. Project CONCORD grew out of that tension.

### 4.2 Ownership and group structure

Ownership is split between the founder and chief executive, Aldous Penhale-Wray (48%), Hargreave Rowe Growth Partners LP, a growth equity fund (31%), and current and former employees, through an enterprise management incentive scheme and direct holdings (21%). Hargreave Rowe has no other stake in the freight software sector, and for SME purposes it is neither a connected nor a partner enterprise. Tolvane Systems Ltd has no subsidiaries and sits in no group. At period end it had 137 employees and turnover of £12,620,000, and its balance sheet total was under the medium-sized enterprise ceiling.

### 4.3 Funding

The company makes a profit and funds itself. Project CONCORD received no grant money, and the company drew no Innovate UK or other public funding in the period. Hargreave Rowe's equity investment in 2021 paid for general growth and was not linked to this project. Trading profit before R&D relief was £302,000, struck after R&D costs had been charged to the profit and loss account.

### 4.4 Technical organisation

About ninety engineers work in five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance, and security engineering. The security engineering team stayed small until 2023, when two principal engineers with cryptographic backgrounds, Dr Zofia Brankovic and Dr Elias Thorne, joined it. They directed the technical work on Project CONCORD and are the competent professionals for this claim.

Five groups contributed to the project team. Principal engineers and the company's machine-learning engineers designed and built the protocols and solver variants. Software and DevOps engineers put together the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites, including the tooling that measured leakage. Data scientists created the simulated shipment generators and the plan-quality metrics. Product managers were the technical owners of customer requirements and of the leakage specification agreed with three design-partner carriers. The chief technology officer, Rhys Ormerod, defined the threat model and chaired the weekly technical review.

The permanent team was joined for set periods by specialist resource, including contract cryptographers and protocol engineers provided through a technical resourcing agency. They worked within the company's engineering process, under the principal engineers' direction.

### 4.5 Facilities and tools

The team is based at the company's Marlowe Court offices, where there is a hardware laboratory with attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Bigger experiments ran on rented cloud infrastructure, including confidential virtual machines and GPU-equipped instances for the homomorphic encryption benchmarks. The project also depended on specialist software licences for formal verification, hardware security module emulation and protocol fuzzing, which section 6 describes.

### 4.6 Design-partner arrangements

In 2023 three carriers, recorded in project files as Partners A, B and C, agreed to serve as design partners. They supplied anonymised lane and volume distributions rather than live shipment data, and they reviewed the leakage specification. They paid nothing towards the work and gained no rights in its outputs. Their role was confined to setting requirements and reviewing the leakage bounds the company planned to offer.

### 4.7 Previous R&D

In earlier years the company claimed R&D relief for the optimisation engine behind Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Project CONCORD stands apart from both: it shares no code with them beyond a geometry library, and it marks the company's first venture into secure computation.