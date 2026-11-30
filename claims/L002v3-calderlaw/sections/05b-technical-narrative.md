### 5.7 Work carried out

#### Work package 1: baseline assessment and data set creation (October to November 2023)

The first phase assessed existing approaches and built the gold-standard data set. Available models and tools were reviewed, and annotated amendment instructions were gathered from official publications. A university team reviewed the annotation guidelines and the annotators were trained. The existing rule-based approach and a number of standard methods were then tested against the data set. The rule-based approach failed on many of the instructions, which confirmed the need for new research. The results are in experiment log entries CLS-EXP-01 to CLS-EXP-06.

#### Work package 2: amendment instruction interpretation (November 2023 to February 2024)

The first hypothesis was that a sequence-to-sequence transformer could generate the structured edit straight from the instruction wording. It was trained and tested between November and December 2023 (CLS-EXP-07 to CLS-EXP-11). The outputs were not good enough: the model sometimes produced text absent from the base provision, and its accuracy was too low for use. The approach was abandoned.

A second hypothesis followed. The model would select spans of text from the base provision instead of generating text, with constrained decoding to keep outputs valid. This was tested in December 2023 (CLS-EXP-12 to CLS-EXP-18). Accuracy went up considerably, although instructions that located a position in the text by ordinal count stayed difficult. A separate component was designed to resolve those positional anchors and was tested in January 2024 (CLS-EXP-19 to CLS-EXP-24). Together the approach reached the target on held-out instructions, and the uncertainty was resolved in February 2024.

#### Work package 3: cross-reference impact (February to April 2024)

Using Neo4j and spaCy, the Company built a graph of provisions and the references between them. The first hypothesis was that following references to a limited depth would find the affected provisions. That produced too many false alerts (CLS-EXP-25 to CLS-EXP-29). The second hypothesis was a graph neural network that used the text of connected provisions to learn which references mattered. It improved results, but not by enough (CLS-EXP-30 to CLS-EXP-34). Analysis of the errors then showed that the type of reference, whether a definition, a condition, an exemption or a procedural link, was a strong sign of impact. Features describing reference type reached the target in April 2024 (CLS-EXP-35 to CLS-EXP-37).

#### Work package 4: long provisions (April to June 2024)

Simple truncation and sliding windows of text were tried first. Both lost conditions and exceptions and gave unsatisfactory accuracy (CLS-EXP-38 to CLS-EXP-42). A hierarchical model was then designed, encoding each clause on its own and combining the clause representations, which improved results (CLS-EXP-43 to CLS-EXP-46). Conditions and exceptions were given particular weight in the model's pooling layer, which improved results further (CLS-EXP-47 to CLS-EXP-49). The target was reached in June 2024.

#### Work package 5: compression and deployment (June to August 2024)

The question was whether the models could run within customer hardware limits. Standard quantisation after training cut memory use but also cut accuracy too far (CLS-EXP-50 to CLS-EXP-53). The team then trained a smaller model by distilling the larger one and applied quantisation-aware training (CLS-EXP-54 to CLS-EXP-60). The resulting model met the memory and speed targets, losing only a little accuracy. The work was achieved in August 2024.

#### Work package 6: integration and validation (August to September 2024)

The components were assembled into one pipeline and tested end to end on instruments that had never been used in development. The overall results met the targets set at the start of the project, and validation was completed on 6 September 2024.

### 5.8 Outcome

The project delivered what it set out to do. The Company now has a working system that interprets amending instructions, identifies directly and indirectly affected obligations, and runs within customer hardware limits. It is a significant technical improvement on the Company's earlier approach and on anything the industry had available.

### 5.9 Project boundaries

R&D began on 16 October 2023, when the baseline assessment started, and ended on 6 September 2024, when end-to-end validation showed the targets had been met. Excluded as not R&D were: design and build of the Statute Watch user interface and alerting features; integration with customer systems and single sign-on; content operations, including routine collection and tagging of documents; marketing, sales and customer support; and productionisation, scaling and monitoring of the system after validation. None of the staff time on these activities was included in the cost apportionment.

### 5.10 Competent professional statement

Dr Anneliese Brandt, with a doctorate in computational linguistics and over ten years in natural language processing, directed the project. The CTO, Rhys Ottoway, supported her. In their professional judgement, a competent professional in the field using readily available knowledge could not have resolved the uncertainties described here, and the project sought an advance in science or technology as the DSIT Guidelines define it. Section 07 has their details.
