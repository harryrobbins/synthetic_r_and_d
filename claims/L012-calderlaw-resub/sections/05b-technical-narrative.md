### 5.6 Method

The project was organised as five work packages (WP1 to WP5) aligned to the four uncertainties and a baseline stage, followed by integration (WP6). For each uncertainty the team recorded a quantitative target (section 5.4), formulated one or more hypotheses, and evaluated each against a fixed evaluation set before proceeding. Three methodological controls applied throughout.

1. **Fixed evaluation sets.** The 412-instruction evaluation set was frozen on 10 November 2023 (CLS-DD-02) and was never used for training or model selection. Model selection used a separate development split. A second set of 61 unseen instruments (584 amended provisions) was held back for final validation and was first used on 22 August 2024.
2. **Annotation quality.** Annotation guidelines were reviewed by the Harnby University Centre for Law and Language, which also audited inter-annotator agreement on a sample (Cohen's kappa 0.81).
3. **Recorded experiments.** Each experiment was logged with configuration, data split, seed, metric and conclusion (CLS-EXP-nn). Failed configurations were retained.

The work was carried out by the engineering and data team under the direction of Dr Anneliese Brandt, who designed the experiments and reviewed results, and Rhys Ottoway, who chaired fortnightly sprint reviews. Kavita Moorcroft and the two externally provided machine-learning engineers implemented and ran most of the model experiments. Oluwaseun Adebayo-Hale and Joel Pentreath built the instrument-processing, graph-construction and evaluation tooling. Callum Rudgley built the GPU experiment environment and the memory and latency benchmark harness. Fiona Tarbert maintained the evaluation protocol, coordinated annotation and recorded acceptance of each target at sprint review.

### 5.7 Chronological account of the work

#### 5.7.1 WP1: baseline measurement and evaluation data (16 October to 30 November 2023)

CLS-DD-01 (16 October 2023) fixed the targets. Between 23 October and 15 November, the team annotated the 412-instruction evaluation set and began a training corpus; by 12 December this corpus had reached 1,904 instructions. In CLS-EXP-01 to CLS-EXP-06 the team measured:

| Experiment | Method | Result |
|---|---|---|
| CLS-EXP-01 | Existing rule and regular-expression component (Company's prior implementation) | 61.9% exact application |
| CLS-EXP-02 | Grammar-based parser of the published type | 74.3% overall; 51.2% on compound and ordinal subset |
| CLS-EXP-03 | Full transitive closure of reference graph | mean 14.6 provisions flagged per amendment; precision 0.11 |
| CLS-EXP-04 | Encoder truncated to 512 tokens, obligation change detection | micro-F1 0.81 |
| CLS-EXP-05 | Text differencing on consolidated versions | not applicable to instructions; cannot attribute obligation change |
| CLS-EXP-06 | Off-the-shelf encoder, 8-bit post-training quantisation | memory 14.8 GB; latency over target (see 5.7.5) |

The team concluded on 30 November (CLS-SR-2023-11) that none of the baseline methods approached the targets, and that the compound and ordinal instructions were the dominant source of failure: 62 of the 106 errors made by the grammar-based parser were of this type.

#### 5.7.2 WP2: amendment-instruction interpretation (16 November 2023 to 9 February 2024)

**Hypothesis H2a: free generation.** The first hypothesis was that a sequence-to-sequence transformer (a T5-class model of about 220 million parameters) could generate a structured edit from the instruction and the base provision, and that the training corpus would suffice. CLS-EXP-07 to CLS-EXP-11 (16 to 22 November) varied model size, input encoding and pre-training. Best exact application was 83.1%. In 9.1% of outputs the generated text contained a string absent from the base provision. A review of the 34 instances showed that the model reproduced plausible regulatory phrasing instead of the base text. The failure is structural to free generation, not a result of the amount of data; H2a was rejected on 24 November.

**Hypothesis H2b: span pointing with constrained decoding.** The second hypothesis was that casting the task as pointer selection over the base tokens, with decoding constrained to valid spans and operations, would eliminate absent text. CLS-EXP-12 to CLS-EXP-18 (4 to 21 December) tested three encoders and two constraint schemes. The best configuration reached 91.4% exact application overall and eliminated hallucinated text. However, on ordinally anchored instructions (for example "the second reference to 'firm'") accuracy was 58.0%. Errors arose because the span pointer identified the right string but selected the wrong occurrence.

**Hypothesis H2c: explicit occurrence enumeration with learned scoring.** The third hypothesis was that ordinal anchors should be handled by enumerating all occurrences of the anchor string in the provision and scoring each, with the ordinal as a feature, instead of expecting the pointer to count. CLS-EXP-19 to CLS-EXP-24 (8 January to 2 February 2024) tested this. A first version (CLS-EXP-19 to CLS-EXP-21) reached 89.0% on the ordinal subset but introduced new errors where an anchor spanned a sentence boundary. Adding a boundary-aware candidate generator (CLS-EXP-22 to CLS-EXP-24) gave 97.1% exact application on the 412-instruction evaluation set. The result was confirmed at the sprint review on 9 February 2024 (CLS-SR-2024-02). Uncertainty 1 was resolved.

#### 5.7.3 WP3: attributing change across cross-references (14 February to 15 April 2024)

A reference graph was constructed from the corpus (41,870 provisions; 96,412 edges) following the design in CLS-DD-03 (14 February). Obligation-change labels for the effect on referencing provisions were annotated for 1,236 amended provisions drawn from 143 instruments.

**H3a: structural limits.** The hypothesis was that limiting propagation to a small number of hops would restore precision. CLS-EXP-25 to CLS-EXP-29 (19 February to 15 March) found that one-hop propagation gave precision 0.29 at recall 0.64; two hops gave recall 0.78 but precision 0.17. No setting reached both targets. H3a was rejected.

**H3b: learned relevance from text.** The second hypothesis was that a graph attention network over node text embeddings would learn which references matter. CLS-EXP-30 to CLS-EXP-34 (18 March to 5 April) tested three message-passing depths. The best configuration reached precision 0.47 at recall 0.90, short of the 0.60 target. An error analysis on 200 false positives showed that the model could not distinguish a reference that imports a definition from a reference that merely cites a procedure.

**H3c: typed references.** The third hypothesis was that the semantic role of the reference determines whether a change propagates. Four types were defined (definitional, conditional, exemption, procedural) and a classifier for them was trained on 2,140 annotated edges, giving reference-type features to the graph model. CLS-EXP-35 to CLS-EXP-37 (8 to 12 April) gave precision 0.63 at recall 0.91. This was accepted at the sprint review on 15 April 2024 (CLS-SR-2024-04). Uncertainty 2 was resolved.

#### 5.7.4 WP4: long provisions (22 April to 12 June 2024)

**H4a: truncation and sliding windows.** The hypothesis was that the governing conditions would usually lie close enough to the obligation for a window approach to suffice. CLS-EXP-38 to CLS-EXP-42 (22 April to 10 May) showed that a 512-token truncation gave micro-F1 0.81 and a sliding window with mean-pooled window representations gave 0.84. The loss concentrated in provisions above 1,500 tokens, where F1 was 0.71.

**H4b: hierarchical encoding.** The hypothesis was that encoding each clause separately and combining clause vectors with cross-attention at provision level would preserve structure at an affordable memory cost. CLS-EXP-43 to CLS-EXP-46 (13 to 24 May) gave micro-F1 0.90 at 11.6 GB for the full-size model during inference on 8,000-token inputs.

**H4c: condition-aware pooling.** An analysis of residual errors showed that most involved an exception clause that was weighted too little. The hypothesis was that a pooling layer that attended specifically to modal triggers and exception markers would recover them. CLS-EXP-47 to CLS-EXP-49 (27 May to 11 June) gave micro-F1 0.925 on the development split. It was accepted at the sprint review on 12 June 2024 (CLS-SR-2024-06). Uncertainty 3 was resolved.
