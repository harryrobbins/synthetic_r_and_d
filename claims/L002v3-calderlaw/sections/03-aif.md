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

Rhys Ottoway, the CTO, supported Dr Anneliese Brandt, who leads the ML work. She holds a doctorate in computational linguistics and has more than ten years in natural language processing. Full details are in section 07.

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

Only one project was undertaken in the period.

#### Project 1: RegDelta – Regulatory Change Intelligence Engine

**Main field of science or technology.** Computer science, specifically artificial intelligence, natural language processing and machine learning applied to legal and regulatory text.

**Baseline.** Before this work, no system in the industry could automatically establish how amendments to regulatory instruments alter the legal obligations beneath them. Regtech products relied on compliance professionals reading text manually, or on simple text comparison that reveals a wording change without saying what it means for the regulated firm. Pre-trained language models, including transformer-based ones, and natural language processing libraries existed, but they were general-purpose and had not been shown to suit the structure of UK and EU regulatory amendments. The Company's earlier platform found changes using rules and regular expressions and could not cover the full range of amendments. At the start of the period, then, the industry's best practice was manual work supplemented by basic automated comparison.

**Advance sought.** The aim was to advance how well machine-learning systems can interpret amending regulatory instruments, and to work out automatically which obligations on regulated firms had changed, including knock-on changes that come through cross-references. The Company proposed a cutting-edge system combining deep learning, graph-based methods and model compression, so that the full solution could run inside the hardware limits of customers' secure environments. Compared with what the industry had, this would be a significant improvement, with accuracy high enough for compliance teams to use. The advance was in the underlying technology and was not limited to the user-facing product.

**Uncertainties.** At the outset it was not known whether a competent professional could achieve the following. It was unclear whether a machine-learning model could reliably convert the wording of amendment instructions, compound and nested ones included, into exact changes to the base text. It was also unclear how to determine automatically whether changing one provision altered the obligations in other provisions that cross-refer to it, without producing large numbers of false alerts. Whether models could handle long legal provisions and their cross-referenced text without losing important conditions and exceptions was another open question. The last was whether the resulting models could be made small and fast enough for customer hardware while remaining accurate. These uncertainties involved technologies including Python, PyTorch, Hugging Face Transformers, spaCy, Neo4j, ONNX Runtime and Kubernetes.

**How and when the uncertainties were resolved.** From October 2023 to September 2024 the Company ran a systematic programme of experiments, recorded in its experiment log and Jira tickets. Each uncertainty had several approaches tried against it, and failed approaches were discarded. A sequence-to-sequence method for amendment instructions was replaced by a span-tagging method with constrained decoding, which was working by early 2024. A graph-based model with features describing the type of cross-reference was built in spring 2024, and it settled the cross-reference uncertainty. A hierarchical model for long provisions was finished by mid-2024. The model was distilled and quantised in August 2024. In September 2024 final end-to-end testing against held-out regulatory instruments was completed; the targets set at the start had been met, and R&D stopped at that point. The later productionisation work and user interface build were not R&D and are not claimed.
