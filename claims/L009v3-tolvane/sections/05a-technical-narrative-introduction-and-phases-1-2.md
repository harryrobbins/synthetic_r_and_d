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