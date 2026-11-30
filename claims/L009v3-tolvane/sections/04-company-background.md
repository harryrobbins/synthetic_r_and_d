## 4. Company Background

### 4.1 The business

Tolvane Systems Ltd, incorporated on 9 June 2011, is a software developer serving the road freight and warehousing sector. The three products are **Tolvane Dispatch** (cloud route planning and dispatch), **Tolvane Forecast** (demand forecasting for contract logistics) and **Tolvane Dock** (a control layer for warehouse robotics). Around sixty hauliers and third-party logistics providers across the United Kingdom and Ireland are customers, mostly on multi-year subscriptions. Turnover for the period was £12,620,000, with subscription income making up roughly 78% of it.

Optimisation is the company's core intellectual property, and its strategy has been to protect whatever data carriers are prepared to host on the platform. Growing demand brought a recurring request: hauliers wanted to share spare vehicle capacity with other carriers on the same lanes. Empty running on UK return legs is commonly estimated at a quarter to a third of vehicle kilometres, so the prize is real. The participants' exposure is just as real, because shipment books reveal customer identities, delivery locations and negotiated rates. No customer would hand that data to a competitor, or to the platform operator in the clear. Project CONCORD was born from that conflict.

### 4.2 Ownership and group structure

Aldous Penhale-Wray, the founder and chief executive, owns 48% of the company. Hargreave Rowe Growth Partners LP, a growth equity fund, holds 31%, and current and former employees hold the remaining 21% through an enterprise management incentive scheme and direct holdings. The fund has no other investment in freight software and is not a connected or partner enterprise under the SME definition. Tolvane Systems Ltd has no subsidiaries and is not part of a group. Its balance sheet total was below the medium-sized enterprise ceiling, and at period end it had 137 employees and turnover of £12,620,000.

### 4.3 Funding

Self-funding is the norm here, and the company is profit-making. In the period Project CONCORD had no grant support, and there was no Innovate UK or other public money either. The 2021 equity from Hargreave Rowe went towards general growth and was not earmarked for this project. Once R&D costs were charged to the profit and loss account, trading profit before R&D relief stood at £302,000.

### 4.4 Technical organisation

Roughly ninety people make up the engineering function, organised into five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance and security engineering. Security engineering stayed a small team until 2023. Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers with cryptography backgrounds, arrived that year and strengthened it. They set the technical direction of Project CONCORD and are the competent professionals named in this claim.

The project drew on all five groups. The principal engineers and machine-learning engineers designed and implemented the protocols and solver variants, while software and DevOps engineers built the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites and the leakage-measurement tooling. Data scientists built the simulated shipment generators and the plan-quality metrics. Product managers owned the customer requirements and the leakage specification agreed with three design-partner carriers, as technical owners. The chief technology officer, Rhys Ormerod, set the threat model and chaired the weekly technical review.

Specialists were also brought in for defined periods. Contract cryptographers and protocol engineers, supplied by a technical resourcing agency, worked alongside the permanent staff inside the company's engineering process, directed by the principal engineers.

### 4.5 Facilities and tools

Work happened mainly at Marlowe Court, where the hardware laboratory houses attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Experiments that needed more capacity ran on rented cloud infrastructure: confidential virtual machines, plus GPU-equipped instances for the homomorphic encryption benchmarks. Specialist licences for formal verification, hardware security module emulation and protocol fuzzing were also used, as set out in section 6.

### 4.6 Design-partner arrangements

Partners A, B and C, as the project records call them, agreed in 2023 to be design partners. The three carriers shared anonymised lane and volume distributions, never live shipment data, and reviewed the leakage specification. Nothing was paid to them for this, and they acquired no rights in the outputs. Their contribution was limited to setting requirements and checking the leakage bounds the company intended to offer.

### 4.7 Previous R&D

Relief has been claimed before, for the optimisation engine underlying Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Apart from a shared geometry library, Project CONCORD has no code in common with either, and it is the company's first piece of secure computation work.