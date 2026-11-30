## 3. Additional Information Form (Amended)

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Calderlaw Systems Ltd |
| Company number | ZZ541228 |
| Corporation tax UTR | 9999991348 |
| Registered office | Floor 2, Tannery Wharf, Mill Lane, Harnby ZZ42 7PB |
| Date of incorporation | 9 June 2016 |
| SIC code | 63110 |
| Accounting period | 1 October 2023 to 30 September 2024 |
| VAT registration | GB 999 541 228 |
| PAYE reference | 999/ZZ54122 |
| Bank sort code and account for refunds | 00-00-54, account ending 1228 (unchanged) |
| Scheme claimed | SME relief (profit-making) |
| Staff headcount at period end | 27 |
| Claim notification | Not required (claim made within previous three years) |
| Status | Amendment superseding the AIF filed 5 April 2025 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Marian Whitcombe |
| Role | Finance Director |
| Telephone | 01632 960 541 |
| Email | finance@calderlaw.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Firm | Tessaly Consulting LLP |
| Responsible partner | Dr Priyanka Vasudevan |
| Agent reference | TC/CLS/2026-R1 |
| Telephone | 01632 960 312 |
| Fee basis | Fixed fee |
| Agents listed on this AIF | Tessaly Consulting LLP |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Edmund Ashdown-Pryce |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for this claim |

### 3.5 Competent professional

Dr Anneliese Brandt (S02), who holds a doctorate in computational linguistics, designed the experimental programme and assessed its results. Rhys Ottoway (S01), Chief Technology Officer, supervised the project. Curricula vitae are in section 07.

### 3.6 Cost totals by category

| Category | Claimed |
|---|---:|
| Staff costs | £319,552 |
| Externally provided workers | £54,600 |
| Contracted-out R&D (subcontractors) | £3,200 |
| Consumables | £1,300 |
| Software | £20,300 |
| Data licences and cloud computing | £33,000 |
| Other | £0 |
| **Total qualifying expenditure** | **£431,952** |

### 3.7 Project details

#### Project 1: RegDelta – obligation-level change attribution in amended regulatory text

**Main field of science or technology.** Computer science: natural language processing, specifically structured information extraction from legal text, long-context sequence modelling and graph-based relevance prediction, together with neural network compression for constrained deployment.

**Baseline.** As at 16 October 2023, published work on amendment-instruction extraction reported exact-application rates of 88% to 93% on single-operation instructions (substitute, omit, insert) but, on the Company's measurements, a grammar-based parser achieved 74.3% exact application on a fixed evaluation set of 412 UK and EU amendment instructions, falling to 51.2% on the 127 compound or ordinally anchored instructions. Sentence-level obligation extraction with BERT-style encoders was reported at F1 0.78 to 0.85, limited to 512 tokens; the Company's provisions averaged 1,940 tokens once cross-referenced text was included, with a maximum of 7,380. Following every cross-reference to propagate change flagged a mean of 14.6 provisions per amended provision, of which 11% were genuinely affected. No published method addressed whether a change propagates across a reference.

**Advance sought.** A system that converts an amending instrument and its base text into obligation-level change records with: at least 97% exact application of amendment instructions; micro-F1 of at least 0.92 for obligation-level change detection on provisions of up to 8,000 tokens; precision of at least 0.60 at recall of at least 0.90 for attributing change across cross-references; and execution within 16 GB of GPU memory at a 95th-percentile latency of no more than 4 seconds per page, with no more than 1.5 points of F1 lost to compression. These figures exceeded the baseline in each dimension.

**Uncertainties.** (1) Whether constrained span selection could resolve compound and ordinally anchored instructions to exact base-text spans at 97% when only about 1,900 annotated instructions were available for training, given that free generation was expected to introduce text absent from the base. (2) Whether a model could learn which cross-references transmit a change in meaning, rather than merely mention a changed provision, when the first-order structural signal (graph proximity) was known to be weak. (3) Whether an encoder fitting in 16 GB could retain conditions and exceptions distributed across provisions of up to 7,380 tokens, where truncation was expected to discard them. (4) Whether quantisation and distillation of the resulting model would remain within 1.5 points of F1, since post-training 4-bit quantisation of comparable encoders was known to degrade structured prediction.

**How and when the uncertainties were resolved.** Uncertainty 1: free generation (16 to 22 November 2023, CLS-EXP-07 to 11) reached 83.1% exact application with 9.1% of outputs containing text absent from the base; span pointing with constrained decoding (December 2023) reached 91.4% overall but 58.0% on ordinal anchors; a learned anchor-resolution component (January to early February 2024) gave 97.1% on the 412-instruction evaluation set, confirmed on 9 February 2024. Uncertainty 2: depth-limited closure gave precision 0.29 at recall 0.64; graph attention over text embeddings gave 0.47 at recall 0.90; adding four reference-type features gave 0.63 at recall 0.91 on 15 April 2024. Uncertainty 3: truncation gave F1 0.81, sliding windows 0.84, a hierarchical encoder 0.90, and condition-aware pooling 0.925 on 12 June 2024. Uncertainty 4: 4-bit post-training quantisation lost 3.9 points; distillation with quantisation-aware training lost 1.1 points at 9.2 GB and 3.4 seconds on 21 August 2024. Validation on 6 September 2024 gave micro-F1 0.921 (0.932 uncompressed) and 97.4% exact application. R&D ended on that date.
