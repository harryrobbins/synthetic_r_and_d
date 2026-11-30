## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Calderlaw Systems Ltd |
| Company number | ZZ541228 |
| Corporation tax UTR | 9999991348 |
| Registered office | Floor 2, Tannery Wharf, Mill Lane, Harnby ZZ42 7PB |
| Date of incorporation | 9 June 2016 |
| SIC code | 63110 (Data processing, hosting and related activities) |
| Accounting period | 1 October 2023 to 30 September 2024 |
| VAT registration | GB 999 541 228 |
| PAYE reference | 999/ZZ54122 |
| Bank sort code and account for refunds | 00-00-54, account ending 1228 |
| Scheme claimed | SME relief (profit-making) |
| Staff headcount at period end | 27 |
| Claim notification | Not required (claim made within previous three years) |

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
| Firm | Northgate Grant & Tax Ltd |
| Contact | Darren Holloway, Claims Executive |
| Agent reference | NGT/CLS/2025-0417 |
| Telephone | 01632 960 880 |
| Fee basis | Contingent, 25% of relief obtained |
| Agents listed on this AIF | Northgate Grant & Tax Ltd |

### 3.4 Senior officer

| Field | Entry |
|---|---|
| Name | Edmund Ashdown-Pryce |
| Position | Chief Executive Officer and director |
| Responsibility | Senior officer for this claim |

### 3.5 Competent professional

Dr Anneliese Brandt, the lead ML engineer, has a doctorate in computational linguistics and more than ten years of work in natural language processing. The CTO, Rhys Ottoway, gave her support. Their details appear in section 07.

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

The Company ran one project in the period.

#### Project 1: RegDelta – Regulatory Change Intelligence Engine

**Main field of science or technology.** Computer science, focused on artificial intelligence, natural language processing and machine learning as applied to legal and regulatory text.

**Baseline.** No system in the industry could automatically work out how amendments to regulatory instruments change the legal obligations beneath them. Regtech tools on the market relied either on compliance professionals reviewing text by hand or on simple text comparison, which shows that wording has changed but not what the change means for the regulated firm. Natural language processing libraries and pre-trained language models, transformer-based ones included, were available, but they were general purpose and had not been shown to work with the structure of UK and EU regulatory amendments. The Company's earlier platform detected changes with rules and regular expressions and could not handle the full range of amendments. The state of the art at the start of the period was therefore manual work plus basic automated comparison.

**Advance sought.** The Company set out to move forward what machine-learning systems can do in interpreting amending regulatory instruments, and to identify automatically which obligations on regulated firms had changed, including knock-on changes caused by cross-references. The advance was a cutting-edge system that combined deep learning, graph-based methods and model compression, so that the whole solution could run within the hardware limits of customers' own secure environments. This would be a major improvement on what the industry had, with accuracy good enough for compliance teams to rely on. The advance was in the underlying technology and was not confined to the user-facing product.

**Uncertainties.** At the start of the project it was not known whether a competent professional could achieve the following. First, whether a machine-learning model could reliably turn the wording of amendment instructions, including compound and nested instructions, into exact changes to the base text. Second, how to decide automatically whether a change to one provision altered the obligations of other provisions that refer to it through cross-references, without producing large numbers of false alerts. Third, whether models could process long legal provisions together with their related cross-referenced text without losing important conditions and exceptions. Fourth, whether the resulting models could be made small and fast enough to run on customer hardware while staying accurate. These uncertainties involved technologies including Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime and Kubernetes.

**How and when the uncertainties were resolved.** Between October 2023 and September 2024 the Company carried out a systematic programme of experiments, recorded in its experiment log and Jira tickets. For each uncertainty several approaches were tried, and the ones that failed were dropped. A sequence-to-sequence approach to amendment instructions was given up in favour of a span-tagging approach with constrained decoding, which was working by early 2024. In spring 2024 a graph-based model using features that describe the type of cross-reference was built, and it resolved the cross-reference uncertainty. A hierarchical model for long provisions was ready by mid-2024. Distillation and quantisation of the model were completed in August 2024. Final end-to-end testing against held-out regulatory instruments finished in September 2024, by which point the targets set at the start had been met and R&D stopped. The later work to productionise the system and build the user interface was not R&D and is not claimed.
