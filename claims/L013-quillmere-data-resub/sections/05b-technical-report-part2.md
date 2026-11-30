#### February to March 2025: online key rotation

The first rotation design, on 4 February 2025 (QDS-ADR-11), re-encrypted segments in a background thread. In the benchmark of 20 February (QDS-BM-04) the 99th percentile latency rose above four seconds during rotation, because re-encryption competed with compaction for disk bandwidth. The design was dropped.

The second design (QDS-ADR-13, 27 February 2025) did the re-encryption as part of compaction, at a limited rate, and kept a manifest recording the key version of each segment. On 28 March 2025 (QDS-BM-05) the 99th percentile latency stayed below 380 milliseconds during rotation. Processes were killed 1,200 times during rotation and no segment was left undecryptable.

#### April to June 2025: audit log

In April 2025 the team prototyped a hash-chained audit log for each partition with periodic Merkle checkpoints. A review on 6 May 2025 (QDS-ADR-17) found that the chain lost continuity when a partition moved to another node. The team replaced this with signed hand-over records: the outgoing owner signs a final checkpoint and the incoming owner starts its chain from it. The result was checked across 500 rebalancing events, including rebalances during key rotation, and verification succeeded each time (QDS-BM-07, 12 June 2025).

In the second half of June the three capabilities were tested together and the leakage and throughput measurements repeated on the combined build (QDS-BM-08, 24 June 2025). The design and results were handed to product engineering on 27 June 2025 (QDS-HO-01).

### 5.7 Results

The project met its targets. Windowed grouping and joins over encrypted keys ran at 64% of plaintext throughput with leakage limited to adjacent window pairs. Key rotation kept 99th percentile latency below 380 milliseconds, with no undecryptable segments after 1,200 injected failures. The audit log stayed verifiable across 500 rebalancing events. Several approaches did not work, and the reasons are recorded in the reports listed in section 07.

### 5.8 Why a competent professional could not simply have known the answer

The competent professionals did not know at the outset whether the targets could be met. The published work on encrypted search did not cover streaming windows, state stores or rebalancing, and no available product did. The team had to build and test candidate designs to find out. The failures of the static tag design, the salted design, the first rotation design and the first audit design show that the answers were not obvious.

### 5.9 Work included in the claim

- **Design and prototyping:** the principal engineers, senior software engineers and software engineer, apportioned as shown in section 06.
- **Attack harness and leakage analysis:** the ML engineer, the data scientist and contractors with cryptography and statistics skills.
- **Test infrastructure and fault injection:** the DevOps engineer, the QA engineer and contract test engineers; cloud compute, storage and licensed datasets.
- **Direction and requirements:** the Chief Technology Officer and the product manager (threat model and measurable criteria).
- **Tools and consumables:** fuzzing, profiling, code analysis and statistical software; hardware security tokens and readers used in key ceremony tests.

### 5.10 Start and end of the project

The project started on 1 July 2024 and ended on 27 June 2025, when the designs and results were handed to product engineering (QDS-HO-01). Productisation, documentation, customer onboarding, pricing and release packaging are not claimed. Production hosting, customer support, sales and marketing are not claimed. Time spent by the engineers on maintenance of existing releases and by directors on general management is excluded by the apportionments.

### 5.11 Competent professional statement

We, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, directed this project. At the start we did not know whether the three targets could be met together, and we could not have found out without building and testing. The work recorded in the architecture decision records and benchmark reports in section 07 resolved each of the uncertainties described above.

### 5.12 Evidence

Evidence is listed in section 07: architecture decision records QDS-ADR-01 to QDS-ADR-22, benchmark reports QDS-BM-01 to QDS-BM-08, tickets under the project code QDS-KEY, weekly time records and supplier invoices. The company holds all of it.
