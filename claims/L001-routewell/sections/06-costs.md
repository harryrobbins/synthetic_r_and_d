## 6. Costs and Relief Computation

### 6.1 Basis of preparation

The costs in this claim are those incurred in the accounting period 1 January 2024 to 31 December 2024 on the two projects described in section 5. All amounts are taken from the company's payroll records, its purchase ledger and its management accounts, as reconciled to the statutory accounts for the period. The company is an SME and claims under the SME scheme as a loss-making company.

### 6.2 Staff costs

Staff costs comprise gross salary, employer's Class 1 National Insurance contributions and employer pension contributions for the nine employees who worked directly on the projects. Bonuses were not paid in the period. Benefits in kind and recruitment fees are not included. The schedule is:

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

Each employee's total cost is multiplied by the proportion of the year they spent on qualifying R&D. The company contributes pension at 5% of salary for all staff.

#### Apportionment method

Staff record time weekly against Jira project keys (RW-P1 and RW-P2) and non-R&D codes. For each individual the Finance Director totalled the R&D-coded hours for the year and, for the percentage claimed, rounded to the nearest 5% where the person's year was not stable, after discussing the result with the team leader. The percentages reflect the shape of each role. The CTO's time is largely management, commercial and fundraising activity, and about 30% of his year went on architecture review and technical decisions on the two projects. The Principal Engineer, the lead of both projects, spent 80% of her time on them. The data scientists spent 70% and 60% respectively, the larger share by Dr Marchetti who worked almost wholly on the partition traces and plan models. The three ML engineers whose percentages are 30%, 40% and 30% also supported customer configuration and the existing forecasting module, and the fourth ML engineer (60%) and the senior software engineer (60%) built adapters, the rig and the Rust solver.

On an assumed 1,800 working hours per full-time employee, the hours attributed to R&D are:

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

Project 1 hours are the hours coded to RW-P1 and Project 2 hours those coded to RW-P2. The extract from the timesheets for one quarter is in section 7.

### 6.3 Externally provided workers

Two contract machine learning engineers were supplied by Calderfield Talent Solutions Ltd, an unconnected staffing agency, under a contract for services in which the company directed and controlled the work. Total invoiced charges for the period were £24,769, of which the qualifying amount is £16,100 (65% of the payments for the workers' services, restricted in accordance with the EPW rules). The workers were engaged on the plan representation and the forecasting experiments. Invoice references are in section 7.

### 6.4 Contracted-out R&D

The company contracted out two pieces of R&D to unconnected UK organisations, in each case as the decision-maker on what work was done and with the company holding the resulting rights:

- an independent distributed-systems research group at a UK university, which reviewed the merge-rule convergence argument and ran model checks, invoiced in two stages;
- an independent functional-safety consultancy, which reviewed the vendor-adapter design and the latency evidence for Project 2.

Total invoiced was £48,308, of which the qualifying amount is £31,400 (65%).

### 6.5 Consumables, software and data and cloud computing

**Consumables (£3,800).** Items consumed in the robotics test bay and the vehicle trials: batteries and charging modules for the loan robots, replacement wheels, shelving trial parts and a batch of ruggedised tablets' protective cases and cabling used in the field trials.

**Software (£13,900).** The discrete-event simulation package and the mixed-integer solver library licences used directly on the two projects, together with an annual licence for a latency-analysis tool used in the rig. The licences are held on a per-seat basis for the engineers named in the claim.

**Data licences and cloud computing (£37,000).** Cloud compute for simulation runs and the forecasting experiments (£24,600), and licences for two road-network and traffic datasets used for the partition models (£12,400). Only development and test environments are included. Production hosting of the company's subscription service is excluded.

### 6.6 Costs by project

The costs were allocated to projects according to the time-coding of staff and the purpose of each non-staff cost:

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

The company is a small enterprise and a loss-making company, and claims under the SME scheme. R&D intensity as stated for information is 12.7%, being qualifying expenditure of £512,342 as a percentage of total relevant expenditure of £4,044,000. As the company is an SME claiming on the loss-making basis, the rate of credit is 10% and the intensity figure does not alter the claim.

### 6.9 Relief computation

| Step | Amount |
|---|---:|
| Total qualifying expenditure | £512,342 |
| Additional deduction (86% of qualifying expenditure) | £440,614 |
| Trading loss before R&D relief | £534,000 |
| Surrenderable loss (qualifying expenditure plus additional deduction) | £952,956 |
| Credit rate | 10% |
| **Payable R&D tax credit claimed** | **£95,296** |

The surrenderable loss of £952,956 is lower than the loss available after the additional deduction (£974,614), and the whole of it is surrendered.

### 6.10 Fee

Claimwise Innovation Ltd's fee is 25% of the relief obtained, payable only on receipt of the credit. The fee is not included in the claim.
