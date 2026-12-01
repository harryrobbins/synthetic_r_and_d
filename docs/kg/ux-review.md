# Caseworker UX review: R&D relief casework prototype

Reviewed 1 December 2026 from the point of view of an HMRC R&D compliance caseworker. I used Playwright (Chromium) at 1400 px and 800 px widths and looked at the worklist, C09, C01, C05, C11, N067, KES-2020, OST-2025, rules, query and about. I also tabbed through C09 with the keyboard. No page logged a console error, and nothing scrolled sideways at 800 px.

## Verdict

The prototype is evidence-rich and mostly honest about being a set of indicators. The Holt cluster (C09) is very good: the evidence is specific (invoice numbers, people over 100%, a connected subcontract) and links to C08 and C10. It is the kind of material a caseworker can take straight into an information request. The prototype still fails the 30-second test on returns where the decisive point is procedural (C05). It never says **what to ask for** or **how much relief is at stake**. Several rules make noise on clean returns (C01), which will cost the tool caseworkers' trust. Some legal citations are wrong against `docs/kg/legal-basis.md`.

## Issues

### P1: must fix

1. **The decisive finding is buried (C05, summary).** The "What the graph found" box lists categories in a fixed order: `CHALLENGES` in `kg/export.py`. On C05 it opens with "Medium Same R&D or costs claimed twice … Same phone (07700 900 412) as Holt Engineering Services Ltd". The point that settles the case comes sixth: "High Wrong scheme or invalid claim: Notification filed 2026-02-03, after the deadline of 2026-01-31." The page never says the consequence, which is that the claim is invalid and nothing is payable. *Fix:* in `case.html` (summary block) add a red "Validity" banner above everything else when R23, R24 or R25 fire. It should read, for example, "Claim notification late. If confirmed, the claim is invalid (CTA 2009 s1045A / s1042C, s1142A); the merits need not be examined." Then sort `c.by_ch` by highest severity before category order.

2. **No next steps, and no value at stake (all case pages, worklist).** No page says what evidence to request, and no finding shows money. The worklist has no relief column, so KES-2020 (£22,668,000 relief) ranks 91st on "Score 6", while small SME claims rank above it. *Fix:* add an `@ask` line to each `kg/rules/R*.rq` and render a "What to ask for" checklist in the summary. Examples:
   - R06: "timesheets for Dr Simon Achterberg and Natasha Grieve from both C09 and C10"
   - R05: "secondment agreements and recharge invoices"
   - R25: "proof of notification submission"

   Add an approximate "relief at stake" to the money findings (R14, R16, R17, R18: amount × scheme rate). Add a "Relief claimed" column to `worklist.html` (`benefit` is already in `worklist.json`) and make the table sortable by it.

3. **False positives from shared identifiers (R02; C01, C05).** C01 is the grade-A clean claim in `docs/answer-key.md`, yet its summary heading is "Same R&D or costs claimed twice" over "Same paye reference (999/ZZ40417) as Holt Freight Intelligence Ltd claim C08". Corvanta, a biotech company, has no link to the Holt group. The cause is a collision in the generated test data: the same 999/ZZ… PAYE and GB 999… VAT numbers were reused across unrelated companies. The site carries 25 "Same paye reference" and 13 "Same vat number" messages, most of them between unrelated companies (e.g. Wexcombe and Halbrook). R02 also counts every version separately (L004, L004v2, L004v3, L014…). A shared PAYE scheme would be a strong signal if it were true, so a false one damages trust. *Fix:*
   - Make the synthetic identifiers unique in the generator.
   - In `kg/rules/R02.rq`, collapse versions to one match per company.
   - Show R02 under "Connected parties", not under the summary heading "Same R&D or costs claimed twice" (its `@challenge` value).

4. **Q4 "Met" tags read as legal conclusions.** Every test row shows a green "Met", but the row is a machine reading of the AIF text. Two examples:
   - On C11 the EDITH project shows "Not mainly the adoption of someone else's product … Met — no sign". The quoted uncertainty itself refers to "the approved assistant", and the answer key's main issue for C11 is the roll-out of an approved third-party AI assistant.
   - "Competent professional named (DSIT paras 20, 23) Met — Dr Simon Achterberg". The Guidelines do not define the competent professional, and CIRD81300 says "A simple assertion … is unlikely to be satisfactory".

   *Fix:* in `_macros.html` `status()`, rename `ok` to "No concern found" and `warn` to "Concern". Rename the last row "Competent professional: named in return (CIRD81300)". Both changes go in `kg/export.py` (lines ~293–312).

5. **Legal citations that are wrong or overstated** (rule `@legal` lines, shown in "How this was found" and on `rules.html`):
   - R07 and R29 cite "DSIT Guidelines para 4 (the project)". The project is defined in **para 19** (legal-basis §1.2).
   - R14 says "dividends are not emoluments (CIRD84000)". legal-basis §4 says the dividend point is an inference from **s1123(2)** ("earnings"), and that CIRD is silent. R19 also says "emoluments"; the statute's word is "earnings".
   - R05 cites "ss.1127-1132"; it should be **ss1127–1132A**.
   - R25: the legal text says the rule applies to a "first-time claimant, or one with no claim in the previous 3 years". The SPARQL fires on any late date without checking the three-year exemption in s1045A(1)(a), so a late notice from a regular claimant would be flagged "invalid". Add that check and the 1 April 2027 note (legal-basis §5).
   - R21 says "30% for periods beginning on or after 1 April 2024, 40% before". It should say the 40% legacy test applies to APs *ending* on or after 1 April 2023 (FA 2024 Sch 1 para 21, as amended by FA 2025 s30). It should also mention the one-year grace in s1044(2A)(b).
   - R36 ("work at Wroclaw", OST-2025) appears under the summary heading "Ineligible costs". R36's own legal text says the claimant's own employees abroad are not restricted. Retitle it as a question ("Who did the Wroclaw work, and on whose payroll?") and give it Note severity.

### P2: should fix

6. **Raw codes and jargon throughout.**
   - Caption "C09 · cohort1 · eris"; worklist Scheme column "eris", "merged-profit", "sme-profit"; KES-2020 caption "large · rdec".
   - Q8 "claimed: eris"; "Connected epw: Tarnbeck Modelling Services Ltd" (C11); "share of contracted out rd"; "Same paye reference".
   - ISO dates in messages ("2026-02-03", "period ending 2019-12-31").
   - Q3 footnote "cosine of text embeddings … centred on the corpus"; "(evergreen)" in the R33 title.

   *Fix:* add a `SCHEME_LABEL` map in `kg/export.py` ("Merged scheme (RDEC), profit-making", "ERIS", "Legacy RDEC") and drop "cohort1" from the caption. Format dates in the SPARQL messages with `ukdate` after export (or emit them as separate typed fields). Rewrite the footnote as "Similarity of wording and meaning, 0–1; above 0.70 is rare between different companies."

7. **Benchmark bug (Q7, C09).** The template shows "Qualifying expenditure ÷ turnover £2 vs £0 z 27.1": a ratio printed as money, next to a raw z-score. *Fix:* in `case.html` line ~253, format non-share values as "2.25× turnover vs 0.13×". Replace "z 27.1" with "far above peers" and keep z only in the tooltip.

8. **The cost-lines table double-counts (Q6, C09).** "Holt Engineering Services – modelling support … £140,000" and "Modelling support … Connected Yes £140,000" both appear. The lines add up to £613,529 against a stated total of £473,529, because the table merges `cost_lines` with `subcontractors` from the pack. *Fix:* in the Q06 query or `case.html`, join each subcontractor onto its cost line instead of listing both. Show a reconciliation row ("Lines total £… vs claimed £…").

9. **Misleading titles and findings that add nothing.**
   - KES-2020: "High Project baseline unchanged from last year" when the text says "19% of the baseline wording … repeats". Retitle it "Baseline largely repeats last year's".
   - N067 R22: "intensity 33.9% stated, 53.3% recomputed" on a profit-making merged-scheme claim, where intensity has no effect. Suppress it when `?effect` is empty.
   - N067 R12 ("built around a third-party product") quotes "The contractor required a lifting and alignment tool". That is customer-specific tooling, not a vendor product.
   - R34 "Work done for a customer" appears under "Same R&D or costs claimed twice" on N067 and OST-2025. Give it its own heading: "Who is entitled to claim".

10. **Copied passages can't be traced, and the heading contradicts the message (Q10).** On C01, R32 reads "87 distinctive passages shared with Tarrowmere Biologics Ltd … different agents", under the summary heading "Templated or high-risk agent practice". None of the passages is shown, so the caseworker cannot judge whether the overlap is template text or the same work. *Fix:* show 3–5 sample passages side by side in `finding_list`, using the same pattern as Q3's "Compare advance sought". Use the agent heading only when it is the same agent.

11. **Duplicates and inconsistent counts (C09).** The £140,000 subcontract drives R04 (High), R18 (Medium) and R20. Both seconded staff fire R01, R05 and R06. The nav badge says "39", the summary "31 findings", the score "43". Q6 "Cost eligibility" shows no finding, although seconded staff are claimed as staffing costs (they are at most EPWs under s1129). *Fix:* add one group-level finding ("Holt group: C08, C09, C10") with the evidence below it. Show findings like R05 and R18 in Q6 as well. Label the badges as "findings".

12. **Accessibility and design-system issues.**
    - The H2 "This return" comes before the H1.
    - Inside "How this was found", H2 jumps to H4 ("Rules that fired").
    - The Q4 test tables, the Q8 table and the Q10 agent table have no `<caption>`.
    - "Open C10" appears 13 times on C09. Add visually hidden context ("Open C10, Holt Engineering Services Ltd").
    - Nav badges are read as bare numbers ("Connected parties 8").
    - Q8 "Claim notification … Met — not required" (C01) should say "Not required". "Unknown — from turnover less profit 35.3%" should say "Estimated 35.3% (not stated in return)".

    Focus states (GOV.UK yellow) and the skip link work. The network has `role="img"`, a label and a table alternative. *Fix:* in `case.html`, make the subnav title a `<p>`, change `_macros.html` `<h4>` to `<h3>`, and add captions.

13. **At 800 px the side nav stacks above the content.** The findings start about 1,000 px down, and network labels are clipped on the right ("5 shared references (HES-2…"). *Fix:* in `app.css`, below 40.0625em, collapse `.app-subnav` into a `govuk-details` "Sections of this return". In `app.js`, keep node labels inside the SVG width.

### P3: nice to have

14. **Links between related returns on the worklist.** C09, C08 and C10 rank 1, 3 and 4 as unrelated rows, and N067 doesn't show that it replaces N017. Add a "Linked returns" line (e.g. "Group: C08, C10" or "Amends N017").
15. **Worklist length.** 259 rows on a 29,600 px page. Add pagination or a default "High only" filter, and sorting by period and value.
16. **Noisy concept panels (Q4/Q5).** "Construction and buildings 29%" for a telematics pipeline, and "Hierarchy 12". Move them into a details element, or drop them.
17. **Case notes.** Notes are stored in the browser only. A "Draft information request" button built from item 2's `@ask` lines would turn "Copy case summary" into the caseworker's actual next action.
