#### February to March 2025: online key rotation

The initial rotation design (QDS-ADR-11, 4 February 2025) re-encrypted segments on a background thread. The 20 February benchmark (QDS-BM-04) recorded 99th percentile latency climbing past four seconds during rotation, since re-encryption was competing with compaction for disk bandwidth, and that design was scrapped.

A second design followed on 27 February 2025 (QDS-ADR-13). It performed re-encryption inside compaction, at a capped rate, and recorded the key version of every segment in a manifest. QDS-BM-05, dated 28 March 2025, showed 99th percentile latency holding under 380 milliseconds throughout rotation. Processes were terminated 1,200 times mid-rotation, and not one segment became undecryptable.

#### April to June 2025: audit log

April 2025 saw a prototype of a hash-chained audit log per partition, with Merkle checkpoints at intervals. On 6 May 2025 a review (QDS-ADR-17) discovered that moving a partition to another node broke the chain's continuity. Signed hand-over records replaced that design: the outgoing owner signs off a final checkpoint, and the incoming owner begins its own chain from that point. Across 500 rebalancing events, some of them during key rotation, verification passed every time (QDS-BM-07, 12 June 2025).

Later in June the three capabilities were brought together and tested as one, with leakage and throughput measured again on the combined build (QDS-BM-08, 24 June 2025). On 27 June 2025 the design and results went to product engineering (QDS-HO-01).

### 5.7 Results

All of the targets were achieved. Windowed grouping and joins over encrypted keys ran at 64% of plaintext throughput, with leakage restricted to adjacent window pairs. Key rotation held 99th percentile latency under 380 milliseconds and left no undecryptable segments after 1,200 injected failures. The audit log remained verifiable through 500 rebalancing events. A number of approaches failed, and section 07 lists the reports that explain why.

### 5.8 Why a competent professional could not simply have known the answer

At the outset the competent professionals could not know whether the targets were attainable. Published work on encrypted search did not extend to streaming windows, state stores or rebalancing, and no product on the market did either. Building and testing candidate designs was the only route to an answer. The failed static tag design, the salted design, the first rotation design and the first audit design show that the answers were far from obvious.

### 5.9 Work included in the claim

- **Design and prototyping:** principal engineers, senior software engineers and the software engineer, with apportionment as set out in section 06.
- **Attack harness and leakage analysis:** the ML engineer, the data scientist and contractors who have cryptography and statistics skills.
- **Test infrastructure and fault injection:** the DevOps engineer, the QA engineer and contract test engineers, plus cloud compute, storage and licensed datasets.
- **Direction and requirements:** the Chief Technology Officer and the product manager, covering the threat model and measurable criteria.
- **Tools and consumables:** fuzzing, profiling, code analysis and statistical software, along with the hardware security tokens and readers used in key ceremony tests.

### 5.10 Start and end of the project

Work started on 1 July 2024 and closed on 27 June 2025, the date on which the designs and results were passed to product engineering (QDS-HO-01). The claim does not cover productisation, documentation, customer onboarding, pricing or release packaging. Production hosting, customer support, sales and marketing are excluded too. The apportionments leave out engineers' time spent maintaining existing releases and directors' time on general management.

### 5.11 Competent professional statement

We, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, directed this project. When we started, we had no idea whether the three targets could be achieved together, and there was no way of finding out short of building and testing. The work documented in the architecture decision records and benchmark reports in section 07 settled each of the uncertainties set out above.

### 5.12 Evidence

The evidence is catalogued in section 07: architecture decision records QDS-ADR-01 to QDS-ADR-22, benchmark reports QDS-BM-01 to QDS-BM-08, tickets under the project code QDS-KEY, weekly time records and supplier invoices. The company keeps all of it.
