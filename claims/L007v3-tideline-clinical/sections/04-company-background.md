## 4. Company Background

### 4.1 The company

Tideline Clinical Systems Ltd was incorporated on 12 March 2017. Its product is Tideline Flow, a software-as-a-service platform sold to NHS acute trusts and to two private hospital groups, and it has three modules: emergency-department triage queueing, inpatient bed management and discharge planning. The company is headquartered in Calderwick. It had 37 employees on 31 October 2025, plus a small number of externally provided workers. For the period, turnover was £5,100,000 and trading profit before R&D was £249,000.

### 4.2 Ownership and funding

Founders Alasdair Thorne and Dr Imogen Falk together hold 41% of the company. Harbourgate Growth Partners LLP, a minority venture investor with no board control, holds 33%; an employee share ownership vehicle holds 18%; and seven private investors hold 8%. No shareholder has more than 50% of the votes, and the company is not part of a group. It has no linked or partner enterprises for the purposes of the relief. CAIRN received no grant funding and no part of its cost was subsidised.

### 4.3 Customers and the technical context

Tideline Flow is hosted in two UK cloud regions. Each customer site also runs a small on-premises "ward node", a hardened mini-PC or virtual machine inside the hospital network, which serves ward tablets and wall displays. Before this claim period the ward node was only a read cache. If the hospital's wide-area link failed, ward staff could look at the last known state but could not safely change anything. During 2024, three customers reported partitions of between 25 minutes and 5 hours, caused by link failure, trust network maintenance, and a ransomware containment event at a neighbouring organisation that forced the trust to isolate segments. The company's customers told us that paper fallback during these events produced reconciliation errors afterwards.

CAIRN was commissioned internally on 4 November 2024 to turn the ward node into a writable replica that stays safe when disconnected. Everything else in the platform (user interface, reporting, integrations with patient administration systems, customer onboarding) was ordinary product development in the same period and is not part of this claim.

### 4.4 Technical organisation

Engineering is organised into four teams: Platform, Clinical Applications, Integrations and Quality. CAIRN was run by a small cross-team group reporting to the CTO, Dr Imogen Falk. The technical lead and competent professional was Dr Hannah Whitcombe, a Principal Engineer with a PhD in distributed computing, who had previously been a research associate at a UK university working on replicated data types. Rafael Imrie (Principal Engineer) led the storage layer and garbage-collection work. Anselm Brook and Priya Venkataraman (Senior Software Engineers) worked on the replication protocol and the anti-entropy transport. Tobias Renner (DevOps Engineer) built and operated the multi-region fault-injection estate, and Mirela Costa (QA Engineer) owned the invariant checkers and the soak-test regime. Gareth Lindqvist (Product Manager) kept the requirements and the clinical safety case input up to date. Callum Aird and Neve Oduya (Software Engineers) implemented components under direction.

### 4.5 Staff and facilities

The R&D group used a dedicated test floor at the Calderwick office, with eight desks, a rack of twelve edge devices standing in for ward nodes, and a managed network switch that emulated link loss. Some staff also worked remotely. Rented cloud capacity in three regions (two UK, one European) emulated forty sites. Every piece of source code, model and test data was worked on in the United Kingdom, and the university subcontractor is a UK institution. No overseas contractor was involved. The clinical event corpus used for load generation was licensed from a UK data provider and holds no identifiable patient data, and real patient data was never loaded into the test estate.

### 4.6 Governance of R&D

Technical decisions on CAIRN were written up as numbered design notes (TCS-ENG series) and reviewed at a weekly technical forum chaired by Dr Falk. Every forum decision was logged in Jira (project key CAIR) with links to the design note and test run. Time was recorded daily in Tempo against Jira issues, and the Finance Manager reviewed the R&D coding each month. The Clinical Safety Officer, a registered clinician engaged part-time, checked the invariants against the hazard log. That officer took no part in the technical work and is not included in the claim.

### 4.7 Claims history

R&D relief has been claimed since the year ended 31 October 2022 (section 2). The earlier projects covered natural-language triage note classification and a queue-prediction model. They are unrelated to CAIRN and are not carried into this claim.
