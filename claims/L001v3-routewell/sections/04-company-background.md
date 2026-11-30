## 4. Company Background

### 4.1 History and business

Alison Greaves, a former operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had built dispatch systems for a parcel carrier, incorporated Routewell Systems Ltd on 12 June 2017. They wanted to put the kind of optimisation tooling that only the largest national networks had within reach of mid-sized hauliers and warehouse operators. The first product, a cloud route planner, came out in 2018. By the end of 2024 the company had 41 customers across the UK, from family-run haulage firms to a third-party logistics provider with six distribution centres.

In 2024 the company sold a subscription platform with three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year ended 31 December 2024 was £3,510,000, and 71% of it was recurring subscription revenue, with the balance coming from implementation and integration work. The company made a trading loss of £534,000 before R&D relief. That loss is down to a decision to keep a large engineering team ahead of revenue, and to the investment in the proprietary AI capabilities this claim describes.

### 4.2 Ownership and group structure

The company is owned as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

Nobody holds more than 50% of the share capital or voting rights, and at 24% the investor sits below the 25% line for a partner enterprise. Routewell has no subsidiaries, belongs to no group, and has no linked or partner enterprises under the SME definition. At period end it had 22 employees, turnover of £3,510,000 and gross assets below the SME ceiling, so it is a small enterprise.

### 4.3 Funding

Equity and subscription revenue have paid for the company's activity. A £1.8 million equity round led by Thornbridge Growth Partners LP closed in March 2022. The projects in this claim received no grant funding and were not subsidised. Customers took part in pilot deployments for both projects but did not commission the underlying technology. The company keeps the intellectual property in all the software it developed, and customers paid ordinary subscription fees for production use, not for the research.

### 4.4 Staff and organisation

At 31 December 2024 the company had 22 staff, organised as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

Nine engineers and scientists have their time included in the claim. Tobias Hallworth, the Chief Technology Officer, sets the technical direction and reviews the architecture of both projects. Priya Venkataraman, Principal Engineer, leads the design of the distributed re-optimisation engine and the orchestration layer, and is the competent professional for the claim. Four machine learning engineers also worked on the projects: Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore. Mr Okafor and Ms Adeyemi concentrated on plan representation and solver tuning for Project 1, while Mr Rhys and Ms Brightmore worked on the forecasting service and robot adapters for Project 2. Two data scientists, Dr Elena Marchetti and Dr Jonas Weil, complete the list. Dr Marchetti built the partition-trace models for Project 1 and Dr Weil led the forecasting experiments for Project 2. Stuart Lindqvist, Senior Software Engineer, built the latency test rig and the vendor adapters.

The other two engineers worked on maintenance and customer-specific configuration, so their time is left out of the claim, as are the customer success, sales, finance and administrative staff.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge. Within it is a 40 m² robotics test bay holding three small mobile robots on loan from vendors, plus shelving and a charging station. Because of the test bay, the orchestration layer could be run against real vendor controllers before any pilot. Development uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package licensed from a third-party supplier, and a commercial mixed-integer solver library. Two data providers licensed the traffic and road-network datasets used in testing.

### 4.6 Engineering practice and record keeping

Engineering runs in two-week sprints tracked in the company's issue system. The two projects in this claim use the project keys RW-P1 and RW-P2. Design reviews are written up as numbered design documents (RW-DES series), test results as numbered reports (RW-REP series), and code sits in a version-controlled monorepo. Every week staff complete timesheets that assign their time either to a project key or to a non-R&D code such as support, customer configuration or internal administration. Each month the Finance Director reviews and approves those timesheets. Section 7 contains the extract for one quarter.

### 4.7 Previous R&D claims

The company has claimed SME R&D relief for the three previous accounting periods. Those claims concerned earlier generations of the route planner and the first release of the forecasting module. This claim's work builds on those modules without duplicating them: neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Commercial context

Logistics operators are dealing with tighter delivery windows and rising labour costs. The company's 2023 customer survey found that 64% of customers lost route efficiency when vehicles drove through areas of poor mobile coverage. It also found that warehouse customers running robots from more than one supplier could not treat them as a single pool. In October 2023 the board resolved to develop the platform in these two directions, to widen the market and to differentiate from competitors (minutes RW-BM-031). Section 5 describes the technical work that followed.
