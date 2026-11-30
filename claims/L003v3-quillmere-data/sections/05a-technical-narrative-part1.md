## 5. Technical Narrative

### 5.1 Introduction

Quillmere Data Ltd's R&D in the accounting period 1 July 2024 to 30 June 2025 is described here. The company ran a single project, KEYSTONE, in information security. Its aim was an appreciable advance in overall knowledge and capability in information security as applied to streaming data platforms. The work was novel, industry-leading and technically uncertain, and there was no readily available solution.

Work started on 1 July 2024, about a week after the board approved the project on 24 June 2024. The core research phase ended on 27 June 2025, when the validated designs were handed to the product engineering team. Everything described here was carried out in the United Kingdom, by company employees and by externally provided workers who took direction from the company.

### 5.2 Competent professionals

The project was directed by two principal engineers, Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, both competent professionals in information security and distributed systems. Dr Sorensen-Pike holds a doctorate in applied cryptography and has twelve years in secure data systems behind her. Mr Lindqvist-Hart brings fifteen years of distributed database engineering and security architecture. They defined the technical objectives, judged the results of each iteration and decided whether each uncertainty had been resolved. Their curricula vitae appear in section 07.

### 5.3 The field and the baseline

The project belongs to information security, and more narrowly to cryptographic data protection in distributed streaming data platforms. Below is what the field knew and could do at the start.

Streaming databases protected tenant data in two ways when the project began. Envelope encryption, with keys held in a cloud key management service, covered data in transit and at rest. Row-level and column-level policies in the query layer governed access. Both were well known and generally available. The catch was that the query engine and its state stores handled plaintext, so one compromised engine process exposed every tenant on its node. No ready-made solution removed the engine from the trusted computing base.

The academic literature described searchable, deterministic and order-revealing encryption schemes, which were known to leak, and published attacks recovered plaintext values from frequency and ordering patterns. Nothing in the literature covered streaming windows, state stores or partition rebalancing. No product on the market offered encrypted windowed aggregation and joins at streaming speed, and the company's searches of the literature and of vendor documentation found none.

Trusted execution environments were considered and set aside. Customers deploy on their own infrastructure, which often lacks the necessary hardware, and nobody knew whether enclave-based systems could meet the project's requirements under streaming workloads.

### 5.4 The advance sought

What the company wanted was a novel, industry-leading capability: a streaming database in which tenant data stays encrypted within the query engine and its state, with leakage quantified and bounded, and with practical performance. It hoped to make an appreciable advance in overall knowledge and capability in the field along three lines.

The first was a way to run windowed grouping and joins over encrypted keys at not less than 60% of plaintext throughput, with leakage bounded to a level that resisted inference attack. The second was online rotation of tenant keys in a log-structured state store, keeping 99th percentile processing latency below 500 milliseconds during rotation and never leaving a segment undecryptable after failure. The third was a tamper-evident audit log that stayed verifiable when partition ownership changed.

The advance is in the field of information security and is not merely an advance for the company's own products. The knowledge gained about leakage from windowed tags and about compaction-driven re-encryption was new, and a competent professional could not readily have deduced it.

### 5.5 The technological uncertainties

Four technological uncertainties were identified at the start and were not resolved until the work below was complete. They were technological, not commercial: the question was whether a system could be built, not whether it could be sold.

**Uncertainty 1: bounded leakage of grouping tags.** Deterministic tags used as grouping keys might or might not be designed so that frequency and inference attacks could not recover plaintext, while still allowing joins between adjacent windows. A competent professional could not readily tell from the literature.

**Uncertainty 2: throughput of tag derivation.** Tag derivation is needed for every record. It was not known whether it could be made efficient enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was uncertain whether tenant keys could be rotated in a running log-structured state store without stalling processing, and without leaving segments that could not be decrypted after a crash during rotation.

**Uncertainty 4: verifiable audit across rebalancing.** It was uncertain whether a hash-chained audit log could be made continuously verifiable when partition ownership moved between nodes.

### 5.6 Methodology

The company used a systematic method throughout. Each uncertainty got a hypothesis, a design recorded in an architecture decision record, a prototype, and a test against measurable criteria. Benchmark reports recorded the results, the competent professionals reviewed them, and each result decided whether to proceed, revise the design or abandon the approach. That discipline kept the work pointed at the uncertainties.

Adversarial testing was central. The company built a harness of learned and statistical inference attacks and used it to measure each candidate design's leakage on synthetic datasets with realistic skew. Performance was measured on isolated clusters with repeatable workloads. Fault injection tested how key rotation and audit verification held up under failure. Each iteration was assessed against its criteria before the next began.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The threat model was agreed at a kick-off meeting on 1 July 2024, documented by the product manager, and approved by the competent professionals (QDS-ADR-01, 3 July 2024). Work on Uncertainty 1 then began.

Through July and August 2024 the team built a first design, in which grouping keys were swapped for deterministic tags derived by a keyed pseudo-random function. The prototype was integrated into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer built the first inference-attack harness, and the data scientist prepared synthetic datasets with realistic skew. That first iteration was tested on 29 August 2024 (QDS-BM-01). The attack harness recovered the large majority of the most frequent values from the static tags, so the iteration failed and the design was abandoned. The same report tested a second iteration, with tags salted per window. Recovery dropped to close to chance, but tags from different windows could no longer be compared, which prevented joins across windows.

On 11 September 2024 a design review concluded that neither design resolved Uncertainty 1. A UK cryptography consultant was commissioned to review the leakage model independently, spending one day on the model and attack harness on 12 September 2024. The review confirmed the way leakage was measured and recommended extending the attack models. By 30 September 2024 the harness had been extended and the next design direction was defined.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

Bridge tokens were designed in October 2024. They are derived when a window closes, and they let tags from adjacent windows be compared without exposing equivalence across non-adjacent windows (QDS-ADR-06, 9 October 2024). A prototype was built in November 2024 (QDS-KEY-160 to QDS-KEY-188). Testing on 14 November 2024 (QDS-BM-02) found recovery by the attack harness had fallen to a low level and that leakage was bounded to adjacent window pairs. Join throughput, however, was 38% of plaintext, under the 60% target. Uncertainty 1 was therefore partly resolved, and Uncertainty 2 became the focus.

Between December 2024 and January 2025 the team looked at three things: vectorised derivation of tags using hardware-accelerated primitives, batching derivation across records, and caching tags for hot keys. Each was tried and measured. Caching helped throughput on skewed workloads but changed the leakage profile, so the cache was reconfigured to expire entries with their window. Batching combined with window-scoped caching was tested on 29 January 2025 (QDS-BM-03). Throughput reached 64% of plaintext, and the leakage bound did not change. Uncertainties 1 and 2 were resolved.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

In early February 2025 the team moved to Uncertainty 3. The first design (QDS-ADR-11, 4 February 2025) re-encrypted state-store segments in a background thread whenever a tenant key rotated. On testing on 20 February 2025 (QDS-BM-04), 99th percentile latency rose above four seconds during rotation, because re-encryption competed with compaction for input and output bandwidth. The iteration missed the target and was abandoned.

The team then redesigned the approach (QDS-ADR-13, 27 February 2025). Re-encryption became part of compaction and was rate limited, and a per-segment manifest recorded the key version. On 28 March 2025 the prototype was tested (QDS-BM-05). The 99th percentile latency stayed below 380 milliseconds during rotation. In fault injection, processes were killed during rotation 1,200 times, and no segment was left undecryptable. Uncertainty 3 was resolved.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

From April 2025 the team worked on Uncertainty 4, prototyping a hash-chained audit log for each partition with periodic Merkle checkpoints. On 6 May 2025 review of the results (QDS-ADR-17) showed that the first design broke chain continuity when partition ownership moved between nodes. The team then designed signed checkpoint hand-over records. The outgoing owner signs a final checkpoint, and the incoming owner uses it as the root of its own chain. The design was checked across 500 rebalancing events in a test cluster, including rebalances during key rotation, and verification succeeded for every event (QDS-BM-07, 12 June 2025). Uncertainty 4 was resolved.

In the last weeks of June 2025 the team ran integration tests on the three capabilities together, repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025), and prepared the hand-over document. The research phase ended on 27 June 2025.
