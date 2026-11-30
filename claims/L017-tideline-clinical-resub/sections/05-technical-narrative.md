## 5. Technical Narrative

### 5.1 Introduction

This section describes the CAIRN project, carried out from 4 November 2024 to 3 October 2025. It is organised around the baseline, the advance sought, the technological uncertainties, the work undertaken and the outcome. It is intended to be read with the additional information form in section 3 and the evidence index in section 7.

### 5.2 Background and objectives

Healthcare organisations depend on software that remains available at the point of care. In hospital environments the network connection between sites and central services can be disrupted. The company's platform helps clinicians manage triage queues and bed allocation, and in its existing form it was not able to support clinical staff safely while a site was disconnected. The company therefore set out to develop a replicated clinical-state layer that would allow each site to continue operating during disruption and to reconcile its data safely when the connection returned.

The objectives of the project were to:

- keep each hospital site able to work during network disruption;
- maintain the integrity of clinical data across sites;
- ensure that important clinical information, such as escalations of patient priority, was never lost;
- keep the volume of stored data under control over time;
- operate reliably on hospital devices and constrained networks; and
- reconcile quickly after connections returned, at the scale of the company's customer base.

### 5.3 Baseline

The company reviewed the existing knowledge and technology in the field of distributed systems at the start of the project (design note TCS-ENG-001). The review covered strongly consistent replication, convergent replication and hybrid approaches. At the start of the project no solution existed in the industry that met all of the company's requirements at the same time. Existing techniques addressed some of the requirements but did not provide a complete, resilient and safe solution for healthcare settings. The company's requirements were demanding in comparison to what was publicly available, and the combination of capabilities that the company needed was not available from existing sources or readily deducible from them by a competent professional.

### 5.4 Advance sought

The project sought to advance the state of the art by creating a robust and scalable replicated clinical-state layer. This would be a novel capability for the healthcare software industry, enabling sites to continue operating safely during disruption while maintaining data integrity. The company intended to demonstrate that the resulting design could operate at the scale required by its customers and to capture the knowledge in a form that could be reused. The advance is considered significant because it improves the resilience of clinical systems and lifts the overall level of capability in distributed systems for healthcare.

### 5.5 Technological uncertainties

The project faced a number of technological uncertainties. At the start of the project the company did not know whether it was possible to:

1. achieve high availability and strong data integrity together;
2. ensure safe behaviour at a site that was disconnected for an extended period;
3. control the growth of replicated data without compromising safety;
4. cope with unreliable time information on hospital devices; and
5. achieve acceptable reconciliation speed on constrained hospital networks.

These uncertainties were not capable of being resolved by a competent professional using standard techniques, and they required a systematic programme of experimentation. They are common to the sector rather than particular to the company.

### 5.6A Significance to the industry

The challenges addressed by the project are not unique to the company. Any provider of software to hospitals and other healthcare organisations faces the same difficulty of keeping systems available and safe when network connections are disrupted. A resilient and reusable approach is therefore of value to the wider sector. The project sought to improve overall capability in distributed systems for healthcare, as well as the company's own platform, and the knowledge gained was recorded so that it could be used again in future work. The company considers that the work represents an appreciable improvement over what was previously available and goes beyond the routine application of existing technology.

### 5.6B Why the problem was not straightforward

The company's requirements pulled in different directions. Greater availability tends to reduce the strength of the guarantees that can be given about the integrity of data, while stronger guarantees tend to reduce availability. In addition, the devices and networks found in hospitals are more variable than those in a typical data centre, with unreliable clocks, constrained links and equipment that can be restarted at any time. A competent professional would not have been able to say at the outset how these competing demands could be satisfied together, and the answer could only be established through modelling and experimentation. The project's team therefore treated each requirement as a hypothesis, designed experiments to test it, and recorded the results.

### 5.6C Project management and governance

The project was managed by the Chief Technology Officer and the Principal Engineer with support from the product, operations and finance functions. Priorities were set at a weekly technical forum. The operations function coordinated suppliers, contractors and the test environments so that experiments could be run to schedule, and the finance function monitored the budget and the cost of suppliers. Progress was tracked in Jira and reported to the board each quarter. This governance allowed the team to run a large number of experiments in a controlled and repeatable way and to decide promptly which approaches should be discarded and which should be developed further.

### 5.6 Approach and methodology

The team adopted an iterative approach. Design proposals were prepared and recorded as design notes, modelled formally using the TLA+ specification language, implemented in prototype form and tested using fault-injection techniques. Results were analysed and fed back into the next iteration. Testing combined simulated network failures with a test environment built on physical devices and cloud infrastructure. An independent academic review of the central safety argument was commissioned from a UK university laboratory. The methodology allowed the team to evaluate alternative approaches against the project's objectives and to retain only those that succeeded.

### 5.7 Work undertaken

**Phase 1: review and modelling (November to December 2024).** The team reviewed the state of the art and produced a formal model of the proposed approach. Initial analysis showed that simple approaches did not meet the objectives, and several alternatives were discarded.

**Phase 2: prototype and testing (January to February 2025).** A first prototype was built and tested under simulated disruption. Testing identified issues with the allocation of shared resources across sites, which led to a revised design. The revised design was modelled and tested again, and the results showed that the issues had been addressed. A test environment across several cloud regions was established during this phase.

**Phase 3: data growth (February to March 2025).** Testing showed that the stored data grew more quickly than was acceptable. The team evaluated several approaches to managing it and adopted the most successful, which was modelled formally and tested over an extended period.

**Phase 4: timing (April to May 2025).** Further testing explored the effect of unreliable device clocks on the integrity of clinical data. The design was revised so that the behaviour of the system did not depend on accurate timing, and was tested again.

**Phase 5: reconciliation performance (May to July 2025).** The team evaluated approaches to speeding up reconciliation over constrained networks. The most effective approach was implemented and tested at the scale of forty sites.

**Phase 6: integration and verification (July to October 2025).** The mechanisms developed in earlier phases were brought together and tested as a whole, with extended testing under random disruption. The university laboratory completed its independent review in September 2025. The project concluded in early October 2025 when the design was finalised and handed to the product team.

### 5.8 Results

The testing showed that the objectives of the project had been met. The system continued to operate during network disruption, maintained the integrity of clinical data, and did not lose important clinical information. Data growth was brought under control and reconciliation performance met the targets that the team had set. Unsuccessful approaches provided useful knowledge about the limits of existing techniques, and these were documented. The results are recorded in the test run records and design notes listed in section 7.

### 5.9 Project boundaries

The project began on 4 November 2024, when the first technological questions were formulated and work to resolve them began. It ended on 3 October 2025, when the design was finalised and handed to the product team. Activities after that date, including product integration, customer rollout and operational support, are not part of the project.

### 5.10 Supporting activities

The project was supported by a number of activities that enabled the technical work to proceed. These included coordination of the test environments and suppliers, management of the project budget and contracts, prioritisation and acceptance of the requirements, and support of the physical and virtual test estate. Staff who carried out these activities are included in the staff costs in section 6 in proportion to the time they spent supporting the project. External workers and suppliers were engaged to provide additional engineering capacity, test infrastructure and specialist tools.

### 5.11 Other activities

Other product development took place in the same period, including user interface improvements, integrations with patient administration systems and customer reporting. These activities are not part of the project.

### 5.12 Competent professional

The competent professional for the project was Dr Hannah Whitcombe, Principal Engineer, who holds a doctorate in computer science (distributed computing) and has more than ten years' experience of replicated systems. She was supported by Dr Imogen Falk, Chief Technology Officer. In their opinion, the uncertainties described above could not have been readily resolved by a competent professional working in the field using publicly available knowledge, and the project sought an advance in the field of distributed systems.

### 5.13 Evidence

The evidence for the project includes design notes, formal specifications and model-checking records, test run records, the independent academic review, the Jira project for the work and time records. An index is provided in section 7.
