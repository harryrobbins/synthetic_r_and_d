## 5. Technical Narrative

### 5.1 Introduction

This section sets out the research and development that Calderlaw Systems Ltd ("the Company") carried out during the accounting period 1 October 2023 to 30 September 2024. The Company ran one qualifying project, CLS-P1 "RegDelta". The report follows the DSIT Guidelines on the meaning of research and development for tax purposes. It covers the baseline, the advance sought, the technological uncertainties, the work done to resolve them, and the project boundaries.

The Company is an innovative regulatory technology business. Like others in a fast-moving sector, it has to keep investing in new technologies to stay competitive. During the period it put substantial investment into artificial intelligence and machine learning, aiming for a cutting-edge capability to interpret regulatory change. A competent professional led the project, which followed a structured, systematic method: hypotheses were formed, experiments were designed and run, and results were analysed and recorded.

Evidence for the work is kept in the Company's Jira project RDX (tickets referenced RDX-nnn), its experiment log (entries CLS-EXP-nn), sprint review minutes (CLS-SR-yyyy-mm) and design documents (CLS-DD-nn). Section 07 holds the full index.

### 5.2 Project CLS-P1 "RegDelta": overview

RegDelta is a project to build a new machine-learning engine that reads amending regulatory instruments and works out on its own which legal obligations have changed. The United Kingdom and European Union regulators and legislators publish changes as amending instruments. These carry instructions such as substituting words, inserting provisions or omitting paragraphs. The effect of an instruction can only be understood by applying it to the existing text and by looking at other provisions that refer to the altered text.

Before the project, the Company's platform detected changes with rules, regular expressions and standard text comparison. That approach could not cope with the range of amendment styles seen in practice, so compliance teams still had to read every instrument by hand to work out what had changed for their firm. RegDelta set out to build technology that could do this automatically, accurately and inside the customer's own secure environment.

The project started on 16 October 2023 and its R&D phase ended on 6 September 2024. It used a range of technologies, including Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime, Docker and Kubernetes, together with GPU computing both on-premise and in the cloud.

### 5.3 Baseline

At the start of the project the state of the art in the industry was as follows. Commercial regulatory change products offered alerting and horizon scanning based on manual review by analysts. Where automation existed, it was simple text comparison of two versions of a document. That highlights differences in wording but does not show whether an obligation has been added, removed or changed. Consolidated versions of legislation are only published by official sources some time after an amendment, so comparing consolidated versions could not produce timely alerts.

Pre-trained language models, BERT-style transformers included, were widely available. They had been applied to general legal text classification and to entity extraction. Still, no system, commercial or open source, applied amendment instructions to the base text and produced obligation-level change records. The available models were not designed for the particular structure and length of regulatory provisions. Standard graph analysis tools existed but were not built to decide which cross-references carry a change in meaning.

A competent professional with access to these tools could therefore not have built the required system without further research and experimentation.

### 5.4 Advance sought

The advance sought was a new capability in machine learning for the legal domain: a system that takes an amending instrument and the existing text and automatically produces a list of changed obligations, including indirect changes. It had to be accurate enough for compliance teams and small enough to run within customers' hardware limits. The Company intended to get there by combining several advanced technologies, namely deep learning, graph-based methods and model compression.

This is an advance in computer science and not simply an application of existing software to a new data set. The system had to handle instruments of varied structure and length, and its accuracy had to be high enough that users could rely on it without reading the full text.

### 5.5 Technological uncertainties

A competent professional could not readily resolve the following technological uncertainties at the start of the project.

**Uncertainty 1: interpreting amendment instructions.** It was uncertain whether a machine-learning model could reliably turn the wording of amendment instructions into exact changes to the base text, especially for compound and nested instructions. It was not known which model architecture would work best.

**Uncertainty 2: cross-reference impact.** It was uncertain how to establish automatically whether a change to one provision changed the meaning of provisions that refer to it. Methods that followed every cross-reference produced large numbers of false alerts, and it was unknown whether a model could learn to tell genuine effects from incidental references.

**Uncertainty 3: long provisions.** It was uncertain whether language models could process long provisions together with the text they refer to without losing the conditions and exceptions that determine the obligation. Standard models are limited in how much text they can take in.

**Uncertainty 4: deployment constraints.** It was uncertain whether the models could be made small and fast enough for customers' hardware while keeping adequate accuracy. Compression techniques are known, but their effect on this particular task was not known.

### 5.6 Methodology

The project ran as a series of work packages, one for each uncertainty, followed by integration and validation. For each work package the team set a measurable target, formed hypotheses, built prototypes, tested them against a labelled data set, and recorded the results in the experiment log. Experiments that missed the target were analysed, and a new hypothesis was formed. The project created a gold-standard data set of annotated amending instruments, and an academic team reviewed the annotation guidelines. The data was split so that test instruments were never used in training.

The Company's engineering and data team carried out the work, with two externally provided machine-learning engineers working under the Company's direction. The Chief Technology Officer supervised the work. The lead ML engineer, who is the competent professional for the project, designed the experiments and reviewed the results. The Product Manager helped define the evaluation protocol and coordinated annotation, and the DevOps Engineer built and maintained the experiment infrastructure.

