## 4. Company Background

### 4.1 History and business

Alison Greaves, formerly an operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had built dispatch systems for a parcel carrier, incorporated Routewell Systems Ltd on 12 June 2017. Their aim was to offer mid-sized hauliers and warehouse operators optimisation tools that had until then been limited to the biggest national networks. The first product, a cloud route planner, came out in 2018. By the close of 2024 the firm had 41 customers across the UK, from family-run haulage businesses to a third-party logistics provider running six distribution centres.

In 2024 the company sold a subscription platform made up of three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year to 31 December 2024 came to £3,510,000, with 71% from recurring subscriptions and the rest from implementation and integration work. Before R&D relief the company recorded a trading loss of £534,000. That loss stems from keeping a large engineering team in place ahead of revenue, along with its spending on the proprietary AI capabilities covered by this claim.

### 4.2 Ownership and group structure

Ownership is split as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

Nobody owns more than 50% of the share capital or voting rights, and the investor's 24% stake falls short of the 25% level that would make it a partner enterprise. The company has no subsidiaries, sits outside any group, and has no linked or partner enterprises under the SME definition. At period end it employed 22 people, had turnover of £3,510,000 and gross assets under the SME ceiling, so it counts as a small enterprise.

### 4.3 Funding

Equity and subscription income have funded the company. An equity round of £1.8 million, led by Thornbridge Growth Partners LP, closed in March 2022. The projects in this claim received no grant money, and none of the work was subsidised. Customers took part in pilot deployments for both projects, but they did not pay for the underlying technology. The company kept the intellectual property in all the software it developed, and customers paid their usual subscription fees for production use rather than for the research.

### 4.4 Staff and organisation

On 31 December 2024 the company employed 22 staff, arranged as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

The nine engineers and scientists whose time is in the claim are:

- Tobias Hallworth, Chief Technology Officer, who determines the technical direction and reviews the architecture of both projects.
- Priya Venkataraman, Principal Engineer, who heads the design of the distributed re-optimisation engine and the orchestration layer. She serves as the competent professional for the claim.
- Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore, machine learning engineers. For Project 1, Mr Okafor and Ms Adeyemi focused chiefly on plan representation and solver tuning; for Project 2, Mr Rhys and Ms Brightmore focused chiefly on the forecasting service and robot adapters.
- Dr Elena Marchetti and Dr Jonas Weil, data scientists. Dr Marchetti developed the partition-trace models for Project 1, while Dr Weil directed the forecasting experiments for Project 2.
- Stuart Lindqvist, Senior Software Engineer, who constructed the latency test rig and the vendor adapters.

The engineering function works as one team on the end-to-end platform, and each named person's contribution spread across the platform's engineering workstreams, as section 5 describes. The other two engineers were on maintenance and customer-specific configuration, so their time is left out of the claim. Customer success, sales, finance and administrative staff are also excluded.

### 4.5 Facilities and tools

Staff work from a 310 m² office at Quayside Works, Thornbridge. The office includes a 40 m² robotics test bay with three small mobile robots lent by vendors, some shelving and a charging station. In the test bay the orchestration layer could be run against real vendor controllers before pilots began. Development uses Python, Rust and Go, a managed Kubernetes cluster for building and testing, a discrete-event simulation package from a third-party supplier, and a commercial mixed-integer solver library. Two data providers licensed the traffic and road-network datasets used in testing.

### 4.6 Engineering practice and record keeping

Engineering runs on two-week sprints, tracked in the company's issue system under project keys RW-P1 and RW-P2 for the two projects in this claim. Design reviews go into numbered design documents (the RW-DES series), test results into numbered reports (the RW-REP series), and code into a version-controlled monorepo. Each week staff fill in a timesheet that assigns time either to a project key or to a non-R&D code such as support, customer configuration or internal administration. The Finance Director checks and approves these timesheets every month. Section 7 contains an extract showing the coding for one quarter.

### 4.7 Previous R&D claims

The company claimed SME R&D relief for each of the three previous accounting periods, covering earlier generations of the route planner and the first release of the forecasting module. This claim's work builds on those modules but is separate from them. Neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Status of this document

This section has been carried over from the earlier claim and its substance is unchanged. It is part of the amended claim that Brightwater Relief Partners Ltd submitted on 4 April 2026.

### 4.9 Commercial context

Logistics firms are under pressure from narrowing delivery windows and higher wages. The company's 2023 customer survey found that 64% of customers lost route efficiency when vehicles travelled through patchy mobile coverage, and that warehouse customers running robots from more than one supplier could not manage them as one pool. In October 2023 the board decided (minutes RW-BM-031) to push the platform in these two directions, to reach a wider market and to set the platform apart from rivals. Section 5 describes the technical work that followed.
