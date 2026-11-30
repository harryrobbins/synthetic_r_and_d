## 8. Engineering and billing working papers

### Appendix F — Cloud bill by service owner

**MSL-AWS-2412, year-end account allocation.** Finance matched the account aliases to the December service register. The view is net of provider credits and includes all invoices listed in Appendix D. The project references describe who primarily used the account during 2024. Shared networking is shown in the consuming account where the provider allocated it to a single resource.

| Account alias and primary use | Jan–Mar | Apr–Jun | Jul–Sep | Oct–Dec | Year total |
|---|---:|---:|---:|---:|---:|
| Tenant-live, reconciliation and API service | £21,000 | £22,000 | £23,000 | £26,000 | £92,000 |
| Stratus transition, parallel tenant capacity | £8,000 | £9,000 | £11,000 | £10,000 | £38,000 |
| Shared operations, backup and telemetry | £6,000 | £7,000 | £9,000 | £11,000 | £33,000 |
| Weft isolated replay cluster | £2,000 | £4,000 | £6,000 | £9,000 | £21,000 |
| **Invoice total** | **£37,000** | **£42,000** | **£49,000** | **£56,000** | **£184,000** |

The invoice pack carries all four accounts to the same Engineering Cloud general ledger code. Tenants pay for the live reconciliation service through the normal subscriptions. The Stratus transition account ran a temporary parallel environment while tenants were moved in cohorts and remained available for rollback. Backups and alerting continued throughout the year. The Weft isolated cluster was stopped between scheduled replay windows.

**Operations handover extract, December 2024.** A production alert for delayed reconciliation opens an incident in the live account. The incident response owner can refer to a replay report but uses the production incident runbook for remediation. If Engineering wants to reproduce the underlying mismatch, it opens a separate request for a corpus and a replay reservation. That reservation is tagged to the Weft account and retains the rule or model version used for the run.

| Reservation | Linked report | Recorded completion evidence |
|---|---|---|
| MSL-RSV-0715 | MSL-BM-0021 | First benchmark trace and matching divergence record |
| MSL-RSV-0918 | MSL-BM-0034 | Replay outputs and shuffled-order comparison |
| MSL-RSV-1014 | MSL-BM-0041 | Six-hour run summary and restart notes |
| MSL-RSV-1213 | MSL-BM-0048 | Fourteen replay outputs and input corpus manifest |

Finance's category worksheet uses the £184,000 invoice total. The reservation sheet does not include the cost of customer-supplied data. The corpus manifest records what was used at the time of the run and retains its own reference even if an engineer reuses the same input in a later support investigation.

### Appendix G — Record coverage for staff allocations

**MSL-TS-0701 / MSL-IN-2509.** Appendix C records the quarter for which WEFT worklogs are available for Elena Varga and Kwame Asante. The interview worksheet covers all teams and the full year. A worklog line belongs to a ticket, and a ticket can keep the WEFT key after the experimental result has been accepted for deployment. The worksheet uses the team lead's estimate of project involvement for the annual schedule. The examples below show the records that the interviewers had to hand.

| Staff or team | Record discussed | Activity shown in the record | Coverage |
|---|---|---|---|
| Elena Varga | MSL-TS-0701 / MSL-ADR-014 | Weft work items and architecture decision | Worklog sample covers Q3 only |
| Kwame Asante | MSL-TS-0701 / WEFT-219 | Weft work items including replay tests | Worklog sample covers Q3 only |
| Freya Doyle | MSL-SR-LUM-01 to 09 | Layout revisions and explanation wording | Sprint review output, no hours |
| Sam Okoro | MSL-SR-STR-01 to 08 | Cluster migration and cohort rollbacks | Change approvals and migrations, no hours per task |
| Jessica Harrow | Product review calendar | Backlog meetings and customer feedback reviews | Meeting records, no worklogs |
| Oliver Marrow | Management calendar | Programme updates, account renewals and planning | Meeting records, no worklogs |

**Interview worksheet extract, September 2025.** The ledger team described the July to September worklog sample as its busiest period for controlled replay and architecture iteration. In the closing months, the team handed shadow-mode communications and tenant release planning to its normal delivery route. The project key stayed with that handover so that the ledger team could track open dependencies across the release. The interviewer retained the Q3 extract and the team lead's annual estimate in the same folder.

The product interview reviewed changes to the backlog and the customer programme alongside workstream progress meetings. The management interview reviewed decisions requiring a director's approval. When a meeting covered more than one workstream, the calendar still supplied one entry and one duration. The worksheet records the estimated percentages used in section 6.2. It has no line-by-line allocation of the calendar entries.

### Appendix H — Conduit supplier acceptance

**MSL-CT-0715, delivery and invoice bridge.** Plaidwise mapped the aggregator's fields to the company's onboarding schema. The contract owner accepted the September delivery upon receiving a reviewed mapping table and populated sample files. The December delivery included the remaining bank templates and an operator checklist. Acceptance required completing the listed checks against the aggregator's expected responses.

| Invoice | Value | Delivery used for acceptance | Review record |
|---|---:|---|---|
| INV-PW-2024-0004 | £15,000 | Phase one mapping table and supported-bank samples | 30 September onboarding review |
| INV-PW-2024-0009 | £15,000 | Remaining templates, runbook and handover | 20 December supplier completion |
| **Fee** | **£30,000** | | |

The supplier completion record classifies exceptions by missing field, unexpected format or unsupported bank status. The owner closed each item when the template or the operator instructions matched the documented aggregator behaviour. The supplier acceptance folder holds sample input and expected output pairs. It does not share the Weft replay cluster or its acceptance records.
