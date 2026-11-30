# Rewrite brief: wording variants of a long-form claim pack

You are producing two **wording variants** of one existing synthetic R&D tax claim pack. Each variant is the
**same claim**: same company, people, facts, figures and structure, expressed in different words. The variants
are used to test whether analysis tools are robust to wording.

## Inputs and outputs

- Source pack: `claims/<SRC>/sections/*.md`. Read every section file in full.
- Write variant 2 to `claims/<ID>v2-<slug>/sections/` and variant 3 to `claims/<ID>v3-<slug>/sections/`.
  `<ID>` is the source's `L0NN` id and `<slug>` is the rest of the source folder name, e.g. source
  `L011-routewell-resub` → `L011v2-routewell-resub` and `L011v3-routewell-resub`.
- Use the **same file names** as the source (01-cover.md, 02-…, 05a/05b…, 07-appendices.md).
- Then run `python3 scripts/assemble.py <ID>v2 <ID>v3` from `/var/web/r_and_d`.

## Keep EXACTLY (copy character for character)

- Every number: £ amounts, percentages, dates, hours, metrics, counts.
- Every table: copy tables verbatim (all rows, columns and cell text), including cost schedules, staff tables,
  timesheets, invoice lists and evidence indexes.
- Every name and identifier: company, people, roles, agents, suppliers, project names and codes, company
  number, UTR, VAT, PAYE, postcodes, addresses, document and evidence references, invoice numbers.
- Every heading: same headings and numbering, in the same order. The banner line in 01-cover.md is unchanged.
- In `03-aif.md`, keep the `#### Project N: <name>` headings and the bold field labels exactly
  (`**Main field of science or technology.**`, `**Baseline.**`, `**Advance sought.**`, `**Uncertainties.**`,
  `**How and when the uncertainties were resolved.**`).

## Change: the prose only

- **Variant 2, close paraphrase:** rephrase every prose sentence. Use different vocabulary and sentence
  structure, merge or split sentences, and keep the order of points within each paragraph.
- **Variant 3, free rewrite:** rewrite each section's prose more freely. You may reorder points within a
  section, convert lists to prose or prose to lists (not tables), and change paragraph boundaries.
- Keep each section's prose length within about ±15% of the source.

## Do NOT change the substance

- **Same claims:** add no facts, experiments, results, justifications or caveats, and remove none.
- **Same quality and weaknesses:** vague text stays vague and specific text stays specific. A commercial-sounding
  "uncertainty" stays commercial, and a confidently described cost item stays confidently described. Do not fix,
  soften or flag anything, and do not make anything worse.
- **Same voice:** keep the same agent's house style (salesy stays salesy, terse stays terse), as if a different
  writer at the same firm had drafted it.
- **No meta-commentary:** never mention that this is a rewrite or variant. "Synthetic" appears only in the banner.

## Before finishing

Check each variant against the source:
- the grand total of qualifying expenditure and every £ figure still appear unchanged;
- the AIF labels are intact.

Reply with the two folder paths, their word counts, and anything you could not keep identical.
