## 4. Company Background

### 4.1 History and business

Routewell Systems Ltd was set up on 12 June 2017 by Alison Greaves, formerly an operations manager at a regional haulage group, and Tobias Hallworth, a software architect who had previously built dispatch systems for a parcel carrier. The aim was to give mid-sized hauliers and warehouse operators optimisation tooling that had until then been limited to the largest national networks. The first product, a cloud route planner, launched in 2018. By the end of 2024 the company served 41 customers across the UK, ranging from family-run haulage firms to a third-party logistics provider operating six distribution centres.

The company's commercial offer in 2024 was a subscription platform in three modules: route optimisation, demand forecasting and warehouse robotics control. Turnover for the year ended 31 December 2024 was £3,510,000. Of that, 71% was recurring subscription revenue and the rest came from implementation and integration services. Before R&D relief the company made a trading loss of £534,000. The loss reflects the decision to keep a large engineering team in place ahead of revenue, and the investment in the proprietary AI capabilities covered by this claim.

### 4.2 Ownership and group structure

The company is owned as follows:

| Shareholder | Holding |
|---|---|
| Alison Greaves | 40% |
| Tobias Hallworth | 27% |
| Employee option pool (exercised and unexercised) | 9% |
| Thornbridge Growth Partners LP (venture investor) | 24% |

No shareholder holds more than 50% of the share capital or voting rights, and the investor's 24% holding is below the 25% threshold for a partner enterprise. The company has no subsidiaries and is not part of a group. It has no linked or partner enterprises for the purposes of the SME definition. At the end of the period it employed 22 people, had turnover of £3,510,000 and gross assets below the SME ceiling, so it qualifies as a small enterprise.

### 4.3 Funding

The company has been financed by equity and by subscription revenue. A £1.8 million equity round, led by Thornbridge Growth Partners LP, closed in March 2022. No grant funding was received for the projects in this claim, and no part of the work was subsidised. Customers contributed to pilot deployments in both projects but did not commission the underlying technology. The company retained the intellectual property in all the software developed. Customers paid ordinary subscription fees for production use, not for the research.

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
- Daniel Okafor, Callum Rhys, Ngozi Adeyemi and Hannah Brightmore, machine learning engineers. Mr Okafor and Ms Adeyemi worked mainly on plan representation and solver tuning for Project 1, while Mr Rhys and Ms Brightmore worked on the forecasting service and robot adapters for Project 2.
- Dr Elena Marchetti and Dr Jonas Weil, data scientists. Dr Marchetti built the partition-trace models for Project 1, and Dr Weil led the forecasting experiments for Project 2.
- Stuart Lindqvist, Senior Software Engineer, who built the latency test rig and the vendor adapters.

The remaining two engineers worked on maintenance and customer-specific configuration, and their time is not included in the claim. Customer success, sales, finance and administrative staff are also excluded.

### 4.5 Facilities and tools

The company works from a 310 m² office at Quayside Works, Thornbridge. The office includes a 40 m² robotics test bay with three small mobile robots on loan from vendors, along with a section of shelving and a charging station. The test bay allowed the orchestration layer to be exercised against real vendor controllers before pilots. Development work uses Python, Rust and Go, a managed Kubernetes cluster for build and test, a discrete-event simulation package licensed from a third-party supplier, and a commercial mixed-integer solver library. Traffic and road-network datasets for testing were licensed from two data providers.

### 4.6 Engineering practice and record keeping

Engineering work is planned in two-week sprints tracked in the company's issue system, with project keys RW-P1 and RW-P2 used for the two projects in this claim. Design reviews are recorded in numbered design documents (RW-DES series), test results in numbered reports (RW-REP series), and code in a version-controlled monorepo. Staff complete weekly timesheets, which allocate time either to project keys or to non-R&D codes such as support, customer configuration and internal administration. The Finance Director reviews and approves timesheets monthly. The extract in section 7 shows the coding for one quarter.

### 4.7 Previous R&D claims

The company has claimed SME R&D relief for the three previous accounting periods. Those claims related to earlier generations of the route planner and to the first release of the forecasting module. The work in this claim builds on those modules but is distinct from them. Neither the distributed re-optimisation mechanism nor the robot orchestration layer existed before January 2024.

### 4.8 Commercial context

Logistics operators face tightening delivery windows and rising labour costs. In its 2023 customer survey the company found that 64% of customers lost route efficiency when vehicles drove through areas of poor mobile coverage, and that warehouse customers with robots from more than one supplier could not run them as a single pool. In October 2023 the board resolved (minutes RW-BM-031) to develop the platform in these two directions, to widen the market it could serve and to set the platform apart from competitors. The technical work that followed is described in section 5.
