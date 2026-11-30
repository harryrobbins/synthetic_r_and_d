## 5. Technical Report

### 5.1 Summary

KEYSTONE was a single information security project that ran from 1 July 2024 to 27 June 2025. The company's engineers carried it out in the United Kingdom, helped by contractors who worked to their direction. The goal was to let TidalLog process streaming data for many tenants while the query engine and state stores touched only encrypted data. Three linked problems were attacked: grouping and joining on encrypted keys, rotating tenant keys while the system runs, and keeping an audit log that can be verified when partitions move between nodes. Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers and the project's competent professionals, led the work; their CVs are in section 07.

### 5.2 What was already known

Ordinarily, streaming databases encrypt data in transit and at rest, using keys from a cloud key management service, and check tenant access in the query layer. The approach is sound, but the engine itself still sees plaintext, so compromising one engine process exposes the data of every tenant on that node.

Published research covers deterministic, searchable and order-revealing encryption, and it shows that those schemes leak information: attackers can recover values from frequency and ordering patterns. However, nothing we found addressed streaming windows, log-structured state stores or partition rebalancing. No commercial streaming database offered encrypted windowed grouping and joins, online key rotation in the state store, or an audit log that survives rebalancing. Trusted execution environments were a possible route, but many of the company's customers run on their own hardware, which does not support them.

### 5.3 What the company set out to do

The company set itself three targets. The first was windowed grouping and joins over encrypted keys at 60% or more of plaintext throughput, with leakage measured against an attack harness and bounded. The second was online rotation of a tenant's keys, with 99th percentile processing latency under 500 milliseconds during rotation and no segment left undecryptable after a failure. The third was an audit log whose hash chain can still be verified after partition ownership changes between nodes.

### 5.4 What was uncertain

Four questions were open when the project began. Could deterministic grouping tags resist inference attacks and still allow joins between adjacent windows? Could tag derivation be fast enough to reach the throughput target? Could keys be rotated in a log-structured state store without stalling processing or risking undecryptable segments after a crash? Could a hash-chained audit log be kept continuous when partitions move? These were technical questions. The literature and existing products did not settle them, and at the start nobody could say whether all three targets could be met together.

### 5.5 How the work was done

For each question, the team wrote a design, recorded it as an architecture decision record, built a prototype and measured it against the targets. Numbered benchmark reports captured the results, and the two competent professionals reviewed them before the next step was chosen. The ML engineer built an attack harness using statistical and learned inference attacks. The data scientist built synthetic datasets with realistic skew, so leakage could be compared between designs. Each experiment had its own cluster, and fault injection was used for the rotation and audit work.

### 5.5A Roles and how the experiments were run

Dr Sorensen-Pike led the tags and leakage work, while Mr Lindqvist-Hart led key rotation and the audit log, with Sunita Marchetti on the state store. Callum Threlfall, Elena Bradwell, Rhys Kettering and Joseph Abara built the prototypes on an experimental branch of the engine and ran the benchmark workloads. Mei-Ling Forsythe wrote the attack harness. Oliver Nwosu prepared the synthetic datasets and the statistics used to compare designs. Nadia Okonkwo-Hale wrote the fault-injection tests, which killed processes at chosen points during rotation and rebalancing. Gareth Pyment built the test clusters. Hannah Prestwick kept the threat model and the list of measurable criteria. Daniel Aldous-Reeve reviewed progress and direction every month. The two agencies' contractors worked on the harness, the statistical testing and test execution.

Every benchmark followed the same method: the workload and cluster configuration were fixed and recorded, the plaintext baseline ran first, and the candidate design ran on the same data afterwards. Leakage was reported as the share of the most frequent values that the attack harness could recover. A competent professional reviewed each report and decided whether the result met the target, justified another iteration, or meant the approach should be dropped.

### 5.6 Work log

#### July to September 2024: grouping tags

The project started on 1 July 2024. The threat model was agreed and recorded on 3 July (QDS-ADR-01). In July and August the team swapped grouping keys for deterministic tags from a keyed pseudo-random function, and built the first version of the attack harness (tickets QDS-KEY-112 to QDS-KEY-131).

The first benchmark report, QDS-BM-01 of 29 August 2024, compared two designs. Static tags let the harness recover most of the commonest values, so that design was dropped. Per-window salted tags reduced recovery to close to chance, but tags from different windows could not be compared, which made joins across windows impossible. Neither design met the targets. The competent professionals reviewed the results on 11 September. An independent UK cryptography consultant then spent one day, on 12 September, reviewing the leakage model and harness. The consultant confirmed the measurement approach and recommended wider attack models, which the team had added by 30 September.

#### October 2024 to January 2025: bridge tokens and throughput

On 9 October 2024 the team designed bridge tokens (QDS-ADR-06). A bridge token is derived when a window closes, and it allows tags from adjacent windows to be compared without revealing matches between windows further apart. The prototype was built in October and November (QDS-KEY-160 to QDS-KEY-188).

The benchmark of 14 November 2024 (QDS-BM-02) showed low attack recovery, with leakage limited to adjacent windows. Join throughput, though, was only 38% of plaintext, so the throughput target was missed.

From December 2024 to January 2025 the team tried vectorised tag derivation, batching of derivation across records and caching of tags for hot keys. Caching helped skewed workloads but changed the leakage profile, so cache entries were set to expire with their window. Batching together with window-scoped caching reached 64% of plaintext throughput on 29 January 2025 (QDS-BM-03), with the leakage bound unchanged.
