#### February to March 2025: online key rotation

The first rotation design, dated 4 February 2025 (QDS-ADR-11), re-encrypted segments in a background thread. It failed: the benchmark of 20 February (QDS-BM-04) showed the 99th percentile latency going above four seconds during rotation, because re-encryption fought compaction for disk bandwidth. The design was dropped.

The second design (QDS-ADR-13, 27 February 2025) moved re-encryption into compaction, ran it at a limited rate and kept a manifest of the key version for each segment. On 28 March 2025 (QDS-BM-05) the 99th percentile latency stayed below 380 milliseconds during rotation. Processes were killed 1,200 times during rotation, and no segment was left undecryptable.

#### April to June 2025: audit log

In April 2025 the team prototyped a hash-chained audit log for each partition, with periodic Merkle checkpoints. A review on 6 May 2025 (QDS-ADR-17) found that the chain lost continuity when a partition moved to another node. Signed hand-over records replaced it: the outgoing owner signs a final checkpoint, and the incoming owner starts its chain from that point. The result was tested across 500 rebalancing events, some of them during key rotation, and verification succeeded every time (QDS-BM-07, 12 June 2025).

In the second half of June the three capabilities were tested together, and the leakage and throughput measurements were repeated on the combined build (QDS-BM-08, 24 June 2025). The design and results went to product engineering on 27 June 2025 (QDS-HO-01).

### 5.7 Results

The project met its targets. Windowed grouping and joins over encrypted keys ran at 64% of plaintext throughput, with leakage confined to adjacent window pairs. Key rotation held 99th percentile latency below 380 milliseconds and left no undecryptable segments after 1,200 injected failures. The audit log stayed verifiable across 500 rebalancing events. Several approaches did not work, and the reports listed in section 07 record why.

### 5.8 Why a competent professional could not simply have known the answer

The competent professionals could not know at the outset whether the targets could be met. Published work on encrypted search did not cover streaming windows, state stores or rebalancing, and no product did either. The only way to find out was to build and test candidate designs. The failures of the static tag design, the salted design, the first rotation design and the first audit design show that the answers were far from obvious.

### 5.9 Work included in the claim

The claim covers the following work:

- **Design and prototyping:** the principal engineers, senior software engineers and software engineer, apportioned as shown in section 06.
- **Attack harness and leakage analysis:** the ML engineer, the data scientist and contractors with cryptography and statistics skills.
- **Test infrastructure and fault injection:** the DevOps engineer, the QA engineer and contract test engineers; cloud compute, storage and licensed datasets.
- **Direction and requirements:** the Chief Technology Officer and the product manager (threat model and measurable criteria).
- **Tools and consumables:** fuzzing, profiling, code analysis and statistical software; hardware security tokens and readers used in key ceremony tests.

### 5.10 Start and end of the project

The project started on 1 July 2024 and ended on 27 June 2025, when the designs and results were handed to product engineering (QDS-HO-01). Productisation, documentation, customer onboarding, pricing and release packaging are not claimed, and neither are production hosting, customer support, sales or marketing. Engineers' time on maintaining existing releases, and directors' time on general management, are excluded through the apportionments.

### 5.11 Competent professional statement

We, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, directed this project. We did not know at the start whether the three targets could be met together, and the only way to find out was to build and test. The architecture decision records and benchmark reports listed in section 07 resolved each of the uncertainties described above.

### 5.12 Evidence

The evidence is listed in section 07: architecture decision records QDS-ADR-01 to QDS-ADR-22, benchmark reports QDS-BM-01 to QDS-BM-08, tickets under the project code QDS-KEY, weekly time records and supplier invoices. All of it is held by the company.
