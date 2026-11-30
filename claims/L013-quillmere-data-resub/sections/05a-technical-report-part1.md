## 5. Technical Report

### 5.1 Summary

KEYSTONE was a single project in the field of information security. It ran from 1 July 2024 to 27 June 2025 and was carried out in the United Kingdom by the company's engineers and by contractors working under their direction. The aim was to let TidalLog process streaming data for many tenants while the query engine and its state stores handled only encrypted data. The company worked on three connected problems: grouping and joining on encrypted keys, rotating tenant keys while the system runs, and keeping an audit log that can be verified when partitions move between nodes.

The project was led by Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, principal engineers and the project's competent professionals. Their CVs are in section 07.

### 5.2 What was already known

Streaming databases usually encrypt data in transit and at rest with keys from a cloud key management service, and enforce tenant access in the query layer. This works, but the engine itself sees plaintext. If an engine process is compromised, the data of every tenant on that node is exposed.

Published research describes deterministic, searchable and order-revealing encryption. Papers also show that these schemes leak information and that attackers can recover values from frequency and ordering patterns. We did not find research covering streaming windows, log-structured state stores or partition rebalancing, and we did not find a commercial streaming database offering encrypted windowed grouping and joins, online key rotation in the state store, or an audit log that survives rebalancing. Trusted execution environments were an option, but many of the company's customers run on their own hardware that does not support them.

### 5.3 What the company set out to do

The company set three targets.

1. Windowed grouping and joins over encrypted keys at 60% or more of plaintext throughput, with leakage that is measured against an attack harness and bounded.
2. Online rotation of a tenant's keys, with 99th percentile processing latency under 500 milliseconds during rotation and no segment left undecryptable after a failure.
3. An audit log whose hash chain can still be verified after partition ownership changes between nodes.

### 5.4 What was uncertain

At the start of the project the company did not know:

- whether deterministic grouping tags could resist inference attacks and still allow joins between adjacent windows;
- whether tag derivation could be fast enough to reach the throughput target;
- whether keys could be rotated in a log-structured state store without stalling processing or risking undecryptable segments after a crash; and
- whether a hash-chained audit log could be kept continuous when partitions move.

These were technical questions. The literature and existing products did not answer them, and the team could not tell in advance if all three targets could be met together.

### 5.5 How the work was done

For each question the team wrote a design (recorded as an architecture decision record), built a prototype, and measured it against the targets. Results were written up in numbered benchmark reports and reviewed by the two competent professionals before the next step was chosen. The ML engineer built an attack harness using statistical and learned inference attacks, and the data scientist built synthetic datasets with realistic skew so that leakage could be compared between designs. Clusters were built for each experiment and fault injection was used for the rotation and audit work.

### 5.5A Roles and how the experiments were run

Dr Sorensen-Pike led the work on tags and leakage. Mr Lindqvist-Hart led the key rotation and audit log work, with Sunita Marchetti on the state store. Callum Threlfall, Elena Bradwell, Rhys Kettering and Joseph Abara built the prototypes in an experimental branch of the engine and ran the benchmark workloads. Mei-Ling Forsythe wrote the attack harness and Oliver Nwosu prepared the synthetic datasets and the statistics used to compare designs. Nadia Okonkwo-Hale wrote the fault-injection tests, which killed processes at chosen points during rotation and rebalancing. Gareth Pyment built the test clusters. Hannah Prestwick kept the threat model and the list of measurable criteria. Daniel Aldous-Reeve reviewed progress and direction each month. The two agencies' contractors worked on the harness, statistical testing and test execution.

Every benchmark used the same method. The workload and cluster configuration were fixed and recorded, the plaintext baseline was run first, and then the candidate design was run on the same data. Leakage was reported as the share of the most frequent values the attack harness could recover. Each report was reviewed by a competent professional, who decided whether the result met the target, justified another iteration, or meant the approach should be dropped.

### 5.6 Work log

#### July to September 2024: grouping tags

The project started on 1 July 2024. The threat model was agreed and recorded on 3 July (QDS-ADR-01). In July and August the team replaced grouping keys with deterministic tags from a keyed pseudo-random function and built the first version of the attack harness (tickets QDS-KEY-112 to QDS-KEY-131).

On 29 August 2024 the first benchmark report (QDS-BM-01) compared two designs. Static tags allowed the harness to recover most of the commonest values, so that design was dropped. Per-window salted tags brought recovery down to close to chance, but tags from different windows could not be compared, so joins across windows were impossible. Neither design met the targets. On 11 September the competent professionals reviewed the results. An independent UK cryptography consultant reviewed the leakage model and harness for one day on 12 September, confirmed the measurement approach and recommended wider attack models, which the team added by 30 September.

#### October 2024 to January 2025: bridge tokens and throughput

On 9 October 2024 the team designed bridge tokens (QDS-ADR-06). These are derived when a window closes and allow tags from adjacent windows to be compared without revealing matches between windows further apart. A prototype was built in October and November (QDS-KEY-160 to QDS-KEY-188).

The benchmark of 14 November 2024 (QDS-BM-02) showed that attack recovery was low and that leakage was limited to adjacent windows. Join throughput was only 38% of plaintext, however, so the throughput target was not met.

From December 2024 to January 2025 the team tried vectorised tag derivation, batching of derivation across records and caching of tags for hot keys. Caching helped skewed workloads but changed the leakage profile, so cache entries were made to expire with their window. The combination of batching and window-scoped caching reached 64% of plaintext throughput on 29 January 2025 (QDS-BM-03), with the leakage bound unchanged.
