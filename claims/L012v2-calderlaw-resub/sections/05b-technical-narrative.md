### 5.6 Method

The team ran five work packages (WP1 to WP5), each tied to one of the four uncertainties or to the baseline stage, followed by an integration package (WP6). For every uncertainty the team set a quantitative target (section 5.4), put forward one or more hypotheses, and tested each against a fixed evaluation set before moving on. Three methodological controls were applied throughout.

1. **Fixed evaluation sets.** The 412-instruction evaluation set was frozen on 10 November 2023 (CLS-DD-02) and was never used for training or model selection. Model selection used a separate development split. A second set of 61 unseen instruments (584 amended provisions) was held back for final validation and was first used on 22 August 2024.
2. **Annotation quality.** The Harnby University Centre for Law and Language reviewed the annotation guidelines and also audited inter-annotator agreement on a sample (Cohen's kappa 0.81).
3. **Recorded experiments.** Each experiment was logged with its configuration, data split, seed, metric and conclusion (CLS-EXP-nn). Failed configurations were kept.

Dr Anneliese Brandt designed the experiments and reviewed results, and Rhys Ottoway chaired the fortnightly sprint reviews. Kavita Moorcroft and the two externally provided machine-learning engineers implemented and ran most of the model experiments. Oluwaseun Adebayo-Hale and Joel Pentreath built the instrument-processing, graph-construction and evaluation tooling. Callum Rudgley built the GPU experiment environment and the memory and latency benchmark harness. Fiona Tarbert maintained the evaluation protocol, coordinated annotation and recorded acceptance of each target at sprint review.

### 5.7 Chronological account of the work

#### 5.7.1 WP1: baseline measurement and evaluation data (16 October to 30 November 2023)

CLS-DD-01 (16 October 2023) fixed the targets. Between 23 October and 15 November the team annotated the 412-instruction evaluation set and started a training corpus, which had reached 1,904 instructions by 12 December. In CLS-EXP-01 to CLS-EXP-06 the team measured:

| Experiment | Method | Result |
|---|---|---|
| CLS-EXP-01 | Existing rule and regular-expression component (Company's prior implementation) | 61.9% exact application |
| CLS-EXP-02 | Grammar-based parser of the published type | 74.3% overall; 51.2% on compound and ordinal subset |
| CLS-EXP-03 | Full transitive closure of reference graph | mean 14.6 provisions flagged per amendment; precision 0.11 |
| CLS-EXP-04 | Encoder truncated to 512 tokens, obligation change detection | micro-F1 0.81 |
| CLS-EXP-05 | Text differencing on consolidated versions | not applicable to instructions; cannot attribute obligation change |
| CLS-EXP-06 | Off-the-shelf encoder, 8-bit post-training quantisation | memory 14.8 GB; latency over target (see 5.7.5) |

On 30 November the team concluded (CLS-SR-2023-11) that none of the baseline methods came close to the targets, and that compound and ordinal instructions were the main source of failure: 62 of the 106 errors made by the grammar-based parser were of this type.

#### 5.7.2 WP2: amendment-instruction interpretation (16 November 2023 to 9 February 2024)

**Hypothesis H2a: free generation.** The first hypothesis was that a sequence-to-sequence transformer (a T5-class model of about 220 million parameters) could generate a structured edit from the instruction and the base provision, and that the training corpus would be sufficient. CLS-EXP-07 to CLS-EXP-11 (16 to 22 November) varied model size, input encoding and pre-training. The best exact application was 83.1%. In 9.1% of outputs the generated text contained a string absent from the base provision. A review of 34 such instances showed that the model reproduced plausible regulatory phrasing rather than the base text. The failure is structural to free generation and not a matter of data volume. H2a was rejected on 24 November.

**Hypothesis H2b: span pointing with constrained decoding.** The second hypothesis was that casting the task as pointer selection over base tokens, with decoding constrained to valid spans and operations, would remove absent text. CLS-EXP-12 to CLS-EXP-18 (4 to 21 December) tested three encoders and two constraint schemes. The best configuration reached 91.4% exact application overall and eliminated hallucinated text. Accuracy on ordinally anchored instructions (for example "the second reference to 'firm'") was 58.0%, however. The errors arose because the span pointer identified the right string but selected the wrong occurrence.

**Hypothesis H2c: explicit occurrence enumeration with learned scoring.** The third hypothesis was that ordinal anchors should be handled by listing every occurrence of the anchor string in the provision and scoring each one, with the ordinal as a feature, rather than expecting the pointer to count. CLS-EXP-19 to CLS-EXP-24 (8 January to 2 February 2024) tested this. A first version (CLS-EXP-19 to CLS-EXP-21) reached 89.0% on the ordinal subset but introduced new errors where an anchor spanned a sentence boundary. Adding a boundary-aware candidate generator (CLS-EXP-22 to CLS-EXP-24) gave 97.1% exact application on the 412-instruction evaluation set. The sprint review on 9 February 2024 confirmed the result (CLS-SR-2024-02). Uncertainty 1 was resolved.

#### 5.7.3 WP3: attributing change across cross-references (14 February to 15 April 2024)

A reference graph was built from the corpus (41,870 provisions; 96,412 edges) following the design in CLS-DD-03 (14 February). Obligation-change labels for the effect on referencing provisions were annotated for 1,236 amended provisions drawn from 143 instruments.

**H3a: structural limits.** The hypothesis was that limiting propagation to a few hops would restore precision. CLS-EXP-25 to CLS-EXP-29 (19 February to 15 March) found that one-hop propagation gave precision 0.29 at recall 0.64, and two hops gave recall 0.78 but precision 0.17. No setting reached both targets, so H3a was rejected.

**H3b: learned relevance from text.** The second hypothesis was that a graph attention network over node text embeddings would learn which references matter. CLS-EXP-30 to CLS-EXP-34 (18 March to 5 April) tested three message-passing depths. The best configuration reached precision 0.47 at recall 0.90, short of the 0.60 target. An error analysis of 200 false positives showed that the model could not tell apart a reference that imports a definition from one that merely cites a procedure.

**H3c: typed references.** The third hypothesis was that the semantic role of a reference determines whether a change propagates. Four types were defined (definitional, conditional, exemption, procedural). A classifier for them was trained on 2,140 annotated edges, and its reference-type features were given to the graph model. CLS-EXP-35 to CLS-EXP-37 (8 to 12 April) gave precision 0.63 at recall 0.91. The sprint review on 15 April 2024 accepted this (CLS-SR-2024-04). Uncertainty 2 was resolved.

#### 5.7.4 WP4: long provisions (22 April to 12 June 2024)

**H4a: truncation and sliding windows.** The hypothesis was that the governing conditions would usually sit close enough to the obligation for a window approach to suffice. CLS-EXP-38 to CLS-EXP-42 (22 April to 10 May) showed that 512-token truncation gave micro-F1 0.81 and a sliding window with mean-pooled window representations gave 0.84. The loss was concentrated in provisions above 1,500 tokens, where F1 was 0.71.

**H4b: hierarchical encoding.** The hypothesis was that encoding each clause separately and combining the clause vectors with cross-attention at provision level would keep the structure at an affordable memory cost. CLS-EXP-43 to CLS-EXP-46 (13 to 24 May) gave micro-F1 0.90 at 11.6 GB for the full-size model during inference on 8,000-token inputs.

**H4c: condition-aware pooling.** Analysis of the residual errors showed that most involved an exception clause that carried too little weight. The hypothesis was that a pooling layer attending specifically to modal triggers and exception markers would recover them. CLS-EXP-47 to CLS-EXP-49 (27 May to 11 June) gave micro-F1 0.925 on the development split. The sprint review on 12 June 2024 accepted it (CLS-SR-2024-06). Uncertainty 3 was resolved.
