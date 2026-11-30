## 5. Technical Narrative

### 5.1 Introduction

This section describes the CAIRN project, which ran from 4 November 2024 to 3 October 2025. It follows the structure of the baseline, the advance sought, the technological uncertainties, the work undertaken and the outcome. It should be read alongside the additional information form in section 3 and the evidence index in section 7.

### 5.2 Background and objectives

Healthcare organisations rely on software that stays available at the point of care. In hospitals, the connection between individual sites and central services can be interrupted. The company's platform helps clinicians manage triage queues and bed allocation, but in its existing form it could not support clinical staff safely while a site was disconnected. The company therefore set out to build a replicated clinical-state layer that would let each site keep operating during disruption and reconcile its data safely once the connection returned.

The project's objectives were to:

- keep each hospital site able to work during network disruption;
- maintain the integrity of clinical data across sites;
- ensure that important clinical information, such as escalations of patient priority, was never lost;
- keep the volume of stored data under control over time;
- operate reliably on hospital devices and constrained networks; and
- reconcile quickly after connections returned, at the scale of the company's customer base.

### 5.3 Baseline

At the start of the project the company reviewed the existing knowledge and technology in distributed systems (design note TCS-ENG-001). The review covered strongly consistent replication, convergent replication and hybrid approaches. It found that no solution existed in the industry that met all of the company's requirements at once. Existing techniques met some of the requirements but did not provide a complete, resilient and safe solution for healthcare settings. The company's requirements were demanding compared with what was publicly available, and the combination it needed was neither available from existing sources nor readily deducible from them by a competent professional.

### 5.4 Advance sought

The project aimed to move the state of the art forward by creating a robust and scalable replicated clinical-state layer. This would be a new capability for the healthcare software industry, allowing sites to keep operating safely through disruption while preserving data integrity. The company intended to show that the resulting design could work at the scale its customers required, and to record the knowledge in a form that could be reused. The advance is regarded as significant because it makes clinical systems more resilient and raises the general level of capability in distributed systems for healthcare.

### 5.5 Technological uncertainties

The project faced a number of technological uncertainties. At the outset, the company did not know whether it was possible to:

1. achieve high availability and strong data integrity together;
2. ensure safe behaviour at a site that was disconnected for an extended period;
3. control the growth of replicated data without compromising safety;
4. cope with unreliable time information on hospital devices; and
5. achieve acceptable reconciliation speed on constrained hospital networks.

A competent professional could not have resolved these uncertainties using standard techniques, and they called for a systematic programme of experimentation. They are common to the sector rather than peculiar to the company.

### 5.6A Significance to the industry

The problems the project tackled are not unique to the company. Any supplier of software to hospitals and other healthcare organisations faces the same difficulty of keeping systems available and safe when network connections are disrupted. A resilient and reusable approach is therefore valuable to the wider sector. The project set out to improve capability in distributed systems for healthcare as a whole, as well as the company's own platform, and the knowledge gained was recorded so it could be drawn on in future work. The company considers the work an appreciable improvement on what was previously available, and one that goes beyond the routine application of existing technology.

### 5.6B Why the problem was not straightforward

The company's requirements pulled in different directions. Greater availability tends to weaken the guarantees that can be given about data integrity, and stronger guarantees tend to reduce availability. Hospital devices and networks, moreover, vary more than those in a typical data centre, with unreliable clocks, constrained links and equipment that can be restarted at any moment. A competent professional would not have been able to say at the outset how these competing demands could be met together, and the answer could only be established through modelling and experimentation. The team therefore treated each requirement as a hypothesis, designed experiments to test it and recorded the results.

### 5.6C Project management and governance

The Chief Technology Officer and the Principal Engineer managed the project, with support from the product, operations and finance functions. Priorities were set at a weekly technical forum. The operations function coordinated suppliers, contractors and test environments so that experiments could run to schedule, and the finance function tracked the budget and supplier costs. Progress was logged in Jira and reported to the board each quarter. This governance let the team run a large number of experiments in a controlled and repeatable way, and decide quickly which approaches to drop and which to develop further.

### 5.6 Approach and methodology

The team worked iteratively. Design proposals were written up as design notes, modelled formally in the TLA+ specification language, built as prototypes and tested with fault-injection techniques. The results were analysed and fed into the next iteration. Testing combined simulated network failures with a test environment built from physical devices and cloud infrastructure. An independent academic review of the central safety argument was commissioned from a UK university laboratory. The method let the team weigh alternative approaches against the project's objectives and keep only those that worked.

### 5.7 Work undertaken

**Phase 1: review and modelling (November to December 2024).** The team reviewed the state of the art and produced a formal model of the proposed approach. Early analysis showed that simple approaches would not meet the objectives, so several alternatives were discarded.

**Phase 2: prototype and testing (January to February 2025).** A first prototype was built and tested under simulated disruption. Testing exposed problems with how shared resources were allocated across sites, which led to a revised design. The revised design was modelled and tested again, and the results showed the problems had been dealt with. A test environment spanning several cloud regions was set up during this phase.

**Phase 3: data growth (February to March 2025).** Testing showed that stored data grew faster than was acceptable. The team weighed several ways of managing it, adopted the most successful, modelled it formally and tested it over an extended period.

**Phase 4: timing (April to May 2025).** Further testing looked at how unreliable device clocks affected the integrity of clinical data. The design was changed so that the system's behaviour no longer depended on accurate timing, and it was tested again.

**Phase 5: reconciliation performance (May to July 2025).** The team assessed ways of speeding up reconciliation over constrained networks. The most effective one was implemented and tested at the scale of forty sites.

**Phase 6: integration and verification (July to October 2025).** The mechanisms developed in the earlier phases were combined and tested as a whole, with extended testing under random disruption. The university laboratory completed its independent review in September 2025. The project closed in early October 2025, when the design was finalised and handed to the product team.

### 5.8 Results

The testing showed that the project's objectives had been met. The system kept working through network disruption, kept clinical data intact and did not lose important clinical information. Data growth was brought under control, and reconciliation performance met the targets the team had set. Unsuccessful approaches shed useful light on the limits of existing techniques, and these were documented. The results are recorded in the test run records and design notes listed in section 7.

### 5.9 Project boundaries

The project began on 4 November 2024, when the first technological questions were framed and work on them started. It ended on 3 October 2025, when the design was finalised and handed to the product team. Activities after that date, including product integration, customer rollout and operational support, do not form part of the project.

### 5.10 Supporting activities

A number of supporting activities enabled the technical work to go ahead. These covered coordinating the test environments and suppliers, managing the project budget and contracts, prioritising and accepting requirements, and supporting the physical and virtual test estate. The staff who carried out these activities are included in the staff costs in section 6, in proportion to the time they spent supporting the project. External workers and suppliers were brought in to add engineering capacity, test infrastructure and specialist tools.

### 5.11 Other activities

Other product development happened in the same period, covering user interface improvements, integrations with patient administration systems and customer reporting. None of these activities forms part of the project.

### 5.12 Competent professional

The competent professional for the project was Dr Hannah Whitcombe, Principal Engineer, who holds a doctorate in computer science (distributed computing) and has over ten years' experience of replicated systems. She was supported by Dr Imogen Falk, Chief Technology Officer. In their opinion, the uncertainties described above could not have been readily resolved by a competent professional working in the field with publicly available knowledge, and the project sought an advance in distributed systems.

### 5.13 Evidence

The evidence for the project comprises design notes, formal specifications and model-checking records, test run records, the independent academic review, the Jira project for the work and the time records. An index appears in section 7.
