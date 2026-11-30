## 3. Additional Information Form

### 3.1 Company details

| Field | Entry |
|---|---|
| Company name | Halbrook Precision Components Ltd |
| Company number | ZZ686700 |
| Corporation tax UTR | 9999946573 |
| Registered office | Unit 12, Marlowe Works, Ashgrave Industrial Estate, Felbridge ZZ44 8DF |
| Works address | As registered office (6,800 m² machining and metrology facility) |
| Date of incorporation | 9 June 2009 |
| Accounting period | 1 November 2023 to 31 October 2024 |
| VAT registration | GB 999 4172 63 |
| PAYE reference | 999/ZZ41207 |
| SIC code | 28990 |
| Bank sort code and account for repayment | 00-00-41, account ending 7722 |
| Scheme claimed | SME R&D relief (profit-making) |
| Staff headcount at period end | 165 |
| Turnover for the period | £18,410,000 |
| First-time claimant | Yes |
| Claim notification submitted | 21 February 2025 |

### 3.2 Company contact

| Field | Entry |
|---|---|
| Name | Alison Crewe |
| Role | Finance Director |
| Telephone | 01632 960 772 |
| Email | finance@halbrook-precision.example |

### 3.3 Agent

| Field | Entry |
|---|---|
| Agent | Tessaly Consulting LLP |
| Agent type | Specialist R&D tax adviser |
| Address | 4th Floor, Quillbeck House, Dunmarrow ZZ12 3AB |
| Lead adviser | Dr Selina Marchbank, CTA |
| Fee basis | Fixed fee, not contingent on the amount of relief obtained |
| Agent authorised to submit | Yes (64-8 dated 3 February 2025) |
| Agents who have advised on this claim | Tessaly Consulting LLP only |

### 3.4 Senior officer of the company

| Field | Entry |
|---|---|
| Name | Gareth Pemberton |
| Role | Managing Director |
| Responsible for | Approval of the claim and the declaration in section 7 |

### 3.5 Cost totals by category

| Category | Amount claimed |
|---|---:|
| Staff costs | £1,165,637 |
| Externally provided workers | £148,500 |
| Contracted-out R&D (subcontractors) | £61,000 |
| Consumables | £261,300 |
| Software | £31,500 |
| Data licences and cloud computing | £32,500 |
| Other | £0 |
| **Total qualifying expenditure** | **£1,700,437** |

### 3.6 Project descriptions

Every pound of qualifying expenditure in the period belongs to the single project the company carried out.

#### Project 1: STRATA, residual-stress-aware adaptive machining of thin-walled aerospace casings

**Main field of science or technology.** Manufacturing engineering. The field spans materials processing and precision machining of nickel-based superalloys and titanium alloys, computational mechanics (finite element analysis of residual stress redistribution) and metrology.

**Baseline.** The published state of the art, as of 1 November 2023, when the project started, treated distortion in machined thin-walled forged and ring-rolled parts as an initial residual stress problem. Contour, slitting and diffraction methods can map that stress in a sacrificial part, and element-deactivation finite element models can predict distortion provided the initial stress field is assumed (Withers and Bhadeshia, 2001; Schajer, 2013). Commercial CAM systems give fixed geometric offsets and stress-relief annealing cycles, but they cannot infer the starting stress of an individual blank without destroying it, nor fit finishing toolpaths to that stress. The company's own routine, which combined a stress-relief anneal, symmetric roughing and hand-iterated finishing guided by CMM feedback, reached first-pass conformance of 71%, scrap of 14% and rework of 15% on thin-walled Inconel 718 and Ti-6Al-4V casings (1.2 to 2.0 mm walls, 310 to 480 mm diameter).

**Advance sought.** The goal was a machining method that forecasts and compensates the distortion of each individual blank, without destructive testing of production parts. Three things were needed: (i) a non-destructive or minimally invasive way of characterising a blank's initial residual stress field to within 40 MPa; (ii) a finite element model, calibrated against that characterisation and against machining-induced surface layer stresses, that predicts final circularity error to within 0.02 mm RMS; and (iii) an adaptive finishing toolpath strategy that runs on a production machine tool without regenerative chatter, reaching first-pass conformance of at least 92% (circularity 0.05 mm, flatness 0.04 mm) with scrap of no more than 3%. The published literature and commercial software offer no such combination.

**Uncertainties.** (1) Whether a ring-rolled blank's initial residual stress could be inferred, accurately enough, from a non-destructive measurement such as ultrasonic acoustoelastic time-of-flight, given that texture and grain size in nickel-alloy forgings confound the stress signal. (2) Whether a finite element model could predict final distortion to within 0.02 mm, when initial stress, machining-induced layer stress, fixture compliance and clamp sequence all interact in a wall only 1.2 mm thick whose stiffness changes continuously as material is removed. (3) Whether toolpath offsets could be updated between roughing and finishing without destabilising the cut, given that the casing's dynamic stiffness and modal frequencies change as the wall thins and no stability data existed for these geometries.

**How and when the uncertainties were resolved.** The work ran from 1 November 2023 to 25 October 2024. Baseline performance was set by 24 casings machined in November and December 2023. Contour-method measurement of six blanks in January and February 2024 found peak hoop stress of 310 MPa and a 2.1-fold variation between lots. Ultrasonic screening in February and March 2024 correlated poorly with the contour data (r-squared 0.41) and was abandoned. A slot-release deflection measurement in March 2024 did better, reaching r-squared 0.83 and 38 MPa RMS error. Between April and June 2024, successive finite element model versions brought prediction error down from 0.094 to 0.026 mm RMS. In June and July 2024, stability-lobe mapping and a spindle-speed modulation schedule resolved chatter in the adaptive loop. A 40-casing verification batch in August 2024 reached 85.0% first-pass conformance. Recalibration over an extended stress envelope came in September 2024, and a 60-casing validation batch in October 2024 then achieved 93.3% first-pass conformance and 1.7% scrap. By 25 October 2024 all three uncertainties were resolved.
