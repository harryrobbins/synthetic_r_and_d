## 5. Technical Narrative

### 5.1 Introduction

This section describes the research and development carried out by Calderlaw Systems Ltd ("the Company") during the accounting period 1 October 2023 to 30 September 2024. The Company carried out one qualifying project, CLS-P1 "RegDelta". The report has been prepared in line with the DSIT Guidelines on the meaning of research and development for tax purposes. It sets out the baseline, the advance sought, the technological uncertainties, the work carried out to resolve them, and the project boundaries.

The Company is an innovative regulatory technology company. In common with other businesses operating in a fast-moving sector, it must continually invest in new technologies to remain competitive. In the period it invested significantly in artificial intelligence and machine learning to develop a cutting-edge capability for the interpretation of regulatory change. The project was led by a competent professional and followed a structured, systematic approach in which hypotheses were formed, experiments were designed and run, and results were analysed and recorded.

Evidence for the work is held in the Company's Jira project RDX (tickets referenced RDX-nnn), its experiment log (entries CLS-EXP-nn), sprint review minutes (CLS-SR-yyyy-mm) and design documents (CLS-DD-nn). A full index is in section 07.

### 5.2 Project CLS-P1 "RegDelta": overview

RegDelta is a project to develop a new machine-learning engine that reads amending regulatory instruments and works out automatically which legal obligations have changed. Regulators and legislators in the United Kingdom and European Union publish changes in the form of amending instruments. These contain instructions such as substituting words, inserting provisions or omitting paragraphs, and the effect of the instruction can only be understood by applying it to the existing text and by considering other provisions that refer to the changed text.

Before the project, the Company's platform detected changes using rules, regular expressions and standard text comparison. This approach was unable to deal with the range of amendment styles seen in practice, and compliance teams still had to read each instrument manually to work out what had changed for their firm. The objective of RegDelta was to build a technology that could do this automatically, accurately and in the customer's own secure environment.

The project began on 16 October 2023 and the R&D phase ended on 6 September 2024. The project used a number of technologies, including Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime, Docker and Kubernetes, together with GPU computing on-premise and in the cloud.

### 5.3 Baseline

At the start of the project the state of the art in the industry was as follows. Commercial regulatory change products offered alerting and horizon scanning based on manual review by analysts. Where automation was available, it was based on simple text comparison of two versions of a document, which highlights differences in wording but does not indicate whether an obligation has been added, removed or changed. Consolidated versions of legislation are published by official sources only some time after an amendment, so comparison of consolidated versions could not provide timely alerts.

Pre-trained language models, including BERT-style transformer models, were widely available. They had been applied to general legal text classification and to entity extraction. However, there was no available system, commercial or open source, that applied amendment instructions to the base text and produced obligation-level change records, and the available models were not designed for the particular structure and length of regulatory provisions. Standard tools for graph analysis were available but were not designed to decide which cross-references carry a change in meaning.

A competent professional with access to these tools would therefore not have been able to build the required system without further research and experimentation.

### 5.4 Advance sought

The advance sought was a new capability in machine learning for the legal domain: a system that could take an amending instrument and the existing text and automatically produce a list of changed obligations, including indirect changes, that was accurate enough for use by compliance teams and small enough to run within customers' own hardware limits. The Company wished to achieve this by combining a number of advanced technologies, namely deep learning, graph-based methods and model compression.

This is an advance in the field of computer science and not merely an application of existing software to a new set of data. The system had to be capable of processing instruments of varied structure and length, and its accuracy had to be good enough that users could rely on it without reading the full text.

### 5.5 Technological uncertainties

The following technological uncertainties could not readily be resolved by a competent professional at the start of the project.

**Uncertainty 1: interpreting amendment instructions.** It was uncertain whether a machine-learning model could reliably turn the wording of amendment instructions into exact changes to the base text, particularly for compound and nested instructions. It was not known which model architecture would be most effective.

**Uncertainty 2: cross-reference impact.** It was uncertain how to establish automatically whether a change to one provision changed the meaning of provisions that refer to it. Approaches that simply followed every cross-reference generated large numbers of false alerts, and it was not known whether a model could learn to separate genuine effects from incidental references.

**Uncertainty 3: long provisions.** It was uncertain whether language models could process long provisions together with the text they refer to, without losing the conditions and exceptions that determine the obligation. Standard models are limited in the length of text they can process.

**Uncertainty 4: deployment constraints.** It was uncertain whether the models could be made small and fast enough to run on customers' hardware while keeping sufficient accuracy. Compression techniques are known but their effect on this particular task was not known.

### 5.6 Methodology

The project was run as a series of work packages, one for each uncertainty, followed by integration and validation. For each work package the team defined a measurable target, formed hypotheses, built prototypes, tested them against a labelled data set, and recorded the results in the experiment log. Experiments that did not meet the target were analysed and a new hypothesis was formed. A gold-standard data set of annotated amending instruments was created for the project, with annotation guidelines reviewed by an academic team. Data was split so that test instruments were not used in training.

The work was carried out by the Company's engineering and data team, with two externally provided machine-learning engineers working under the Company's direction. The Chief Technology Officer supervised the work and the lead ML engineer, who is the competent professional for the project, designed the experiments and reviewed results. The Product Manager helped define the evaluation protocol and coordinated annotation, and the DevOps Engineer built and maintained the experiment infrastructure.
