## 5. Technical Narrative

### 5.1 Scope and conventions

This section describes the research and development that Calderlaw Systems Ltd ("the Company") carried out in the accounting period 1 October 2023 to 30 September 2024. One project is claimed: CLS-P1 "RegDelta". The account follows the structure of the DSIT Guidelines on the meaning of R&D for tax purposes: baseline, advance, uncertainties, systematic work, outcome and boundaries.

The account is assembled from records made at the time. Experiments are cited by their entry in the experiment log (CLS-EXP-nn); design documents are CLS-DD-nn; sprint review minutes are CLS-SR-yyyy-mm; Jira tickets are RDX-nnn. Section 07 indexes each of them. Model performance figures are taken from those entries. "Exact application" means that the structured edit produced by the system, when applied to the base provision, yields text identical to the annotated amended provision. Obligation-level change detection is scored as micro-averaged F1 over annotated (provision, obligation, change-type) triples.

### 5.2 The technical problem

#### 5.2.1 Amending instruments

UK and EU regulatory change is published as amending instruments rather than as revised texts. An instrument contains editorial instructions such as "in rule 4.2.3R, for 'twelve' substitute 'six'", "after paragraph (b) insert ...", "omit paragraph (4)", or "for the second reference to 'the firm' substitute 'the relevant person'". Official consolidated texts appear later. In the Company's corpus the median lag was 19 days and the maximum 112 days. A subscriber who wants to know what has changed on the day of publication therefore has to apply the instructions to the base text personally.

The instructions are not uniform. Single-operation instructions with quoted anchors are common, but a substantial minority are compound (several operations in one sentence), positional ("the second reference to", "the final sentence"), refer to annexes replaced by reference to a schedule elsewhere in the instrument, or depend on a commencement provision. In the Company's evaluation set of 412 instructions, 127 (30.8%) were compound or ordinally anchored.

#### 5.2.2 From textual change to obligation change

The user's question is not "what text changed" but "what must a regulated firm now do differently". An obligation is modelled as a tuple of subject, modality (must, must not, may), action, condition and exception, qualified by the provision that creates it. A change to the number "twelve" in a rule on reporting deadlines changes an obligation; a change to a heading does not. An obligation expressed in provision A may also depend on text in provision B (a definition, a condition, an exemption or a procedure) through a cross-reference. Amending B can therefore change the obligation in A even though A is untouched. In the Company's corpus of 41,870 provisions, the reference graph has 96,412 cross-reference edges.

The project goal was a system that takes an amending instrument and the base text and emits obligation-level change records, including those arising through cross-references, accurately enough that a compliance function can rely on them without reading the instrument.

### 5.3 Baseline: the state of knowledge at 16 October 2023

The baseline is what a competent professional could have achieved, starting on 16 October 2023, from published methods and commercially available tools. The Company established it empirically in work package 1 (section 5.7.1) as well as from the literature.

**Textual comparison.** Differencing algorithms in the tradition of Myers (1986) compare two versions of a text and report insertions and deletions. They work on consolidated versions and so inherit the publication lag. They cannot operate on instructions, and they say nothing about whether a change affects an obligation.

**Amendment-instruction extraction.** Published work on extracting editorial operations from amending legislation has largely relied on pattern grammars or cascaded finite-state tools, and has been evaluated on single-jurisdiction corpora. Reported exact-application rates are 88% to 93% for single-operation instructions with quoted anchors. The authors of that work report that compound and positionally anchored instructions are the dominant error class. The Company implemented a grammar-based parser of this kind and measured it on its evaluation set: 74.3% exact application overall (306 of 412) and 51.2% on the 127 compound or ordinally anchored instructions (65 of 127).

**Obligation extraction.** Encoder models of the BERT family (Devlin et al., 2019), fine-tuned for deontic classification and obligation extraction, report F1 in the range 0.78 to 0.85 at sentence level. These encoders accept at most 512 tokens. In the Company's data a provision, once the text of the provisions it references is included, averages 1,940 tokens (maximum 7,380). For a typical provision, the condition or exception that governs the obligation therefore lies outside the window.

**Cross-reference propagation.** Graph analysis tools can compute the transitive closure of a reference graph. Applied to the Company's graph, following every reference from an amended provision flagged a mean of 14.6 provisions per amendment, of which 11% were found on annotation to have a changed obligation. We found no published method that classified whether a reference transmits a change in meaning.

**Compression.** Post-training 8-bit and 4-bit quantisation (e.g. Dettmers et al., 2022; Frantar et al., 2023), knowledge distillation (Hinton et al., 2015) and quantisation-aware training (Jacob et al., 2018) are established for general language tasks. Their effect on structured, long-context legal prediction at the accuracy required here was not documented. 4-bit post-training quantisation of encoders was known to degrade structured prediction.

In summary, at the start of the project no combination of published methods or commercial tools was known to (a) apply compound and positionally anchored instructions at better than 51% exact application on the Company's data; (b) retain governing conditions over provisions of around 2,000 tokens or more; or (c) discriminate meaning-bearing cross-references from incidental ones.

### 5.4 Advance sought

The advance sought was a system that exceeded the baseline in each of the following measurable respects. The targets were fixed in CLS-DD-01 on 16 October 2023, before any experiment was run.

| Dimension | Baseline measured or reported | Target |
|---|---|---|
| Exact application of amendment instructions (412-instruction evaluation set) | 74.3% overall; 51.2% on compound and ordinal subset | at least 97% overall |
| Obligation-level change detection, provisions up to 8,000 tokens | F1 0.78 to 0.85 reported (sentence level, 512 tokens); 0.81 measured on the Company's provisions at 512 tokens | micro-F1 at least 0.92 |
| Attribution of change across cross-references | precision 0.11 (full closure) | precision at least 0.60 at recall at least 0.90 |
| Inference footprint | none available at the required accuracy | within 16 GB of GPU memory; 95th-percentile latency at most 4 s per page; compression loss at most 1.5 F1 points |

The 16 GB limit comes from the secure customer environments in which the Company's largest customers allow software to run. It is a constraint on the technical problem, not a commercial preference. A solution that depended on a hosted model would not have been usable by those customers, and the team knew of no method that reached the required accuracy under that constraint.

### 5.5 Technological uncertainties

**Uncertainty 1: exact interpretation of compound and ordinal instructions.** It was not known whether instruction interpretation could be cast as selecting spans from the base provision under constrained decoding, as in pointer-network formulations (Vinyals et al., 2015), and still reach 97% exact application with a training corpus of only about 1,900 annotated instructions. Free generation with a sequence-to-sequence model (Raffel et al., 2020) was the obvious alternative, but it was expected to introduce text absent from the base, which would be unacceptable for a legal record. It was also unclear whether ordinal anchors ("the second reference to") could be learned from so few examples, or whether they required explicit enumeration of candidate occurrences.

**Uncertainty 2: which references transmit change.** It was not known whether a model could learn to separate references that carry a change in meaning from incidental ones. The full-closure baseline had shown that graph proximity is an unreliable signal. Graph attention networks (Veličković et al., 2018) offered a candidate architecture, but whether node text alone would carry enough signal, or whether a structural typing of the references was necessary, could not be foreseen.

**Uncertainty 3: long-range conditions.** It was not known whether an encoder that fitted in 16 GB could retain conditions and exceptions distributed across provisions of up to 7,380 tokens. Sparse-attention long-context encoders (Beltagy et al., 2020) were available, but their memory behaviour on the Company's inputs, and whether they preserved the specific conditional structure of regulatory text, was not known.

**Uncertainty 4: accuracy under compression.** It was not known whether the model resulting from Uncertainties 1 to 3 could be reduced to the 16 GB, 4 s envelope with a loss of no more than 1.5 F1 points. The teacher model needed approximately 38 GB, so a reduction in memory by a factor of more than four was required.

A competent professional in natural language processing could not have determined the answers to these questions from the literature or from the tools available. Each was resolved only by experiment.
