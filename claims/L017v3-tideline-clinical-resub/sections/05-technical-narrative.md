## 5. Technical Narrative

### 5.1 Introduction

This section covers the CAIRN project, which ran from 4 November 2024 to 3 October 2025. It is arranged around the baseline, the advance sought, the technological uncertainties, the work undertaken and the outcome. Read it together with the additional information form in section 3 and the evidence index in section 7.

### 5.2 Background and objectives

Software that stays available at the point of care matters a great deal in healthcare. In hospitals, the link between a site and central services can be disrupted. The company's platform helps clinicians manage triage queues and bed allocation, but in its existing form it could not support clinical staff safely while a site was cut off. The company therefore set out to build a replicated clinical-state layer that would let each site keep working through disruption and reconcile its data safely when the connection came back. The project aimed to keep each site working during disruption, maintain clinical data integrity across sites, make sure important clinical information such as escalations of patient priority was never lost, keep stored data under control over time, run reliably on hospital devices and constrained networks, and reconcile quickly once connections returned at the scale of the company's customer base.

### 5.3 Baseline

At the start of the project, the company reviewed the existing knowledge and technology in distributed systems (design note TCS-ENG-001). The review covered strongly consistent replication, convergent replication and hybrid approaches. No solution in the industry met all of the company's requirements at the same time. Existing techniques satisfied some of them but offered no complete, resilient and safe solution for healthcare settings. The company's requirements were more demanding than anything publicly available, and the combination it needed was neither on offer from existing sources nor something a competent professional could readily work out from them.

### 5.4 Advance sought

The project set out to move the state of the art forward by building a robust and scalable replicated clinical-state layer. It would be a novel capability for the healthcare software industry, letting sites keep operating safely through disruption while preserving data integrity. The company wanted to show that the design could work at the scale its customers required, and to capture the knowledge in a form that others could reuse. The advance matters because it improves the resilience of clinical systems and raises the level of capability in distributed systems for healthcare overall.

### 5.5 Technological uncertainties

The project faced a number of technological uncertainties. When it started, the company did not know whether it was possible to achieve high availability and strong data integrity together, to ensure safe behaviour at a site disconnected for an extended period, to control the growth of replicated data without compromising safety, to cope with unreliable time information on hospital devices, or to achieve acceptable reconciliation speed on constrained hospital networks.

These uncertainties could not be resolved by a competent professional using standard techniques, and they called for a systematic programme of experimentation. They are common to the sector rather than particular to the company.

### 5.6A Significance to the industry

The challenges the project addressed are not unique to the company. Every provider of software to hospitals and other healthcare organisations has the same difficulty in keeping systems available and safe when network connections are disrupted, so a resilient and reusable approach is of value to the wider sector. The project sought to improve capability in distributed systems for healthcare generally, as well as on the company's own platform, and the knowledge gained was recorded for use in future work. The company considers the work an appreciable improvement on what was previously available, going beyond the routine application of existing technology.

### 5.6B Why the problem was not straightforward

The company's requirements pulled against each other. Greater availability tends to weaken the guarantees that can be given about data integrity, while stronger guarantees tend to reduce availability. Hospital devices and networks are also more variable than those in a typical data centre: their clocks are unreliable, their links are constrained, and equipment can be restarted at any time. A competent professional could not have said at the outset how these competing demands could be met together. The answer could only be established through modelling and experimentation, so the team treated each requirement as a hypothesis, designed experiments to test it and recorded the results.

### 5.6C Project management and governance

The Chief Technology Officer and the Principal Engineer managed the project, supported by the product, operations and finance functions. A weekly technical forum set priorities. The operations function coordinated suppliers, contractors and test environments so that experiments ran to schedule, while the finance function monitored the budget and supplier costs. Progress was tracked in Jira and reported to the board every quarter. Thanks to this governance, the team could run a large number of experiments in a controlled and repeatable way and decide promptly which approaches to discard and which to develop further.

### 5.6 Approach and methodology

The team worked iteratively. Each design proposal was recorded as a design note, modelled formally using the TLA+ specification language, implemented as a prototype and tested with fault-injection techniques, and the results fed into the next iteration. Testing combined simulated network failures with a test environment made up of physical devices and cloud infrastructure. A UK university laboratory was commissioned to carry out an independent academic review of the central safety argument. This approach let the team compare alternatives against the project's objectives and keep only the ones that succeeded.

### 5.7 Work undertaken

**Phase 1: review and modelling (November to December 2024).** The team reviewed the state of the art and built a formal model of the proposed approach. Early analysis showed that simple approaches would not meet the objectives, and several alternatives were dropped.

**Phase 2: prototype and testing (January to February 2025).** A first prototype was built and tested under simulated disruption. The testing revealed problems in how shared resources were allocated across sites, which prompted a revised design. That design was modelled and tested again, and the results showed the problems had been addressed. A test environment across several cloud regions was set up in this phase.

**Phase 3: data growth (February to March 2025).** Testing showed that stored data was growing faster than was acceptable. The team evaluated several ways of managing it, adopted the most successful one, modelled it formally and tested it over an extended period.

**Phase 4: timing (April to May 2025).** Further testing examined how unreliable device clocks affected the integrity of clinical data. The design was revised so that the system no longer depended on accurate timing, and it was tested again.

**Phase 5: reconciliation performance (May to July 2025).** The team assessed approaches to speeding up reconciliation over constrained networks. The most effective approach was implemented and tested at the scale of forty sites.

**Phase 6: integration and verification (July to October 2025).** The mechanisms built in earlier phases were brought together and tested as a whole, with extended testing under random disruption. The university laboratory finished its independent review in September 2025. The project concluded in early October 2025, when the design was finalised and handed to the product team.

### 5.8 Results

The testing showed that the project had met its objectives. The system kept operating through network disruption, maintained the integrity of clinical data and did not lose important clinical information. Data growth was brought under control, and reconciliation performance met the targets the team had set. Unsuccessful approaches gave useful knowledge of the limits of existing techniques, and these were documented. The results appear in the test run records and design notes listed in section 7.

### 5.9 Project boundaries

The project began on 4 November 2024, when the first technological questions were formulated and work to resolve them started. It ended on 3 October 2025, when the design was finalised and handed to the product team. Later activities, including product integration, customer rollout and operational support, are not part of the project.

### 5.10 Supporting activities

Several supporting activities enabled the technical work to proceed: coordinating the test environments and suppliers, managing the project budget and contracts, prioritising and accepting requirements, and supporting the physical and virtual test estate. The staff who carried these out are included in the staff costs in section 6 in proportion to the time they spent on the project. External workers and suppliers were engaged to add engineering capacity, test infrastructure and specialist tools.

### 5.11 Other activities

Other product development took place in the same period, including user interface improvements, integrations with patient administration systems and customer reporting. None of these activities is part of the project.

### 5.12 Competent professional

The competent professional for the project was Dr Hannah Whitcombe, Principal Engineer, who holds a doctorate in computer science (distributed computing) and has more than ten years' experience of replicated systems. Dr Imogen Falk, Chief Technology Officer, supported her. In their view, a competent professional working in the field with publicly available knowledge could not have readily resolved the uncertainties described above, and the project sought an advance in distributed systems.

### 5.13 Evidence

The evidence comprises design notes, formal specifications and model-checking records, test run records, the independent academic review, the Jira project for the work and the time records. Section 7 contains an index.
