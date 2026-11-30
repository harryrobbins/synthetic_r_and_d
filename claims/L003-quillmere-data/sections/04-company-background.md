## 4. Company Background

### 4.1 The company

Quillmere Data Ltd ("Quillmere" or "the company") was incorporated in England on 9 March 2016 by two founders, Rosalind Achterberg and Daniel Aldous-Reeve, both of whom are still directors. The company designs and sells TidalLog, a streaming database and data platform for regulated organisations. TidalLog ingests event streams, maintains continuously updated materialised views and supports standard SQL queries over live and historical data. Customers are principally financial services firms, health data processors and public sector bodies, who deploy TidalLog on their own Kubernetes clusters or consume it as a managed service.

The company is based in a leased office and engineering floor in Harrowmere. It has no overseas subsidiaries and all of the research and development described in this claim was carried out in the United Kingdom. At the end of the period the company employed 43 people, of whom 29 worked in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

The company's shares are held by the two founders (together 61%), a venture investor (27%) and an employee share scheme (12%). The company is a small company for the purposes of the research and development relief provisions.

The company is under common ownership with Quillmere Platform Services Ltd ("QPS"), a company that operates the shared production hosting estate, provides facilities and management services across the two companies and employs the company's customer support function. QPS is not engaged in research and development and no costs of QPS are included in the qualifying expenditure. Quillmere Data Ltd was charged £954,000 by QPS in the period for hosting, facilities and management services, as shown in the management accounts.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has been loss-making since its Series A round in 2021 as it has invested in the product. The company expects the capabilities developed in KEYSTONE to support its move towards larger regulated customers who require demonstrable tenant isolation.

### 4.4 Funding

The company has been funded by equity investment. It received no grant funding and no subsidised financing in the period, and the project has not been the subject of any customer-funded development contract. The company has not received any state aid for the activities claimed.

### 4.5 Staff and organisation

The engineering function is led by Daniel Aldous-Reeve, Chief Technology Officer. Beneath him sits a security and cryptography group of three principal engineers, Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall, who set the technical direction of KEYSTONE. A fourth principal engineer, Sunita Marchetti, leads the storage and state-store team and contributed to the key rotation work. Two senior software engineers (Elena Bradwell and Rhys Kettering) and a software engineer (Joseph Abara) developed the prototypes. Mei-Ling Forsythe, an ML engineer, built the adversarial inference harness, supported by Oliver Nwosu, a data scientist, who carried out the statistical analysis of leakage. Nadia Okonkwo-Hale, a QA engineer, designed the fault-injection tests, and Gareth Pyment, a DevOps engineer, built and operated the test clusters. Hannah Prestwick, a product manager, defined the threat model with customers and maintained the requirements.

Competent professionals for the project were Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart. Their curricula vitae are in section 07.

### 4.6 Facilities

Research and development was carried out at the company's Harrowmere engineering floor, which houses a dedicated test laboratory with eight physical servers on an isolated network. Larger experiments were run in rented cloud environments, created for each test and torn down afterwards. The isolated network was used for fault-injection and for key ceremony tests, in which hardware security tokens were used to authorise key operations.

### 4.7 Previous claims and quality management

The company has previously claimed relief for its work on the storage engine (period ended 30 June 2022) and on query planning (period ended 30 June 2023). KEYSTONE is a separate project that began on 1 July 2024. The company's engineering work is managed through a ticketing system in which each ticket is assigned to a project code; the code QDS-KEY is used for all KEYSTONE work. Time is recorded weekly against project codes in the same system. Design decisions are recorded in numbered architecture decision records (QDS-ADR) and measurement results in numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

TidalLog competes in a market where several vendors offer streaming databases. The company's industry-leading position in security is a significant part of its proposition to regulated customers. The company's board approved the KEYSTONE project on 24 June 2024 on the basis that the technical work was uncertain and that the benefits would be realised only if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability are separate from the project and are not part of this claim.
