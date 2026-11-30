## 5. Technical Narrative

### 5.1 Introduction

This section describes the research and development carried out by Quillmere Data Ltd in the accounting period from 1 July 2024 to 30 June 2025. The company carried out a single project, KEYSTONE, in the field of information security. The project aimed for an appreciable advance in overall knowledge and capability in information security as applied to streaming data platforms. The work was new, industry-leading and technically uncertain, and no ready solution existed.

The board approved the project on 24 June 2024, and it began on 1 July 2024. The core research phase closed on 27 June 2025, when the validated designs went to the product engineering team. Company employees and externally provided workers, operating under the company's direction, carried out all of the work in the United Kingdom.

### 5.2 Competent professionals

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers, directed the project. Each is a competent professional in information security and distributed systems. Dr Sorensen-Pike has a doctorate in applied cryptography and twelve years in secure data systems. Mr Lindqvist-Hart has fifteen years in distributed database engineering and security architecture. They set the technical objectives, judged each iteration's results and decided whether each uncertainty had been resolved. Section 07 contains their CVs.

### 5.3 The field and the baseline

The project sits in information security, specifically cryptographic data protection in distributed streaming data platforms. What the field could do at the project's start is set out below.

At the start of the project, streaming databases guarded tenant data in two ways. Envelope encryption, with keys kept in a cloud key management service, protected data in transit and at rest. Row-level and column-level policies in the query layer controlled access. Both approaches were well known and widely available. However, the query engine and state stores still processed plaintext, so compromising one engine process exposed every tenant on that node. No ready-made solution took the engine out of the trusted computing base.

Academic work covered searchable, deterministic and order-revealing encryption. These schemes were known to leak, and published attacks recovered plaintext values from frequency and ordering patterns. The literature said nothing about streaming windows, state stores or partition rebalancing. No product offered encrypted windowed aggregation and joins at streaming speed, and the company's searches of the literature and vendor documentation turned up none.

The company also looked at trusted execution environments and rejected them. Customers run on their own infrastructure, which often lacks the required hardware, and the performance of enclave-based systems under streaming load was unknown and not known to meet the project's needs.

### 5.4 The advance sought

The company aimed for a new, leading-edge capability: a streaming database in which tenant data stays encrypted inside the query engine and its state. Leakage would be measured and limited, and performance would be practical. The company hoped to make an appreciable advance in overall knowledge and capability in the field, along three lines.

First, the company looked for a way to run windowed grouping and joins over encrypted keys at no less than 60% of plaintext throughput, with leakage held to a level that resists inference attack. Second, it sought a method for online tenant key rotation in a log-structured state store, keeping 99th percentile processing latency under 500 milliseconds during rotation and never leaving a segment undecryptable after failure. Third, it wanted a tamper-evident audit log that could still be verified when partition ownership changed.

This is an advance in information security, not only in the company's own products. What the team learned about leakage from windowed tags, and about re-encryption driven by compaction, was new, and a competent professional could not readily have worked it out.

### 5.5 The technological uncertainties

Four technological uncertainties were recognised at the outset and stayed open until the work below was finished.

**Uncertainty 1: bounded leakage of grouping tags.** Nobody knew whether deterministic grouping tags could be built so that frequency and inference attacks failed to recover plaintext, and still permit joins between neighbouring windows. Working from the literature, a competent professional could not readily tell.

**Uncertainty 2: throughput of tag derivation.** Tag derivation has to run for every record. It was unclear whether it could be sped up enough to reach 60% of plaintext throughput.

**Uncertainty 3: online key rotation.** It was unsure whether tenant keys could be rotated inside a running log-structured state store without halting processing, and without leaving segments that a crash during rotation made undecryptable.

**Uncertainty 4: verifiable audit across rebalancing.** It was unclear whether a hash-chained audit log could stay continuously verifiable as partition ownership moved between nodes.

These were technical questions, not commercial ones: whether a system could be built, not whether it could be sold.

### 5.6 Methodology

Throughout, the company followed a systematic method. For every uncertainty, it stated a hypothesis, wrote a design into an architecture decision record, built a prototype and tested that prototype against measurable criteria. The competent professionals reviewed results recorded in numbered benchmark reports, and those results decided whether to continue, revise the design or drop the approach. This structure kept the work aimed at resolving the uncertainties.

Adversarial testing sat at the heart of the work. A harness of learned and statistical inference attacks measured each candidate design's leakage on synthetic datasets with realistic skew. Throughput was measured on isolated clusters running repeatable workloads, and fault injection checked whether key rotation and audit verification held up under failure. A candidate was judged against its criteria before the next one started.

### 5.7 Chronological work log: Phase 1, grouping tags (1 July to 30 September 2024)

The project opened on 1 July 2024 with a kick-off meeting. The product manager wrote up the threat model, and the competent professionals approved it (QDS-ADR-01, 3 July 2024). The team then moved to Uncertainty 1.

In July and August 2024, the team's first design swapped grouping keys for deterministic tags produced by a keyed pseudo-random function. The prototype went into the company's experimental engine branch (QDS-KEY-112 to QDS-KEY-131). The ML engineer wrote the first inference-attack harness, and the data scientist built synthetic datasets with realistic skew.

Testing of the first iteration took place on 29 August 2024 (QDS-BM-01). The attack harness recovered most of the commonest values from the static tags, so the design failed and was dropped. The same report tested a second iteration, where tags were salted per window. Recovery fell to around chance, but tags from different windows could no longer be compared, so cross-window joins were blocked.

A design review on 11 September 2024 found that neither design settled Uncertainty 1, according to the competent professionals. A UK cryptography consultant was then commissioned to review the leakage model independently, spending one day on the model and attack harness on 12 September 2024. The review backed the way leakage was measured and advised adding attack models. By 30 September 2024 the harness had grown and the team had chosen its next design path.

### 5.8 Chronological work log: Phase 2, bridge tokens and throughput (1 October 2024 to 31 January 2025)

October 2024 brought the bridge token design: tokens generated when a window closes, letting tags from neighbouring windows be matched without revealing matches across windows further apart (QDS-ADR-06, 9 October 2024). A prototype followed in November 2024 (QDS-KEY-160 to QDS-KEY-188).

Tests on 14 November 2024 (QDS-BM-02) found the attack harness's recovery rate had dropped to a low level, with leakage limited to adjacent window pairs. Join throughput, though, reached only 38% of plaintext, short of the 60% target. Uncertainty 1 was thus partly settled, and Uncertainty 2 took centre stage.

From December 2024 through January 2025 the team explored vectorised tag derivation on hardware-accelerated primitives, batching derivation across records, and caching tags for frequently used keys. Each approach was tried and measured. Caching sped up skewed workloads but changed the leakage profile, so the team changed the cache so entries expired with their window. Batching combined with window-scoped caching was tested on 29 January 2025 (QDS-BM-03): throughput hit 64% of plaintext while the leakage bound stayed the same. Uncertainties 1 and 2 were then settled.

### 5.9 Chronological work log: Phase 3, online key rotation (1 February to 31 March 2025)

Early February 2025 saw the team take up Uncertainty 3. Under the first design (QDS-ADR-11, 4 February 2025), segments were re-encrypted in a background thread whenever a tenant key rotated. Testing the prototype on 20 February 2025 (QDS-BM-04) showed 99th percentile latency climbing above four seconds during rotation, as re-encryption and compaction fought over I/O bandwidth. Missing the target, the iteration was dropped.

The redesign (QDS-ADR-13, 27 February 2025) moved re-encryption into compaction, rate-limited it, and added a per-segment manifest to record the key version. Tested on 28 March 2025 (QDS-BM-05), the prototype kept 99th percentile latency under 380 milliseconds during rotation. Fault injection killed processes 1,200 times during rotation, and no segment was left undecryptable. Uncertainty 3 was settled.

### 5.10 Chronological work log: Phase 4, audit log (1 April to 27 June 2025)

Work on Uncertainty 4 began in April 2025. Each partition got a prototype hash-chained audit log with periodic Merkle checkpoints. Reviewing results on 6 May 2025 (QDS-ADR-17) showed that the first design lost chain continuity whenever partition ownership changed hands. The fix was signed checkpoint hand-over records: the outgoing owner signs a final checkpoint, which the incoming owner adopts as its chain's root. In a test cluster, the design was checked across 500 rebalancing events, some of them during key rotation, and every one verified (QDS-BM-07, 12 June 2025). Uncertainty 4 was settled.

In late June 2025 the team tested all three capabilities together and repeated the leakage and throughput measurements on the integrated build (QDS-BM-08, 24 June 2025). It also wrote the hand-over document. The research phase closed on 27 June 2025.
