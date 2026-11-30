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