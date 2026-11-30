## 4. Company Background

### 4.1 The company

Quillmere Data Ltd ("Quillmere" or "the company") was set up in England on 9 March 2016 by two founders, Rosalind Achterberg and Daniel Aldous-Reeve, who both remain directors. The firm builds and sells TidalLog, a streaming database and data platform aimed at regulated organisations. TidalLog takes in event streams, keeps continuously refreshed materialised views and handles standard SQL queries across live and historical data. Its customers are mainly financial services firms, health data processors and public sector bodies, which either run TidalLog on their own Kubernetes clusters or use it as a managed service.

The company operates from a leased office and engineering floor in Harrowmere. It has no overseas subsidiaries, and all the R&D covered by this claim took place in the UK. By period end, the company had 43 staff, 29 of them in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

Shares are owned by the two founders (61% together), a venture investor (27%) and an employee share scheme (12%). For R&D relief purposes the company counts as a small company.

Quillmere Platform Services Ltd ("QPS") shares common ownership with the company. QPS runs the shared production hosting estate, supplies facilities and management services to both companies, and employs the company's customer support staff. QPS does no R&D, and none of its costs are in the qualifying expenditure. In the period, QPS charged Quillmere Data Ltd £954,000 for hosting, facilities and management services, per the management accounts.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has run at a loss since its Series A round in 2021 while investing in the product. It expects KEYSTONE's capabilities to help it move up to larger regulated customers who need clear proof of tenant isolation.

### 4.4 Funding

Equity investment has funded the company. In the period it received no grants and no subsidised finance, and no customer-funded development contract covered the project. It has received no state aid for the activities claimed.

### 4.5 Staff and organisation

Daniel Aldous-Reeve, Chief Technology Officer, leads engineering. Under him, a security and cryptography group of three principal engineers, Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall, set KEYSTONE's technical direction. Sunita Marchetti, another principal engineer, heads the storage and state-store team and worked on key rotation. Elena Bradwell and Rhys Kettering (senior software engineers) and Joseph Abara (software engineer) built the prototypes. Mei-Ling Forsythe, an ML engineer, created the adversarial inference harness, with Oliver Nwosu, a data scientist, analysing leakage statistically. Nadia Okonkwo-Hale, a QA engineer, wrote the fault-injection tests, and Gareth Pyment, a DevOps engineer, set up and ran the test clusters. Hannah Prestwick, product manager, worked with customers to define the threat model and kept the requirements current.

The competent professionals for the project were Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart. Section 07 includes their CVs.

### 4.6 Facilities

R&D took place at the Harrowmere engineering floor, which includes a dedicated test lab with eight physical servers on an isolated network. Bigger experiments ran in rented cloud environments, set up for each test and then taken down. The isolated network supported fault injection and key ceremony tests, where hardware security tokens authorised key operations.

### 4.7 Previous claims and quality management

The company claimed relief before for its storage engine work (period ended 30 June 2022) and for query planning (period ended 30 June 2023). KEYSTONE is a distinct project starting 1 July 2024. Engineering work runs through a ticketing system, with each ticket tied to a project code; all KEYSTONE work uses QDS-KEY. Time is logged weekly against project codes in the same system. Design choices go into numbered architecture decision records (QDS-ADR), and measurement results go into numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

TidalLog faces several streaming database vendors. The company's leading position in security is central to what it offers regulated customers. On 24 June 2024 the board approved KEYSTONE, on the basis that the technical work was uncertain and the benefits would come only if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability sit outside the project and are not claimed.
