### 5.7 Work carried out

#### Work package 1: baseline assessment and data set creation (October to November 2023)

The first phase assessed existing approaches and built the gold-standard data set. The Company reviewed available models and tools and gathered a set of annotated amendment instructions from official publications. A university team reviewed the annotation guidelines, and annotators were trained. The Company then tested its existing rule-based approach and a number of standard methods against the data set. The rule-based approach could not cope with many of the instructions, which confirmed that new research was needed. The results are recorded in experiment log entries CLS-EXP-01 to CLS-EXP-06.

#### Work package 2: amendment instruction interpretation (November 2023 to February 2024)

The team's first hypothesis was that a sequence-to-sequence transformer could produce the structured edit straight from the instruction wording. The model was trained and tested between November and December 2023 (CLS-EXP-07 to CLS-EXP-11). Its results fell short. It sometimes generated text that did not appear in the base provision, and its accuracy was too low for use, so the approach was dropped.

The team then tried a second hypothesis: restrict the model to selecting spans of text from the base provision instead of generating text, and use constrained decoding to keep outputs valid. This was tested in December 2023 (CLS-EXP-12 to CLS-EXP-18). Accuracy rose markedly, but instructions that pointed to a position in the text by ordinal count stayed hard. A separate component was therefore designed to resolve positional anchors, and it was tested in January 2024 (CLS-EXP-19 to CLS-EXP-24). Together the two reached the target on held-out instructions, and the uncertainty was resolved in February 2024.

#### Work package 3: cross-reference impact (February to April 2024)

The Company built a graph of provisions and the references between them, using Neo4j and spaCy. The first hypothesis was that following references to a limited depth would identify the affected provisions. Testing showed this produced too many false alerts (CLS-EXP-25 to CLS-EXP-29). The second hypothesis was that a graph neural network using the text of the connected provisions could learn which references mattered. It improved results but not far enough (CLS-EXP-30 to CLS-EXP-34). The team then analysed the errors and found that the type of reference, whether a definition, a condition, an exemption or a procedural link, was a strong sign of impact. Adding features describing the reference type reached the target in April 2024 (CLS-EXP-35 to CLS-EXP-37).

#### Work package 4: long provisions (April to June 2024)

The team first tested straightforward truncation and sliding windows of text. Both dropped conditions and exceptions and gave unsatisfactory accuracy (CLS-EXP-38 to CLS-EXP-42). A hierarchical model was then designed that encoded each clause separately and combined the clause representations, and this improved results (CLS-EXP-43 to CLS-EXP-46). Results improved further when particular attention was paid to conditions and exceptions in the model's pooling layer (CLS-EXP-47 to CLS-EXP-49). The target was reached in June 2024.

#### Work package 5: compression and deployment (June to August 2024)

The team looked into whether the models could run within customer hardware limits. Standard quantisation methods cut memory use but reduced accuracy too much when applied after training (CLS-EXP-50 to CLS-EXP-53). The team then tried training a smaller model by distilling the larger one and applying quantisation-aware training (CLS-EXP-54 to CLS-EXP-60). This gave a model that met the memory and speed targets with a small loss of accuracy. The result was achieved in August 2024.

#### Work package 6: integration and validation (August to September 2024)

The components were joined into a single pipeline and tested end to end on instruments that had not been used during development. The overall results met the targets set at the start of the project. Validation was completed on 6 September 2024.

### 5.8 Outcome

The project achieved its objectives. The Company now has a working system that interprets amending instructions, identifies directly and indirectly affected obligations, and runs within customer hardware limits. The project gave a significant technical improvement over the Company's earlier approach and over what was available to the industry.

### 5.9 Project boundaries

R&D started on 16 October 2023, when the baseline assessment began. It ended on 6 September 2024, when end-to-end validation showed the targets had been met. The following were excluded because they are not R&D: design and build of the Statute Watch user interface and alerting features; integration with customer systems and single sign-on; content operations, including routine collection and tagging of documents; marketing, sales and customer support; and productionisation, scaling and monitoring of the system after validation. Staff time on these activities was left out of the cost apportionment.

### 5.10 Competent professional statement

Dr Anneliese Brandt, who holds a doctorate in computational linguistics and has more than ten years in natural language processing, directed the project. She was supported by the CTO, Rhys Ottoway. In their professional judgement, a competent professional working in the field with readily available knowledge could not have resolved the uncertainties described in this section, and the project sought an advance in science or technology as defined in the DSIT Guidelines. Their details appear in section 07.
