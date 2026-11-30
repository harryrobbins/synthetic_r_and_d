## 4. Company Background

### 4.1 The company

Founded in England on 9 March 2016 by Rosalind Achterberg and Daniel Aldous-Reeve, who are still its directors, Quillmere Data Ltd ("Quillmere" or "the company") makes TidalLog, a streaming database and data platform for regulated organisations. It takes in event streams, keeps materialised views continuously up to date and answers standard SQL queries over both live and historical data. Most of its customers are financial services firms, health data processors and public sector bodies. They run TidalLog on their own Kubernetes clusters or take it as a managed service.

Based in a leased office and engineering floor in Harrowmere, the company has no overseas subsidiaries, and every bit of the R&D in this claim was done in the United Kingdom. The company had 43 people on its payroll at period end, 29 of them in engineering, data science and quality assurance.

### 4.2 Ownership and connected companies

The two founders hold 61% of the shares together, a venture investor holds 27% and an employee share scheme holds 12%. The company is a small company for the purposes of the R&D relief provisions.

The company shares common ownership with Quillmere Platform Services Ltd ("QPS"). QPS runs the shared production hosting estate, provides facilities and management services across both companies, and employs the company's customer support staff. It does no R&D, and none of its costs are in the qualifying expenditure. The management accounts show that QPS charged Quillmere Data Ltd £954,000 in the period for hosting, facilities and management services.

### 4.3 Financial position

| Item | Figure for the period |
|---|---:|
| Turnover | £2,600,000 |
| Trading loss before R&D relief | £332,000 |
| Qualifying expenditure claimed | £977,700 |
| Total relevant expenditure as stated | £3,891,000 |

The company has been loss-making since its Series A round in 2021, as it has put money into the product. KEYSTONE's capabilities should help it move towards larger regulated customers that need demonstrable tenant isolation.

### 4.4 Funding

Equity investment is the company's source of funding. It received no grant funding and no subsidised financing in the period. The project was not the subject of any customer-funded development contract, and the company has not received state aid for the activities claimed.

### 4.5 Staff and organisation

Daniel Aldous-Reeve, the Chief Technology Officer, leads engineering. Reporting to him, three principal engineers form the security and cryptography group: Dr Anika Sorensen-Pike, Tobias Lindqvist-Hart and Callum Threlfall. They set the technical direction of KEYSTONE. Sunita Marchetti, a fourth principal engineer, runs the storage and state-store team and also contributed to the key rotation work. Elena Bradwell and Rhys Kettering, senior software engineers, and Joseph Abara, a software engineer, developed the prototypes.

On the testing side, Mei-Ling Forsythe, an ML engineer, built the adversarial inference harness, and Oliver Nwosu, a data scientist, carried out the statistical analysis of leakage. Nadia Okonkwo-Hale, a QA engineer, designed the fault-injection tests, and Gareth Pyment, a DevOps engineer, built and ran the test clusters. Hannah Prestwick, a product manager, worked with customers to define the threat model and kept the requirements up to date.

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart are the competent professionals for the project, and section 07 holds their curricula vitae.

### 4.6 Facilities

The Harrowmere engineering floor hosted the R&D, including a dedicated test laboratory with eight physical servers on an isolated network. Larger experiments ran in rented cloud environments that were created for each test and torn down afterwards. The isolated network served fault-injection work and key ceremony tests, in which hardware security tokens authorised key operations.

### 4.7 Previous claims and quality management

Earlier relief was claimed for work on the storage engine (period ended 30 June 2022) and on query planning (period ended 30 June 2023). KEYSTONE, which began on 1 July 2024, is a separate project. Engineering work is tracked in a ticketing system where each ticket belongs to a project code, and all KEYSTONE work sits under QDS-KEY. Time is recorded weekly against project codes in that system. Design decisions are logged in numbered architecture decision records (QDS-ADR), and measurement results in numbered benchmark reports (QDS-BM).

### 4.8 Commercial context

Several vendors sell streaming databases in the TidalLog market, and the company's leading position in security is a major part of its pitch to regulated customers. On 24 June 2024 the board approved KEYSTONE. Its reasoning was that the technical work was uncertain and that the benefits would only be realised if the technical targets were met. Commercial planning, pricing and sales preparation for the resulting capability are separate from the project and are not part of this claim.
