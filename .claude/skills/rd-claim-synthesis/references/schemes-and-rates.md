# UK R&D tax relief: schemes, eligibility and rates

Reference for generating SYNTHETIC claims. Compiled 2026-11-30 from gov.uk guidance and HMRC's CIRD manual (see Sources). "Not stated" means the page read did not give it. Do not fill gaps from memory.

## 1. Which scheme applies

The **accounting period start date** decides the scheme. The **expenditure date** decides the rate inside a legacy scheme.

- **Period begins before 1 April 2024**: legacy schemes.
  - **Legacy SME scheme**: SMEs, for costs that are not subsidised and not contracted to them.
  - **Legacy RDEC**: large companies. SMEs also use it for (a) work subcontracted to them by a large company or by a person not liable to UK CT, (b) projects with notified State aid, and (c) the subsidised part of costs (for example grant-funded costs). The unsubsidised part may still go under the SME scheme.
- **Period begins on or after 1 April 2024**: merged scheme.
  - **Merged RDEC**: any company that is trading, chargeable to CT and has a qualifying R&D project. Company size and subsidy are "no longer relevant".
  - **ERIS (enhanced R&D intensive support)**: loss-making, R&D-intensive SMEs. This is the only place SME status still matters.
  - A company eligible for ERIS may choose merged RDEC instead. It cannot claim both schemes for the same expenditure.
- **Straddling periods**:
  - A period beginning before 1 April 2024 stays wholly in the legacy schemes, even if it ends after that date.
  - Inside a legacy period, rates follow the expenditure date. A period straddling 1 April 2023 therefore splits costs between the old and new SME/RDEC rates.
  - The SME 40% intensity rule applies to periods that begin before 1 April 2024 and end on or after 1 April 2023, and only to expenditure from 1 April 2023.
  - No gov.uk page read sets out a fuller apportionment method.
- **Must-trade conditions (all schemes)**: trading, within the charge to CT, a project meeting the R&D definition, and qualifying costs.

## 2. Rates

### Legacy SME scheme (CIRD127000)

| Expenditure incurred on/after | Additional deduction | Total enhanced deduction | Payable credit (% of surrenderable loss) |
|---|---|---|---|
| 1 Apr 2000 | 50% | 150% | 16% |
| 1 Aug 2008 | 75% | 175% | 14% |
| 1 Apr 2011 | 100% | 200% | 12.5% |
| 1 Apr 2012 | 125% | 225% | 11% |
| 1 Apr 2014 | 125% | 225% | 14.5% |
| 1 Apr 2015 | 130% | 230% | 14.5% |
| 1 Apr 2023 | 86% | 186% | 10% (14.5% if R&D intensive, at least 40%) |

### Legacy RDEC (large-company page)

| Expenditure dates | Credit rate (% of qualifying expenditure) |
|---|---|
| 1 Apr 2015 to 31 Dec 2017 | 11% |
| 1 Jan 2018 to 31 Mar 2020 | 12% |
| 1 Apr 2020 to 31 Mar 2023 | 13% |
| 1 Apr 2023 to 31 Mar 2024 | 20% |

### Merged scheme and ERIS (periods beginning on or after 1 Apr 2024)

- **Merged RDEC**
  - 20% of qualifying expenditure (CIRD115000). Ring-fence trades get 49%.
  - The credit is taxable as trading income.
- **Notional tax deduction (payment step 2)**
  - Step 2 uses the main rate for companies with profits chargeable at the main rate, and the small profits rate for "other companies". Loss-makers and small-profit companies therefore get the lower rate.
  - CIRD112100 gives no number, and its worked example uses 25%.
  - The current rates are main 25% and small profits 19% (gov.uk/corporation-tax-rates, not re-read here). The net cash benefit of the credit is therefore about 15% at 25% and about 16.2% at 19%.
- **ERIS**
  - 86% additional deduction, giving a 186% total deduction.
  - Payable credit up to 14.5% of the surrenderable loss. The credit is not taxable.
  - Expenditure from before 1 April 2023 follows the SME table.
- **ERIS intensity threshold**
  - 30% for periods beginning on or after 1 April 2024.
  - The legacy SME threshold was 40%, and the legacy rule had no loss-making condition.

### Payment steps for merged RDEC (CTA09 s1042I, CIRD112100)

1. Set the credit (and any credit carried forward) against this period's CT.
2. Apply the notional tax deduction to any excess.
3. Apply the PAYE cap. Any excess carries forward.
4. Set the remainder against CT of other periods.
5. Optionally surrender the remainder to group companies.
6. Set the remainder against other HMRC debts (VAT, PAYE).
7. Pay the remainder, but only if the company is a going concern, is not under enquiry, and has PAYE and VAT returns up to date.

## 3. ERIS R&D intensity (CTA09 s1045ZA, CIRD123000)

- **Formula**: `I = ΣR / ΣT`, summed across the claimant and every company connected with it on **at least one day** of the period, worldwide.
  - **R (relevant R&D expenditure)**: costs that would qualify for R&D relief in the period, whether or not claimed. They normally must also fall within T. Exception: a payment to a connected company is excluded from T but can still count in R.
  - **T (total relevant expenditure)** includes:
    - costs brought into account under GAAP above the profit-before-tax line;
    - s1045 pre-trading expenditure;
    - s1308 amounts deducted in the tax computation.
  - **T excludes**:
    - payments or transfers of value to a connected company, which removes intra-group recharges;
    - s1308(5) amortisation add-backs.
- **Threshold**: I must be at least 30%.
- **Grace period (one year)**
  - A company also passes if it met the intensity condition in its **last 12-month accounting period** and made a valid SME or ERIS claim for that period, for expenditure from 1 April 2023.
  - Claims that relied on this retrospective rule and were made before Royal Assent (22 Feb 2024) are invalid.
  - The guidance does not say whether the rule can be used in two consecutive years. It only refers to the "last 12-month period".
- **Loss-making test**: the company must have a trading loss **before** the 86% additional deduction. With no loss, it gets neither the deduction nor the credit.
- **Mismatched periods**
  - Where periods align, use exact figures.
  - Where periods differ, or a connected company is overseas, use a reasonable method. Day-based apportionment is allowed, but if spending is uneven, look at when costs were actually incurred.
  - Apply the basis consistently, be able to explain it, and make sure it reflects economic reality.
- **Anti-avoidance**: CIRD123000 states no specific anti-avoidance rule for intensity and gives no worked examples.

## 4. SME definition (needed for ERIS and the legacy SME scheme)

- **Thresholds**: fewer than 500 staff, AND either turnover under €100m OR balance sheet total under €86m (SME guidance page).
- **Headcount**
  - Measured in full-time person-years. Part-time, seasonal and temporary staff count as fractions.
  - Includes employees, secondees, owner-managers and non-sleeping partners.
  - Excludes apprentices and students on vocational training, and periods of maternity or parental leave.
  - Turnover is measured net of VAT. Figures are converted to euros.
  - Year-end figures are normally used.
- **Linked enterprises**: more than 50% of voting rights, control rights, or common control. Add **100%** of their staff, turnover and balance sheet.
- **Partner enterprises**: a 25% or greater holding of votes or capital. Add a **proportionate** share. For example, a 30% holding means 30% of their figures.
- **Change of status**
  - A company keeps its status until a threshold is crossed in **two consecutive** years. The CIRD92000 example: 480 staff in year 1 and 510 in year 2 is still an SME in year 2, and large in year 3.
  - **Exception**: no grace period where the company is taken over by, or becomes linked to, a large enterprise. It loses SME status in the period the change happens.
  - Venture capital and institutional-investor carve-outs exist (CIRD92100 and 92200). They were not read in detail.

## 5. Going concern (CTA09 s1112G, CIRD191000)

- **Definition**: all three must hold.
  - The latest published accounts were prepared on a going-concern basis. There is an exception for an intra-group transfer of the trade.
  - That basis does not depend on the R&D relief or credit.
  - The company is not in liquidation or administration.
- **Merged RDEC**
  - Nothing is payable at step 7 if the company is not a going concern when it claims.
  - The amount becomes payable again if it regains going-concern status by the last date it could amend the claim.
- **ERIS**
  - A company that is not a going concern cannot claim, and cannot make a s1045 election.
  - If it stops being a going concern after claiming but before payment, the claim is treated as never made.

## 6. PAYE/NIC cap (CTA09 s1112B–E, CIRD140000)

- **Cap**: £20,000 plus 300% of the company's relevant PAYE and Class 1 NIC for the period. The £20,000 is pro-rated for periods shorter than 12 months.
- **Effect**
  - Merged RDEC: the excess carries forward as credit to the next period.
  - ERIS: any credit above the cap is invalid.
- **Relevant PAYE/NIC**
  - Includes connected companies' PAYE/NIC attributable to externally provided workers (EPWs) they supply, or to R&D they do for the claimant.
  - Excludes the claimant's own PAYE/NIC attributable to staff or R&D it supplies to connected companies.
- **Exemption**: the cap does not apply only if **both** conditions hold.
  - **Condition A**: the company is creating, or preparing to create, relevant IP, or performing significant management activities on IP it owns. This must be done wholly or mainly by its own employees. Holding an exclusive licence does not count, and subcontracting the R&D does not meet the test.
  - **Condition B**: spending on connected-company subcontractors and EPWs is **at most 15%** of qualifying R&D expenditure.

## 7. Contracted-out and contracted-in R&D

### Before 1 April 2024

- **Contracted-in work**
  - An SME doing work contracted to it by a large company, or by a person not liable to UK CT, must claim under RDEC.
  - Work contracted to it by anyone else is not claimable at all.
  - The July 2023 SME-page update says costs can be claimed where the subcontractor is connected.
- **Subcontractor payments**
  - Large companies, and SMEs whose costs are fully subsidised, can claim only for qualifying bodies, individuals, or firms of individuals.
  - Other SMEs have no such restriction.
- **Independent R&D contributions** were claimable only under RDEC, and are not claimable from 1 April 2024.

### From 1 April 2024 (CTA09 s1133, contracting-out guidance)

- **Who claims**: the **customer** claims only if all three conditions hold.
  - (a) There is a contract.
  - (b) The contract obligations require R&D.
  - (c) It is reasonable to assume the customer **intended or contemplated** R&D of that sort.
  - Otherwise the contractor claims, for R&D it initiates.
- **Intended or contemplated**: needs more than awareness. The customer must be able to **specify** the R&D, judged at the date of the contract.
  - **Indicators**: IP ownership, financial risk, autonomy, how results will be exploited, the decision process, the seniority of decision-makers, and the parties' competence.
  - **Contract wording**: generic wording that "R&D may be required" is not enough, and its absence is not conclusive.
  - **Customer specifies only an outcome**: the contractor claims.
  - **Customer's competent professionals shape the requirements**: the customer may claim.
- **Contractor exception (ss1042F, 1053A)**
  - The contractor may claim if every customer is ineligible, or is not contracting out in the course of a taxable trade.
  - **Examples**: overseas customers outside UK CT, government departments, charities, HEIs, health bodies.
  - Groups can jointly elect to treat a customer as ineligible.
- **Subcontracting chains**
  - The ultimate customer claims if the conditions hold at each level.
  - A payment that is only partly for R&D is apportioned on a just and reasonable basis.
- **Subcontractor and EPW cost rules**
  - **Unconnected subcontractors and EPWs**: 65% of the payment.
  - **Connected subcontractors and EPWs**: the lower of the payment and the provider's relevant costs.
- **Overseas restriction**
  - Contractor and EPW costs qualify only for UK R&D, or for overseas R&D where s1138A(2) is met.
  - **s1138A(2) conditions**: the conditions necessary for the R&D are absent in the UK, present abroad, and it would be wholly unreasonable to replicate them in the UK.
  - **Permitted conditions**: geography, environment, population, legal or regulatory requirements.
  - **Never sufficient alone**: **cost** and **availability of workers**.
  - EPWs whose earnings are within UK PAYE and NIC qualify.
- **Subsidised costs**: no restriction under the merged scheme or ERIS from 1 April 2024.
- **Northern Ireland**
  - NI SMEs claiming ERIS are not subject to the overseas restriction on contractors and EPWs. Any costs that cannot go under ERIS (for example because of de minimis limits) can go under merged RDEC.
  - Companies with no trade in goods and no electricity-market activity can opt out of the NI rules on the additional information form.

### Other legacy SME exclusions (SME page)

- Arts, humanities and social sciences projects, including economics.
- Projects over €7.5m of relief.
- Projects receiving other State aid.

## 8. Metadata consistency checks for a synthetic claim

- **Period start before 1 Apr 2024**: the scheme must be SME or legacy RDEC, never "merged" or "ERIS". Period start on or after 1 Apr 2024: merged RDEC or ERIS only.
- **ERIS claim**:
  - SME status, including linked and partner enterprises;
  - a tax loss before the 86% uplift;
  - intensity at least 30%, or the prior-period grace rule with a prior SME or ERIS claim;
  - going concern;
  - credit no more than 14.5% of the surrenderable loss and within the PAYE cap (unless exempt).
- **Legacy SME at 14.5% on post-April-2023 spend**: requires intensity of at least 40%. Otherwise the rate is 10%.
- **RDEC credit**: equals the rate × qualifying expenditure. A profitable company uses the 25% notional tax rate at step 2, and a loss-maker uses 19%. Any amount above the cap must appear as carried forward.
- **Exemption from the PAYE cap**: own-employee IP creation, and connected subcontractors and EPWs at no more than 15% of qualifying spend.
- **Contracted-in revenue**:
  - Pre-2024: forces RDEC, or no claim.
  - Post-2024: the narrative must show the company itself decided on and specified the R&D.
- **Overseas subcontractor or EPW lines (post-2024)**: need a stated s1138A reason, and that reason must not be cost or availability of staff.
- **Large company**: should never appear under the legacy SME scheme or ERIS.

## 9. Grey areas and aggressive positions (and how they show up)

1. **Trimming the intensity denominator.**
   - **Position**: exclude cost-of-sales, inventory or "non-operational" costs from T. Push costs below the PBT line, or capitalise them. Treat some third-party costs as connected-party payments so they drop out of T.
   - **Signals**:
     - intensity just over 30% (for example 30.2% to 32%);
     - T well below the P&L total costs, or turnover minus loss;
     - a sharp rise in capitalised development or "exceptional" items;
     - "connected" suppliers with no group link anywhere else in the claim.
2. **Omitting connected companies from the intensity calculation.**
   - **Position**: leave out an overseas parent, sister company, or a company connected for only part of the period.
   - **Signals**:
     - a group structure or common director mentioned in the narrative, but T covers one entity only;
     - "connected companies: none" alongside recharge or management-fee lines.
3. **Stretching the grace period.**
   - **Position**: rely on the prior-year rule when the prior period was not 12 months, had no valid claim, or itself relied on the grace rule.
   - **Signals**: an intensity figure under 30% with "met in prior period" ticked, and a prior period that is short or that had no claim on record.
4. **Fabricating a loss.**
   - **Position**: accelerate costs or add large director bonuses so the pre-uplift result is a loss.
   - **Signals**: a trading loss of only a few thousand pounds before enhancement; year-end bonuses or accruals spiking in the claim year.
5. **Misstating SME status.**
   - **Position**: ignore linked or partner enterprises (for example a VC, a large-company shareholder, or a common owner of several companies). Count headcount as heads rather than full-time person-years. Claim the two-year transition after a takeover by a large group, where none applies.
   - **Signals**:
     - "independent SME" alongside a shareholder of 25% or more, or a parent that is a known large group;
     - staff, turnover or balance sheet just under 500, €100m or €86m;
     - an acquisition date inside the claim period.
6. **Artificial group structuring (enveloping).**
   - **Position**: put R&D into a new small, loss-making entity (the "R&D company") so it is intensive and SME, with the profitable sister company paying a recharge.
   - **Signals**:
     - a newly incorporated claimant with no turnover except intra-group income;
     - staff seconded from a group company;
     - the intensity calculation excludes the profitable sister company.
7. **Claiming as contractor rather than decision-maker (post-2024).**
   - **Position**: a contractor claims for R&D its customer specified, or a customer claims for R&D it only specified as an outcome. Both sides may claim the same work.
   - **Signals**:
     - "client-funded" or "bespoke development for customer" in the narrative, while the claimant asserts it decided on the R&D;
     - a claimant whose revenue is mostly contract fees from UK taxable customers;
     - a customer claim with contractor costs but no in-house competent professional who shaped the specification.
8. **Pre-2024 contracted-in work under the SME scheme.**
   - **Position**: an SME doing work for a large client claims at 230% or 186% instead of under RDEC (or no claim).
   - **Signals**: the scheme is SME while the narrative describes client-commissioned work.
9. **Using an ineligible customer to claim as contractor.**
   - **Position**: label a UK customer as "overseas" or "government" to use the ss1042F/1053A exception.
   - **Signal**: the customer is named as a UK trading company.
10. **Overseas costs presented as UK, or a weak s1138A reason.**
    - **Position**: claim offshore developers as "EPWs", or justify the overseas work by "specialist skills scarce in UK", which is excluded.
    - **Signals**: invoices in foreign currency or from overseas suppliers; the overseas justification mentions cost, speed or talent shortage.
11. **Gaming the PAYE cap exemption.**
    - **Position**: claim the exemption while most of the work is done by connected-company staff or EPWs (over 15%), or by contractors rather than employees. Alternatively, inflate PAYE/NIC with director salaries paid for one month.
    - **Signals**: the credit exceeds £20,000 + 3 × PAYE/NIC with no exemption justification; very low PAYE alongside large contractor costs.
12. **Hiding grant funding (legacy periods).**
    - **Position**: claim grant-funded costs under the SME scheme rather than RDEC.
    - **Signals**: an Innovate UK or other grant in the accounts, with no RDEC element in the claim.
13. **Going concern.**
    - **Position**: claim ERIS where the accounts carry a material-uncertainty note, or where going concern depends on the R&D credit.
    - **Signals**: the accounts narrative says the directors rely on the R&D tax credit to fund operations; insolvency or administration events shortly after the claim.
14. **Scheme and date mismatch.**
    - **Position**: a period that begins 1 March 2024 is claimed under ERIS, or is apportioned as if it straddled the scheme change.
    - **Signal**: the period-start date contradicts the scheme shown.
15. **Exploiting the step-2 rate.**
    - **Position**: a profitable company applies the 19% loss-maker notional tax rate.
    - **Signal**: the step-2 deduction is 19% of the excess while CT is computed at the main rate.

## Sources (read 2026-11-30)

| Page | URL | Last updated |
|---|---|---|
| Check if you can claim R&D relief | https://www.gov.uk/guidance/corporation-tax-research-and-development-rd-relief | 8 May 2024 |
| R&D expenditure credit (large companies) | https://www.gov.uk/guidance/corporation-tax-research-and-development-tax-relief-for-large-companies | 21 Nov 2024 |
| R&D relief for SMEs | https://www.gov.uk/guidance/corporation-tax-research-and-development-tax-relief-for-small-and-medium-sized-enterprises | 16 Jan 2026 |
| Merged scheme and ERIS | https://www.gov.uk/guidance/research-and-development-rd-tax-relief-the-merged-scheme-and-enhanced-rd-intensive-support | 8 Jan 2026 |
| Check what R&D costs you can claim | https://www.gov.uk/guidance/check-what-research-and-development-rd-costs-you-can-claim | Published 31 Oct 2024; no update date shown |
| Contracting-out and overseas restrictions (draft guidance) | https://www.gov.uk/government/consultations/draft-guidance-research-and-development-rd-tax-reliefs-new-contracting-out-rules-and-overseas-restrictions/research-and-development-tax-reliefs-new-contracting-out-rules-and-overseas-restrictions-draft-guidance | 27 Mar 2024 (labelled draft) |
| CIRD110000, merged RDEC | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird110000 | 29 Oct 2026 (manual) |
| CIRD112100, payment steps | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird112100 | 29 Oct 2026 |
| CIRD115000, RDEC rates | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird115000 | 29 Oct 2026 |
| CIRD123000, intensity condition | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird123000 | 29 Oct 2026 |
| CIRD127000, ERIS and SME rates | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird127000 | 29 Oct 2026 |
| CIRD140000, PAYE cap | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird140000 | 29 Oct 2026 |
| CIRD191000, going concern | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird191000 | 29 Oct 2026 |
| CIRD91800, headcount and financials | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird91800 | 29 Oct 2026 |
| CIRD92000, change of status | https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/cird92000 | 29 Oct 2026 |

The CIRD date is the manual-wide "Updated" stamp. It does not necessarily mean that particular page changed.
