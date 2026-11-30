## 7. Appendices

### 7.1 Competent professional curricula vitae

**Dr Hannah Whitcombe, Principal Engineer (S09).** Holds a PhD in computer science (distributed computing) from the University of Northmere, awarded in 2013, with a thesis on convergent replication under partial failure. She was a research associate in the Northmere Distributed Systems Laboratory from 2013 to 2016, working on delta-state replicated data types, and has three peer-reviewed papers on replicated data types and anti-entropy. From 2016 to 2020 she was a senior engineer at a UK telecommunications-network vendor, building a replicated configuration store for carrier-grade equipment. She joined Tideline in March 2020 and is the technical lead of CAIRN, with eleven years' experience in replicated systems.

**Dr Imogen Falk, Chief Technology Officer and co-founder (S01).** PhD in computer science (formal methods for safety-critical software), 2010. Eighteen years' experience in health informatics and distributed architectures, most recently as principal architect at a UK health-software supplier. She chairs the technical forum, reviews design notes and approves the release of research results to the product team.

**Rafael Imrie, Principal Engineer (S10).** MEng, with thirteen years' experience in storage engines and embedded databases. He led the storage and garbage-collection workstream.

### 7.2 Evidence index

| Ref | Date | Description |
|---|---|---|
| TCS-ENG-001 | 22 Nov 2024 | Literature and open-source review: replicated stores for clinical state |
| TCS-TLA-001 | 26 Nov 2024 | First TLA+ specification of the ward-node protocol (one resource, three sites) |
| TCS-RUN-003 | 29 Nov 2024 | Model-checker trace showing I1 violation under pure CRDT merge (14 steps) |
| TCS-ENG-004 | 20 Dec 2024 | Decision record: static partitioning rejected (69% utilisation) |
| TCS-ENG-007 | 24 Jan 2025 | Design of three-region fault-injection estate |
| TCS-RUN-041 to 057 | 28 Jan 2025 | First fault-injection campaign, timestamp-based assignment (0.7% double allocation) |
| TCS-ENG-011 | 7 Feb 2025 | Lease and sub-lease design with skew-sized safety margin |
| TCS-RUN-118 | 14 Feb 2025 | Lease recall crossing sub-lease failure |
| TCS-TLA-004 | 19 Feb 2025 | Model-check log, 2.1 billion states, epoch fence |
| TCS-RUN-130 to 209 | 14 to 21 Feb 2025 | 400-hour soak, zero double allocations |
| TCS-RUN-212 | 24 Feb 2025 | Metadata growth measurement, 38 MB per site per day |
| TCS-RUN-231 | 6 Mar 2025 | Bounded-history GC experiment (I2 violations in 3 of 900 runs) |
| TCS-ENG-015 | 14 Mar 2025 | Epoch-fence garbage collection design |
| TCS-TLA-006 | 21 Mar 2025 | Model-check log, 880 million states |
| TCS-RUN-267 | 27 Mar 2025 | 72-hour growth measurement, 6.4 MB per site per day |
| TCS-ENG-018 | 1 Apr 2025 | Skew profile from three customer ward nodes |
| TCS-RUN-301 to 318 | 1 Apr 2025 | Clock-step campaign, 11 projection anomalies |
| TCS-ENG-021 | 22 Apr 2025 | Clock-free merge design |
| TCS-TLA-008 | 2 May 2025 | Model check with clock-step action, 1.4 billion states |
| TCS-RUN-340 to 372 | 5 to 16 May 2025 | Clock-step campaign at ±8 s, no I2 violation |
| TCS-RUN-401 | 21 May 2025 | Full-state exchange, 41 s convergence at 2 Mbit/s |
| TCS-RUN-423 | 12 Jun 2025 | Bloom-filter reconciliation evaluation |
| TCS-ENG-026 | 26 Jun 2025 | Incremental Merkle range hashing |
| TCS-RUN-455 to 497 | 14 to 18 Jul 2025 | Convergence at 40 sites, median 1.6 s and p99 7.8 s |
| TCS-TLA-011 | 5 Aug 2025 | Combined-mechanism model, deadlock counter-example |
| TCS-RUN-510 to 580 | 25 Aug to 30 Sep 2025 | Scale and 30-day soak |
| TCS-UNI-001 | 12 Sep 2025 | Northmere University proof report |
| TCS-ENG-031 | 3 Oct 2025 | Freeze and hand-over note |
| CAIR export | 31 Oct 2025 | Jira project CAIR issue export (CAIR-101 to CAIR-418) |

### 7.3 Timesheet extract

The table below is the Tempo export of hours charged to Jira project CAIR, split by quarter of the accounting period. Q1 runs November to January, Q2 February to April, Q3 May to July and Q4 August to October.

| Ref | Name | Q1 | Q2 | Q3 | Q4 | Total hours | R&D % |
|---|---|---:|---:|---:|---:|---:|---:|
| S01 | Dr Imogen Falk | 158 | 178 | 178 | 146 | 660 | 40% |
| S02 | Tobias Renner | 238 | 267 | 267 | 218 | 990 | 60% |
| S03 | Priya Venkataraman | 119 | 134 | 134 | 108 | 495 | 30% |
| S04 | Callum Aird | 119 | 134 | 134 | 108 | 495 | 30% |
| S05 | Neve Oduya | 198 | 223 | 223 | 181 | 825 | 50% |
| S06 | Gareth Lindqvist | 277 | 312 | 312 | 254 | 1,155 | 70% |
| S07 | Mirela Costa | 356 | 401 | 401 | 327 | 1,485 | 90% |
| S08 | Anselm Brook | 119 | 134 | 134 | 108 | 495 | 30% |
| S09 | Dr Hannah Whitcombe | 277 | 312 | 312 | 254 | 1,155 | 70% |
| S10 | Rafael Imrie | 119 | 134 | 134 | 108 | 495 | 30% |

### 7.4 Invoice and supplier list

| Supplier | Description | Category | Claimed |
|---|---|---|---:|
| Fernwick Contract Engineering Ltd | Two Rust/Go engineers, 1 Dec 2024 to 30 Sep 2025 | Externally provided workers | £54,400 |
| Basalt Reliability Partners Ltd | Site-reliability contractor, fault-injection estate, 6 Jan to 30 Sep 2025 | Externally provided workers | £32,500 |
| Northmere University, Distributed Systems Laboratory | Mechanised proof, 15 Jun to 12 Sep 2025 (ref TCS-UNI-001) | Contracted-out R&D | £13,100 |
| Pinecrest Components Ltd | Edge-device memory cards, power supplies, cabling (PO 4471) | Consumables | £600 |
| ChaosHarbor Ltd | Fault-injection platform licence, 12 months from 1 Jan 2025 | Software | £11,400 |
| TraceLens Analytics Ltd | Distributed-trace analysis licence | Software | £7,500 |
| Cloud provider (project tag cairn-test) | Multi-region test clusters, compute and egress | Cloud computing | £61,200 |
| Medlake Data Services Ltd | Generated de-identified clinical event corpus licence | Data licences | £21,500 |
| **Total (excluding staff)** | | | **£202,200** |

### 7.5 Director's declaration

Alasdair Thorne, Chief Executive Officer and director of Tideline Clinical Systems Ltd, states that to the best of his knowledge and belief the information in this claim and the additional information form is correct and complete. He confirms that the expenditure was incurred in the accounting period 1 November 2024 to 31 October 2025, relates to research and development carried out in the United Kingdom, and has not been claimed in any other period or under any other scheme.

Signed: Alasdair Thorne
Date: 30 September 2026
