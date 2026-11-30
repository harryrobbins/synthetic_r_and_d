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

During the period the company carried out one research and development project, which falls under **information security**: *Project CONCORD, a privacy-preserving protocol for cross-carrier load consolidation*. Its goal was to let rival road haulage carriers work out a joint consolidation plan from their pooled shipment books, while no carrier, the platform operator or any other third party could see another carrier's shipments, rates or customer locations. Meeting that goal required advances in secure multi-party computation, oblivious data access inside trusted execution environments, and quantification of residual leakage. Published techniques applied directly could not deliver these advances at the scale and latency the logistics setting demands.

### Contents of this pack

1. Cover sheet and claim summary
2. Claim notification
3. Additional Information Form (AIF)
4. Company background
5. Technical narrative
6. Costs methodology and schedules
7. Appendices: competent professional, evidence index, timesheet extract, supplier list and declaration

### Basis of preparation

The claim has been prepared by Kittering R&D Advisory Ltd from the company's project records, work-management exports, benchmark reports and interviews with the technical leads. It follows the DSIT Guidelines on what counts as research and development for tax purposes. Every figure comes from the schedules in section 6.

---

## 2. Claim Notification

For this accounting period, a claim notification form was **not required**.

Advance notice to HMRC is needed by companies that have made no R&D relief claim in any of the three accounting periods before the claim period, and by companies whose earlier claims fall outside that window. Tolvane Systems Ltd has claimed before, so it is not a first-time claimant. Relief was claimed for the periods ended 31 December 2022 and 31 December 2023, both within the previous three years. For the period 1 January 2024 to 31 December 2024, the company is therefore outside the notification requirement.

| Item | Detail |
|---|---|
| Company | Tolvane Systems Ltd (ZZ562799) |
| Period of claim | 1 January 2024 to 31 December 2024 |
| Most recent previous claim | Accounting period ended 31 December 2023, submitted 18 September 2024 |
| Earlier claim | Accounting period ended 31 December 2022, submitted 29 June 2023 |
| Notification required | No |
| Claim filed | 23 September 2025, within the period permitted for a company tax return amendment |

Kittering R&D Advisory Ltd, the company's agent, checked this position against the claim history in its client file. The claim is submitted through the company's corporation tax return for the period, and the Additional Information Form reproduced in section 3 accompanies it.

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

Principal Engineer Dr Zofia Brankovic has a doctorate in cryptographic protocols and twelve years of work in applied cryptography and secure computation. Dr Elias Thorne, also a Principal Engineer, has a doctorate in trusted systems and eleven years of experience in confidential computing and hardware security. Section 7 contains both curricula vitae.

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

Only one project was carried out by the company in the period.

#### Project 1: Project CONCORD, privacy-preserving cross-carrier load consolidation

**Main field of science or technology.** Information security, covering applied cryptography (secure multi-party computation), confidential computing in trusted execution environments, and measuring information leakage in optimisation workloads. Combinatorial optimisation under restricted information also featured, but only as a way of testing the security results, not as an objective in its own right.

**Baseline.** When the project started, published work on computing over data held by mutually distrusting parties fell into three families. Generic secret-sharing and garbled-circuit frameworks give strong confidentiality but run every pairwise comparison inside the secure protocol. Property-preserving encryption, meaning deterministic and order-preserving schemes, scales well but leaks equality and order, and published inference attacks exploit that leakage. Trusted-broker designs work, but they need a third party that carriers will not accept. The company benchmarked a leading open-source MPC framework (TLV-BM-001): it took 41 minutes to assess shipment compatibility for three parties with 500 shipments each, and the cost grows quadratically. No published protocol produced a consolidation plan for several thousand shipments per party inside a daily planning window while limiting what each party learns.

**Advance sought.** The aim was a protocol and reference implementation that lets three to eight competing carriers, each holding up to 5,000 shipments per planning window, compute a joint load-consolidation plan in under 20 minutes. Each party would learn only its own assignments and a quantified, bounded leakage profile, and the design would stay secure against a malicious participant with abort. The novelty was the combination of leakage-bounded pruning, an access-pattern-oblivious solver in a trusted execution environment, and low-overhead active-security checking. Together, these were expected to shift the achievable operating point by roughly two orders of magnitude.

**Uncertainties.** Nobody knew whether coarse spatio-temporal bucketing with padding could cut compatibility evaluations by at least 100 times while keeping leakage inside a formally stated bound, given that padding and pruning work against each other. Nobody knew whether a local-search solver, whose memory accesses vary with the data, could run in an enclave without revealing adjacency structure through those accesses, or whether hiding that structure would cost only a practical multiple of plaintext runtime. It was also unclear whether active-security checking could be added for less than twice the semi-honest cost, and whether plan quality under these constraints would stay within 5% of an unconstrained optimum. A competent professional could not work out these outcomes from the published literature.

**How and when the uncertainties were resolved.** From January to December 2024 the company ran fourteen controlled experiments, logged as TLV-BM-001 to TLV-BM-012 and TLV-ATK-001 to TLV-ATK-004. Fixed-grid bucketing (March to April) failed the leakage test. Adaptive hierarchical buckets with padding (May to June) pruned 140 times within the target bound. Enclave solver variants (June to September) went from a 310-fold slowdown to 3.4-fold, with a 3.8% plan-quality gap against plaintext. Active-security checking (September to October) fell from 6.2 times to 1.7 times overhead. Integrated benchmarks in November and December reached 19 minutes 40 seconds for eight parties with 5,000 shipments each, and the final specification TLV-DES-009 was signed off on 13 December 2024.

---

## 4. Company Background

### 4.1 The business

Incorporated on 9 June 2011, Tolvane Systems Ltd builds software for road freight and warehousing. Its products are **Tolvane Dispatch**, a cloud route-planning and dispatch platform, **Tolvane Forecast**, a demand-forecasting service for contract logistics, and **Tolvane Dock**, a control layer for warehouse robotics. About sixty hauliers and third-party logistics providers in the UK and Ireland use the company's products, most under multi-year subscriptions. The period's revenue was £12,620,000, roughly 78% of it from subscriptions.

The company's technical approach treats optimisation as its core intellectual property, and keeps the data carriers are willing to put on the platform secure. As the customer base expanded, hauliers kept asking for a way to share spare vehicle capacity with other carriers on the same lanes. The idea has clear commercial appeal, since empty running on UK return legs is often put at between a quarter and a third of vehicle kilometres. It is also risky for the participants, as shipment books expose customer identities, delivery locations and negotiated rates. No customer would release such data to a competitor or to the platform operator in readable form. Project CONCORD grew out of that tension.

### 4.2 Ownership and group structure

Ownership is split between the founder and chief executive, Aldous Penhale-Wray (48%), Hargreave Rowe Growth Partners LP, a growth equity fund (31%), and current and former employees, through an enterprise management incentive scheme and direct holdings (21%). Hargreave Rowe has no other stake in the freight software sector, and for SME purposes it is neither a connected nor a partner enterprise. Tolvane Systems Ltd has no subsidiaries and sits in no group. At period end it had 137 employees and turnover of £12,620,000, and its balance sheet total was under the medium-sized enterprise ceiling.

### 4.3 Funding

The company makes a profit and funds itself. Project CONCORD received no grant money, and the company drew no Innovate UK or other public funding in the period. Hargreave Rowe's equity investment in 2021 paid for general growth and was not linked to this project. Trading profit before R&D relief was £302,000, struck after R&D costs had been charged to the profit and loss account.

### 4.4 Technical organisation

About ninety engineers work in five groups: platform and infrastructure, optimisation and machine learning, product engineering, quality assurance, and security engineering. The security engineering team stayed small until 2023, when two principal engineers with cryptographic backgrounds, Dr Zofia Brankovic and Dr Elias Thorne, joined it. They directed the technical work on Project CONCORD and are the competent professionals for this claim.

Five groups contributed to the project team. Principal engineers and the company's machine-learning engineers designed and built the protocols and solver variants. Software and DevOps engineers put together the multi-party test harness, the enclave deployment pipeline and the benchmark infrastructure. Quality assurance engineers wrote the adversarial test suites, including the tooling that measured leakage. Data scientists created the simulated shipment generators and the plan-quality metrics. Product managers were the technical owners of customer requirements and of the leakage specification agreed with three design-partner carriers. The chief technology officer, Rhys Ormerod, defined the threat model and chaired the weekly technical review.

The permanent team was joined for set periods by specialist resource, including contract cryptographers and protocol engineers provided through a technical resourcing agency. They worked within the company's engineering process, under the principal engineers' direction.

### 4.5 Facilities and tools

The team is based at the company's Marlowe Court offices, where there is a hardware laboratory with attestation-capable servers, secure-element development boards and a small bench for fault and timing measurements. Bigger experiments ran on rented cloud infrastructure, including confidential virtual machines and GPU-equipped instances for the homomorphic encryption benchmarks. The project also depended on specialist software licences for formal verification, hardware security module emulation and protocol fuzzing, which section 6 describes.

### 4.6 Design-partner arrangements

In 2023 three carriers, recorded in project files as Partners A, B and C, agreed to serve as design partners. They supplied anonymised lane and volume distributions rather than live shipment data, and they reviewed the leakage specification. They paid nothing towards the work and gained no rights in its outputs. Their role was confined to setting requirements and reviewing the leakage bounds the company planned to offer.

### 4.7 Previous R&D

In earlier years the company claimed R&D relief for the optimisation engine behind Tolvane Dispatch and for a forecasting model in Tolvane Forecast. Project CONCORD stands apart from both: it shares no code with them beyond a geometry library, and it marks the company's first venture into secure computation.

---

## 5. Technical Narrative

### 5.1 Overview

Project CONCORD, the only project in the claim, is covered here. The section runs through the problem and the baseline, the advance sought, the technical uncertainties, the methodology, a chronological account of the work across five phases, the project's boundaries, and the competent professionals' statement. Citations of the form TLV-BM-nnn (benchmark reports), TLV-ATK-nnn (attack notebooks), TLV-DES-nnn (design documents) and TLV-JIRA-CNC-nnn (work-management epics) are indexed in section 7.

Work on the project began on 8 January 2024 and ended on 13 December 2024. Requirements discussions with the design-partner carriers were held in the second half of 2023, before the period, and no claim is made for them.

### 5.2 The problem

Normally, a haulier running a part-loaded vehicle on a lane where a rival has spare demand cannot take up the match, since neither side can compare shipment books without revealing them. The computation is a multi-party consolidation problem. Each of *n* carriers holds shipments, and each shipment carries an origin and destination, a collection window, a delivery window, a volume and weight, a handling class and a reserve rate. The joint goal is an assignment of shipments to vehicles across all carriers that cuts total vehicle kilometres, respecting compatibility constraints and each carrier's minimum acceptable rate.

The security demands are the hard part. Each carrier may learn only the shipments allocated to its own vehicles, including the pickup details of any partner shipment it carries, and nothing about shipments that were not matched to it. The platform operator may learn nothing beyond agreed aggregates. A carrier that departs from the protocol must gain no extra knowledge by doing so, and deviations should be caught where possible. The company set acceptable leakage formally: a function that reveals the padded number of shipments in each coarse spatio-temporal bucket and nothing more precise. It committed to proving or measuring that bound.

### 5.3 Baseline

Before work began, the company's principal engineers reviewed the literature and tested the technologies on offer. There were three families of approach, and none satisfied the requirement.

**Generic secure multi-party computation.** Frameworks built on secret sharing and garbled circuits can evaluate any function without exposing inputs. The price is that every comparison runs inside the protocol. The company encoded pairwise compatibility (great-circle distance within a detour tolerance, overlapping time windows, volume and weight capacity, handling class, rate floor) as a Boolean and arithmetic circuit of about 3,100 gates. On a three-node cluster, TLV-BM-001 ran a leading open-source framework and took 41 minutes for three parties with 500 shipments each, equal to 750,000 cross-party comparisons. Because cost grows with the square of the shipment count, a realistic 5,000 shipments per party extrapolates to more than 60 hours.

**Property-preserving encryption.** Deterministic encryption of geocells and order-preserving encryption of time and volume fields let a server join and sort ciphertexts at database speed. The company reproduced published inference attacks against a replayed anonymised lane dataset (TLV-ATK-001). Frequency analysis, together with public road-network knowledge, placed 71% of delivery locations to within one kilometre. The approach was consequently rejected on security grounds.

**Trusted third party or enclave-only designs.** A neutral broker could run the optimiser in the clear, but the design partners ruled this out on contractual grounds. A standard solver inside a trusted execution environment removes the broker's view, yet the host can still watch memory access patterns. The literature on controlled-channel and cache attacks suggests that this is unsafe for data-dependent algorithms. For problems with this structure, the literature did not document the cost of generic oblivious RAM for solver workloads.

### 5.4 Advance sought

The advance was a protocol design with a reference implementation, not a commercial service. It would let between three and eight carriers, each with up to 5,000 shipments per planning window, obtain a consolidation plan in under 20 minutes. Leakage would be bounded by the agreed bucket-count function, the design would resist a malicious party with abort, and plan quality would sit within 5% of the plaintext optimum, measured in vehicle kilometres saved. That operating point lies about two orders of magnitude past what the generic baseline manages, and it avoids the leakage that comes with property-preserving encryption. The contribution would be fresh knowledge on how far these techniques can be combined, shown through measured trade-offs among pruning ratio, padding overhead, leakage, runtime and plan quality, and transferable to other multi-party matching problems beyond freight.

### 5.5 Technical uncertainties

At the start of the project, the following uncertainties were open, and no competent professional could settle them from published sources.

**U1. Leakage-bounded pruning.** The only credible route to the required speed was to skip most pairs inside the protocol: shipments would first be grouped into coarse buckets, and only pairs in compatible buckets would be evaluated. But bucket occupancy reveals density, and padding buckets with dummy shipments to conceal it adds work. It was unknown whether any bucketing and padding scheme could reach a pruning ratio of at least 100 times while keeping leakage within a formally stated bound, or whether the two demands could not be met together on realistic lane distributions.

**U2. Access-pattern-oblivious solving.** Nobody knew whether a local-search consolidation solver, whose memory accesses depend on the data, could run in a trusted execution environment without leaking the shipments' adjacency structure through its access trace, and at an overhead that kept the 20-minute target within reach. Published oblivious RAM constructions implied overheads of several hundred times for this access pattern, which would defeat the purpose.

**U3. Cost of active security.** Whether security against malicious parties could be added to the pruned protocol for less than twice the semi-honest cost was not known. Standard techniques, cut-and-choose and authenticated sharing, interact with dummy padding in ways the literature had not analysed.

**U4. Plan quality under constraint.** An oblivious solver and coarse pruning both discard information that the optimiser would ordinarily rely on. It was unclear whether plan quality would still fall within 5% of the plaintext optimum.

### 5.6 Methodology

The team followed the systematic investigation method set out in the DSIT Guidelines: hypotheses, controlled experiments, measured results and recorded conclusions. Each experiment carried a written hypothesis and pass criterion in the work-management system (epic TLV-JIRA-CNC-1 and its child tickets), together with a fixed benchmark dataset and a logged result.

Three datasets were used. The first came from a simulated generator, calibrated to anonymised lane and volume distributions from the three design-partner carriers, which produced shipments for up to eight simulated carriers. The second was a replay set used solely for the inference attacks. The third held adversarial scenarios in which a simulated malicious party tried to learn another party's shipments by departing from the protocol. Plan quality was checked against a plaintext solver run on the same shipments. Security was assessed through a mix of formal argument in the simulation paradigm, automated leakage measurement and attack experiments. Specialist licensed tools for formal verification and protocol fuzzing, hardware security module emulation, and rented cloud capacity (confidential virtual machines and GPU time for the homomorphic encryption comparison) all supported the work.

### 5.7 Work log

#### Phase 1: Threat model and baselines (8 January to 15 March 2024)

A two-week threat-modelling exercise, led by Rhys Ormerod and Dr Zofia Brankovic, opened the work. It produced the leakage specification TLV-DES-001, which set out the permitted output function, the adversary model (semi-honest first, and malicious with abort in the final design) and the properties to be shown. Contract protocol engineers arrived through a resourcing agency from mid-January and worked with the principal engineers on the baseline implementations.

The generic MPC baseline was built and measured (TLV-BM-001). The compatibility circuit was implemented in two frameworks, and three circuit optimisations were tried. One replaced the great-circle distance with a fixed-point approximation, cutting the gate count from about 4,900 to 3,100 with no change in results beyond a 0.2% error. Runtime for three parties with 500 shipments each fell from 63 minutes to 41 minutes. That showed circuit optimisation by itself could not bridge a gap of two orders of magnitude.

At the same time, the team ran inference attacks against property-preserving encryption (TLV-ATK-001 and TLV-ATK-002). Deterministic geocell encryption was broken, with 71% of locations recovered as noted above. Order-preserving encryption of time windows contributed a further 9 percentage points. These findings ruled out the cheapest design and established that nothing finer than a padded bucket count could leave the protocol.

The third baseline was the plain enclave design. A standard solver was ported into a confidential virtual machine, and a page-fault-granularity trace analysis was applied to it (TLV-ATK-003). From the trace, an observer could rebuild which shipment pairs the solver handled together, which is exactly the adjacency structure the protocol has to conceal. By the end of Phase 1 the problem was clear, and none of the three baselines met it.

#### Phase 2: Leakage-bounded pruning (18 March to 28 June 2024)

The working hypothesis was that, once shipments were placed into coarse buckets inside the protocol, only pairs in neighbouring buckets would need exact evaluation. The open question was how to choose the buckets and the padding.

*Iteration 2.1, fixed grid (18 March to 12 April).* Shipments were assigned to cells of a fixed geographic grid crossed with two-hour windows, giving a pruning ratio of 38 times on the simulated dataset. The leakage analysis (TLV-BM-003), though, showed that bucket counts exposed density, and that comparing counts across planning windows let a partner work out when one large customer's shipments were moving. An adversary's measured advantage in guessing whether a given customer was active went beyond the bound in the specification.

*Iteration 2.2, fixed grid with uniform padding (15 April to 10 May).* Each bucket was padded up to the maximum occupancy, so counts stayed constant. Leakage dropped to the specification bound, but the padding multiplied the evaluations by roughly four, leaving net pruning at only 9.5 times. That settled half of U1: each requirement could be met alone, but not both together on a fixed grid. Dr Brankovic and a contract applied cryptographer, who had joined in March, built a formal model of the trade-off, which was written up as TLV-DES-004.

*Iteration 2.3, adaptive hierarchical buckets (13 May to 28 June).* The team switched to a quadtree-style structure, with the parties jointly choosing the refinement depth from padded counts at the coarser level. Cells were refined only where every party held enough shipments for padding to stay cheap. To keep the refinement decision itself leak-free, each cell needed a secret-shared threshold comparison, and the number of refinement rounds was fixed beforehand. After three rounds of parameter search, partly run on rented GPU instances to evaluate parameter grids in parallel, the scheme reached a pruning ratio of 140 times with leakage inside the bound (TLV-BM-005). This settled U1 in the affirmative and produced the first end-to-end figure: 3 parties with 5,000 shipments each in 83 minutes, against a target of 20.

---

#### Phase 3: Oblivious solver in a trusted execution environment (1 July to 20 September 2024)

Since pruning delivered most of the reduction, the time still left lay in the optimisation phase, which worked on the pruned candidate set. The team looked at running that phase inside an enclave, under U2.

*Iteration 3.1, direct port (1 July to 19 July).* A standard local-search consolidation solver was moved into a confidential virtual machine with remote attestation. It ran 1.4 times slower than plaintext. Repeating the Phase 1 page-granularity attack on the pruned data (TLV-ATK-003, extended) reconstructed 54% of shipment adjacency. As expected, the design was unsafe.

*Iteration 3.2, generic oblivious RAM (22 July to 9 August).* Every solver data structure was wrapped in a Path-ORAM implementation. The attack no longer worked, but runtime came out 310 times slower than plaintext (TLV-BM-007), well beyond target. Profiling traced most of the cost to the solver's neighbourhood evaluation, which touched many small records on every move. The pessimism in the literature about this workload was therefore justified, and a structural change was required.

*Iteration 3.3, oblivious neighbourhood evaluation (12 August to 30 August).* The principal engineers, working with a contract enclave engineer who had provided the low-level memory-management work since June, swapped random access for oblivious sorting-network passes over the candidate set, and for batched oblivious compare-and-swap on moves. Overhead dropped to 11 times plaintext. The attack succeeded on none of the traces in the test set. The result was only partial, since the target overhead was about 4 times.

*Iteration 3.4, data-independent move schedule (2 September to 12 September).* The team stripped out the data-dependent control flow from the search, so that the next move to try came from a fixed schedule rather than from the data. Overhead dropped to 3.4 times, yet plan quality suffered as well: the gap to the plaintext optimum widened to 9.1%, beyond the 5% target of U4.

*Iteration 3.5, batched adaptive scheduling (13 September to 20 September).* The schedule became adaptive in coarse batches. The only input used to pick each next batch was the padded count of improvements found in the batch before. That count was written into the leakage specification as a documented output, and TLV-DES-006 demonstrates that it reveals nothing beyond the bucket-count function. The plan-quality gap narrowed to 3.8% at 3.9 times overhead (TLV-BM-008). U2 and U4 were both resolved this way: the oblivious solver was feasible at a cost that kept the target in reach, and plan quality was acceptable.

#### Phase 4: Active security and independent review (23 September to 15 November 2024)

Up to this point the protocol had only secured the semi-honest model. Phase 4 took on U3.

*Iteration 4.1, cut-and-choose on the pruning stage (23 September to 11 October).* A cut-and-choose construction was applied to the secret-shared bucket-assignment stage. It caught every injected deviation in the adversarial scenarios, but that stage ran at 6.2 times its semi-honest runtime, chiefly because checking dummy shipments multiplied the number of opened circuits (TLV-BM-009).

*Iteration 4.2, authenticated sharing with batched checks (14 October to 1 November).* The team swapped cut-and-choose for information-theoretic MACs on the shares, with one batched check at the end of each stage. The padding dummies are public to the protocol's designers but secret to the parties, so they needed a bespoke authentication tag. That tag stopped a party from quietly substituting a real shipment for a dummy. Overhead dropped to 1.7 times (TLV-BM-010), and U3 was resolved positively.

*Independent review (28 October to 15 November).* The company hired an unconnected UK assurance firm to check the protocol specification and to look for side channels in the dummy-generation code. The reviewer found a timing difference in the dummy-shipment generator that varied with the number of real shipments held, which could have revealed occupancy to a network-level observer. The generator was rewritten to run in constant time, and the review was run again on the fix (TLV-REV-001 and TLV-REV-002).

Throughout this phase, the contract cryptographers and protocol engineers collaborated with the principal engineers on the security argument, which was set down as the simulation-based proof sketch in TLV-DES-008.

#### Phase 5: Integration, benchmarking and closure (18 November to 13 December 2024)

The last phase brought together the pruning stage, the oblivious solver and the active-security checks, and measured the combined system against the targets.

The test matrix spanned three, five and eight parties, with 2,000 and 5,000 shipments per party in each configuration, run on a cluster of confidential virtual machines. Results are in TLV-BM-011 and TLV-BM-012:

| Parties | Shipments per party | Runtime | Plan-quality gap | Leakage within bound |
|---|---:|---|---:|---|
| 3 | 5,000 | 14 min 20 s | 3.6% | Yes |
| 5 | 5,000 | 17 min 05 s | 3.8% | Yes |
| 8 | 5,000 | 19 min 40 s | 4.1% | Yes |

Each of the three configurations met the 20-minute target, the 5% quality target and the leakage bound. The adversarial scenarios were run again on the integrated system: every injected deviation was caught, and the protocol aborted without revealing anything further. Attack notebooks TLV-ATK-001 to TLV-ATK-004 were executed again on the final traces, and none recovered more than the permitted output.

The results were pulled together in the final specification, TLV-DES-009. Mr Ormerod reviewed it, and Dr Brankovic and Dr Thorne signed it off on 13 December 2024, the day the project was closed.

### 5.8 Outcomes

The project delivered its advance. It showed that the three obstacles that make secure freight consolidation impractical (quadratic comparison cost, access-pattern leakage inside an enclave, and the cost of active security) can be brought down to a runtime under 20 minutes for up to eight carriers with 5,000 shipments each, with no leakage beyond the agreed bucket-count function. It also produced documented negative results, which count as knowledge in their own right. Fixed-grid bucketing cannot meet the leakage and pruning requirements together on realistic lane distributions. Generic oblivious RAM runs roughly two orders of magnitude too slow for this solver. Cut-and-choose is a poor fit for protocols with padded dummy records.

### 5.9 Boundaries of the project

The project started on 8 January 2024, when TLV-JIRA-CNC-1 was opened to cover the leakage specification and threat model. It finished on 13 December 2024, when the final specification was signed off. These activities lay outside the project and are excluded from the claim:

- productisation of the protocol as a feature of Tolvane Dispatch, including tenant onboarding, user interface and billing;
- integration with carriers' transport management systems;
- operational monitoring, service-level work and customer support;
- commercial and contractual negotiations with design-partner carriers;
- marketing and sales work on the planned consolidation service.

None of this work started before 13 December 2024, and it is accounted for outside this claim.

### 5.10 Competent professional statement

Dr Zofia Brankovic and Dr Elias Thorne, both principal engineers at the company, planned and oversaw the work described above. Dr Brankovic has a doctorate in cryptographic protocols and has worked in applied secure computation for twelve years. Dr Thorne has a doctorate in trusted systems and eleven years' experience in confidential computing. Each has read this narrative and states, in their professional judgement, that the uncertainties in section 5.5 could not readily have been deduced by a competent professional in information security, that the experiments described resolved them, and that the project delivered a genuine advance in cryptographic and confidential computing for multi-party optimisation. Section 7 holds their curricula vitae.

---

## 6. Costs Methodology and Schedules

### 6.1 Approach

The costs here belong to Project CONCORD and cover the accounting period 1 January 2024 to 31 December 2024. Finance Manager Hollis Treadgold compiled them, and Kittering R&D Advisory Ltd reviewed them against payroll, the general ledger, supplier invoices and the work-management system. Each category was tested against the DSIT Guidelines and HMRC's guidance on qualifying expenditure for the SME scheme.

### 6.2 Staff costs

Staff costs cover gross salary, employer's Class 1 National Insurance contributions and employer pension contributions for employees who were directly and actively engaged on the project. Bonuses are excluded. Salary is the employee's annualised basic pay for the period, and employer NIC and pension come from payroll records. Thirty employees are included.

Each employee's share of time on Project CONCORD was fixed in three steps. First, engineers and data scientists logged time against project tickets in the work-management system, with the project epic (TLV-JIRA-CNC-1) kept apart from all other work. Second, each line manager checked the monthly total per person and confirmed a monthly allocation, rounded to the nearest ten per cent, for anyone whose time was not fully captured in tickets. Product managers and the chief technology officer were in this group, because their project work included reviews and decisions that were never logged as tickets. Third, the Finance Manager averaged the twelve monthly allocations, and the chief technology officer reviewed the result. Only time on qualifying activity counted. Time spent onboarding the design partners, running customer demonstrations and holding commercial discussions was recorded separately and left out.

The chief technology officer's apportionment reflects time on the threat model, the weekly technical review and the specification sign-off. Product managers' apportionment reflects their work as technical owners of the leakage specification and the plan-quality metrics. DevOps engineers built and ran the confidential-computing test clusters and the multi-party harness. Quality assurance engineers wrote the adversarial and leakage-measurement tests. Machine-learning engineers and data scientists produced the simulated shipment generators, the plaintext reference solver and the plan-quality analysis.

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

**Contracted-out research and development: £25,900.** The company hired Halden Assurance Ltd, an unconnected UK security assurance firm, to review the protocol and test the implementation for side channels. The amounts claimed are the invoiced charges for work directly tied to the project, and the company decided what was tested. The invoices are £19,400 for the independent protocol and implementation review (28 October to 15 November 2024) and £6,500 for a laboratory side-channel testing session on the enclave hardware.

**Consumables: £2,300.** Secure-element development boards (£1,400) and smart cards used in prototype authentication tests (£900), both consumed in the experiments in Phases 3 and 4.

**Software: £85,500.** Licences used directly in the research: a formal-verification toolchain for checking the protocol state machines (£41,000), a hardware security module emulation suite used before the enclave hardware was available (£28,500), and a protocol fuzzing licence used throughout Phase 4 (£16,000). The licences belong to the security engineering team and the project, and company-wide software is left out.

**Data licences and cloud computing: £50,900.** Rented cloud capacity for running the experiments: confidential virtual machine instances for the enclave and multi-party benchmarks (£31,400), GPU instances for the parameter search in Iteration 2.3 and the homomorphic encryption comparison (£12,600), and storage and data transfer for the simulated datasets and benchmark outputs (£6,900). Production hosting of Tolvane Dispatch is not included.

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

Under the SME definition the company is a medium-sized enterprise, with no linked or partner enterprises whose data would change that status. The PAYE and NIC cap does not apply to it, since that cap only concerns the payable credit of loss-making companies. The claimed benefit is **£336,418**.

### 6.6 R&D intensity

For the scheme information, R&D intensity is stated as qualifying expenditure of £1,564,736 divided by total relevant expenditure of £13,434,000, which gives **11.7%**. Turnover for the period was £12,620,000, and trading profit before R&D relief was £302,000.

---

## 7. Appendices

### 7.1 Competent professionals

**Dr Zofia Brankovic, Principal Engineer (ref S21).** Holds a DPhil in cryptographic protocols and has twelve years in applied cryptography and secure computation. Spent four years as a postdoctoral researcher in a university cryptography group and four years as a security protocol engineer at a payments technology company, joining Tolvane in March 2023. Has nine peer-reviewed publications on secure multi-party computation and oblivious data structures. Led the cryptographic design of Project CONCORD, along with the leakage specification and the security argument.

**Dr Elias Thorne, Principal Engineer (ref S26).** Holds a PhD in trusted systems and has eleven years in confidential computing and hardware security. Worked as a research engineer on hardware attestation for an embedded systems vendor (five years) and as a security architect for a cloud infrastructure provider (three years), joining Tolvane in May 2023. Has six publications on side-channel resistance and trusted execution environments. Led the enclave solver work in Phase 3 and the independent review in Phase 4.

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

This extract comes from the work-management system and the monthly allocation record for selected team members. It sets project hours against contracted hours for October 2024. Each person's hours match the average apportionment in the cost schedule.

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

To the best of my knowledge and belief, the information in this claim is correct and complete. The project costs claimed were incurred in the accounting period 1 January 2024 to 31 December 2024, and the company holds the records cited in the evidence index.

Marguerite Dunnock, Finance Director
Date: 23 September 2025
