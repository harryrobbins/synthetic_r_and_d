## 8. Lodestar contract and ledger working papers

### 8.1 Acceptance record for HFI-CON-0031

The project office approved the milestone invoices against the following deliveries. The payment schedule is in section 7.4. Each work item links to a repository, deployment record or evaluation artefact. A milestone can be accepted when all listed items are present in the Lodestar workspace.

| Invoice | Buyer acceptance date | Milestone | Delivery items | Workspace owners in the acceptance record |
|---|---|---|---|---|
| HDL-INV-0001 | 28 June 2024 | Base models | LDS-214 / lod-base-06, corridor benchmark and sparse-lane fitting notes | Natasha Grieve and Simon Achterberg |
| HDL-INV-0002 | 30 September 2024 | Cold-start procedure | LDS-377 / lod-profile-09, matching procedure and cohort backtest | Natasha Grieve and Simon Achterberg |
| HDL-INV-0003 | 31 December 2024 | Reconciliation | LDS-502 / lod-recon-12, reliability-weighted reconciliation and holdout comparison | Simon Achterberg and Natasha Grieve |
| HDL-INV-0004 | 31 March 2025 | Production serving | LDS-SERVE / lod-live-03, endpoint configuration and support handover | Luke Fensome and Bethany Coles |

**Project office note.** Acceptance is recorded by the Product Owner. The contract sets the deliverable sequence and gives the company the right to request another test against a supplied holdout. The production serving milestone was accepted after an Operations reader could retrieve the published output and received the rollback procedure. The paper cites the December holdout for model performance. It does not record a fresh model performance test in March.

### 8.2 Staff recharge source extract

Holt Engineering Services submitted the monthly invoices in section 7.4 with an attached roster. The following is the year-end provider confirmation supplied to the project office. References are retained as displayed in the provider's time report.

| Roster ID | Worker | Example work referenced on recharge support |
|---|---|---|
| HE-011 | Dr Simon Achterberg | LDS-214 / lod-base-06 and LDS-502 / lod-recon-12 |
| HE-014 | Natasha Grieve | LDS-377 / lod-profile-09 and LDS-502 / lod-recon-12 |
| HE-018 | Imran Qadir | Corridor model maintenance and routine tuning runs |
| HE-021 | Bethany Coles | Input validation and serving handover for lod-live-03 |
| HE-023 | Luke Fensome | Endpoint configuration, rollout and runbook for lod-live-03 |

| Bridge item | Amount |
|---|---:|
| Provider salary, employer NIC and pension cost for roster | £433,280 |
| Contract uplift at 15% | £64,992 |
| **Recipient ledger, HES-INV-2404 to HES-INV-2503** | **£498,272** |

The Accounts Payable approval matches the roster and the contract rate. A separate project-office approval accepts the fixed-fee deliveries against the work items in section 8.1. The claim working papers use both approvals. The roster confirmation groups work by ticket. It has no fixed-fee invoice fields.

### 8.3 Subscription and data allocation

**HFI-BILL-0001, management reporting view.** The Azure tenant and telematics feed were reported as the Lodestar platform pool, with internal allocation key HL-ML-01. Below are supplier costs before onward billing. Receivables for group allocations are held separately from the supplier expense account.

| Cost pool component | Apr–Jun | Jul–Sep | Oct–Dec | Jan–Mar | Total |
|---|---:|---:|---:|---:|---:|
| Azure isolated holdout and reconciliation experiments | £4,000 | £6,000 | £9,000 | £5,000 | £24,000 |
| Azure configuration sweeps and scheduled refreshes | £7,000 | £5,000 | £5,000 | £4,000 | £21,000 |
| Azure live inference, logs and endpoint capacity | £7,500 | £9,500 | £10,000 | £10,000 | £37,000 |
| TrakSure benchmark snapshot licence, apportioned in management reporting | £1,500 | £1,500 | £1,500 | £1,500 | £6,000 |
| **Gross supplier expense** | **£20,000** | **£22,000** | **£25,500** | **£20,500** | **£88,000** |
| Internal re-invoice allocation, including Q4 true-up | £20,000 | £22,000 | £24,000 | £22,000 | £88,000 |

The TrakSure supplier document is annual. The quarter columns for that line are allocations. The Q3 onward invoice carried a £1,500 timing adjustment to Q4 against the annual cost pool. The platform administrator confirmed that both the internal allocation and the vendor cost export use HL-ML-01. The isolated queue retains its run identifier with each export, while the live endpoint is identified by the pricing service that calls it.
