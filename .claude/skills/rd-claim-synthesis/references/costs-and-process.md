# Qualifying costs and claim process (UK R&D relief)

Researched 2026-11-30 from gov.uk guidance and the CIRD manual. The CIRD manual pages cited show "Updated: 29 October 2026". The other pages' dates are listed under Sources. Use this file to make synthetic claims realistic. Every figure below comes from the cited page. Where the guidance is silent, this file says so rather than filling the gap.

Regimes by accounting period (AP):
- **APs beginning before 1 Apr 2024:** the SME scheme or RDEC.
- **APs beginning on or after 1 Apr 2024:** the merged RDEC scheme (20%) or ERIS (an extra 86% deduction, so 186% in total; payable credit up to 14.5% of the surrenderable loss; R&D intensity of at least 30%).
- **PAYE cap:** £20,000 + 300% of relevant PAYE/NIC.
- **Payment condition:** all expenditure must have been paid.

Detail is in `schemes-and-rates.md`.

## General rules (all categories)
- Costs count only from the start of the R&D (when work to resolve the scientific or technological uncertainty begins) to its end (when the uncertainty is resolved or work stops).
- Costs must be **paid** before the claim is made.
- Only the listed categories qualify. **Never qualifying:**
  - production and distribution of goods or services
  - **capital expenditure**
  - land
  - patents and trademarks
  - rent, rates and leasing
- Qualifying indirect activities (QIAs) can be claimed only where they are part of the project and specifically identifiable. Examples:
  - scientific and technical information services
  - project-only security
  - project admin, clerical, finance and HR
  - maintenance of R&D equipment
  - feasibility studies that set strategic direction
- **Data and cloud costs on QIAs never qualify.**
- **Categories under the reformed reliefs** (CIRD131000):
  - staffing
  - software
  - data licences
  - cloud computing
  - consumables
  - EPWs
  - contractor payments
  - clinical trial subjects
- **Contributions to independent research:** abolished for APs from 1 Apr 2024. Before that date they were RDEC only, paid to an unconnected qualifying body, individual or firm.

## Staff costs (CIRD83200 / CIRD133000)
- **In:**
  - salaries, wages, perquisites and profits (emoluments)
  - employer secondary Class 1 NIC
  - employer pension contributions
  - equivalent compulsory overseas social security (EEA and Switzerland)
  - cash reimbursed expenses incurred in doing the job
  - staff training costs (per the gov.uk costs page)
- **Bonuses and one-off payments:** only to the extent attributable under s1124.
- **Out:**
  - benefits in kind (company car, fuel, accommodation, vouchers)
  - redundancy pay, PILON and gardening leave
  - home-to-work travel
  - spend charged to a company credit card (this is not a "reimbursed expense")
  - furlough pay for no work
  - routine payroll and other clerical work that would have happened anyway
- **Dividends:** neither page mentions them. They are not emoluments, so a director paid by dividends has little or no qualifying staff cost. (This is an inference, not stated in the guidance.)
- **Who counts:** directors and employees of the **claimant company only** who are "directly and actively engaged". It is the duties that count, not the job title.
- **Recharges:** staff recharged from another group company are not staff costs. They may qualify as EPWs.
- **Apportionment by time:** for example, 90% of time on R&D means 90% of salary.
- **Support staff:** support staff are never 100% if they have other duties.
- **Corporate functions are excluded:** HR line-management support, and finance work on accounts or audit of project spend.

## Externally provided workers (EPWs) (CIRD137000)
- **What an EPW is:** a worker supplied by a staff provider under contract.
- **What an EPW is not:**
  - agency recruitment fees
  - outsourcing of part of the R&D (that is a contractor payment)
  - self-employed consultants (also contractor payments)
- **Unconnected parties:** **65%** of the payment that is attributable to qualifying earnings.
- **Connected parties:** the **lower of** the payment and the provider's relevant expenditure, as shown in GAAP accounts for a period ending no more than 12 months after the claimant's period.
  - A provider's profit margin is therefore not claimable.
  - The connection test is at CIRD82150 / CIRD192000.
- **Election to be treated as connected:** a joint, irrevocable election made in writing within **2 years** of the end of the AP in which the contract was entered.
- **Overseas restriction (APs from 1 Apr 2024):** only earnings subject to UK PAYE/NIC, wholly or in part, qualify, unless the s1138A exception applies.
  - Manual example: 6 of 10 workers are UK-based, so 65% × 60% = 39% of the payment qualifies.
- **AIF:** asks optionally for the number of EPWs and the providers' PAYE references (from Apr 2023).

## Contracted-out R&D / subcontractors (CIRD138000, CIRD161000)
- **APs before 1 Apr 2024:**
  - SMEs could claim for subcontracting to any contractor.
  - Large companies, and SMEs fully subsidised, could claim only for payments to qualifying bodies, individuals or partnerships of individuals.
  - Unconnected: 65%. Connected: lower of payment and contractor's relevant costs.
- **APs from 1 Apr 2024 (all company sizes):**
  - Only the company that **decided on or initiated** the R&D can claim. It must evidence that it made the decision and planned the work.
  - **Test:** R&D is contracted out when it is "reasonable to assume" the customer **intended or contemplated** R&D of that sort when contracting.
    - "Intended or contemplated" needs a specific appreciation of the R&D to be done, not mere awareness.
    - A client indifferent to how the work is delivered does not intend the R&D.
  - **Evidence HMRC weighs:**
    - contract wording
    - IP ownership
    - financial risk
    - autonomy
    - how the results will be exploited
    - the decision process and the seniority of decision-takers
    - whether the client's primary objective was a finished project or the R&D itself
  - **Agreement between the parties** on who claims is "generally persuasive".
  - **Scoping at the provider's own risk:** a provider can claim pre-contract scoping work. Implementation work after the contract is normally the client's to claim.
  - **Contractor claims:** a contractor can claim for R&D contracted to it only if the client is an "irrelievable client", meaning an ineligible company or a person outside a taxable trade.
- **Unconnected contractor:** **65%** of the relevant portion (UK R&D, plus overseas R&D within s1138A).
  - Example: £50k paid, of which £25k is UK work and £25k is overseas (non-exempt). The claim is £25k × 65% = **£16,250**.
- **Connected contractor (or joint election):** lower of the payment and the contractor's own relevant expenditure.
  - That relevant expenditure is the contractor's staffing, software, data, cloud, consumables, clinical trial payments and qualifying EPWs.
  - Its payments to third parties are excluded.

## Consumables (CIRD82300 / CIRD82400 / CIRD136000)
- **Qualifying consumables:** items used up or transformed by the R&D so that they are "no longer so useable in their original form". Examples:
  - materials and chemicals
  - ingredients
  - fuel, power and water
- **Prototype components:** components built into a prototype can qualify.
- **Mixed-use utilities:** apportion them, including standing charges. HMRC accepts floor area or staff numbers as a basis and "doesn't expect detailed enquiries" if the basis is reasonable.
- **Indirect use:** does not qualify. Example: power for a training facility.
- **s1126A (from 1 Apr 2015):** consumables physically or chemically incorporated into items **sold or transferred in the ordinary course of business** are excluded.
  - The cost is lost in the AP when the item is sold.
  - It remains claimable in earlier years, and for any portion retained for trials or scrapped.
- **Not "ordinary course" for s1126A:**
  - waste transfers
  - inevitable by-products
  - fortuitous one-off sales
  - sales below the cost of the incorporated consumables

## Software (CIRD134000)
- **Qualifying:** revenue spend on software used in R&D, including QIAs.
- **Partly used for R&D:** use an "appropriate apportionment", for example by staff numbers where R&D and non-R&D staff share a product.
  - Close to 100% only if used almost exclusively for R&D.
  - "Much lower" if it is mostly used for other tasks.
- **Examples:** HR software used for routine work on R&D staff is in. Software to train HR staff is out.

## Data licences and cloud computing (APs beginning on or after 1 Apr 2023; CIRD135000)
- **Data licence:** a licence to access and use a collection of digital data.
- **Cloud computing:** covers data storage, hardware facilities, operating systems and software platforms.
- **Must be used directly** in resolving the scientific or technological uncertainty.
  - **QIA use does not qualify**, unlike software.
  - **Production hosting of a live product is not R&D use.** That follows from the "directly contribute" test, though the manual gives no hosting example.
- **Draft guidance** (consultation outcome, not final manual text):
  - Buying data outright, where ownership passes, is likely capital and so does not qualify.
  - Building your own cloud infrastructure is not this category and may be capital.
  - Mixed use can be apportioned by staff hours, licence numbers or storage ratios.

## Clinical trial volunteers (CIRD139000)
- Payments to subjects of clinical trials qualify.

## Overseas restriction (APs from 1 Apr 2024; CIRD150000–152000)
- **Restricted expenditure:**
  - contractor payments for R&D done overseas
  - EPWs whose earnings are not subject to UK PAYE/NIC
- **Not restricted (on these pages):** the claimant's **own employees**. They are staff costs, and the overseas pages do not mention them.
- **Exception (s1138A):** the R&D is done abroad because a condition **necessary** for it is absent in the UK, and it would be **"wholly unreasonable"** to replicate that condition here.
  - Qualifying conditions: geographical, environmental or social (for example disease incidence, trial population, physical features, centres of expertise, facilities, material supply, IP and legal factors), or legal and regulatory requirements.
  - **Disregarded:** the cost of the R&D and the availability of workers. "These are the only conditions that are excluded."
  - Example: a cheaper overseas trial fails the test. A German trial required for price reimbursement can pass.
- **Northern Ireland:** NI-registered SMEs claiming ERIS are exempt unless they opt out. The restriction still applies to their merged RDEC expenditure.

## Subsidised expenditure
- **APs before 1 Apr 2024:**
  - Subsidised SME costs (notified state aid or a grant) go to RDEC.
  - The uncovered part of a cost can go to the SME scheme.
- **APs from 1 Apr 2024:** **no subsidy restriction** under merged RDEC or ERIS.

## Apportionment and evidence
- **HMRC's stated approach:** a "reasonable", "pragmatic" basis, with no detailed enquiry into whether a slightly more accurate method exists (CIRD82300, CIRD134000).
- **Typical bases:**
  - time for staff and EPWs
  - staff numbers or licence counts for software
  - floor area or staff numbers for utilities
  - hours or storage ratio for cloud
- **Evidence the guidance names:**
  - contract terms and decision records for contracting-out
  - provider GAAP accounts for connected EPWs or contractors
  - an optional supporting R&D report covering methodology, sampling and the competent professionals
- **Timesheets:** not explicitly required by the pages read.

## AIF fields
Sources: the gov.uk AIF guidance (updated 26 Sep 2025), CIRD182000 (statutory content under SI 2023/813, Sch 2), and BDO's Apr 2025 guide for the cost-category labels (marked [BDO]). **No character limits are stated in any source.**

**When and how it is submitted**
- **Mandatory** for claims made on or after **8 Aug 2023**.
- One AIF is required per AP. A period of account over 12 months needs two (for example, 16 months = 12 + 4).
- It must be submitted **on or before** the claim date. On the same day, the AIF goes first: if the CT600 arrives first, the claim is rejected and HMRC removes R&D from the CT600.
- A missing or unsatisfactory AIF makes the claim **invalid**. Answers must address the question directly: references to external documents and "nonsense responses" are not accepted, and incomplete answers raise the enquiry risk.
- It can be filed by the company (Government Gateway login for the claimant's UTR) or by an agent (agent services account; no Online Agent Authorisation needed).
- There is no group login. The form cannot be viewed after submission, so a copy should be saved.
- HMRC emails a **submission reference** (receipt).

**1. Business details**
- registered name
- CT UTR (must match the CT600)
- employer PAYE reference
- VAT number
- SIC code
- NI companies only: CRN (8 characters, or "NI" + 6 digits) and registered address

**2. Contact details**
- name and role of the person completing the form
- **whether that person is the senior responsible officer**
- email (with consent to use it) and telephone
- the **main senior internal R&D contact** (for example a director)
- **every agent involved** in the claim: anyone who advised, analysed costs, helped with technical assessments, provided information, or completed the AIF or CT600

**3. About the claim**
- AP start and end dates (must match the CT600; use mean dates if a mean accounting date applies; a mismatch means rejection)
- whether the AP is part of a long period of account
- NI questions: trade in goods or electricity, s1112J(4) opt-out, de minimis aid over the last 3 years, and declarations

**4. Scheme and expenditure**
- scheme claimed (merged RDEC / ERIS, or SME / RDEC for older periods)
- qualifying expenditure **by category**. [BDO] lists the categories as:
  - staffing costs
  - EPWs
  - consumable items
  - contracted-out R&D
  - contributions to independent R&D (pre-Apr 2024)
  - software licences
  - payments to clinical trial participants
  - cloud computing services
  - data licences
- qualifying indirect activity expenditure. CIRD182000 says it is entered as a **global figure**. The gov.uk page says to give QIA costs "for each project". Model both: a global figure and a per-project split.
- **where the activity took place**

**5. EPWs and contracted-out R&D**
- **EPWs:**
  - number of EPWs
  - UK PAYE references of the providers for **up to 10 of the largest groups**
  - **overseas EPW amounts**
- **Contracted-out R&D:**
  - **overseas amounts**
  - a **s1138A narrative** justifying overseas work
  - **contractor company details**

**6. ERIS / intensity** (if claiming the higher SME rate)
- eligibility
- PAYE cap exemption
- qualifying expenditure not already claimed under RDEC
- total relevant expenditure (GAAP trading costs + s1045 pre-trading costs + s1308 capitalised R&D, excluding payments to connected companies)
- trading and operating expenses
- **connected companies** (connected on at least one day of the period): name, registration, R&D expenditure, total expenditure, s1308 adjustments

**7. Capitalised R&D**
- whether a s1308 deduction was taken, and the amount

**8. Projects**
- **total number of projects**
- **how many to describe:**
  - 1–3 projects: describe all of them.
  - 4–10 projects: describe at least 3, together covering at least 50% of qualifying expenditure.
  - More than 10 projects: describe at least 3 covering at least 50%. If that needs more than 10 projects, describe the 10 with the highest spend.
- **Mixed SME/RDEC claims:** apply the rule to each scheme separately.
- **Per described project:**
  1. project name
  2. main field of science or technology (mathematics counts as science from Apr 2023)
  3. **baseline**: the knowledge or capability at the start that the company aimed to advance
  4. **advance sought**: a "significant appreciable improvement", not routine
  5. **scientific or technological uncertainties**: why they are uncertain for the industry, and why a competent professional could not resolve them readily
  6. **how the project sought to overcome them**: direct activities and QIAs, methods, why the work was not straightforward, and whether the uncertainties were resolved (or why not)
  7. scheme
  8. qualifying expenditure for the project (and the relief claimed)

**9. Optional supporting report**
- Send by email to RD.IncentivesReliefs@hmrc.gov.uk or attach to the CT600.

**10. Declarations**
- NI de minimis declarations.
- [BDO] also describes approval by a named responsible individual.

## Claim notification & amendments

**Claim notification (CNF)** — guidance updated 29 Oct 2026
- **Who must file:** companies claiming for APs beginning on or after **1 Apr 2023** that are first-time claimants, or whose last claim was made more than **3 years** before the last day of the notification window.
- **Exemption from the 3-year test is lost** if:
  - HMRC removed the prior claim from the CT600, or
  - the prior claim was for a pre-Apr 2023 AP made by amendment received on or after 1 Apr 2023.
- **Window:** from the first day of the period of account to **6 months after its end**. Example: a period of account from 1 Jan to 31 Dec 2024 has a window ending 30 Jun 2025.
- **Claim made within the window:** filing the claim itself (on the CT600 or by amendment) received within the window counts instead of a CNF.
- **Content:**
  - UTR
  - senior internal R&D contact
  - contact details of all agents involved
  - AP and period-of-account dates
  - high-level summary of planned R&D
- **Missing the window:** the claim is **invalid**. This is a hard cut-off.
- **NEW:** "You do not need to submit a claim notification form for claims made on or after **1 April 2027**" (added 29 Oct 2026, no reason given).

**Amending a claim**
- **Time limit:** CT600 amendments must usually be made **within 12 months of the filing deadline**.
  - The CT filing deadline is 12 months after the AP end, so this is about 24 months from AP end. That conversion is a general CT rule, not stated on the page.
- **After the window:**
  - Overpaid tax can still be claimed through overpayment relief.
  - An R&D overclaim goes through the **R&D disclosure service**, or the CDF if deliberate.
  - Disclosures cover up to 4 years back (reasonable care) or 6 years (careless).
- **AIF on amendment (CIRD182000):**
  - Amending a valid claim does **not** strictly need a new AIF.
  - A new AIF for "material changes" (adding or removing a project, or a significant expenditure change) "may reduce the risk of compliance intervention".
  - A **new AIF is mandatory** when a claim is withdrawn and remade, or when a different scheme is claimed by amendment (for example, ERIS originally and RDEC on amendment).
- **Overclaim disclosures and agents:**
  - A non-authorised agent must file **COMP1a**.
  - HMRC may ask for the **name of the agent who prepared the original claim**.
  - The offer must be the full overclaimed amount, not the net after the agent's fee.
  - The disclosure reduction is limited if correction takes more than about 3 years.
- **Agent change:** no page explains a change of agent. The practical effect is that the AIF and CNF list "all agents involved", so a resubmission via a new firm should name both the old and the new agent.

## HMRC on error, fraud and agents
Source: *Approach to R&D tax reliefs 2023–24*, published 30 Oct 2024.

**Error and fraud rates (overall / SME / RDEC)**

| Year | Overall | SME | RDEC | Total value |
|---|---|---|---|---|
| 2020-21 | 16.7% | 24.4% | 3.6% | £1,127m |
| 2021-22 | 17.6% | 25.8% | 4.6% | £1,337m |
| 2022-23 (illustrative) | 13.3% | 19.5% | 1.7% | £1,051m |
| 2023-24 (illustrative) | 7.8% | 14.6% | 2.8% | £601m |

**MREP2 findings (2021-22 SME claims)**
- About half of claims were non-compliant in whole or part, and **30% were wholly non-compliant**.
- **21%** of claims involved some R&D but overclaimed.
- Non-compliance was **26% of claimed value**.
- Fraud markers appeared in fewer than 10% of cases (about 5% of value).
- **First-time claimants:** 64% of value was non-compliant, and 46% of claims were wholly non-compliant.
- **Claims over £1m:** about 75% compliant. Smaller bands were 29–58% compliant.
- **Non-compliance by value, by sector:**
  - accommodation and catering: 91%
  - wholesale and retail: 64%
  - other services: 44%
  - finance: 38%
  - professional: 20%
  - manufacturing: 15%

**Agents and advisers**
- Over 90% of claimants use an agent.
- About half use a specialist R&D agent.
- Non-compliance by value: 28% with an agent vs 21% without.
- Over 90% of fraud cases used **nominee bank accounts**.
- HMRC does not regulate agents.

**HMRC's response**
- **Measures introduced:**
  - AIF, officer and adviser notification, and digital-only claims (Aug 2023)
  - claim notification (APs from Apr 2023)
  - restrictions on assignments (Nov 2023) and nominations (Apr 2024)
- **Compliance activity in 2023-24:**
  - 9,700 checks (17% coverage)
  - £441m recovered
  - 77% of checks led to an adjustment
- **Agent Educational Model (Jan 2024):** Agent Relationship Managers for agents with multiple similar-risk claims.
- **Volume contact:** HMRC writes to customers making similar errors.

## Grey areas and aggressive positions

| Position | Arguable / wrong | Figure signal | Text signal |
|---|---|---|---|
| 100% of director time apportioned to R&D | Arguable only for a tiny pure-R&D start-up. Usually wrong, because directors also run the business | Staff costs ≈ entire payroll; director salary claimed in full; staff R&D % identical (100%) for everyone | Directors named as "lead engineer" with no technical detail; no mention of management duties |
| Director paid mainly by dividends, dividends added to staff costs | Wrong (dividends are not emoluments) | Staff cost exceeds PAYE salary in the accounts; PAYE cap headroom inconsistent | "Remuneration" used loosely; no payroll figures |
| Benefits in kind (car, health) in staff costs | Wrong | Staff cost per head above salary + NIC + pension | — |
| Re-badging business-as-usual time (support, maintenance, routine development, sales engineering) | Wrong where there is no uncertainty; arguable for a QIA slice | Stable or rising R&D share across years with no new projects; 80–100% of a dev team | Baseline describes the company's own product, not the field; "uncertainties" are deadlines, integration or client requirements; vague "how resolved" |
| Cloud hosting of the live production app | Wrong (not used directly in resolving uncertainty) | Cloud line ≈ whole AWS/Azure bill; cloud grows with customers or revenue | "Platform hosting", "uptime", "customers", "scaling to users" |
| R&D compute or test environments in the cloud | Legitimate if apportioned | Cloud = small share of the bill, apportioned by hours or environment | "Training runs", "test cluster", "experimental environment" |
| Cloud or data costs on QIAs (HR, finance systems) | Wrong | Cloud on a project tagged admin or support | — |
| Company-wide software licences (Microsoft 365, CRM, accounting) claimed at a high % | Arguable only at a low % by staff numbers; wrong at 100% | Software ≈ the whole IT spend; % above the R&D headcount share | No apportionment basis stated |
| Connected EPW or contractor claimed at the invoiced cost-plus amount | Wrong (lower of payment and provider's GAAP relevant cost) | Connected EPW claimed at 100% of the invoice; no provider accounts; group recharge also counted as staff | "Group service company", "intercompany recharge" |
| Unconnected EPW or contractor claimed at 100% | Wrong (65% cap) | Claimed amount = invoice total, not 0.65 × invoice | — |
| Group payroll recharge treated as own staff costs | Wrong (EPW rules apply) | No employer PAYE reference, or a group company's | "Employed via parent" |
| Contractors who are in fact overseas (offshore dev shop, overseas EPWs) | Wrong for APs from Apr 2024 unless s1138A applies; cost and skills shortage are excluded reasons | Overseas amount = 0 while contractor names or currencies are foreign; or an overseas amount with a narrative citing cost or talent | "Specialist talent unavailable in the UK", "more cost-effective team in [country]" |
| Customer-driven work claimed by the supplier (merged scheme) | Wrong if the client intended or contemplated the R&D; arguable if self-initiated scoping at own risk | Contracted-out income; client-funded projects claimed in full | "Bespoke solution for client X", "client specification" |
| Consumables later incorporated into products sold | Wrong in the year of sale; arguable for scrapped or retained items | Consumables ≈ cost of sales; high consumables in a manufacturing or food business | "Pilot batch sold", "first production run" |
| Consumables only indirectly used (office power, general rent) | Wrong (rent is excluded; indirect power is excluded) | Utilities claimed at 100%; rent in consumables | — |
| Capital equipment (servers, laptops, tooling) as consumables or software | Wrong | Consumables spike in a year of capital purchases | "Purchased new rig" |
| Costs outside the project dates (pre-uncertainty build, post-launch) | Wrong | Project spend runs the full AP while the narrative says it ended mid-year | "Completed in Q2", yet 12 months of costs |
| Grant-funded work double-counted (pre-Apr 2024 SME) | Wrong under the SME scheme (route to RDEC) | Grant income in accounts; same project at the SME rate | Innovate UK mentioned |
| Inflated project count with boilerplate | Signals poor quality | Many small projects; described projects cover just over 50%; identical costs per project | Copy-paste baselines, advances and uncertainties; field = "software" for everything; sector of accommodation, catering or retail |

## Legitimate amendment vs aggressive resubmission

**Legitimate amendment (same agent or in-house)**
- **Timing:** within 12 months of the filing deadline.
- **Direction:** often a **reduction**, or a modest increase with a specific cause:
  - a missed invoice
  - corrected apportionment
  - an s1126A adjustment
  - an EPW figure corrected to 65%
- **Figures:**
  - The change is concentrated in one or two categories.
  - Totals reconcile to the accounts.
  - The project count is unchanged or changes by one with a stated reason.
- **New AIF:** filed only for a material change. It names the same senior officer and agents and explains the change.
- **Text:** the same projects keep consistent baselines and advances. The new wording adds specifics (methods, results) and states the correction plainly, for example "staff % reduced from 85% to 60% after timesheet review".

**Aggressive resubmission via a new agent**
- **Timing and process:**
  - Arrives close to the amendment deadline.
  - Is filed after HMRC rejected or removed the original claim (which also means a CNF is needed again).
  - Or is a withdraw-and-remake that requires a new AIF.
- **Agents:**
  - A **new agent** appears.
  - The original agent is omitted, even though "all agents involved" must be listed.
  - The senior officer changes to an external-facing name.
- **Figures:**
  - Total **rises substantially** (for example 1.5–3×) with no change in headcount or turnover.
  - Staff R&D % jumps to 90–100%.
  - New cloud, software and data lines equal to whole IT bills.
  - Connected or unconnected EPWs claimed at 100%.
  - Overseas contractor amounts reclassified to 0.
  - Extra projects added so that the described ones just clear 50%.
  - Round numbers, or identical per-project costs.
- **Text:**
  - Projects renamed or re-scoped.
  - Generic uncertainty language reused across clients (agent templating).
  - The baseline is shifted downward to make the advance look larger.
  - Activities previously called routine are now "experimental".
  - The how-resolved answers are vaguer, not more specific.
- **Linked signals:**
  - The same agent has many similar resubmissions (the HMRC Agent Relationship Manager trigger).
  - Payment goes to a different or nominee bank account.
  - Fee-netted payments.

## Sources
All accessed 2026-11-30.
- Check if you can claim R&D relief — https://www.gov.uk/guidance/corporation-tax-research-and-development-rd-relief (updated 8 May 2024)
- RDEC for large companies — https://www.gov.uk/guidance/corporation-tax-research-and-development-tax-relief-for-large-companies (updated 21 Nov 2024)
- Merged scheme and ERIS — https://www.gov.uk/guidance/research-and-development-rd-tax-relief-the-merged-scheme-and-enhanced-rd-intensive-support (updated 8 Jan 2026)
- Check what R&D costs you can claim — https://www.gov.uk/guidance/check-what-research-and-development-rd-costs-you-can-claim (published 31 Oct 2024, no later date shown)
- AIF guidance — https://www.gov.uk/guidance/submit-detailed-information-before-you-claim-research-and-development-rd-tax-relief (updated 26 Sep 2025)
- Claim notification — https://www.gov.uk/guidance/tell-hmrc-that-youre-planning-to-claim-research-and-development-rd-tax-relief (updated 29 Oct 2026)
- Claimed too much R&D relief — https://www.gov.uk/guidance/tell-hmrc-if-youve-claimed-too-much-research-and-development-rd-tax-relief (updated 14 Aug 2026)
- Making changes to a Company Tax Return — https://www.gov.uk/company-tax-returns/making-changes (no date shown)
- HMRC approach to R&D tax reliefs 2023–24 — https://www.gov.uk/government/publications/hmrcs-approach-to-research-and-development-tax-reliefs-2023-to-2024/approach-to-research-and-development-tax-reliefs-2023-to-2024 (published 30 Oct 2024; no 2024–25 edition found)
- CIRD manual pages, each showing updated 29 Oct 2026, under https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/:
  - cird82000, cird82300, cird82400, cird83000, cird83200 (legacy categories)
  - cird131000, cird133000, cird134000, cird135000, cird137000, cird138000 (reformed categories)
  - cird150000, cird150500, cird151000, cird151100 (overseas restriction)
  - cird161000 (contracted out)
  - cird182000 (AIF content)
- Draft guidance on data and cloud (consultation outcome): https://www.gov.uk/government/consultations/draft-guidance-research-and-development-rd-tax-reliefs (via search summary; not final text)
- [BDO] HMRC R&D Additional Information Form – a guide, 29 Apr 2025: https://www.bdo.co.uk/en-gb/insights/tax/innovation-and-research-and-development-tax-incentives/hmrc-r-d-additional-information-form-a-guide (secondary source, used only for the AIF cost-category labels)
