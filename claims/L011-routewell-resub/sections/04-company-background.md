## 4. Company Background

### 4.1 History and business

Routewell Systems Ltd was incorporated on 12 June 2017 by Alison Greaves, a former operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had previously built dispatch systems for a parcel carrier. The company set out to give mid-sized hauliers and warehouse operators the kind of optimisation tooling previously available only to the largest national networks. Its first product, a cloud route planner, was released in 2018. By the end of 2024 the company served 41 customers across the UK, ranging from family-run haulage firms to a third-party logistics provider operating six distribution centres.

The company's commercial offer in 2024 was a subscription platform in three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year ended 31 December 2024 was £3,510,000, of which 71% was recurring subscription revenue and the remainder implementation and integration services. The company made a trading loss of £534,000 before R&D relief. The loss reflects the company's decision to maintain a large engineering team ahead of revenue and its investment in the proprietary AI capabilities described in this claim.

### 4.2 Ownership and group structure

The company is owned as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

No shareholder holds more than 50% of the share capital or voting rights, and the investor's holding of 24% is below the 25% threshold for a partner enterprise. The company has no subsidiaries and is not part of a group. It has no linked or partner enterprises for the purposes of the SME definition. At the end of the period the company employed 22 people, had turnover of £3,510,000 and gross assets below the SME ceiling, and it qualifies as a small enterprise.

### 4.3 Funding

The company has been funded by equity and by subscription revenue. A £1.8 million equity round, led by Thornbridge Growth Partners LP, closed in March 2022. No grant funding was received for the projects in this claim and no part of the work was subsidised. Customers contributed to pilot deployments in both projects but did not commission the underlying technology: the company retained the intellectual property in all software developed, and customers paid ordinary subscription fees for production use, not for the research.

### 4.4 Staff and organisation

At 31 December 2024 the company had 22 staff, organised as follows:

| Function | Headcount |
|---|---:|
| Executive and finance | 3 |
| Engineering (including CTO) | 11 |
| Customer success and implementation | 5 |
| Sales and marketing | 3 |

The nine engineers and scientists whose time is included in the claim are:

- Tobias Hallworth, Chief Technology Officer, who sets the technical direction and reviews the architecture of both projects.
- Priya Venkataraman, Principal Engineer, who leads the design of the distributed re-optimisation engine and the orchestration layer. She is the competent professional for the claim.
- Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore, machine learning engineers. Mr Okafor and Ms Adeyemi worked mainly on the plan-representation and solver tuning for Project 1; Mr Rhys and Ms Brightmore on the forecasting service and robot adapters for Project 2.
- Dr Elena Marchetti and Dr Jonas Weil, data scientists. Dr Marchetti built the partition-trace models for Project 1 and Dr Weil led the forecasting experiments for Project 2.
- Stuart Lindqvist, Senior Software Engineer, who built the latency test rig and the vendor adapters.

The engineering function operates as a single team on the company's end-to-end platform, and the contribution of each named individual extended across the platform's engineering workstreams as described in section 5. The remaining two engineers worked on the company's maintenance and customer-specific configuration and their time is not included in the claim. Customer success, sales, finance and administrative staff are excluded.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge, which includes a robotics test bay of 40 m² equipped with three small mobile robots on loan from vendors, a section of shelving and a charging station. The test bay allowed the company to exercise the orchestration layer against real vendor controllers before pilots. Development work uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package licensed from a third-party supplier, and a commercial mixed-integer solver library. Datasets for traffic and road-network testing were licensed from two data providers.

### 4.6 Engineering practice and record keeping

Engineering work is planned in two-week sprints tracked in the company's issue system, with project keys RW-P1 and RW-P2 used for the two projects in this claim. Design reviews are recorded in numbered design documents (RW-DES series), test results in numbered reports (RW-REP series) and code in a version-controlled monorepo. Staff complete weekly timesheets, which allocate time to project keys or to non-R&D codes such as support, customer configuration and internal administration. The Finance Director reviews and approves timesheets monthly. The extract in section 7 shows the coding for one quarter.

### 4.7 Previous R&D claims

The company has claimed SME R&D relief for the three previous accounting periods. Those claims related to the earlier generations of the route planner and the first release of the forecasting module. The work in this claim builds on those modules but is distinct from them: neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Status of this document

This section is carried forward from the earlier claim and is unchanged in substance. It forms part of the amended claim submitted by Brightwater Relief Partners Ltd on 4 April 2026.

### 4.9 Commercial context

Logistics operators face tightening delivery windows and rising labour costs. In its 2023 customer survey the company found that 64% of customers lost route efficiency when vehicles drove through areas of poor mobile coverage, and that warehouse customers with robots from more than one supplier were unable to run them as a single pool. The company's board resolved in October 2023 (minutes RW-BM-031) to develop its platform in these two directions, to widen the market it could serve and to differentiate the platform from competitors. The technical work that followed is described in section 5.
