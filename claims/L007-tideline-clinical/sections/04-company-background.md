## 4. Company Background

### 4.1 The company

Tideline Clinical Systems Ltd was incorporated on 12 March 2017 and sells a software-as-a-service platform, Tideline Flow, to NHS acute trusts and two private hospital groups. Flow has three modules: emergency-department triage queueing, inpatient bed management and discharge-planning. The company is headquartered in Calderwick and had 37 employees on 31 October 2025, plus a small number of externally provided workers. Turnover for the period was £5,100,000 and trading profit before R&D was £249,000.

### 4.2 Ownership and funding

The company is owned 41% by its founders (Alasdair Thorne and Dr Imogen Falk), 33% by Harbourgate Growth Partners LLP (a minority venture investor holding no board control), 18% by an employee share ownership vehicle and 8% by seven private investors. No shareholder holds more than 50% of the votes and the company is not part of a group. It has no linked or partner enterprises for the purposes of the relief. It has not received grant funding for CAIRN, and no part of the project cost was subsidised.

### 4.3 Customers and the technical context

Tideline Flow is hosted in two UK cloud regions. Every customer site also runs a small on-premises "ward node" (a hardened mini-PC or virtual machine inside the hospital network) that serves ward tablets and wall displays. Until the period of this claim the ward node was a read cache: when the hospital's wide-area link failed, ward staff could view the last known state but could not safely change it. Three customers reported partitions of between 25 minutes and 5 hours during 2024 (link failure, trust network maintenance, and a ransomware containment event at a neighbouring organisation that forced the trust to isolate segments). The company's customers told us that paper fallback during these events created reconciliation errors afterwards.

CAIRN was commissioned internally on 4 November 2024 to turn the ward node into a writable replica that remains safe when disconnected. The rest of the platform (user interface, reporting, integrations with patient administration systems, customer onboarding) was delivered as ordinary product development in the same period and is not part of this claim.

### 4.4 Technical organisation

Engineering is organised in four teams: Platform, Clinical Applications, Integrations and Quality. CAIRN was run by a small cross-team group reporting to the CTO, Dr Imogen Falk. Dr Hannah Whitcombe (Principal Engineer, PhD in distributed computing, previously a research associate at a UK university working on replicated data types) was the technical lead and the competent professional for the project. Rafael Imrie (Principal Engineer) led the storage layer and the garbage-collection work. Anselm Brook and Priya Venkataraman (Senior Software Engineers) worked on the replication protocol and the anti-entropy transport respectively. Tobias Renner (DevOps Engineer) built and operated the multi-region fault-injection estate. Mirela Costa (QA Engineer) owned the invariant checkers and the soak-test regime. Gareth Lindqvist (Product Manager) maintained the requirements and the clinical safety case input, and Callum Aird and Neve Oduya (Software Engineers) implemented components under direction.

### 4.5 Staff and facilities

The R&D group worked in the Calderwick office on a dedicated test floor (eight desks, a rack of twelve edge devices used as ward-node stand-ins, and a managed network switch used to emulate link loss) and remotely. The test estate also used rented cloud capacity in three regions (two UK and one European) to emulate forty sites. All work on source code, models and test data took place in the United Kingdom; the university subcontractor is a UK institution. No overseas contractor was used. The generated clinical event corpus used for load generation was licensed from a UK data provider and contains no identifiable patient data. Real patient data was never loaded into the test estate.

### 4.6 Governance of R&D

Technical decisions on CAIRN were recorded as numbered design notes (TCS-ENG series) and reviewed at a weekly technical forum chaired by Dr Falk. Each forum decision was logged in Jira (project key CAIR) with a link to the design note and test run. Time was recorded daily in Tempo against Jira issues; the Finance Manager reviewed the R&D coding monthly. The Clinical Safety Officer (a registered clinician engaged part-time) reviewed the invariants against the hazard log but did not take part in the technical work and is not included in the claim.

### 4.7 Claims history

The company has claimed R&D relief since the year ended 31 October 2022 (section 2). Earlier projects concerned natural-language triage note classification and a queue-prediction model. They are unrelated to CAIRN and are not continued in this claim.
