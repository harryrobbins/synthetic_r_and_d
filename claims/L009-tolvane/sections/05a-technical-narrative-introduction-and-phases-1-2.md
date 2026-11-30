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
