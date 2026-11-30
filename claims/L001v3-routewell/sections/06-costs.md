## 6. Costs and Relief Computation

### 6.1 Basis of preparation

This claim covers the costs incurred in the accounting period 1 January 2024 to 31 December 2024 on the two projects set out in section 5. The amounts come from payroll records, the purchase ledger and management accounts, and they have been reconciled to the statutory accounts for the period. Routewell is an SME claiming under the SME scheme as a loss-making company.

### 6.2 Staff costs

Staff costs are gross salary, employer's Class 1 National Insurance and employer pension contributions for the nine people who worked directly on the projects. No bonuses were paid in the period, and benefits in kind and recruitment fees are left out. The schedule follows.

| Ref | Name | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |
|---|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Tobias Hallworth | CTO | £107,500 | £13,579 | £5,375 | £126,454 | 30% | £37,936 |
| S02 | Priya Venkataraman | Principal Engineer | £94,000 | £11,716 | £4,700 | £110,416 | 80% | £88,333 |
| S03 | Daniel Okafor | ML Engineer | £62,500 | £7,369 | £3,125 | £72,994 | 30% | £21,898 |
| S04 | Dr Elena Marchetti | Data Scientist | £73,000 | £8,818 | £3,650 | £85,468 | 70% | £59,828 |
| S05 | Callum Rhys | ML Engineer | £72,000 | £8,680 | £3,600 | £84,280 | 40% | £33,712 |
| S06 | Ngozi Adeyemi | ML Engineer | £64,000 | £7,576 | £3,200 | £74,776 | 30% | £22,433 |
| S07 | Stuart Lindqvist | Senior Software Engineer | £66,500 | £7,921 | £3,325 | £77,746 | 60% | £46,648 |
| S08 | Hannah Brightmore | ML Engineer | £67,000 | £7,990 | £3,350 | £78,340 | 60% | £47,004 |
| S09 | Dr Jonas Weil | Data Scientist | £74,500 | £9,025 | £3,725 | £87,250 | 60% | £52,350 |
| **Total staff** | | | | | | | | **£410,142** |

Every employee's total cost is multiplied by the share of the year spent on qualifying R&D. The company pays pension at 5% of salary for all staff.

#### Apportionment method

Staff log their time weekly against the Jira project keys (RW-P1 and RW-P2) and non-R&D codes. The Finance Director totalled each person's R&D-coded hours for the year. Where a person's year was not stable, the percentage claimed was rounded to the nearest 5%, after the result had been discussed with the team leader. The percentages follow the shape of each role. The CTO's year was mostly management, commercial and fundraising work, and around 30% of it went on architecture review and technical decisions for the two projects. The Principal Engineer led both projects and spent 80% of her time on them. The two data scientists spent 70% and 60%, with Dr Marchetti taking the larger share because she worked almost entirely on the partition traces and plan models. The three ML engineers at 30%, 40% and 30% also gave time to customer configuration and the existing forecasting module. The fourth ML engineer (60%) and the senior software engineer (60%) built the adapters, the rig and the Rust solver.

Taking 1,800 working hours as the year for a full-time employee, the R&D hours come to:

| Ref | Name | Annual hours | R&D % | R&D hours | Project 1 hours | Project 2 hours |
|---|---|---:|---:|---:|---:|---:|
| S01 | Tobias Hallworth | 1,800 | 30% | 540 | 162 | 378 |
| S02 | Priya Venkataraman | 1,800 | 80% | 1,440 | 648 | 792 |
| S03 | Daniel Okafor | 1,800 | 30% | 540 | 270 | 270 |
| S04 | Dr Elena Marchetti | 1,800 | 70% | 1,260 | 567 | 693 |
| S05 | Callum Rhys | 1,800 | 40% | 720 | 144 | 576 |
| S06 | Ngozi Adeyemi | 1,800 | 30% | 540 | 243 | 297 |
| S07 | Stuart Lindqvist | 1,800 | 60% | 1,080 | 378 | 702 |
| S08 | Hannah Brightmore | 1,800 | 60% | 1,080 | 324 | 756 |
| S09 | Dr Jonas Weil | 1,800 | 60% | 1,080 | 432 | 648 |
| **Total** | | 16,200 | | **8,280** | **3,168** | **5,112** |

The Project 1 column is the hours coded to RW-P1 and the Project 2 column the hours coded to RW-P2. Section 7 has the timesheet extract for one quarter.

### 6.3 Externally provided workers

Calderfield Talent Solutions Ltd, an unconnected staffing agency, supplied two contract machine learning engineers under a contract for services, and the company directed and controlled their work. Invoiced charges for the period totalled £24,769. Under the EPW rules, the qualifying amount is 65% of the payments for the workers' services, which is £16,100. The workers were engaged on the plan representation and the forecasting experiments. Section 7 gives the invoice references.

### 6.4 Contracted-out R&D

Two pieces of R&D were contracted out to unconnected UK organisations. In each case the company decided what work was done and holds the resulting rights. One was a distributed-systems research group at a UK university, which reviewed the merge-rule convergence argument, ran model checks and invoiced in two stages. The other was an independent functional-safety consultancy, which reviewed the vendor-adapter design and the latency evidence for Project 2. Total invoiced was £48,308, and the qualifying amount is £31,400 (65%).

### 6.5 Consumables, software and data and cloud computing

**Consumables (£3,800).** Batteries and charging modules for the loan robots, replacement wheels, shelving trial parts, and a batch of protective cases and cabling for the ruggedised tablets used in field trials. All were used up in the robotics test bay and the vehicle trials.

**Software (£13,900).** Per-seat licences for the discrete-event simulation package and the mixed-integer solver library, used directly on the two projects, plus an annual licence for a latency-analysis tool used on the rig. The licences cover the engineers named in the claim.

**Data licences and cloud computing (£37,000).** Cloud compute for simulation runs and the forecasting experiments came to £24,600. Licences for two road-network and traffic datasets used in the partition models came to £12,400. Only development and test environments are included, and production hosting for the subscription service is excluded.

### 6.6 Costs by project

Costs were split between the projects using staff time-coding and the purpose of each non-staff cost:

| Category | Project 1 | Project 2 | Total |
|---|---:|---:|---:|
| Staff costs | £157,207 | £252,935 | £410,142 |
| Externally provided workers | £6,100 | £10,000 | £16,100 |
| Contracted-out R&D | £12,000 | £19,400 | £31,400 |
| Consumables | £600 | £3,200 | £3,800 |
| Software | £3,826 | £10,074 | £13,900 |
| Data licences and cloud computing | £12,400 | £24,600 | £37,000 |
| **Total** | **£192,133** | **£320,209** | **£512,342** |

### 6.7 Total qualifying expenditure

| Category | Claimed |
|---|---:|
| Staff costs | £410,142 |
| Externally provided workers | £16,100 |
| Contracted-out R&D (subcontractors) | £31,400 |
| Consumables | £3,800 |
| Software | £13,900 |
| Data licences and cloud computing | £37,000 |
| Other | £0 |
| **Total qualifying expenditure** | **£512,342** |

### 6.8 R&D intensity and scheme

Routewell is a small, loss-making enterprise claiming under the SME scheme. For information only, the stated R&D intensity is 12.7%: qualifying expenditure of £512,342 as a share of total relevant expenditure of £4,044,000. The rate of credit for an SME on the loss-making basis is 10%, so the intensity figure has no effect on the claim.

### 6.9 Relief computation

| Step | Amount |
|---|---:|
| Total qualifying expenditure | £512,342 |
| Additional deduction (86% of qualifying expenditure) | £440,614 |
| Trading loss before R&D relief | £534,000 |
| Surrenderable loss (qualifying expenditure plus additional deduction) | £952,956 |
| Credit rate | 10% |
| **Payable R&D tax credit claimed** | **£95,296** |

The whole of the surrenderable loss, £952,956, is surrendered. That figure is below the loss left after the additional deduction (£974,614).

### 6.10 Fee

Claimwise Innovation Ltd is paid 25% of the relief obtained, and only once the credit has been received. That fee is not part of the claim.
