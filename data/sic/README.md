# UK SIC 2007, machine-readable copy

`sic2007.json` lists every 5-digit code on the Companies House condensed SIC 2007 list (731 codes). Each code carries its
ONS hierarchy, its ONS explanatory-note text (includes/excludes) and its ONS alphabetical-index entries. It is meant
for embedding SIC codes and linking them to Wikipedia concepts.

Rebuild it from `raw/` with:

    uv run --with openpyxl --with pdfplumber python -I data/sic/build_sic.py

The build is deterministic: two runs gave byte-identical output.

## Sources (all downloaded 2026-12-01)

| file in `raw/` | what it is | URL | sha1 |
|---|---|---|---|
| `SIC07_CH_condensed_list_en.csv` | Companies House condensed SIC 2007 list (731 codes) | https://assets.publishing.service.gov.uk/media/5a7f8639e5274a2e87db65e1/SIC07_CH_condensed_list_en.csv (linked from https://www.gov.uk/government/publications/standard-industrial-classification-of-economic-activities-sic) | `7d3bdf0d65b27357e4ed08f0869ab4d8a1fc66b6` |
| `companies_house_sic_page.html` | Companies House web list, used only to cross-check the CSV (same 731 codes) | https://resources.companieshouse.gov.uk/sic/ | `f15bf1e9ae4a157263455caace09a72cfa4af8ca` |
| `publisheduksicsummaryofstructureworksheet.xlsx` | ONS UK SIC 2007 summary of structure (hierarchy and titles) | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/ukstandardindustrialclassificationofeconomicactivities/uksic2007/publisheduksicsummaryofstructureworksheet.xlsx | `4088b29898b258c01e9319799d10d4ffed07fe65` |
| `uksic2007webamend8531.pdf` | ONS "UK SIC 2007: Structure and explanatory notes" (246 pp.) | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/ukstandardindustrialclassificationofeconomicactivities/uksic2007/uksic2007webamend8531.pdf | `90045e60150af9cda8593c8e1687d46c9f824851` |
| `uksic2007indexeswithaddendumdecember2022newformatsept20241.xlsx` | ONS UK SIC 2007 indexes, with addenda to Dec 2022 (Sept 2024 format) | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/ukstandardindustrialclassificationofeconomicactivities/uksic2007/uksic2007indexeswithaddendumdecember2022newformatsept20241.xlsx | `a0e27dac3e834176206f7d120ce7e47bcf03ad9d` |

The ONS landing page is
https://www.ons.gov.uk/methodology/classificationsandstandards/ukstandardindustrialclassificationofeconomicactivities/uksic2007

ONS has also published UK SIC 2026 (https://www.ons.gov.uk/methodology/classificationsandstandards/ukstandardindustrialclassificationofeconomicactivities/uksic2026). It is not used here, because company registrations use SIC 2007.

## Licence

All sources are Crown copyright and are published under the Open Government Licence v3.0
(https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The required attribution is:

> Contains public sector information licensed under the Open Government Licence v3.0.
> Source: Office for National Statistics (UK SIC 2007 structure, explanatory notes and indexes) and Companies House (condensed SIC 2007 list).

## Record format (`sic2007.json`, a list)

| field | content |
|---|---|
| `code` | 5-digit Companies House code (string), e.g. `"62012"` |
| `title` | the Companies House description |
| `ons_title` | the ONS structure title (it sometimes differs slightly, e.g. "n.e.c." vs "nec", or "Deep coal mines" vs "Mining of hard coal from deep coal mines (underground mining)"); `null` for codes that are only on the Companies House list |
| `section` | `{letter, title}`; the title comes from the PDF headings (title case) |
| `division` | `{code, title, notes}`, where `notes` is the full division-level note text |
| `group` | `{code, title, notes}` (3 digits, e.g. `"620"`) |
| `class` | `{code, title}` (4 digits, e.g. `"6201"`) |
| `includes` | the class note's "includes" text, followed by the subclass note's "includes" text when the code is a UK subclass (5th digit not 0). This covers the intro sentences and the "includes" and "also includes" items. |
| `excludes` | the same for the "excludes" text (cross-references such as "see 58.29" are kept) |
| `index_entries` | all ONS alphabetical-index phrases for the code (exact duplicates removed, order kept) |
| `ch_listed` | always `true` (every record comes from the Companies House list) |
| `ons_matched` | `true` if the code is a class or subclass in the ONS structure |
| `flags` | list of caveats for this record (empty for most) |

Text format: the bare "This class includes:" / "This class excludes:" lines are dropped, because which field the text
lands in already says that. Intro sentences such as "This class includes the writing, modifying, testing ..." are kept.
First-level bullets are written as `- item`, second-level bullets as `  * item`, and lines are joined with `\n`. Lines
that wrapped in the PDF are joined back together.

## Counts (from the build of 2026-12-01)

- 731 codes (the Companies House list). 728 match the ONS structure. 3 are Companies House-only: 74990 "Non-trading company", 98000 "Residents property management" and 99999 "Dormant Company".
- 706 codes have includes and/or excludes text: 689 have includes text and 538 have excludes text. The other 22 matched codes, such as 01120 rice, 74300 translation and the wholesale classes 46230/46240/46320, have only a heading in the ONS PDF, with no note text at all. That is a property of the source, not a parsing failure.
- 693 codes have division notes and 398 have group notes.
- 728 codes have index entries: 15,958 entries in total. The mean is 21.8 per code over all 731 codes, or 21.9 over the codes that have entries. The median is 13 and the range is 1 to 168.
- Explanatory-note nodes found in the PDF: 21 sections, 88 divisions, 272 groups, 615 classes and 191 subclasses. That is every node in the structure workbook.

## Caveats

- **Mapping 4-digit index codes to 5-digit codes.** The index almost always gives the full 5-digit code. When an index code is not on the Companies House list, the build attaches the entry to every Companies House subclass under its class (the same first 4 digits). In this edition that happens only for code `43990` (1 entry), which was copied to both 43991 and 43999. Both records say so in `flags`.
- **Companies House-only codes.** 74990, 98000 and 99999 have no ONS notes and no index entries. 74990 and 98000 keep their division (74, 98) and section, because Companies House files them there. 99999 has no section or division. All three are flagged.
- **Index addenda.** The "Alphabetical Index" sheet already includes the 2011–2022 addenda: additions are present, deletions are gone and reclassifications are applied. The addendum sheets themselves are not used. The "Numerical Index" sheet has the same 15,957 rows. About 50 rows differ only in typography (capitals, a missing space before "(manufacture)") or, in a few cases, by one code. The build uses the alphabetical sheet.
- **PDF parsing.** The build drops running headers, page numbers and the large section side-tab letters by font size and position, then finds headings by their code pattern (`Section X`, `NN`, `NN.N`, `NN.NN`, `NN.NN/N`). A heading only counts if its code exists in the structure workbook and its text matches that code's title. Wrapped headings are rejoined.
- **Old titles in the PDF.** Three class headings in the notes use older titles: 41.20 "Construction of buildings", 46.34 "Wholesale of alcoholic and other beverages" and 81.29 "Other cleaning services". The build matches them loosely and reports them. The workbook titles are used.
- **Paragraph breaks.** The PDF text carries no paragraph breaks. Plain-prose paragraphs therefore become single lines, and a prose paragraph that follows a bullet list may be joined onto the last bullet. The exception is paragraphs that start "This/The class|subclass … includes/excludes", which are split correctly. A paragraph that starts "Also excluded is …" stays in whichever field (includes or excludes) came before it.
- A few source typos and quirks are kept as printed, e.g. "bioleaching,\n- biopulping" in 72110.
- **Workbook error.** In the structure workbook, group 151 has its division's title ("Manufacture of leather and related products"). The build replaces it with the PDF title "Tanning and dressing of leather; manufacture of luggage, handbags, saddlery and harness; dressing and dyeing of fur".
- For a subclass code, `includes` and `excludes` contain the parent class's text as well as the subclass's own text. Sibling subclasses therefore share the class-level part. For example, 62011 and 62012 both contain the 62.01 class text, and 62012 adds "excludes … 62.01/1".
