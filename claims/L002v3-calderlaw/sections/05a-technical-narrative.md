## 5. Technical Narrative

### 5.1 Introduction

The research and development that Calderlaw Systems Ltd ("the Company") carried out in the accounting period 1 October 2023 to 30 September 2024 is described here. The Company ran one qualifying project, CLS-P1 "RegDelta". The report follows the DSIT Guidelines on the meaning of research and development for tax purposes, and covers the baseline, the advance sought, the technological uncertainties, the work done to resolve them and the project boundaries.

Investing in new technology is a constant need for a regulatory technology business working in a fast-moving sector. In the period the Company put substantial resources into artificial intelligence and machine learning in pursuit of a cutting-edge way to interpret regulatory change. A competent professional led the project. Its approach was structured and systematic: hypotheses were formed, experiments designed and run, and the results analysed and written down.

The evidence sits in the Company's Jira project RDX (tickets referenced RDX-nnn), its experiment log (entries CLS-EXP-nn), sprint review minutes (CLS-SR-yyyy-mm) and design documents (CLS-DD-nn). Section 07 indexes all of it.

### 5.2 Project CLS-P1 "RegDelta": overview

RegDelta builds a new machine-learning engine that reads amending regulatory instruments and determines on its own which legal obligations have changed. Amending instruments are how UK and EU regulators and legislators publish changes. They carry instructions to substitute words, insert provisions or omit paragraphs. To understand what an instruction does, one has to apply it to the existing text and also look at the other provisions that refer to the changed text.

Before the project, the Company's platform detected changes using rules, regular expressions and standard text comparison. That could not handle the range of amendment styles met in practice, so compliance teams still had to read each instrument manually to see what had changed for their firm. RegDelta set out to do this automatically, accurately and inside the customer's own secure environment.

The project began on 16 October 2023, and its R&D phase ended on 6 September 2024. Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime, Docker and Kubernetes were among the technologies used, alongside GPU computing both on-premise and in the cloud.

### 5.3 Baseline

As the project started, the industry's state of the art looked like this. Commercial regulatory change products provided alerting and horizon scanning through manual review by analysts. Where automation was used, it was simple text comparison between two versions of a document. That shows where the wording differs but not whether an obligation was added, removed or changed. Official sources publish consolidated legislation only some time after an amendment, so comparing consolidated versions could not give timely alerts.

BERT-style transformer models and other pre-trained language models were widely available, and had been applied to general legal text classification and entity extraction. No commercial or open source system existed that applied amendment instructions to the base text and produced obligation-level change records. The available models were not built for the particular structure and length of regulatory provisions. Graph analysis tools were around too, but none was designed to decide which cross-references carry a change in meaning.

A competent professional with access to these tools could not have built the required system without further research and experimentation.

### 5.4 Advance sought

The advance sought was a new capability in machine learning for the legal domain. Given an amending instrument and the existing text, the system would automatically list the changed obligations, including indirect changes. It had to be accurate enough for compliance teams and small enough to fit within customers' hardware limits. The Company intended to reach this by combining deep learning, graph-based methods and model compression.

This is an advance in computer science, not just existing software pointed at a new data set. The system had to handle instruments of varied structure and length, and its accuracy had to be strong enough for users to rely on it without reading the full text.

### 5.5 Technological uncertainties

A competent professional could not readily resolve the following technological uncertainties when the project began.

**Uncertainty 1: interpreting amendment instructions.** It was uncertain whether a machine-learning model could reliably turn amendment instruction wording into exact changes to the base text, especially for compound and nested instructions. The most effective model architecture was not known.

**Uncertainty 2: cross-reference impact.** It was uncertain how to establish automatically whether a change to one provision changed the meaning of provisions that refer to it. Methods that followed every cross-reference generated large numbers of false alerts, and whether a model could learn to separate genuine effects from incidental references was not known.

**Uncertainty 3: long provisions.** It was uncertain whether language models could process long provisions along with the text they refer to, without losing the conditions and exceptions that determine the obligation. Standard models cap the amount of text they can process.

**Uncertainty 4: deployment constraints.** It was uncertain whether the models could be made small and fast enough for customers' hardware while keeping adequate accuracy. Compression techniques are known, but their effect on this task was unknown.

### 5.6 Methodology

The project was organised as work packages, one per uncertainty, followed by integration and validation. For each work package the team set a measurable target, formed hypotheses, built prototypes, tested them on a labelled data set, and logged the results in the experiment log. When an experiment missed its target, it was analysed and a new hypothesis formed. The project produced a gold-standard data set of annotated amending instruments, and an academic team reviewed the annotation guidelines. Test instruments were kept out of training.

The engineering and data team did the work, with two externally provided machine-learning engineers working under the Company's direction. The CTO supervised. The lead ML engineer, the competent professional for the project, designed the experiments and reviewed the results. The Product Manager helped define the evaluation protocol and coordinated annotation, and the DevOps Engineer built and ran the experiment infrastructure.

