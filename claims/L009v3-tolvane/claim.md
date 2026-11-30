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

The company ran one research and development project in the period, classed under **information security**: *Project CONCORD, a privacy-preserving protocol for cross-carrier load consolidation*. The aim was a setup in which competing road haulage carriers could compute a shared consolidation plan from their combined shipment books, without any carrier, the platform operator or a third party learning another carrier's shipments, rates or customer locations. Achieving it called for progress in secure multi-party computation, oblivious data access in trusted execution environments and measurement of residual leakage. Applying published techniques would not have delivered any of this at the scale and latency the logistics setting requires.

### Contents of this pack

1. Cover sheet and claim summary
2. Claim notification
3. Additional Information Form (AIF)
4. Company background
5. Technical narrative
6. Costs methodology and schedules
7. Appendices: competent professional, evidence index, timesheet extract, supplier list and declaration

### Basis of preparation

This pack was assembled by Kittering R&D Advisory Ltd. The source material was the company's project records, work-management exports and benchmark reports, together with interviews held with the technical leads. The claim is made in line with the DSIT Guidelines on the meaning of research and development for tax purposes, and the figures in section 6 are the basis for every amount shown.

---

## 2. Claim Notification

For this accounting period the claim notification form is **not required**.

A company must give HMRC notice in advance if it has not claimed R&D relief in any of the three accounting periods before the claim, or if its last claims sit outside that three-period window. Tolvane Systems Ltd is not a first-time claimant: it claimed for the periods ended 31 December 2022 and 31 December 2023, and both claims were submitted within the previous three years. That places the period 1 January 2024 to 31 December 2024 outside the notification requirement.

| Item | Detail |
|---|---|
| Company | Tolvane Systems Ltd (ZZ562799) |
| Period of claim | 1 January 2024 to 31 December 2024 |
| Most recent previous claim | Accounting period ended 31 December 2023, submitted 18 September 2024 |
| Earlier claim | Accounting period ended 31 December 2022, submitted 29 June 2023 |
| Notification required | No |
| Claim filed | 23 September 2025, within the period permitted for a company tax return amendment |

Checked against the claim history in its client file, the position has been confirmed by the company's agent, Kittering R&D Advisory Ltd. The claim goes in through the corporation tax return for the period; the Additional Information Form in section 3 is reproduced alongside it.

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

Two Principal Engineers qualify as competent professionals here. Dr Zofia Brankovic holds a doctorate in cryptographic protocols and has spent twelve years on applied cryptography and secure computation. Dr Elias Thorne holds a doctorate in trusted systems and has spent eleven years on confidential computing and hardware security. Both CVs appear in section 7.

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

In the period the company ran a single project.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** The field is information security. Within it sit applied cryptography (secure multi-party computation), confidential computing in trusted execution environments and the measurement of information leakage in optimisation workloads. Combinatorial optimisation under restricted information was touched on too, but served only to test the security results and was not a goal of its own.

**Baseline.** Before the project began, the published approaches to computing over data held by mutually distrusting parties fell into three groups. Generic secret-sharing and garbled-circuit frameworks keep inputs confidential, but they carry out every pairwise comparison inside the protocol. Property-preserving encryption (deterministic and order-preserving schemes) scales, yet it leaks equality and order, and published inference attacks use that leak. Trusted-broker designs function, but carriers would not accept a third party holding the data. On the company's own benchmark, TLV-BM-001, a leading open-source MPC framework needed 41 minutes to evaluate shipment compatibility for three parties with 500 shipments each, with cost rising quadratically. No published protocol could build a consolidation plan for several thousand shipments per party within a daily planning window while bounding what each party learns.

**Advance sought.** A protocol and reference implementation was the goal: three to eight competing carriers, each with up to 5,000 shipments per planning window, would compute a joint load-consolidation plan in under 20 minutes. Every party would see only its own assignments plus a quantified, bounded leakage profile, and the protocol would resist a malicious participant with abort. The expected advance came from pairing leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment and low-overhead active-security checking. The team expected that combination to move the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** At the outset, several things were unresolved. It was unclear whether bucketing spatially and temporally with padding could prune compatibility checks by at least 100 times while keeping leakage within a bound that could be stated formally, because padding and pruning pull against each other. It was also unclear whether a local-search solver, with memory accesses that depend on the data, could run in an enclave without exposing adjacency through its access patterns, and whether hiding that structure would cost only a practical multiple of plaintext runtime. Two further questions were open: whether active-security checking could be added for under twice the semi-honest cost, and whether plan quality under these constraints would stay within 5% of an unconstrained optimum. None of these outcomes could be deduced by a competent professional from published literature.

**How and when the uncertainties were resolved.** The company carried out fourteen controlled experiments between January and December 2024, recorded as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing, tried from March to April, did not pass the leakage test. Adaptive hierarchical buckets with padding, from May to June, pruned 140 times inside the target bound. The enclave solver variants, worked on from June to September, cut a 310-fold slowdown to 3.4-fold, leaving a 3.8% plan-quality gap against plaintext. Active-security checking went from 6.2 times to 1.7 times overhead between September and October. In November and December the integrated benchmarks reached 19 minutes 40 seconds for eight parties with 5,000 shipments each, and TLV-DES-009, the final specification, was signed off on 13 December 2024.

---

## 4. Company Background

### 4.1 The business

Tolvane Systems Ltd, incorporated on 9 June 2011, is a software developer serving the road freight and warehousing sector. The three products are **Tolvane Dispatch** (cloud route planning and dispatch), **Tolvane Forecast** (demand forecasting for contract logistics) and **Tolvane Dock** (a control layer for warehouse robotics). Around sixty hauliers and third-party logistics providers across the United Kingdom and Ireland are customers, mostly on multi-year subscriptions. Turnover for the period was £12,620,000, with subscription income making up roughly 78% of it.

Optimisation is the company's core intellectual property, and its strategy has been to protect whatever data carriers are prepared to host on the platform. Growing demand brought a recurring request: hauliers wanted to share spare vehicle capacity with other carriers on the same lanes. Empty running on UK return legs is commonly estimated at a quarter to a third of vehicle kilometres, so the prize is real. The participants' exposure is just as real, because shipment books reveal customer identities, delivery locations and negotiated rates. No customer would hand that data to a competitor, or to the platform operator in the clear. Project CONCORD was born from that conflict.

### 4.2 Ownership and group structure

Aldous Penhale-Wray, the founder and chief executive, owns 48% of the company. Hargreave Rowe Growth Partners LP, a growth equity fund, holds 31%, and current and former employees hold the remaining 21% through an enterprise management incentive scheme and direct holdings. The fund has no other investment in freight software and is not a connected or partner enterprise under the SME definition. Tolvane Systems Ltd has no subsidiaries and is not part of a group. Its balance sheet total was below the medium-sized enterprise ceiling, and at period end it had 137 employees and turnover of £12,620,000.

### 4.3 Funding

Self-funding is the norm here, and the company is profit-making. In the period Project CONCORD had no grant support, and there was no Innovate UK or other public money either. The 2021 equity from Hargreave Rowe went towards general growth and was not earmarked for this project. Once R&D costs were charged to the profit and loss account, trading profit before R&D relief stood at £302,000.

### 4.4 Technical organisation

Roughly ninety people make up the engineering function, organised into five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance and security engineering. Security engineering stayed a small team until 2023. Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers with cryptography backgrounds, arrived that year and strengthened it. They set the technical direction of Project CONCORD and are the competent professionals named in this claim.

The project drew on all five groups. The principal engineers and machine-learning engineers designed and implemented the protocols and solver variants, while software and DevOps engineers built the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites and the leakage-measurement tooling. Data scientists built the simulated shipment generators and the plan-quality metrics. Product managers owned the customer requirements and the leakage specification agreed with three design-partner carriers, as technical owners. The chief technology officer, Rhys Ormerod, set the threat model and chaired the weekly technical review.

Specialists were also brought in for defined periods. Contract cryptographers and protocol engineers, supplied by a technical resourcing agency, worked alongside the permanent staff inside the company's engineering process, directed by the principal engineers.

### 4.5 Facilities and tools

Work happened mainly at Marlowe Court, where the hardware laboratory houses attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Experiments that needed more capacity ran on rented cloud infrastructure: confidential virtual machines, plus GPU-equipped instances for the homomorphic encryption benchmarks. Specialist licences for formal verification, hardware security module emulation and protocol fuzzing were also used, as set out in section 6.

### 4.6 Design-partner arrangements

Partners A, B and C, as the project records call them, agreed in 2023 to be design partners. The three carriers shared anonymised lane and volume distributions, never live shipment data, and reviewed the leakage specification. Nothing was paid to them for this, and they acquired no rights in the outputs. Their contribution was limited to setting requirements and checking the leakage bounds the company intended to offer.

### 4.7 Previous R&D

Relief has been claimed before, for the optimisation engine underlying Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Apart from a shared geometry library, Project CONCORD has no code in common with either, and it is the company's first piece of secure computation work.

---

## 5. Technical Narrative

### 5.1 Overview

The claim contains one project, Project CONCORD, and this section is devoted to it. Read in order, it covers the problem and baseline, the advance sought, the technical uncertainties, methodology, a five-phase chronology, the project boundaries and the competent professional statement. The evidence index in section 7 lists every reference, whether a benchmark report (TLV-BM-nnn), an attack notebook (TLV-ATK-nnn), a design document (TLV-DES-nnn) or a work-management epic (TLV-JIRA-CNC-nnn).

The project's dates were 8 January 2024 to 13 December 2024. Requirements talks with the design-partner carriers came earlier, in the second half of 2023. Those talks fall outside the period and are not claimed.

### 5.2 The problem

A haulier with a part-loaded vehicle on a lane where a competitor has spare demand usually cannot exploit the match. Neither party can compare its shipment book without exposing it. The underlying computation is multi-party consolidation. Each of *n* carriers holds shipments, with an origin and destination, a collection window, a delivery window, a volume and weight, a handling class and a reserve rate. Across all carriers together, the task is to assign shipments to vehicles so that total vehicle kilometres fall, subject to compatibility constraints and to each carrier's minimum acceptable rate.

Security is where the difficulty lies. Carriers must see only the shipments given to their own vehicles, the pickup details of partner shipments they carry included, and nothing about shipments left unmatched. Beyond agreed aggregates, the platform operator must learn nothing. Deviating from the protocol must not earn a carrier any extra knowledge, and deviations should be detected wherever possible. The company gave acceptable leakage a formal definition: a function that outputs the padded count of shipments per coarse spatio-temporal bucket and nothing finer. It also committed to proving or measuring that bound.

### 5.3 Baseline

The principal engineers started by surveying the literature and testing the technologies then available. They found three families of approach, and none of them met the requirement.

**Generic secure multi-party computation.** Secret-sharing and garbled-circuit frameworks can compute any function without disclosing inputs, but every comparison takes place inside the protocol, which is costly. The company wrote pairwise compatibility (great-circle distance inside a detour tolerance, overlapping time windows, volume and weight capacity, handling class, rate floor) as a Boolean and arithmetic circuit of around 3,100 gates. A leading open-source framework on a three-node cluster was the test bed for TLV-BM-001: three parties with 500 shipments each took 41 minutes, which equals 750,000 cross-party comparisons. Since cost scales with the square of the shipment count, a realistic 5,000 shipments per party would extrapolate to over 60 hours.

**Property-preserving encryption.** Deterministic encryption applied to geocells, and order-preserving encryption applied to time and volume fields, allow ciphertexts to be joined and sorted by a server at database speed. Running published inference attacks on a replayed anonymised lane dataset (TLV-ATK-001) showed the weakness: combining frequency analysis with public road-network knowledge recovered 71% of delivery locations to within one kilometre. The design was therefore turned down on security grounds.

**Trusted third party or enclave-only designs.** A neutral broker could solve the problem in the clear, though the design partners would not accept that on contract. Placing a standard solver inside a trusted execution environment hides its data from the broker, but not its memory access patterns from the host. Controlled-channel and cache attack research suggests that this is unsafe for data-dependent algorithms. The literature gave no figure for what generic oblivious RAM would cost on solver workloads of this structure.

### 5.4 Advance sought

This was to be a protocol design and reference implementation rather than a commercial service. Between three and eight carriers, each with as many as 5,000 shipments per planning window, would be able to get a consolidation plan in under 20 minutes. The agreed bucket-count function would bound leakage, security would hold against a malicious party with abort, and plan quality would stay within 5% of the plaintext optimum in vehicle kilometres saved. That is roughly two orders of magnitude beyond the generic baseline, and it sidesteps the leakage of property-preserving encryption. The novelty would lie in measured trade-offs among pruning ratio, padding overhead, leakage, runtime and plan quality, which could carry over to other multi-party matching problems outside freight.

### 5.5 Technical uncertainties

Several uncertainties were open when the project began. A competent professional could not have resolved any of them from published sources.

**U1. Leakage-bounded pruning.** To reach the required speed, most pairs had to be excluded before the protocol ran in full: shipments would be grouped into coarse buckets, and only pairs in compatible buckets evaluated. Yet bucket occupancy discloses density, and dummy shipments added as padding to hide it increase the work. Open questions: could any bucketing and padding scheme achieve a pruning ratio of at least 100 times while keeping leakage inside a bound that could be formally stated, and, for realistic lane distributions, might the two aims simply be incompatible?

**U2. Access-pattern-oblivious solving.** The question was whether a local-search consolidation solver could run inside a trusted execution environment, given that its memory accesses vary with the data, without the access trace revealing which shipments are adjacent. The overhead also had to leave the 20-minute target reachable. Published oblivious RAM constructions pointed to overheads of several hundred times for this access pattern, enough to defeat the purpose.

**U3. Cost of active security.** Would protection against malicious parties cost less than twice the semi-honest figure once added to the pruned protocol? Nobody could say. The usual methods, cut-and-choose and authenticated sharing, interact with dummy padding in ways that had not been studied in the literature.

**U4. Plan quality under constraint.** Once the solver is oblivious and the pruning is coarse, the optimiser loses information it would normally use. Whether plan quality would stay within 5% of the plaintext optimum was unknown.

### 5.6 Methodology

Method followed the DSIT Guidelines on systematic investigation: a hypothesis, controlled experiments, measured results and documented conclusions. Each experiment was logged in the work-management system (epic TLV-JIRA-CNC-1 and its child tickets) with a written hypothesis and pass criterion, run against a fixed benchmark dataset, and given a recorded result.

The work drew on three datasets. A simulated generator, calibrated to anonymised lane and volume distributions from the three design-partner carriers, made shipments for up to eight simulated carriers. A replay set served only to run the inference attacks. A set of adversarial scenarios let a simulated malicious party attempt to learn other parties' shipments by deviating from the protocol. Plan quality was scored against a plaintext solver on identical shipments. Security was judged through formal argument in the simulation paradigm, automated leakage measurement and attack experiments, and the team used licensed formal-verification and protocol-fuzzing tools, hardware security module emulation and rented cloud capacity, including confidential virtual machines and GPU time for the homomorphic encryption comparison.

### 5.7 Work log

#### Phase 1: Threat model and baselines (8 January to 15 March 2024)

The project opened with a two-week threat-modelling exercise, led by Rhys Ormerod and Dr Zofia Brankovic. Its output was the leakage specification TLV-DES-001, covering the permitted output function, the adversary model (semi-honest at first, malicious with abort in the final design) and the properties that had to be demonstrated. From mid-January, contract protocol engineers from a resourcing agency joined the principal engineers on the baseline implementations.

The team built and measured the generic MPC baseline (TLV-BM-001), writing the compatibility circuit in two frameworks and trying three circuit optimisations. Swapping the great-circle distance for a fixed-point approximation brought the gate count down from about 4,900 to 3,100, with results off by no more than 0.2%. For three parties with 500 shipments each, runtime dropped from 63 minutes to 41 minutes. Circuit tuning alone, then, could not close a gap of two orders of magnitude.

Alongside this, attacks on property-preserving encryption ran (TLV-ATK-001 and TLV-ATK-002). Deterministic geocell encryption fell, with 71% of locations recovered as noted above, and order-preserving encryption of time windows added 9 percentage points on top. The cheapest design was thereby ruled out, and it was fixed that only a padded bucket count, nothing finer, could leave the protocol.

A third baseline came from the plain enclave design: a standard solver ported to a confidential virtual machine, then examined with a page-fault-granularity trace analysis (TLV-ATK-003). That trace let an observer reconstruct which shipment pairs the solver considered together, the very adjacency the protocol must hide. So by the close of Phase 1 the problem was well defined, and all three baselines fell short.

#### Phase 2: Leakage-bounded pruning (18 March to 28 June 2024)

The hypothesis was that, if shipments were first sorted into coarse buckets inside the protocol, only pairs in neighbouring buckets would need exact checking. What remained was deciding how to choose buckets and padding.

*Iteration 2.1, fixed grid (18 March to 12 April).* Shipments went into cells of a fixed geographic grid, split into two-hour windows, and the simulated dataset pruned by 38 times. The leakage analysis (TLV-BM-003) found a problem, though: bucket counts disclosed density, and comparing counts between planning windows showed a partner when one large customer's shipments had moved. An adversary's measured chance of spotting whether that customer was active was above the specification's bound.

*Iteration 2.2, fixed grid with uniform padding (15 April to 10 May).* Padding every bucket to the maximum occupancy kept counts constant. Leakage then met the specification bound, but evaluations rose roughly fourfold and net pruning fell to 9.5 times. Half of U1 was answered: each requirement could be satisfied alone, but not together on a fixed grid. Dr Brankovic and a contract applied cryptographer, who joined in March, formalised the trade-off, and the model is recorded in TLV-DES-004.

*Iteration 2.3, adaptive hierarchical buckets (13 May to 28 June).* A quadtree-style structure replaced the grid. The parties agreed the refinement depth together, using padded counts at the coarser level, and cells were split only where every party had enough shipments for padding to stay cheap. To keep the refinement choice itself leak-free, each cell required a secret-shared threshold comparison, with the number of refinement rounds fixed in advance. Three rounds of parameter search followed, partly on rented GPU instances that evaluated parameter grids in parallel. The result was a pruning ratio of 140 times with leakage inside the bound (TLV-BM-005). U1 was thus resolved in the affirmative, and the first end-to-end figure came out at 83 minutes for 3 parties with 5,000 shipments each, against a target of 20.

---

#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

Most of the saving had come from pruning, so the time that remained was spent in optimisation over the pruned candidate set. The team explored running that stage in an enclave, the subject of U2.

*Iteration 3.1, direct port (1 July to 19 July).* The standard local-search solver was run as-is in a confidential virtual machine with remote attestation, which made it 1.4 times slower than plaintext. The page-granularity attack from Phase 1 was repeated on the pruned data (TLV-ATK-003, extended), and it recovered 54% of shipment adjacency. That confirmed the design was unsafe, as had been expected.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* The team wrapped all the solver's data structures in a Path-ORAM implementation. That stopped the attack, but runtime rose to 310 times plaintext (TLV-BM-007), far outside the target. Profiling pointed to the neighbourhood evaluation, which read many small records for each move, as the main source of cost. The literature's gloomy view of this workload had been right, and the design needed a structural change.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* With a contract enclave engineer who had handled the low-level memory management from June onwards, the principal engineers replaced random access with oblivious sorting-network passes over the candidate set and batched oblivious compare-and-swap for moves. That brought overhead to 11 times plaintext, and the attack failed on every trace in the test set. This was only a partial success, because the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* Data-dependent control flow was taken out of the search. The next move to try was now picked by a fixed schedule that ignored the data. Overhead fell to 3.4 times, but plan quality slipped, with the gap to the plaintext optimum reaching 9.1%, above the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* Adaptivity came back in coarse batches. Each new batch was chosen using only the padded count of improvements from the batch before. This count was added to the leakage specification as a documented output, and TLV-DES-006 shows that it discloses nothing beyond the bucket-count function. At 3.9 times overhead, the plan-quality gap shrank to 3.8% (TLV-BM-008). That resolved U2 and U4: the oblivious solver was viable at a cost that left the target reachable, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

So far the protocol protected only against semi-honest parties. Phase 4 was aimed at U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* Cut-and-choose was applied to the secret-shared bucket-assignment stage. Every injected deviation in the adversarial scenarios was detected, but the stage took 6.2 times its semi-honest runtime. Most of that came from checking dummy shipments, which multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* Cut-and-choose gave way to information-theoretic MACs on the shares, plus one batched check at the close of each stage. Padding dummies are known to the protocol's designers but hidden from the parties, so they needed a bespoke authentication tag; without one, a party could swap a real shipment in for a dummy unnoticed. Overhead fell to 1.7 times (TLV-BM-010), which resolved U3 positively.

*Independent review (28 October to 15 November).* An unconnected UK assurance firm was engaged to review the protocol specification and test the implementation for side channels in the dummy-generation code. Its reviewer identified a timing difference in the dummy-shipment generator, one that depended on how many real shipments a party held and so could have exposed occupancy to a network-level observer. The generator was rewritten to behave in constant time, and the review was repeated on the fix (TLV-REV-001 and TLV-REV-002).

The contract cryptographers and protocol engineers spent this phase working alongside the principal engineers on the security argument. The outcome is the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

In the final phase the pruning stage, the oblivious solver and the active-security checks were combined into one system and measured against the targets.

Tests ran on a cluster of confidential virtual machines across a matrix of three, five and eight parties, each at 2,000 and at 5,000 shipments per party. The results are recorded in TLV-BM-011 and TLV-BM-012, and are tabulated below:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Every one of the three configurations came in under the 20-minute target, inside the 5% quality target and within the leakage bound. When the adversarial scenarios were rerun on the integrated system, each injected deviation was detected and the protocol aborted without giving anything more away. The attack notebooks TLV-ATK-001 to TLV-ATK-004 were run again on the final traces, and none of them recovered more than the permitted output.

A summary of the results went into the final specification, TLV-DES-009. Mr Ormerod reviewed it, and Dr Brankovic and Dr Thorne gave their sign-off on 13 December 2024, which is also the date the project closed.

### 5.8 Outcomes

The advance was achieved. Three obstacles stand in the way of secure freight consolidation: quadratic comparison cost, access-pattern leakage inside an enclave, and the expense of active security. The project showed all three can be managed, reaching under 20 minutes for up to eight carriers with 5,000 shipments each, with leakage confined to the agreed bucket-count function. The negative results also count as knowledge. On realistic lane distributions, fixed-grid bucketing cannot meet both the leakage and pruning requirements. Generic oblivious RAM is about two orders of magnitude too slow for this solver. Cut-and-choose suits protocols with padded dummy records poorly.

### 5.9 Boundaries of the project

Project CONCORD opened on 8 January 2024, with TLV-JIRA-CNC-1 holding the leakage specification and threat model. The final specification was signed off on 13 December 2024, which closed the project. Excluded from the claim are the activities listed below, as being outside the project:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

Work on these began only after 13 December 2024, so it is accounted for outside this claim.

### 5.10 Competent professional statement

The work above was planned and supervised by Dr Zofia Brankovic and Dr Elias Thorne, principal engineers at the company. Dr Brankovic has twelve years in applied secure computation and a doctorate in cryptographic protocols. Dr Thorne has eleven years in confidential computing and a doctorate in trusted systems. Having reviewed this narrative, both confirm in their professional judgement that the uncertainties in section 5.5 were not readily deducible by a competent professional in information security, that the experiments resolved them, and that the project was a genuine advance in cryptographic and confidential computing for multi-party optimisation. Their CVs are in section 7.

---

## 6. Costs Methodology and Schedules

### 6.1 Approach

Costs for Project CONCORD in the accounting period 1 January 2024 to 31 December 2024 are set out in this section. Hollis Treadgold, the Finance Manager, put the figures together, and Kittering R&D Advisory Ltd checked them against payroll, the general ledger, supplier invoices and the work-management system. Every category was tested against the DSIT Guidelines and HMRC's guidance on qualifying expenditure under the SME scheme.

### 6.2 Staff costs

The staff figure is built from gross salary, employer's Class 1 NICs and employer pension contributions, for employees directly and actively working on the project. Bonuses are left out. Each salary is the annualised basic pay for the period, and the NIC and pension amounts come from payroll. Thirty employees appear in the schedule.

Time on Project CONCORD was apportioned in three stages. Engineers and data scientists booked their hours to project tickets, with the epic TLV-JIRA-CNC-1 separated from everything else. For people whose time was not fully captured in tickets, each line manager confirmed a monthly allocation per person, to the nearest ten per cent. The product managers and the chief technology officer fell into that group, since their reviews and decisions were not logged as tickets. Finally, the Finance Manager averaged the twelve monthly allocations and the chief technology officer reviewed the outcome. Only qualifying activity was counted. Design-partner onboarding, customer demonstrations and commercial discussions were recorded separately and excluded.

Each role's apportionment tracks its real work. The chief technology officer's time went on the threat model, the weekly technical review and signing off the specification. Product managers were the technical owners of the leakage specification and the plan-quality metrics. DevOps engineers set up and ran the confidential-computing test clusters and the multi-party harness, while quality assurance engineers wrote the adversarial and leakage-measurement tests. The machine-learning engineers and data scientists built the simulated shipment generators, the plaintext reference solver and the plan-quality analysis.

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

**Contracted-out research and development: £25,900.** Halden Assurance Ltd, an unconnected UK security assurance firm, was engaged to review the protocol and test the implementation for side channels. The claim includes only invoiced charges for work directly connected with the project, and the company chose what was tested. Two invoices make up the total: £19,400 for the independent protocol and implementation review (28 October to 15 November 2024) and £6,500 for a laboratory side-channel testing session on the enclave hardware.

**Consumables: £2,300.** The total is made up of hardware secure-element development boards (£1,400) and smart cards for prototype authentication tests (£900). Both were used up in the Phase 3 and Phase 4 experiments.

**Software: £85,500.** Three licences were used directly in the research: a formal-verification toolchain that checked the protocol state machines (£41,000), a hardware security module emulation suite used until the enclave hardware arrived (£28,500), and a protocol fuzzing licence in use across Phase 4 (£16,000). They are specific to the security engineering team and this project, and company-wide software is not included.

**Data licences and cloud computing: £50,900.** This covers the rented cloud capacity behind the experiments. Confidential virtual machine instances, used for the enclave and multi-party benchmarks, account for £31,400. GPU instances, which ran the Iteration 2.3 parameter search and the homomorphic encryption comparison, account for £12,600. Storage and data transfer for the simulated datasets and benchmark outputs account for £6,900. Production hosting of Tolvane Dispatch is excluded.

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

The company counts as a medium-sized enterprise under the SME definition. It has no linked or partner enterprises whose figures would alter that. The PAYE and NIC cap, which applies only to the payable credit of loss-making companies, has no bearing on this claim. The claimed benefit is **£336,418**.

### 6.6 R&D intensity

R&D intensity, as reported in the scheme information, is qualifying expenditure of £1,564,736 over total relevant expenditure of £13,434,000, giving **11.7%**. Over the same period, turnover was £12,620,000 and trading profit before R&D relief was £302,000.

---

## 7. Appendices

### 7.1 Competent professionals

**Dr Zofia Brankovic, Principal Engineer (ref S21).** Her background is a DPhil in cryptographic protocols and twelve years in applied cryptography and secure computation: four years as a postdoctoral researcher in a university cryptography group, then four years as a security protocol engineer at a payments technology company. She joined Tolvane in March 2023 and has nine peer-reviewed publications on secure multi-party computation and oblivious data structures. She led the cryptographic design of Project CONCORD, the leakage specification and the security argument.

**Dr Elias Thorne, Principal Engineer (ref S26).** A PhD in trusted systems, followed by eleven years in confidential computing and hardware security. Five years as a research engineer on hardware attestation for an embedded systems vendor, then three years as a security architect for a cloud infrastructure provider, before joining Tolvane in May 2023. Six publications cover side-channel resistance and trusted execution environments. In Phase 3 he led the enclave solver work, and in Phase 4 the independent review.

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

Selected team members' project hours and contracted hours for October 2024, drawn from the work-management system and the monthly allocation record. Each person's hours are in line with the average apportionment in the cost schedule.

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

I confirm that, as far as I know and believe, everything in this claim is correct and complete. The project costs claimed were incurred between 1 January 2024 and 31 December 2024, and the company keeps the records listed in the evidence index.

Marguerite Dunnock, Finance Director
Date: 23 September 2025
