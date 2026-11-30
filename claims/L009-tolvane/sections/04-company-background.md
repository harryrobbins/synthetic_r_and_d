## 4. Company Background

### 4.1 The business

Tolvane Systems Ltd was incorporated on 9 June 2011 and develops software for the road freight and warehousing sector. Its products are **Tolvane Dispatch**, a cloud route-planning and dispatch platform; **Tolvane Forecast**, a demand-forecasting service for contract logistics; and **Tolvane Dock**, a control layer for warehouse robotics. The company serves around sixty hauliers and third-party logistics providers in the United Kingdom and Ireland, most of them on multi-year subscriptions. Revenue in the period was £12,620,000, of which subscription income accounted for roughly 78%.

The company's technical strategy has been to treat optimisation as the core intellectual property, while securing the data that carriers are prepared to place on the platform. As the customer base grew, hauliers repeatedly asked for a means of sharing spare vehicle capacity with other carriers on the same lanes. That is commercially attractive, because empty running on UK return legs is commonly estimated at between a quarter and a third of vehicle kilometres. It is also commercially dangerous for the participants, because shipment books reveal customer identities, delivery locations and negotiated rates. No customer was willing to place such data with a competitor or with the platform operator in the clear. That tension produced Project CONCORD.

### 4.2 Ownership and group structure

The company is owned by its founder and chief executive Aldous Penhale-Wray (48%), Hargreave Rowe Growth Partners LP, a growth equity fund (31%), and current and former employees through an enterprise management incentive scheme and direct holdings (21%). Hargreave Rowe holds no other investment in the freight software sector and is not a connected or partner enterprise for the purposes of the SME definition. Tolvane Systems Ltd has no subsidiaries and is not part of a group. At the period end it employed 137 people, had turnover of £12,620,000 and a balance sheet total below the medium-sized enterprise ceiling.

### 4.3 Funding

The company is profit-making and self-funding. It received no grant funding for Project CONCORD and no Innovate UK or other public funding in the period. The equity investment by Hargreave Rowe in 2021 funded general growth and was not tied to this project. Trading profit before R&D relief for the period was £302,000, after R&D costs charged to the profit and loss account.

### 4.4 Technical organisation

The engineering organisation comprises roughly ninety people in five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance, and security engineering. Security engineering was a small team until 2023, when it was strengthened by the arrival of two principal engineers with cryptographic backgrounds, Dr Zofia Brankovic and Dr Elias Thorne. They led the technical direction of Project CONCORD and are the competent professionals for this claim.

The project team drew on all five groups. Principal engineers and the company's machine-learning engineers designed and implemented the protocols and solver variants. Software and DevOps engineers built the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites, including the leakage-measurement tooling. Data scientists built the simulated shipment generators and the plan-quality metrics. Product managers acted as technical owners of the customer requirements and of the leakage specification agreed with three design-partner carriers. The chief technology officer, Rhys Ormerod, set the threat model and chaired the weekly technical review.

Alongside the permanent team, the project used specialist resource brought in for defined periods, including contract cryptographers and protocol engineers supplied through a technical resourcing agency, who worked inside the company's engineering process under the direction of the principal engineers.

### 4.5 Facilities and tools

The team works from the company's offices at Marlowe Court, which include a hardware laboratory with attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Larger experiments ran on rented cloud infrastructure, including confidential virtual machines and GPU-equipped instances for the homomorphic encryption benchmarks. The project relied on specialist software licences for formal verification, hardware security module emulation and protocol fuzzing, described in section 6.

### 4.6 Design-partner arrangements

Three carriers (referred to in project records as Partners A, B and C) agreed in 2023 to act as design partners. They contributed anonymised lane and volume distributions, not live shipment data, and reviewed the leakage specification. They did not fund the work and received no rights in its outputs. Their involvement was limited to requirements and to reviewing the leakage bounds the company proposed to offer.

### 4.7 Previous R&D

The company has claimed R&D relief in earlier years for the optimisation engine behind Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Project CONCORD is separate from those projects, shares no code with them other than a geometry library, and is the company's first work in secure computation.
