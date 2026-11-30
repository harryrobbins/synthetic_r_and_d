## 5. Technical Narrative

### 5.1 Scope and conventions

Calderlaw Systems Ltd ("the Company") carried out the research and development described here during 1 October 2023 to 30 September 2024. Only one project is claimed, CLS-P1 "RegDelta", and the account is laid out to match the DSIT Guidelines on the meaning of R&D for tax purposes: baseline, advance, uncertainties, systematic work, outcome and boundaries.

Everything below is drawn from records made as the work happened. Experiments are cited by log entry (CLS-EXP-nn), design documents by CLS-DD-nn, sprint review minutes by CLS-SR-yyyy-mm, and Jira tickets by RDX-nnn. Section 07 indexes all of them, and model performance figures come from those entries. By "exact application" we mean that the structured edit the system produces, applied to the base provision, gives text identical to the annotated amended provision. Obligation-level change detection is scored as micro-averaged F1 over annotated (provision, obligation, change-type) triples.

### 5.2 The technical problem

#### 5.2.1 Amending instruments

UK and EU regulatory change arrives as amending instruments, not as revised texts. An instrument carries editorial instructions such as "in rule 4.2.3R, for 'twelve' substitute 'six'", "after paragraph (b) insert ...", "omit paragraph (4)", or "for the second reference to 'the firm' substitute 'the relevant person'". The official consolidated text follows later; in the Company's corpus the median lag was 19 days and the longest 112 days. So anyone who wants to know, on the day of publication, what has changed has to apply the instructions to the base text.

The instructions vary a great deal. Single-operation instructions with quoted anchors are common. A substantial minority, however, are compound (several operations in one sentence), positional ("the second reference to", "the final sentence"), refer to annexes replaced by reference to a schedule elsewhere in the instrument, or depend on a commencement provision. Of the 412 instructions in the Company's evaluation set, 127 (30.8%) were compound or ordinally anchored.

#### 5.2.2 From textual change to obligation change

What a user needs to know is not "what text changed" but "what must a regulated firm now do differently". An obligation is modelled as a tuple: subject, modality (must, must not, may), action, condition and exception, qualified by the provision that creates it. Changing the number "twelve" in a rule on reporting deadlines changes an obligation; changing a heading does not. An obligation in provision A can also depend on text in provision B (a definition, a condition, an exemption or a procedure) through a cross-reference. So amending B can change the obligation in A even though A itself is untouched. The Company's corpus has 41,870 provisions and a reference graph with 96,412 cross-reference edges.

The project set out to build a system that takes an amending instrument and the base text and emits obligation-level change records, cross-reference effects included, accurately enough that a compliance function could rely on them without reading the instrument.

### 5.3 Baseline: the state of knowledge at 16 October 2023

The baseline is what a competent professional could have achieved from published methods and commercially available tools, starting on 16 October 2023. The Company confirmed it empirically in work package 1 (section 5.7.1), as well as from the literature.

- **Textual comparison.** Differencing algorithms in the tradition of Myers (1986) compare two versions of a text and report insertions and deletions. They work on consolidated versions and so inherit the publication lag. They cannot operate on instructions and say nothing about whether a change affects an obligation.
- **Amendment-instruction extraction.** Published work on pulling editorial operations out of amending legislation has mostly used pattern grammars or cascaded finite-state tools, evaluated on single-jurisdiction corpora. Reported exact-application rates are 88% to 93% for single-operation instructions with quoted anchors, and those authors say compound and positionally anchored instructions are the dominant error class. The Company built a grammar-based parser of this kind and measured it on its evaluation set: 74.3% exact application overall (306 of 412) and 51.2% on the 127 compound or ordinally anchored instructions (65 of 127).
- **Obligation extraction.** Encoders of the BERT family (Devlin et al., 2019), fine-tuned for deontic classification and obligation extraction, report sentence-level F1 of 0.78 to 0.85. They accept at most 512 tokens. In the Company's data, a provision with the text of the provisions it references included averages 1,940 tokens (maximum 7,380), so for a typical provision the condition or exception that governs the obligation falls outside the window.
- **Cross-reference propagation.** Graph tools can compute the transitive closure of a reference graph. On the Company's graph, following every reference from an amended provision flagged a mean of 14.6 provisions per amendment, of which 11% were found on annotation to have a changed obligation. We found no published method that classified whether a reference transmits a change in meaning.
- **Compression.** Post-training 8-bit and 4-bit quantisation (e.g. Dettmers et al., 2022; Frantar et al., 2023), knowledge distillation (Hinton et al., 2015) and quantisation-aware training (Jacob et al., 2018) are established for general language tasks. Their effect on structured, long-context legal prediction at the accuracy needed here was undocumented, and 4-bit post-training quantisation of encoders was known to degrade structured prediction.

Taken together, at the start of the project no combination of published methods or commercial tools was known to (a) apply compound and positionally anchored instructions at better than 51% exact application on the Company's data; (b) retain governing conditions over provisions of around 2,000 tokens or more; or (c) tell meaning-bearing cross-references apart from incidental ones.

### 5.4 Advance sought

The advance sought was a system that beat the baseline on each of the measures below. The targets were fixed in CLS-DD-01 on 16 October 2023, before any experiment was run.

| Dimension | Baseline measured or reported | Target |
|---|---|---|
| Exact application of amendment instructions (412-instruction evaluation set) | 74.3% overall; 51.2% on compound and ordinal subset | at least 97% overall |
| Obligation-level change detection, provisions up to 8,000 tokens | F1 0.78 to 0.85 reported (sentence level, 512 tokens); 0.81 measured on the Company's provisions at 512 tokens | micro-F1 at least 0.92 |
| Attribution of change across cross-references | precision 0.11 (full closure) | precision at least 0.60 at recall at least 0.90 |
| Inference footprint | none available at the required accuracy | within 16 GB of GPU memory; 95th-percentile latency at most 4 s per page; compression loss at most 1.5 F1 points |

The 16 GB ceiling reflects the secure customer environments in which the largest customers allow software to run. It is a limit on the technical problem and not a commercial preference. A solution relying on a hosted model would have been unusable for those customers, and no method the team knew of reached the required accuracy within that limit.

### 5.5 Technological uncertainties

**Uncertainty 1: exact interpretation of compound and ordinal instructions.** Nobody knew whether interpreting instructions could be cast as selecting spans from the base provision under constrained decoding, in the manner of pointer networks (Vinyals et al., 2015), and still reach 97% exact application with only about 1,900 annotated training instructions. Free generation with a sequence-to-sequence model (Raffel et al., 2020) was the obvious alternative, but it was expected to introduce text absent from the base, which a legal record cannot tolerate. It was also open whether ordinal anchors ("the second reference to") could be learned from so few examples, or whether they needed explicit enumeration of candidate occurrences.

**Uncertainty 2: which references transmit change.** It was unknown whether a model could learn to separate references that carry a change in meaning from incidental ones. The full-closure baseline had already shown that graph proximity is an unreliable signal. Graph attention networks (Veličković et al., 2018) offered a candidate architecture, but whether node text alone would carry enough signal, or whether the references needed structural typing, could not be foreseen.

**Uncertainty 3: long-range conditions.** It was unknown whether an encoder that fitted in 16 GB could keep conditions and exceptions spread across provisions of up to 7,380 tokens. Sparse-attention long-context encoders (Beltagy et al., 2020) existed, but how their memory behaved on the Company's inputs, and whether they kept the specific conditional structure of regulatory text, was not known.

**Uncertainty 4: accuracy under compression.** It was unknown whether the model that came out of Uncertainties 1 to 3 could be shrunk into the 16 GB, 4 s envelope while losing no more than 1.5 F1 points. The teacher needed about 38 GB, so memory had to come down by more than a factor of four.

No competent professional in natural language processing could have settled these questions from the literature or the available tools. Each one was settled only by experiment.
