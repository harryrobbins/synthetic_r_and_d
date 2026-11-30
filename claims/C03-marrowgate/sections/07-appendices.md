## 7. Appendices

Related source extracts and reconciliations are reproduced in section 8.

### Appendix A: Competent professional curriculum vitae

**Elena Varga**
Chief Technology Officer, Marrowgate Software Ltd (from 2021). Head of Engineering, Marrowgate Software Ltd (2019 to 2021).

**Qualifications**
MSc in Distributed Systems, awarded with distinction. BSc in Computer Science, awarded with first-class honours.

**Experience**

*Marrowgate Software Ltd, Manchester, 2019 to present.* Chief Technology Officer, responsible for the engineering, data and platform functions of a 22-person engineering organisation. Technical lead for the LedgerLoom reconciliation platform, including the deterministic ledger core, the multi-tenant hosting estate and the bank and ERP connectivity layer. Competent professional for the Company's research and development projects in 2024: Project Weft, Project Lumen, Project Stratus and Project Conduit. Author of the architecture decision records for the reconciliation protocol and the lineage design.

*Tallowfield Payments Ltd, Manchester, 2015 to 2019.* Staff engineer, settlement and reconciliation services for a high-volume card acquiring business. Designed and operated the services that matched card scheme settlement files against merchant ledgers, with responsibility for correctness, throughput and audit.

*Earlier roles, 2011 to 2015.* Software engineer and senior software engineer in financial data and integration projects for two UK software companies.

**Professional activities**
Speaker on event-sourced financial systems at two UK engineering conferences. Member of the programme committee for a regional distributed systems meetup. Reviewer of technical submissions for a UK software engineering journal.

**Kwame Asante**
Principal Engineer (ledger core), Marrowgate Software Ltd (from 2020, Principal Engineer since 2023).

**Qualifications**
BEng in Electrical and Electronic Engineering, with a postgraduate certificate in Software Engineering.

**Experience**

*Marrowgate Software Ltd, Manchester, 2020 to present.* Senior engineer and then Principal Engineer responsible for the LedgerLoom ledger core. Principal implementer of the replay harness, the adversarial corpus generator and the determinism tests described in Section 5.4 of this claim. Co-author of the lineage clock implementation and of the two-phase matching protocol.

*Previous roles, 2012 to 2020.* Software engineer in payments and settlement systems, followed by senior engineer on a distributed messaging platform for a UK financial data provider.

### Appendix B: Evidence index

The records below are held on the Company's files and are available to HMRC on request. Document identifiers follow the Company's evidence scheme. Jira references are to the WEFT, LUM, STR and CND projects.

| Reference | Date | Description | Project |
|---|---|---|---|
| WEFT-100 | 8 January 2024 | Jira epic opened, including technical charter | Weft |
| WEFT-112 | 22 January to 5 February 2024 | Deterministic match key derivation: export of work item history | Weft |
| MSL-DN-0003 | 19 February 2024 | Design note: evaluation of exactly-once delivery from the event transport | Weft |
| MSL-DN-0007 | 12 March 2024 | Design note: evaluation of Bloom filter de-duplication | Weft |
| MSL-ADR-014 | 9 April 2024 | Architecture decision record: two-phase matching with compensating events | Weft |
| MSL-EN-0412 | 22 April 2024 | Engineering notebook: matching state machine, with review on 26 April 2024 | Weft |
| MSL-EN-0438 | 29 April 2024 | Engineering notebook: lineage clocks and property test results | Weft |
| WEFT-147 | 3 May 2024 | Alias edges implemented as events | Weft |
| WEFT-151 | 14 May 2024 | Epoch-indexed lineage clocks implemented | Weft |
| WEFT-198 | 14 May to 6 June 2024 | Replay harness: build record and first determinism failure | Weft |
| WEFT-205 | 17 June 2024 | Adversarial corpus generator, version 1 | Weft |
| WEFT-203 | 1 July to 2 August 2024 | Two-phase proposal, confirm and compensating event | Weft |
| MSL-BM-0021 | 15 July 2024 | Benchmark report, run 1 | Weft |
| MSL-BM-0034 | 18 September 2024 | Benchmark report, run 2 | Weft |
| MSL-BM-0041 | 14 October 2024 | Benchmark report, six-hour soak test | Weft |
| WEFT-219 | 16 September 2024 | Determinism tests extended to shuffled orders | Weft |
| WEFT-260 | 4 November 2024 | Shadow mode established for two tenants | Weft |
| MSL-BM-0048 | 13 December 2024 | Determinism report: fourteen replays of a 2.1-million-event corpus | Weft |
| MSL-SR-LUM-01 to 09 | 15 April to 25 November 2024 | Sprint review minutes | Lumen |
| MSL-SR-STR-01 to 08 | 26 February to 19 December 2024 | Sprint review minutes and cohort migration records | Stratus |
| MSL-SR-CND-01 to 06 | 12 August to 12 December 2024 | Sprint review minutes and bank onboarding records | Conduit |
| MSL-CT-0102 | 15 January 2024 | Framework agreement with Northgate Contract Resourcing Ltd | Weft, Lumen |
| MSL-CT-0715 | 15 July 2024 | Integration subcontract with Plaidwise Ltd | Conduit |
| MSL-TS-0701 | Exported 14 October 2024 | Jira worklog extract, WEFT project, 1 July to 30 September 2024 (Appendix C) | Weft |
| MSL-IN-2509-01 to 06 | September 2025 | Structured interview notes with team leads on staff allocations | All |

### Appendix C: Time-recording extract

The extract below is taken from Jira worklog records for the WEFT project, for the period 1 July 2024 to 30 September 2024. It covers the two individuals who logged time against WEFT work items during that quarter. The share is the proportion of each individual's recorded hours in the quarter that relate to WEFT work items.

| Name | Role | Total hours recorded, Q3 2024 | Hours on WEFT work items | WEFT share |
|---|---|---:|---:|---:|
| Elena Varga | CTO / competent professional | 440 | 310 | 70% |
| Kwame Asante | Principal Engineer (ledger) | 440 | 396 | 90% |

Worklog records for the other members of staff in the table at Section 6.2 relate to work items outside the WEFT project and are not reproduced in this extract.

### Appendix D: Invoice and supplier list

| Supplier | Document reference | Date | Net amount | Cost line |
|---|---|---|---:|---|
| Northgate Contract Resourcing Ltd | INV-NCR-2024-0011 | 31 January 2024 | £24,000 | EPW (unconnected) |
| Northgate Contract Resourcing Ltd | INV-NCR-2024-0047 | 30 April 2024 | £24,000 | EPW (unconnected) |
| Northgate Contract Resourcing Ltd | INV-NCR-2024-0083 | 31 July 2024 | £24,000 | EPW (unconnected) |
| Northgate Contract Resourcing Ltd | INV-NCR-2024-0121 | 31 October 2024 | £24,000 | EPW (unconnected) |
| JetBrains | Annual licence renewals, 2024 | Various | £7,200 | Software |
| GitHub | Organisation subscription, 2024 | Various | £9,600 | Software |
| Jira | Cloud subscription, 2024 | Various | £6,800 | Software |
| Figma | Organisation subscription, 2024 | Various | £5,400 | Software |
| Slack | Workspace subscription, 2024 | Various | £8,900 | Software |
| Salesforce | Sandbox subscription, 2024 | Various | £700 | Software |
| AWS | Monthly invoices, January to December 2024 (twelve invoices) | Various | £184,000 | Data and cloud |
| Plaidwise Ltd | INV-PW-2024-0004 | 30 September 2024 | £15,000 | Subcontract |
| Plaidwise Ltd | INV-PW-2024-0009 | 20 December 2024 | £15,000 | Subcontract |

Software subscriptions total £38,600. Agency invoices total £96,000. Subcontract invoices total £30,000.

### Appendix E: Director's declaration

I confirm that I am a director of Marrowgate Software Ltd and that I have reviewed the claim for research and development tax relief for the accounting period 1 January 2024 to 31 December 2024, together with the supporting narrative, cost schedules and records indexed in this pack. I confirm that, to the best of my knowledge and belief, the information given is correct and complete, that the projects described were carried out by the Company, and that the costs claimed were incurred by the Company in carrying out those projects. I confirm that the Company will keep the records referred to in this claim for the period required by law and will make them available on request.

Signed:

Oliver Marrow
Chief Executive Officer and director, Marrowgate Software Ltd

Date: 14 October 2026
