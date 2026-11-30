## 5. Technical Report

### 5.1 Summary

KEYSTONE was one project in information security, running from 1 July 2024 to 27 June 2025. Company engineers in the United Kingdom carried it out, together with contractors who took direction from them. Its purpose was to let TidalLog handle streaming data for many tenants while the query engine and its state stores saw nothing but encrypted data. Three linked problems were tackled: grouping and joining on encrypted keys, rotating tenant keys while the system keeps running, and maintaining an audit log that can be checked when partitions shift between nodes.

Dr Anika Sorensen-Pike and Tobias Lindqvist-Hart, both principal engineers, led the project as its competent professionals. Section 07 holds their CVs.

### 5.2 What was already known

Typically, streaming databases protect data in transit and at rest using keys from a cloud key management service, and tenant access is checked in the query layer. That approach works, although the engine still handles plaintext. A compromised engine process would therefore expose the data of every tenant hosted on that node.

The research literature covers deterministic, searchable and order-revealing encryption, and it also documents that these schemes leak information, letting attackers recover values from frequency and ordering patterns. Nothing we came across addressed streaming windows, log-structured state stores or partition rebalancing. Nor did we find a commercial streaming database providing encrypted windowed grouping and joins, online key rotation within the state store, or an audit log that carries through rebalancing. Trusted execution environments could have been used, but many of the company's customers operate their own hardware, which does not support them.

### 5.3 What the company set out to do

Three targets were set.

1. Grouping and joins over encrypted keys, windowed, at 60% or above of plaintext throughput, with leakage measured against an attack harness and kept within bounds.
2. Online rotation of a tenant's keys in which the 99th percentile processing latency stays below 500 milliseconds during rotation, and no segment is left undecryptable after a failure.
3. An audit log whose hash chain can still be verified once partition ownership has changed hands between nodes.

### 5.4 What was uncertain

When the project began, the company was unsure of the following:

- whether deterministic grouping tags could withstand inference attacks while still permitting joins between adjacent windows;
- whether tag derivation could run quickly enough to hit the throughput target;
- whether keys could be rotated within a log-structured state store without stalling processing or risking undecryptable segments after a crash; and
- whether a hash-chained audit log could be kept unbroken when partitions move.

These were engineering questions that neither the literature nor existing products resolved. The team had no way of knowing beforehand whether all three targets could be achieved at once.

### 5.5 How the work was done

Each question was handled the same way: the team drafted a design, recorded it as an architecture decision record, built a prototype and measured the prototype against the targets. The numbered benchmark reports were reviewed by the two competent professionals before the next step was picked. The ML engineer put together an attack harness that used statistical and learned inference attacks, and the data scientist produced synthetic datasets with realistic skew so the designs' leakage could be compared. A cluster was built for every experiment, and fault injection formed part of the rotation and audit work.

### 5.5A Roles and how the experiments were run

Dr Sorensen-Pike was responsible for the tags and leakage work. Mr Lindqvist-Hart directed key rotation and the audit log, and Sunita Marchetti contributed to the state store. The prototypes were built on an experimental branch of the engine by Callum Threlfall, Elena Bradwell, Rhys Kettering and Joseph Abara, who also ran the benchmark workloads. Mei-Ling Forsythe authored the attack harness; Oliver Nwosu readied the synthetic datasets and the statistics for comparing designs. Nadia Okonkwo-Hale wrote the fault-injection tests that stopped processes at chosen moments during rotation and rebalancing. Gareth Pyment set up the test clusters, and Hannah Prestwick maintained the threat model along with the measurable criteria. Each month Daniel Aldous-Reeve checked progress and direction. Contractors from the two agencies helped with the harness, the statistical testing and running the tests.

All benchmarks followed one procedure. The workload and cluster setup were fixed and written down, the plaintext baseline ran first, and the candidate design then ran against identical data. Leakage was expressed as the proportion of the most common values that the attack harness managed to recover. A competent professional reviewed each report and determined whether the result hit the target, whether another round was warranted, or whether the approach had to be abandoned.

### 5.6 Work log

#### July to September 2024: grouping tags

Work began on 1 July 2024, and the threat model was agreed and written down on 3 July (QDS-ADR-01). During July and August the team swapped grouping keys for deterministic tags generated by a keyed pseudo-random function, and it produced the first attack harness (tickets QDS-KEY-112 to QDS-KEY-131).

The first benchmark report, QDS-BM-01, dated 29 August 2024, compared two designs. The static tags let the harness recover most of the most common values, so that design was abandoned. Per-window salted tags pushed recovery close to chance, yet tags from separate windows were not comparable, which ruled out joins across windows. Neither design reached the targets. The competent professionals went over the findings on 11 September. On 12 September an independent UK cryptography consultant spent one day reviewing the leakage model and the harness; the consultant confirmed the measurement method and advised wider attack models, and the team had those in place by 30 September.

#### October 2024 to January 2025: bridge tokens and throughput

The team came up with bridge tokens on 9 October 2024 (QDS-ADR-06). They are generated as a window closes and let tags from neighbouring windows be compared, without exposing matches between windows that are further apart. The prototype was constructed during October and November (QDS-KEY-160 to QDS-KEY-188).

Benchmark QDS-BM-02, run on 14 November 2024, found attack recovery to be low and leakage confined to adjacent windows. Even so, join throughput reached just 38% of plaintext, so the throughput target was missed.

Between December 2024 and January 2025 the team experimented with vectorised tag derivation, derivation batched across records, and caching of tags for frequently used keys. Caching improved skewed workloads but altered the leakage profile, which is why cache entries were set to lapse along with their window. Batching combined with window-scoped caching achieved 64% of plaintext throughput on 29 January 2025 (QDS-BM-03), and the leakage bound was left as it was.
