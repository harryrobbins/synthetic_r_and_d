## 4. Company Background

### 4.1 History and business

Alison Greaves, a former operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had built dispatch systems for a parcel carrier, set up Routewell Systems Ltd on 12 June 2017. They wanted to put optimisation tools that only the largest national networks had within reach of mid-sized hauliers and warehouse operators. A cloud route planner, the first product, was released in 2018, and by the end of 2024 the company had 41 UK customers, from family haulage firms to a third-party logistics provider running six distribution centres.

The 2024 offer was a subscription platform with three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover in the year to 31 December 2024 was £3,510,000, of which 71% was recurring subscription revenue and the rest came from implementation and integration services. The company made a trading loss of £534,000 before R&D relief. That loss reflects a deliberate choice to keep a large engineering team ahead of revenue, and its investment in the proprietary AI capabilities covered by this claim.

### 4.2 Ownership and group structure

Ownership is as set out below:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

No shareholder has more than 50% of the share capital or voting rights. The investor's 24% holding sits below the 25% threshold for a partner enterprise, and the company has no subsidiaries, is not part of a group and has no linked or partner enterprises for SME purposes. At the end of the period it employed 22 people, had turnover of £3,510,000 and gross assets below the SME ceiling, so it is a small enterprise.

### 4.3 Funding

Equity and subscription revenue have paid for the company's work. A £1.8 million equity round led by Thornbridge Growth Partners LP closed in March 2022. The projects in this claim received no grant funding and were not subsidised in any way. Customers helped to pilot both projects but did not commission the underlying technology. The company kept the intellectual property in all software it developed, and customers paid normal subscription fees for production use, not for the research.

### 4.4 Staff and organisation

At 31 December 2024 the company had 22 staff, distributed as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

The nine engineers and scientists whose time is in the claim are Tobias Hallworth, Chief Technology Officer, who sets the technical direction and reviews the architecture of both projects; Priya Venkataraman, Principal Engineer, who leads the design of the distributed re-optimisation engine and the orchestration layer and is the competent professional for the claim; Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore, machine learning engineers, of whom Mr Okafor and Ms Adeyemi mainly worked on plan representation and solver tuning for Project 1 and Mr Rhys and Ms Brightmore on the forecasting service and robot adapters for Project 2; Dr Elena Marchetti and Dr Jonas Weil, data scientists, where Dr Marchetti built the partition-trace models for Project 1 and Dr Weil led the forecasting experiments for Project 2; and Stuart Lindqvist, Senior Software Engineer, who built the latency test rig and the vendor adapters.

The engineering function works as one team on the end-to-end platform, so each named person's contribution spread across the workstreams described in section 5. The other two engineers worked on maintenance and customer-specific configuration, and their time is not in the claim. Customer success, sales, finance and administrative staff are excluded too.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge. Within it, a 40 m² robotics test bay holds three small mobile robots on loan from vendors, along with shelving and a charging station. The test bay let the company run the orchestration layer against real vendor controllers before each pilot. Development uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package from a third-party supplier, and a commercial mixed-integer solver library, and traffic and road-network datasets come from two data providers.

### 4.6 Engineering practice and record keeping

Engineers plan their work in two-week sprints, logged in the issue system under project keys RW-P1 and RW-P2. Design reviews are numbered RW-DES documents, test results are numbered RW-REP reports, and code sits in a version-controlled monorepo. Each week, staff record their time on timesheets that assign hours either to a project key or to non-R&D codes such as support, customer configuration and internal administration. The Finance Director approves the timesheets monthly, and section 7 shows the coding for one quarter.

### 4.7 Previous R&D claims

Three earlier accounting periods carried SME R&D claims, covering earlier generations of the route planner and the first release of the forecasting module. The present work builds on those modules but is distinct: neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Status of this document

This section comes from the earlier claim and its substance is unchanged. It forms part of the amended claim that Brightwater Relief Partners Ltd submitted on 4 April 2026.

### 4.9 Commercial context

Logistics operators face narrowing delivery windows and rising labour costs. The company's 2023 customer survey found that 64% of customers lost route efficiency when vehicles drove through areas with poor mobile coverage, and that warehouse customers with robots from more than one supplier could not run them as one pool. In October 2023 the board resolved (minutes RW-BM-031) to develop the platform along these two lines, to widen its market and to set it apart from competitors. Section 5 describes the technical work that followed.
