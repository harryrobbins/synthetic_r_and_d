## 5. Technical Narrative

### 5.1 Introduction

This section describes the research and development carried out by Quillmere Data Ltd in the accounting period from 1 July 2024 to 30 June 2025. The company carried out a single project, KEYSTONE, in the field of information security. The project sought to achieve an appreciable advance in overall knowledge and capability in the field of information security as applied to streaming data platforms. The work was novel, industry-leading and technically uncertain, and no readily available solution existed.

The project was approved by the board on 24 June 2024 and began on 1 July 2024. The core research phase ended on 27 June 2025, when the validated designs were handed to the product engineering team. All work described here was carried out in the United Kingdom by the company's employees and by externally provided workers working under the company's direction.

### 5.2 Competent professionals

The project was directed by Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers. Both are competent professionals in the field of information security and distributed systems. Dr Sorensen-Pike holds a doctorate in applied cryptography and has twelve years of experience in secure data systems. Mr Lindqvist-Hart has fifteen years of experience in distributed database engineering and security architecture. They were responsible for defining the technical objectives, assessing the results of each iteration and deciding whether each uncertainty had been resolved. Their curricula vitae are in section 07.

### 5.3 The field and the baseline

The field of the project is information security, and in particular cryptographic data protection in distributed streaming data platforms. The baseline knowledge and capability in the field at the start of the project is described below.

Streaming databases at the start of the project protected tenant data in two ways. Data was encrypted in transit and at rest using envelope encryption with keys held in a cloud key management service. Access to data was enforced in the query layer by row-level and column-level policies. These approaches were well known and generally available. Under them, however, the query engine and its state stores handled plaintext. The consequence was that a compromise of an engine process exposed the data of every tenant on that node. No readily available solution existed to remove the engine from the trusted computing base.

The academic literature described searchable, deterministic and order-revealing encryption schemes. These were known to leak information, and published attacks demonstrated recovery of plaintext values from frequency and ordering patterns. The literature did not address streaming windows, state stores, or rebalancing of partitions. No product on the market offered encrypted windowed aggregation and joins at streaming speeds, and the company's searches of the literature and of vendor documentation did not identify any.

Trusted execution environments were considered and were not suitable. The company's customers deploy on their own infrastructure, which frequently does not provide the necessary hardware, and the performance of enclave-based systems under streaming workloads was not known to meet the project's requirements.

### 5.4 The advance sought

The advance sought was a novel and industry-leading capability: a streaming database in which tenant data remains encrypted within the query engine and its state, with quantified and bounded leakage, and with practical performance. The company sought to achieve an appreciable advance in overall knowledge and capability in the field, in three respects.

First, the company sought a method to execute windowed grouping and joins over encrypted keys at not less than 60% of plaintext throughput, with leakage bounded to a level that resisted inference attack. Second, the company sought a method for online rotation of tenant keys in a log-structured state store that held 99th percentile processing latency below 500 milliseconds during rotation, and which could not leave any segment undecryptable after failure. Third, the company sought a tamper-evident audit log that remained verifiable when partition ownership changed.

The advance is an advance in the field of information security. It is not an advance of the company's own products alone. The knowledge gained about the leakage of windowed tags and the behaviour of compaction-driven re-encryption was new and was not readily deducible by a competent professional.

### 5.5 The technological uncertainties

The following technological uncertainties were identified at the start of the project and were not resolved until the work described below was complete.

**Uncertainty 1: bounded leakage of grouping tags.** It was not known whether deterministic tags used as grouping keys could be designed so that frequency and inference attacks could not recover plaintext values, while still allowing joins between adjacent windows. A competent professional could not readily determine this from the literature.

**Uncertainty 2: throughput of tag derivation.** It was not known whether tag derivation, which is required for every record, could be made efficient enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was uncertain whether tenant keys could be rotated in a running log-structured state store without stalling processing, and without leaving segments that could not be decrypted after a crash during rotation.

**Uncertainty 4: verifiable audit across rebalancing.** It was uncertain whether a hash-chained audit log could be made continuously verifiable when partition ownership moved between nodes.

These uncertainties were technological, not commercial. They concerned whether a system could be built, not whether it could be sold.

### 5.6 Methodology

The company adopted a systematic methodology throughout the project. For each uncertainty a hypothesis was formulated, a design was prepared and recorded in an architecture decision record, a prototype was built, and the prototype was tested against measurable criteria. Results were recorded in numbered benchmark reports, reviewed by the competent professionals, and used to decide whether to proceed, to revise the design or to abandon an approach. The use of a systematic approach ensured that the work was properly directed at resolving the uncertainties.

Adversarial testing was central. The company built a harness of learned and statistical inference attacks, and used it to measure the leakage of each candidate design against synthetic datasets with realistic skew. Performance was measured on isolated clusters using repeatable workloads. Fault injection was used to test the resilience of key rotation and audit verification. Each iteration was assessed against its criteria before the next was begun.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The project began on 1 July 2024 with a kick-off meeting and definition of the threat model, which was documented by the product manager and approved by the competent professionals (QDS-ADR-01, 3 July 2024). The team then began work on Uncertainty 1.

During July and August 2024 the team developed a first design in which grouping keys were replaced with deterministic tags derived by a keyed pseudo-random function. A prototype was integrated into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer built the first version of the inference-attack harness, and the data scientist prepared synthetic datasets with realistic skew.

The first iteration was tested on 29 August 2024 (QDS-BM-01). The attack harness recovered the large majority of the most frequent values from the static tags. This iteration was therefore unsuccessful, and the design was abandoned. A second iteration, in which tags were salted per window, was tested in the same report. It reduced recovery to a level close to chance, but it prevented joins across windows because tags from different windows could not be compared.

The team then convened a design review on 11 September 2024 at which the competent professionals concluded that neither design resolved Uncertainty 1. An independent review of the leakage model was commissioned from a UK cryptography consultant, who spent one day reviewing the model and attack harness on 12 September 2024. The review confirmed the approach to measuring leakage and recommended extending the attack models. By 30 September 2024 the harness had been extended and the team had defined the next design direction.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

In October 2024 the team designed bridge tokens, which are derived at window close and allow tags from adjacent windows to be compared without exposing equivalence across non-adjacent windows (QDS-ADR-06, 9 October 2024). The design was prototyped in November 2024 (QDS-KEY-160 to QDS-KEY-188).

Testing on 14 November 2024 (QDS-BM-02) showed that recovery by the attack harness fell to a low level, and the leakage was bounded to adjacent window pairs. Join throughput, however, was 38% of plaintext, below the 60% target. Uncertainty 1 was therefore partly resolved, and Uncertainty 2 became the focus.

Between December 2024 and January 2025 the team investigated vectorised derivation of tags using hardware-accelerated primitives, batching of derivation across records, and caching of tags for hot keys. Several approaches were tried and measured. Caching improved throughput on skewed workloads but was found to alter the leakage profile, and the team therefore reconfigured the cache so that cached entries expired with the window. The combination of batching and window-scoped caching was tested on 29 January 2025 (QDS-BM-03). Throughput reached 64% of plaintext and the leakage bound was unchanged. Uncertainties 1 and 2 were resolved.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

The team turned to Uncertainty 3 in early February 2025. The first design (QDS-ADR-11, 4 February 2025) re-encrypted segments in the state store in a background thread when a tenant key was rotated. The prototype was tested on 20 February 2025 (QDS-BM-04). During rotation, 99th percentile latency rose to more than four seconds because re-encryption competed with compaction for input and output bandwidth. This iteration did not meet the target and was abandoned.

The team then redesigned the approach so that re-encryption was carried out as part of compaction and was rate limited, with a per-segment manifest recording the key version (QDS-ADR-13, 27 February 2025). The prototype was tested on 28 March 2025 (QDS-BM-05). The 99th percentile latency remained below 380 milliseconds during rotation. Fault injection, in which processes were killed during rotation 1,200 times, left no segment undecryptable. Uncertainty 3 was resolved.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

From April 2025 the team worked on Uncertainty 4. A hash-chained audit log was prototyped for each partition, with periodic Merkle checkpoints. The first design was found, on review of results on 6 May 2025 (QDS-ADR-17), to break chain continuity when partition ownership moved between nodes. The team then designed signed checkpoint hand-over records, in which the outgoing owner signs a final checkpoint that the incoming owner uses as the root of its chain. The design was verified across 500 rebalancing events in a test cluster, including rebalances during key rotation, and verification succeeded for every event (QDS-BM-07, 12 June 2025). Uncertainty 4 was resolved.

In the final weeks of June 2025 the team completed integration testing of the three capabilities together, repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025), and prepared the hand-over document. The project's research phase ended on 27 June 2025.
