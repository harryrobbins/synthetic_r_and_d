> SYNTHETIC TEST DATA – FICTIONAL COMPANY – PREPARED FOR HMRC HACKATHON – NOT A REAL TAX CLAIM

## 1. Cover Sheet and Claim Summary

**Claimant:** Tolvane Systems Ltd
**Company number:** ZZ562799
**Corporation tax UTR:** 9999988457
**Registered office:** Unit 4, Marlowe Court, Estbridge Business Quarter, Estbridge ZZ31 4TR
**Accounting period:** 1 January 2024 to 31 December 2024
**Relief scheme:** SME research and development relief (profit-making company)
**Company status:** Medium-sized enterprise, 137 employees at period end, not part of a group
**Agent:** Kittering R&D Advisory Ltd (partner responsible: Philippa Strand CTA)
**Senior officer:** Marguerite Dunnock, Finance Director
**Date of this claim pack:** 23 September 2025

### Claim at a glance

| Item | Figure |
|---|---|
| Total qualifying expenditure (as claimed) | £1,564,736 |
| R&D intensity (as stated) | 11.7% |
| Turnover | £12,620,000 |
| Trading profit before R&D relief | £302,000 |
| Additional deduction rate | 86% |
| Additional deduction | £1,345,673 |
| Net benefit | £336,418 |

### Project claimed

The company carried out one research and development project in the period, classified under the field of **information security**: *Project CONCORD, a privacy-preserving protocol for cross-carrier load consolidation*. The project sought to enable competing road haulage carriers to compute a joint consolidation plan over their combined shipment books without any carrier, the platform operator or any third party learning the shipments, rates or customer locations of another carrier. Its resolution required advances in secure multi-party computation, oblivious data access in trusted execution environments and the quantification of residual leakage, none of which was achievable by applying published techniques at the scale and latency the logistics setting demands.

### Contents of this pack

1. Cover sheet and claim summary
2. Claim notification
3. Additional Information Form (AIF)
4. Company background
5. Technical narrative
6. Costs methodology and schedules
7. Appendices: competent professional, evidence index, timesheet extract, supplier list and declaration

### Basis of preparation

The claim has been prepared by Kittering R&D Advisory Ltd from the company's project records, work-management exports, benchmark reports and interviews with the technical leads, and is made in accordance with the DSIT Guidelines on the meaning of research and development for tax purposes. All figures are drawn from the schedules in section 6.

---

## 2. Claim Notification

A claim notification form was **not required** for this accounting period.

The requirement to notify HMRC in advance applies to companies that have not claimed R&D relief in any of the three accounting periods immediately preceding the period of the claim, and to companies whose previous claims fall outside that window. Tolvane Systems Ltd is not a first-time claimant. The company claimed relief for the accounting periods ended 31 December 2022 and 31 December 2023, and those claims were submitted within the previous three years. The company therefore falls outside the notification requirement for the period 1 January 2024 to 31 December 2024.

| Item | Detail |
|---|---|
| Company | Tolvane Systems Ltd (ZZ562799) |
| Period of claim | 1 January 2024 to 31 December 2024 |
| Most recent previous claim | Accounting period ended 31 December 2023, submitted 18 September 2024 |
| Earlier claim | Accounting period ended 31 December 2022, submitted 29 June 2023 |
| Notification required | No |
| Claim filed | 23 September 2025, within the period permitted for a company tax return amendment |

The company's agent, Kittering R&D Advisory Ltd, has confirmed the position against the company's claim history held in its client file. The claim is made through the company's corporation tax return for the period with the Additional Information Form reproduced in section 3.

---

## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Tolvane Systems Ltd |
| Company number | ZZ562799 |
| Corporation tax UTR | 9999988457 |
| Registered office | Unit 4, Marlowe Court, Estbridge Business Quarter, Estbridge ZZ31 4TR |
| Date of incorporation | 9 June 2011 |
| Accounting period | 1 January 2024 to 31 December 2024 |
| VAT registration | GB 999 562 799 |
| PAYE reference | 999/ZZ56279 |
| SIC code | 62090 (other information technology service activities) |
| Bank sort code and account for refunds | 00-00-56, account ending 2799 |
| Scheme claimed | SME research and development relief (profit-making company) |
| Staff headcount at period end | 137 |
| Claim notification | Not required (claim made within the previous three years) |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Hollis Treadgold |
| Role | Finance Manager |
| Telephone | 01632 960 562 |
| Email | finance@tolvane-systems.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Kittering R&D Advisory Ltd |
| Responsible partner | Philippa Strand CTA |
| Agent reference | KRD/TLV/2025-01 |
| Telephone | 01632 960 877 |
| Fee basis | Contingent, 10% of relief obtained |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Marguerite Dunnock |
| Position | Finance Director and board member |
| Responsibility | Senior officer for this claim, with oversight of the company's R&D governance and tax compliance |

### 3.5 Competent professionals

Dr Zofia Brankovic, Principal Engineer, holds a doctorate in cryptographic protocols and has twelve years' experience in applied cryptography and secure computation. Dr Elias Thorne, Principal Engineer, holds a doctorate in trusted systems and has eleven years' experience in confidential computing and hardware security. Their curricula vitae are in section 7.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £1,400,136 |
| Externally provided workers | £0 |
| Contracted-out R&D (subcontractors) | £25,900 |
| Consumables | £2,300 |
| Software | £85,500 |
| Data licences and cloud computing | £50,900 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,564,736** |


### 3.7 Projects

The company undertook one project in the period.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** Information security: applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and the measurement of information leakage in optimisation workloads. The project also touched combinatorial optimisation under restricted information, which was a means of testing the security results rather than a separate objective.

**Baseline.** At the start of the project, the published state of the art for computing over data held by mutually distrusting parties fell into three families. Generic secret-sharing and garbled-circuit frameworks provide strong confidentiality but evaluate every pairwise comparison inside the secure protocol. Property-preserving encryption (deterministic and order-preserving schemes) scales but leaks equality and order, which published inference attacks exploit. Trusted-broker designs work but require a third party that carriers will not accept. The company's own benchmark of a leading open-source MPC framework (TLV-BM-001) took 41 minutes to evaluate shipment compatibility for three parties with 500 shipments each, and scaling is quadratic. No published protocol delivered a consolidation plan for several thousand shipments per party within a daily planning window while bounding what each party learns.

**Advance sought.** A protocol and reference implementation allowing three to eight competing carriers, each holding up to 5,000 shipments per planning window, to compute a joint load-consolidation plan in under 20 minutes, with each party learning only its own assignments and a quantified, bounded leakage profile, secure against a malicious participant with abort. The advance lay in the combination of leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment and low-overhead active-security checking, which together were expected to move the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** It was not known whether coarse spatio-temporal bucketing with padding could prune compatibility evaluations by at least 100 times while keeping leakage within a bound that could be stated formally, since padding and pruning pull in opposite directions. It was not known whether a local-search solver, whose memory accesses depend on the data, could run inside an enclave without exposing adjacency structure through access patterns, or whether the cost of hiding that structure would remain within a practical multiple of plaintext runtime. It was not known whether active-security checking could be added for under twice the semi-honest cost, nor whether plan quality under these constraints would stay within 5% of an unconstrained optimum. A competent professional could not deduce these outcomes from published literature.

**How and when the uncertainties were resolved.** Between January and December 2024 the company ran fourteen controlled experiments, logged as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing (March to April) failed the leakage test; adaptive hierarchical buckets with padding (May to June) pruned by 140 times within the target bound. Enclave solver variants (June to September) moved from a 310-fold slowdown to 3.4-fold with a 3.8% plan-quality gap against plaintext. Active-security checking (September to October) was reduced from 6.2 times to 1.7 times overhead. Integrated benchmarks in November and December achieved 19 minutes 40 seconds for eight parties with 5,000 shipments each, and the final specification TLV-DES-009 was signed off on 13 December 2024.

---

## 4. Company Background

### 4.1 The business

Tolvane Systems Ltd was incorporated on 9 June 2011 and develops software for the road freight and warehousing sector. Its products are **Tolvane Dispatch**, a cloud route-planning and dispatch platform; **Tolvane Forecast**, a demand-forecasting service for contract logistics; and **Tolvane Dock**, a control layer for warehouse robotics. The company serves around sixty hauliers and third-party logistics providers in the United Kingdom and Ireland, most of them on multi-year subscriptions. Revenue in the period was £12,620,000, of which subscription income accounted for roughly 78%.

The company's technical strategy has been to treat optimisation as the core intellectual property, while securing the data that carriers are prepared to place on the platform. As the customer base grew, hauliers repeatedly asked for a means of sharing spare vehicle capacity with other carriers on the same lanes. That is commercially attractive, because empty running on UK return legs is commonly estimated at between a quarter and a third of vehicle kilometres. It is also commercially dangerous for the participants, because shipment books reveal customer identities, delivery locations and negotiated rates. No customer was willing to place such data with a competitor or with the platform operator in the clear. That tension produced Project CONCORD.

### 4.2 Ownership and group structure

The company is owned by its founder and chief executive Aldous Penhale-Wray (48%), Hargreave Rowe Growth Partners LP, a growth equity fund (31%), and current and former employees through an enterprise management incentive scheme and direct holdings (21%). Hargreave Rowe holds no other investment in the freight software sector and is not a connected or partner enterprise for the purposes of the SME definition. Tolvane Systems Ltd has no subsidiaries and is not part of a group. At the period end it employed 137 people, had turnover of £12,620,000 and a balance sheet total below the medium-sized enterprise ceiling.

### 4.3 Funding

The company is profit-making and self-funding. It received no grant funding for Project CONCORD and no Innovate UK or other public funding in the period. The equity investment by Hargreave Rowe in 2021 funded general growth and was not tied to this project. Trading profit before R&D relief for the period was £302,000, after R&D costs charged to the profit and loss account.

### 4.4 Technical organisation

The engineering organisation comprises roughly ninety people in five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance, and security engineering. Security engineering was a small team until 2023, when it was strengthened by the arrival of two principal engineers with cryptographic backgrounds, Dr Zofia Brankovic and Dr Elias Thorne. They led the technical direction of Project CONCORD and are the competent professionals for this claim.

The project team drew on all five groups. Principal engineers and the company's machine-learning engineers designed and implemented the protocols and solver variants. Software and DevOps engineers built the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites, including the leakage-measurement tooling. Data scientists built the simulated shipment generators and the plan-quality metrics. Product managers acted as technical owners of the customer requirements and of the leakage specification agreed with three design-partner carriers. The chief technology officer, Rhys Ormerod, set the threat model and chaired the weekly technical review.

Alongside the permanent team, the project used specialist resource brought in for defined periods, including contract cryptographers and protocol engineers supplied through a technical resourcing agency, who worked inside the company's engineering process under the direction of the principal engineers.

### 4.5 Facilities and tools

The team works from the company's offices at Marlowe Court, which include a hardware laboratory with attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Larger experiments ran on rented cloud infrastructure, including confidential virtual machines and GPU-equipped instances for the homomorphic encryption benchmarks. The project relied on specialist software licences for formal verification, hardware security module emulation and protocol fuzzing, described in section 6.

### 4.6 Design-partner arrangements

Three carriers (referred to in project records as Partners A, B and C) agreed in 2023 to act as design partners. They contributed anonymised lane and volume distributions, not live shipment data, and reviewed the leakage specification. They did not fund the work and received no rights in its outputs. Their involvement was limited to requirements and to reviewing the leakage bounds the company proposed to offer.

### 4.7 Previous R&D

The company has claimed R&D relief in earlier years for the optimisation engine behind Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Project CONCORD is separate from those projects, shares no code with them other than a geometry library, and is the company's first work in secure computation.

---

## 5. Technical Narrative

### 5.1 Overview

This section describes Project CONCORD, the single project in the claim. It is organised as follows: the problem and the baseline; the advance sought; the technical uncertainties; the methodology; a chronological account of the work in five phases; the boundaries of the project; and the statement of the competent professionals. References in the form TLV-BM-nnn (benchmark reports), TLV-ATK-nnn (attack notebooks), TLV-DES-nnn (design documents) and TLV-JIRA-CNC-nnn (work-management epics) are listed in the evidence index in section 7.

The project ran from 8 January 2024 to 13 December 2024. Preparatory requirements discussions with design-partner carriers took place in the second half of 2023, outside the period, and are not claimed.

### 5.2 The problem

A haulier that dispatches a part-loaded vehicle on a lane where a competitor has spare demand cannot ordinarily exploit the match, because neither party can compare shipment books without disclosing them. The computational task is a multi-party consolidation problem. Each of *n* carriers holds a set of shipments, each with an origin and destination, a collection window, a delivery window, a volume and weight, a handling class and a reserve rate. The joint task is to find an assignment of shipments to vehicles across carriers that reduces total vehicle kilometres, subject to compatibility constraints and to each carrier's minimum acceptable rate.

The security requirement is the difficult part. Each carrier must learn only the shipments assigned to its own vehicles, including the pickup details of any partner shipment it carries, and nothing about shipments that are not matched to it. The platform operator must learn nothing beyond agreed aggregates. A carrier that deviates from the protocol must not be able to learn more by doing so, and must be detected where possible. The company defined acceptable leakage formally, as a function that outputs the padded number of shipments per coarse spatio-temporal bucket and nothing finer, and committed to proving or measuring that bound.

### 5.3 Baseline

Before starting, the company's principal engineers surveyed the literature and tested the available technologies. Three families of approach existed and none met the requirement.

**Generic secure multi-party computation.** Frameworks based on secret sharing and garbled circuits can compute any function without revealing inputs. The cost is that every comparison happens inside the protocol. The company expressed pairwise compatibility (great-circle distance within a detour tolerance, overlapping time windows, volume and weight capacity, handling class, rate floor) as a Boolean and arithmetic circuit of roughly 3,100 gates. TLV-BM-001, run on a leading open-source framework on a three-node cluster, took 41 minutes for three parties with 500 shipments each, which is 750,000 cross-party comparisons. Cost scales with the square of shipments, so a realistic 5,000 shipments per party extrapolated to over 60 hours.

**Property-preserving encryption.** Deterministic encryption of geocells and order-preserving encryption of time and volume fields allow a server to join and sort ciphertexts at database speed. The company reproduced published inference attacks on a replayed anonymised lane dataset (TLV-ATK-001). Frequency analysis combined with public road-network knowledge recovered 71% of delivery locations to within one kilometre. The approach was therefore rejected on security grounds.

**Trusted third party or enclave-only designs.** A neutral broker could run the optimiser in the clear, which design partners rejected on contractual grounds. Running a standard solver inside a trusted execution environment removes the broker's visibility but not the host's observation of memory access patterns, and the literature on controlled-channel and cache attacks indicates that this is not safe for data-dependent algorithms. The cost of generic oblivious RAM for solver workloads was not documented in the literature for problems of this structure.

### 5.4 Advance sought

The advance was a protocol design and reference implementation, not a commercial service. It would allow between three and eight carriers, each with up to 5,000 shipments per planning window, to obtain a consolidation plan in under 20 minutes, with leakage bounded by the agreed bucket-count function, security against a malicious party with abort, and plan quality within 5% of the plaintext optimum measured in vehicle kilometres saved. That operating point sits roughly two orders of magnitude beyond what the generic baseline delivers and avoids the leakage of the property-preserving alternative. The advance would be new knowledge about how far these techniques can be combined, expressed in measured trade-offs between pruning ratio, padding overhead, leakage, runtime and plan quality, and would be transferable beyond freight to other multi-party matching problems.

### 5.5 Technical uncertainties

The following uncertainties existed at the start of the project and could not be resolved by a competent professional from published sources.

**U1. Leakage-bounded pruning.** The only credible route to the required speed was to avoid evaluating most pairs inside the protocol, by first grouping shipments into coarse buckets and evaluating only pairs in compatible buckets. Bucket occupancy, however, leaks density, and padding buckets with dummy shipments to hide it increases the work. It was not known whether any bucketing and padding scheme could deliver a pruning ratio of at least 100 times with leakage confined to a bound that could be stated formally, or whether the two requirements were mutually exclusive for realistic lane distributions.

**U2. Access-pattern-oblivious solving.** It was not known whether a local-search consolidation solver, whose memory accesses depend on the data, could be run inside a trusted execution environment without exposing the adjacency structure of shipments through its access trace, at an overhead that left the 20-minute target attainable. Published oblivious RAM constructions suggested overheads of several hundred times for this access pattern, which would defeat the purpose.

**U3. Cost of active security.** It was not known whether security against malicious parties could be added to the pruned protocol for less than twice the semi-honest cost, because the standard techniques (cut-and-choose, authenticated sharing) interact with the dummy padding in ways not analysed in the literature.

**U4. Plan quality under constraint.** Making the solver oblivious and the pruning coarse removes information the optimiser would normally use. It was not known whether plan quality would remain within 5% of the plaintext optimum.

### 5.6 Methodology

The team worked in the way the DSIT Guidelines describe for systematic investigation: hypotheses, controlled experiments, measured results and documented conclusions. Every experiment had a written hypothesis and pass criterion in the work-management system (epic TLV-JIRA-CNC-1 and its child tickets), a fixed benchmark dataset and a recorded result.

Three datasets were used. The first was a simulated generator calibrated to anonymised lane and volume distributions from the three design-partner carriers, producing shipments for up to eight simulated carriers. The second was a replay set used only to run the inference attacks. The third was a set of adversarial scenarios in which a simulated malicious party tried to learn another party's shipments by deviating from the protocol. Plan quality was measured against a plaintext solver on the same shipments. Security properties were assessed by a combination of formal argument in the simulation paradigm, automated leakage measurement and attack experiments. The work relied on specialist licensed tools for formal verification and protocol fuzzing, on hardware security module emulation, and on rented cloud capacity, including confidential virtual machines and GPU time for the homomorphic encryption comparison.

### 5.7 Work log

#### Phase 1: Threat model and baselines (8 January to 15 March 2024)

The work began with a two-week threat-modelling exercise led by Rhys Ormerod and Dr Zofia Brankovic, which produced the leakage specification TLV-DES-001: the permitted output function, the adversary model (semi-honest first, malicious with abort in the final design), and the list of properties to be demonstrated. Contract protocol engineers brought in through a resourcing agency joined from mid-January and worked with the principal engineers on the baseline implementations.

The generic MPC baseline was built and measured (TLV-BM-001). The team implemented the compatibility circuit in two frameworks and tried three circuit optimisations, including replacing the great-circle distance with a fixed-point approximation, which reduced the gate count from about 4,900 to 3,100 without changing results beyond a 0.2% error. Runtime for three parties and 500 shipments each improved from 63 minutes to 41 minutes, which confirmed that circuit optimisation alone could not close a gap of two orders of magnitude.

In parallel the team ran the inference attacks against property-preserving encryption (TLV-ATK-001 and TLV-ATK-002). Deterministic geocell encryption was broken to the 71% location recovery noted above. Order-preserving encryption of time windows added a further 9 percentage points. These results ruled out the cheapest design and fixed the requirement that nothing finer than a padded bucket count could leave the protocol.

A third baseline was the plain enclave design. A standard solver was ported into a confidential virtual machine and the team applied a page-fault-granularity trace analysis (TLV-ATK-003). An observer of the trace could reconstruct which shipment pairs the solver considered together, which is the adjacency structure the protocol must hide. At the end of Phase 1 the problem was therefore clear and none of the three baselines satisfied it.

#### Phase 2: Leakage-bounded pruning (18 March to 28 June 2024)

The team hypothesised that if shipments were first assigned to coarse buckets inside the protocol, only pairs in neighbouring buckets would need exact evaluation. The question was how to choose buckets and padding.

*Iteration 2.1, fixed grid (18 March to 12 April).* Shipments were placed into cells of a fixed geographic grid crossed with two-hour windows. A pruning ratio of 38 times was achieved on the simulated dataset. The leakage analysis (TLV-BM-003) showed, however, that bucket counts revealed density, and that comparing counts between planning windows allowed a partner to infer when a particular large customer's shipments moved. The measured advantage of an adversary guessing whether a given customer was active exceeded the bound in the specification.

*Iteration 2.2, fixed grid with uniform padding (15 April to 10 May).* Every bucket was padded to the maximum occupancy so that counts were constant. Leakage fell to the specification bound but the padding multiplied the number of evaluations by roughly four, so net pruning was only 9.5 times. This resolved one half of U1: the two requirements could be met individually but not together with a fixed grid. Dr Brankovic and a contract applied cryptographer who joined in March developed a formal model of the trade-off, written up as TLV-DES-004.

*Iteration 2.3, adaptive hierarchical buckets (13 May to 28 June).* The team moved to a quadtree-style structure whose refinement depth was chosen jointly by the parties from padded counts at the coarser level, so that cells were refined only where all parties had enough shipments for the padding to remain cheap. Making the refinement decision itself leak-free required a secret-shared threshold comparison per cell, with the number of refinement rounds fixed in advance. After three rounds of parameter search, run in part on rented GPU instances to evaluate parameter grids in parallel, the scheme achieved a pruning ratio of 140 times with leakage within the bound (TLV-BM-005). This resolved U1 positively and gave the first end-to-end figure: 3 parties with 5,000 shipments each in 83 minutes, against a target of 20.

---

#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

With pruning achieving most of the reduction, the remaining time was in the optimisation phase, which operated on the pruned candidate set. The team investigated running that phase in an enclave under U2.

*Iteration 3.1, direct port (1 July to 19 July).* A standard local-search consolidation solver was ported to run in a confidential virtual machine with remote attestation. It ran 1.4 times slower than plaintext. The page-granularity attack from Phase 1, repeated on the pruned data (TLV-ATK-003, extended), reconstructed 54% of shipment adjacency. The design was unsafe, as expected.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* All solver data structures were wrapped in a Path-ORAM implementation. The attack failed, but runtime was 310 times slower than plaintext (TLV-BM-007), far beyond target. Profiling showed that most of the cost came from the solver's neighbourhood evaluation, which touched many small records per move. This confirmed that the literature's pessimism for this workload was justified and that a structural change was needed.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* The principal engineers, with a contract enclave engineer who supplied the low-level memory-management work in June onwards, replaced random access by oblivious sorting-network passes over the candidate set and batched oblivious compare-and-swap for moves. Overhead fell to 11 times plaintext. The attack succeeded on none of the traces in the test set. This was a partial result: the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* The team removed the data-dependent control flow from the search, replacing the choice of which move to try next with a fixed schedule independent of the data. Overhead fell to 3.4 times, but plan quality fell too: the gap to the plaintext optimum rose to 9.1%, outside the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* The schedule was made adaptive in coarse batches, where the only information used to choose the next batch was the padded count of improvements found in the previous one. This quantity was added to the leakage specification as a documented output, and TLV-DES-006 shows it adds no information beyond the bucket-count function. The plan-quality gap fell to 3.8% at an overhead of 3.9 times (TLV-BM-008). U2 and U4 were thereby resolved: the oblivious solver was feasible at a cost that left the target within reach, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

The protocol up to this point secured the semi-honest model. Phase 4 addressed U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* A cut-and-choose construction was applied to the secret-shared bucket-assignment stage. It detected all injected deviations in the adversarial scenarios but cost 6.2 times the semi-honest runtime for that stage, mainly because verifying dummy shipments multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* The team replaced cut-and-choose with information-theoretic MACs on the shares and a single batched check at the end of each stage. The padding dummies, which are public to the protocol's designers but secret to the parties, needed a bespoke authentication tag so that a party could not substitute a real shipment for a dummy undetected. Overhead fell to 1.7 times (TLV-BM-010). U3 was resolved in the positive.

*Independent review (28 October to 15 November).* The company commissioned an unconnected UK assurance firm to review the protocol specification and to examine the implementation for side channels on the dummy-generation code. The reviewer reported a timing difference in the dummy-shipment generator that depended on the number of real shipments held, which would have leaked occupancy to a network-level observer. The generator was rewritten to constant-time behaviour and the review was repeated on the fix (TLV-REV-001 and TLV-REV-002).

During this phase the contract cryptographers and protocol engineers worked with the principal engineers on the security argument, which was written up as the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

The final phase integrated the pruning stage, the oblivious solver and the active-security checks, and measured the combined system against the targets.

The test matrix covered three, five and eight parties, with 2,000 and 5,000 shipments per party in each configuration, on a cluster of confidential virtual machines. Results in TLV-BM-011 and TLV-BM-012:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

All three configurations met the 20-minute target, the 5% quality target and the leakage bound. The adversarial scenarios were rerun on the integrated system; every injected deviation was detected and the protocol aborted without disclosing further information. The attack notebooks TLV-ATK-001 to TLV-ATK-004 were re-executed on the final traces and none recovered more than the permitted output.

Results were summarised in the final specification TLV-DES-009, which was reviewed by Mr Ormerod and signed off by Dr Brankovic and Dr Thorne on 13 December 2024. The project was closed that day.

### 5.8 Outcomes

The project achieved its advance. It demonstrated that the three problems that make secure freight consolidation impractical, namely quadratic comparison cost, access-pattern leakage in an enclave and the cost of active security, can be reduced to a runtime of under 20 minutes for up to eight carriers with 5,000 shipments each, without leakage beyond the agreed bucket-count function. It also generated documented negative results that constitute knowledge in their own right: fixed-grid bucketing cannot satisfy the leakage and pruning requirements together on realistic lane distributions; generic oblivious RAM is roughly two orders of magnitude too slow for this solver; and the cut-and-choose construction is poorly suited to protocols with padded dummy records.

### 5.9 Boundaries of the project

The project began on 8 January 2024, when the leakage specification and threat model were opened as TLV-JIRA-CNC-1. It ended on 13 December 2024 with sign-off of the final specification. The following activities were outside the project and are excluded from the claim:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

Work on these began only after 13 December 2024 and is accounted for outside this claim.

### 5.10 Competent professional statement

The work described above was planned and overseen by Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers at the company. Dr Brankovic holds a doctorate in cryptographic protocols and has worked in applied secure computation for twelve years. Dr Thorne holds a doctorate in trusted systems and has eleven years' experience in confidential computing. Each of them has reviewed this narrative and confirms that, in their professional judgement, the uncertainties set out in section 5.5 were not readily deducible by a competent professional working in the field of information security, that they were resolved by the experiments described, and that the project achieved a genuine advance in the field of cryptographic and confidential computing for multi-party optimisation. Their curricula vitae are in section 7.

---

## 6. Costs Methodology and Schedules

### 6.1 Approach

The costs in this claim are those of Project CONCORD in the accounting period 1 January 2024 to 31 December 2024. They have been compiled by the company's Finance Manager, Hollis Treadgold, and reviewed by Kittering R&D Advisory Ltd against payroll, the general ledger, supplier invoices and the work-management system. Each category has been tested against the DSIT Guidelines and HMRC's guidance on qualifying expenditure for the SME scheme.

### 6.2 Staff costs

Staff costs comprise gross salary, employer's Class 1 National Insurance contributions and employer pension contributions for employees directly and actively engaged on the project. Bonuses are not included. The salary figure is the annualised basic salary of the employee in the period; employer NIC and pension are calculated from payroll records. Thirty employees are included.

The proportion of each employee's time spent on Project CONCORD was established in three steps. First, engineers and data scientists recorded time against project tickets in the work-management system during the period, with time in the project epic (TLV-JIRA-CNC-1) separated from all other work. Second, each line manager reviewed the aggregate per person each month and confirmed a monthly allocation to the nearest ten per cent for people whose time was not captured completely in tickets, for example the product managers and the chief technology officer, whose project work included reviews and decisions not recorded as tickets. Third, the Finance Manager averaged the monthly allocations across the twelve months and the result was reviewed by the chief technology officer. Only time spent on qualifying activity was counted. Time on onboarding the design partners, customer demonstrations and commercial discussions was recorded separately and excluded.

For the chief technology officer the apportionment reflects time on the threat model, the weekly technical review and the sign-off of the specification. For product managers it reflects work as technical owner of the leakage specification and the plan-quality metrics. DevOps engineers built and operated the confidential-computing test clusters and the multi-party harness. Quality assurance engineers wrote adversarial and leakage-measurement tests. The machine-learning engineers and data scientists produced the simulated shipment generators, the plaintext reference solver and the plan-quality analysis.

| Ref | Name | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |
|---|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Rhys Ormerod | CTO | £114,000 | £14,476 | £5,700 | £134,176 | 20% | £26,835 |
| S02 | Devika Anand | Product Manager | £76,500 | £9,301 | £3,825 | £89,626 | 30% | £26,888 |
| S03 | Tobias Wenlock | DevOps Engineer | £67,000 | £7,990 | £3,350 | £78,340 | 60% | £47,004 |
| S04 | Fenella Marsh | Software Engineer | £53,500 | £6,127 | £2,675 | £62,302 | 30% | £18,691 |
| S05 | Idris Calloway | QA Engineer | £47,000 | £5,230 | £2,350 | £54,580 | 60% | £32,748 |
| S06 | Mei-Ling Strand | ML Engineer | £87,500 | £10,819 | £4,375 | £102,694 | 80% | £82,155 |
| S07 | Joss Hartigan | Software Engineer | £56,000 | £6,472 | £2,800 | £65,272 | 40% | £26,109 |
| S08 | Ottilie Brandt | DevOps Engineer | £67,000 | £7,990 | £3,350 | £78,340 | 40% | £31,336 |
| S09 | Nathaniel Okafor-Bell | Product Manager | £60,000 | £7,024 | £3,000 | £70,024 | 40% | £28,010 |
| S10 | Saoirse Pellam | Software Engineer | £56,000 | £6,472 | £2,800 | £65,272 | 70% | £45,690 |
| S11 | Anya Voss | ML Engineer | £72,000 | £8,680 | £3,600 | £84,280 | 70% | £58,996 |
| S12 | Gareth Lindqvist | Product Manager | £72,000 | £8,680 | £3,600 | £84,280 | 80% | £67,424 |
| S13 | Kofi Ashworth | Software Engineer | £53,500 | £6,127 | £2,675 | £62,302 | 40% | £24,921 |
| S14 | Hettie Moorcroft | DevOps Engineer | £60,000 | £7,024 | £3,000 | £70,024 | 40% | £28,010 |
| S15 | Dr Lucan Verity | Principal Engineer | £96,000 | £11,992 | £4,800 | £112,792 | 70% | £78,954 |
| S16 | Imran Tellis | Principal Engineer | £85,500 | £10,543 | £4,275 | £100,318 | 40% | £40,127 |
| S17 | Beatrix Hale | Data Scientist | £62,500 | £7,369 | £3,125 | £72,994 | 40% | £29,198 |
| S18 | Jago Penhallow | Software Engineer | £60,000 | £7,024 | £3,000 | £70,024 | 70% | £49,017 |
| S19 | Wilhelmina Cross | Senior Software Engineer | £71,500 | £8,611 | £3,575 | £83,686 | 30% | £25,106 |
| S20 | Alasdair Fenn | DevOps Engineer | £74,000 | £8,956 | £3,700 | £86,656 | 90% | £77,990 |
| S21 | Dr Zofia Brankovic | Principal Engineer | £97,000 | £12,130 | £4,850 | £113,980 | 80% | £91,184 |
| S22 | Perpetua Nkemelu | ML Engineer | £62,500 | £7,369 | £3,125 | £72,994 | 90% | £65,695 |
| S23 | Callan Reyes | QA Engineer | £40,500 | £4,333 | £2,025 | £46,858 | 50% | £23,429 |
| S24 | Oonagh Sinclair | QA Engineer | £52,000 | £5,920 | £2,600 | £60,520 | 90% | £54,468 |
| S25 | Haroon Baptiste | Senior Software Engineer | £66,000 | £7,852 | £3,300 | £77,152 | 60% | £46,291 |
| S26 | Dr Elias Thorne | Principal Engineer | £94,000 | £11,716 | £4,700 | £110,416 | 90% | £99,374 |
| S27 | Ysolde Grange | Data Scientist | £67,000 | £7,990 | £3,350 | £78,340 | 80% | £62,672 |
| S28 | Piers Delamere | Product Manager | £68,000 | £8,128 | £3,400 | £79,528 | 30% | £23,858 |
| S29 | Cormac Ashdown | Principal Engineer | £92,000 | £11,440 | £4,600 | £108,040 | 30% | £32,412 |
| S30 | Linnea Haskett | Software Engineer | £59,500 | £6,955 | £2,975 | £69,430 | 80% | £55,544 |
| **Total staff** | | | | | | | | **£1,400,136** |


### 6.3 Other cost categories

**Contracted-out research and development: £25,900.** The company engaged Halden Assurance Ltd, an unconnected UK security assurance firm, to review the protocol and test the implementation for side channels. Amounts claimed are the invoiced charges for work directly connected with the project and the company made the decisions on what to test. The invoices comprise £19,400 for the independent protocol and implementation review (28 October to 15 November 2024) and £6,500 for a laboratory side-channel testing session on the enclave hardware.

**Consumables: £2,300.** Hardware secure-element development boards (£1,400) and smart cards used in prototype authentication tests (£900) consumed in the experiments in Phases 3 and 4.

**Software: £85,500.** Licences used directly in the research: a formal-verification toolchain used to check the protocol state machines (£41,000), a hardware security module emulation suite used before the enclave hardware was available (£28,500) and a protocol fuzzing licence used throughout Phase 4 (£16,000). Licences are specific to the security engineering team and the project; company-wide software is excluded.

**Data licences and cloud computing: £50,900.** Rented cloud capacity used to run the experiments: confidential virtual machine instances for the enclave and multi-party benchmarks (£31,400), GPU instances used for the parameter search in Iteration 2.3 and the homomorphic encryption comparison (£12,600), and storage and data transfer for the simulated datasets and benchmark outputs (£6,900). Production hosting of Tolvane Dispatch is excluded.

### 6.4 Summary of qualifying expenditure

| Category | Claimed |
|---|---:|
| Staff costs | £1,400,136 |
| Externally provided workers | £0 |
| Contracted-out R&D (subcontractors) | £25,900 |
| Consumables | £2,300 |
| Software | £85,500 |
| Data licences and cloud computing | £50,900 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,564,736** |


### 6.5 Relief computation

| Item | Amount |
|---|---:|
| Total qualifying expenditure | £1,564,736 |
| Additional deduction at 86% | £1,345,673 |
| Net benefit at 25% of the additional deduction | £336,418 |

The company is a medium-sized enterprise under the SME definition and has no linked or partner enterprises whose data would affect that status. The company is not subject to the PAYE and NIC cap, which applies only to the payable credit of loss-making companies. The claimed benefit is **£336,418**.

### 6.6 R&D intensity

For the purpose of the scheme information, R&D intensity is stated as qualifying expenditure of £1,564,736 divided by total relevant expenditure of £13,434,000, which is **11.7%**. Turnover for the period was £12,620,000 and trading profit before R&D relief was £302,000.

---

## 7. Appendices

### 7.1 Competent professionals

**Dr Zofia Brankovic, Principal Engineer (ref S21).** DPhil in cryptographic protocols. Twelve years in applied cryptography and secure computation. Postdoctoral researcher in a university cryptography group (four years); security protocol engineer at a payments technology company (four years); joined Tolvane in March 2023. Nine peer-reviewed publications on secure multi-party computation and oblivious data structures. Led the cryptographic design of Project CONCORD, the leakage specification and the security argument.

**Dr Elias Thorne, Principal Engineer (ref S26).** PhD in trusted systems. Eleven years in confidential computing and hardware security. Research engineer on hardware attestation for an embedded systems vendor (five years); security architect for a cloud infrastructure provider (three years); joined Tolvane in May 2023. Six publications on side-channel resistance and trusted execution environments. Led the enclave solver work in Phase 3 and the independent review in Phase 4.

### 7.2 Evidence index

| Reference | Date | Description |
|---|---|---|
| TLV-JIRA-CNC-1 | 8 Jan 2024 | Project epic and child tickets, with hypotheses and pass criteria |
| TLV-DES-001 | 26 Jan 2024 | Threat model and leakage specification v1 |
| TLV-BM-001 | 8 Mar 2024 | Generic MPC compatibility benchmark, three parties, 500 shipments each |
| TLV-BM-002 | 13 Mar 2024 | Circuit optimisation results (gate count and fixed-point distance) |
| TLV-ATK-001 | 22 Feb 2024 | Inference attack on deterministic geocell encryption |
| TLV-ATK-002 | 7 Mar 2024 | Inference attack on order-preserving time windows |
| TLV-ATK-003 | 14 Mar 2024 | Page-granularity trace attack on a plain enclave solver |
| TLV-BM-003 | 11 Apr 2024 | Fixed-grid bucketing: pruning and leakage measurement |
| TLV-DES-004 | 9 May 2024 | Formal model of the pruning and padding trade-off |
| TLV-BM-004 | 10 May 2024 | Fixed grid with uniform padding results |
| TLV-BM-005 | 27 Jun 2024 | Adaptive hierarchical buckets: pruning ratio and leakage |
| TLV-DES-006 | 19 Sep 2024 | Leakage specification v2, adaptive batch scheduling |
| TLV-BM-006 | 18 Jul 2024 | Direct enclave port: runtime and attack result |
| TLV-BM-007 | 8 Aug 2024 | Path-ORAM wrapped solver: runtime |
| TLV-BM-008 | 19 Sep 2024 | Oblivious neighbourhood evaluation and adaptive batches: runtime and plan quality |
| TLV-ATK-004 | 30 Aug 2024 | Controlled-channel attack on oblivious solver variants |
| TLV-BM-009 | 10 Oct 2024 | Cut-and-choose active-security overhead |
| TLV-BM-010 | 31 Oct 2024 | Authenticated sharing with batched checks: overhead |
| TLV-REV-001 | 8 Nov 2024 | Independent protocol and implementation review report |
| TLV-REV-002 | 15 Nov 2024 | Review of the constant-time dummy generator fix |
| TLV-DES-008 | 12 Nov 2024 | Simulation-based security argument |
| TLV-BM-011 | 5 Dec 2024 | Integrated benchmark, three and five parties |
| TLV-BM-012 | 10 Dec 2024 | Integrated benchmark, eight parties |
| TLV-DES-009 | 13 Dec 2024 | Final protocol specification and sign-off |

### 7.3 Timesheet extract: October 2024

Extract from the work-management system and monthly allocation record for selected team members, showing project hours against contracted hours for October 2024. Hours for each person are consistent with the average apportionment in the cost schedule.

| Ref | Name | Role | Contracted hours | R&D hours (Concord) | Other hours | R&D % of month |
|---|---|---|---:|---:|---:|---:|
| S01 | Rhys Ormerod | CTO | 165.0 | 33.0 | 132.0 | 20% |
| S02 | Devika Anand | Product Manager | 165.0 | 49.5 | 115.5 | 30% |
| S03 | Tobias Wenlock | DevOps Engineer | 165.0 | 99.0 | 66.0 | 60% |
| S06 | Mei-Ling Strand | ML Engineer | 165.0 | 132.0 | 33.0 | 80% |
| S11 | Anya Voss | ML Engineer | 165.0 | 115.5 | 49.5 | 70% |
| S15 | Dr Lucan Verity | Principal Engineer | 165.0 | 115.5 | 49.5 | 70% |
| S21 | Dr Zofia Brankovic | Principal Engineer | 165.0 | 132.0 | 33.0 | 80% |
| S26 | Dr Elias Thorne | Principal Engineer | 165.0 | 148.5 | 16.5 | 90% |
| S29 | Cormac Ashdown | Principal Engineer | 165.0 | 49.5 | 115.5 | 30% |


### 7.4 Supplier and invoice list

| Supplier | Nature | Reference | Amount in claim |
|---|---|---|---:|
| Halden Assurance Ltd | Protocol and implementation review | HA-2024-0417 | £19,400 |
| Halden Assurance Ltd | Side-channel laboratory session | HA-2024-0431 | £6,500 |
| Secura Element Supply Ltd | Secure-element development boards | SES-88213 | £1,400 |
| Secura Element Supply Ltd | Smart cards | SES-88790 | £900 |
| Provable Systems Ltd | Formal-verification toolchain licence | PS-24-1180 | £41,000 |
| Enclavia Labs Ltd | Hardware security module emulation suite | EL-2024-066 | £28,500 |
| Fuzzwright Ltd | Protocol fuzzing licence | FW-24-0372 | £16,000 |
| Cumulo Cloud Services Ltd | Confidential virtual machine instances | CCS-2024 (monthly) | £31,400 |
| Cumulo Cloud Services Ltd | GPU instances | CCS-2024 (monthly) | £12,600 |
| Cumulo Cloud Services Ltd | Storage and data transfer | CCS-2024 (monthly) | £6,900 |

### 7.5 Director's declaration

I declare that the information in this claim is, to the best of my knowledge and belief, correct and complete, that the project costs claimed were incurred in the accounting period 1 January 2024 to 31 December 2024, and that the company has the records referred to in the evidence index.

Marguerite Dunnock, Finance Director
Date: 23 September 2025
