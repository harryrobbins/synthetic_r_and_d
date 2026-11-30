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

Dr Anneliese Brandt, ML Engineer (Lead), holds a doctorate in computational linguistics and has over ten years of experience in natural language processing. She was supported by Rhys Ottoway, Chief Technology Officer. Their details are in section 07.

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

The Company undertook one project in the period.

#### Project 1: RegDelta – Regulatory Change Intelligence Engine

**Main field of science or technology.** Computer science, with a specific focus on artificial intelligence, natural language processing and machine learning applied to legal and regulatory text.

**Baseline.** The industry did not have a system capable of automatically understanding how amendments to regulatory instruments change the underlying legal obligations. Existing regtech tools available in the industry rely on manual review by compliance professionals or on simple text comparison tools, which show that text has changed but not what the change means for the regulated firm. Existing natural language processing libraries and pre-trained language models, including transformer-based models, were available, but these were general-purpose and had not been shown to work for the structure of UK and EU regulatory amendments. The Company's own earlier version of its platform used rules and regular expressions to detect changes and could not handle the full range of amendments. At the start of the period the state of the art in the industry therefore consisted of manual processes and basic automated comparison.

**Advance sought.** The Company sought to advance the capability of machine-learning systems to interpret amending regulatory instruments and to identify automatically which obligations on regulated firms had changed, including knock-on changes caused by cross-references. The advance was a cutting-edge system that combined deep learning, graph-based methods and model compression so that the whole solution could run within the hardware limits of customers' own secure environments. This would be a significant improvement over what was available to the industry, and would be capable of accuracy sufficient for use by compliance teams. The advance was in the underlying technology, and was not limited to the user-facing product.

**Uncertainties.** At the start of the project it was not known whether the following could be achieved by a competent professional. First, it was uncertain whether a machine-learning model could reliably convert the wording of amendment instructions, including compound and nested instructions, into exact changes to the base text. Second, it was uncertain how to determine automatically whether a change to one provision altered the obligations in other provisions that referred to it through cross-references, without producing large numbers of false alerts. Third, it was uncertain whether models could process long legal provisions with their related cross-referenced text without losing important conditions and exceptions. Fourth, it was uncertain whether the resulting models could be made small and fast enough to run on customer hardware while remaining accurate. These uncertainties used technologies including Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime and Kubernetes.

**How and when the uncertainties were resolved.** The Company followed a systematic programme of experiments between October 2023 and September 2024, recorded in its experiment log and Jira tickets. Several approaches were tried for each uncertainty and the failed approaches were discarded. A sequence-to-sequence approach to amendment instructions was abandoned in favour of a span-tagging approach with constrained decoding, which was working by early 2024. A graph-based model with features describing the type of cross-reference was developed in spring 2024 and resolved the cross-reference uncertainty. A hierarchical model for long provisions was developed by mid-2024. Distillation and quantisation of the model were completed in August 2024. Final end-to-end testing against held-out regulatory instruments was completed in September 2024, at which point the targets set at the start of the project had been met and R&D ceased. Subsequent work to productionise the system and build the user interface was not R&D and is not claimed.
