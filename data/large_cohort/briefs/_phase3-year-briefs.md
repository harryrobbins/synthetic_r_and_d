# Phase 3 brief: write the per-year briefs for the AIF writers

The figures are now fixed in `data/large_cohort/spec.json` (your company's entry). For each FY, the spec lists:
- the claim totals and cost categories;
- the scheme and credit;
- the **top 20 projects with £ values and ranks** (chosen from your `projects_by_year` by weight);
- the planted issues and hard negatives with their value at risk and notes.

Cheaper models (Claude Haiku or DeepSeek Flash) will now write each year's 10 detailed AIF rows **only from your
brief**. They do not read the bible, so everything they need must be in the brief, and anything not in the brief
will be invented by them. Be concrete.

## Write one file per FY: `data/large_cohort/companies/<slug>/<fy>/brief.json`

Work through the years **in order, 2016 → 2025**, so each programme's baseline moves forward: this year's baseline
is last year's outcome, unless the project carries the `evergreen_project` plant.

```json
{
  "claim_id": "<from spec>", "fy": 2016, "period": "<start> to <end>",
  "company_context": "150-250 words: the company's situation this FY (business, events, R&D strategy, who prepares the claim, adviser), written for the writer",
  "adviser": "<name>", "adviser_style": "<how the claim text should read: from skeleton adviser style + this company's voice>",
  "overviews": [
    {"rank": 1, "project_id": "...", "name": "...", "value": 0, "programme_id": "...", "overview": "100-200 words: aim, technology, stage this year, what happened"}
  ],
  "aif_briefs": [
    {
      "rank": 1, "project_id": "...", "project_name": "name as it appears on the AIF", "value": 0,
      "programme": "programme name and one-line context",
      "field_science_technology": "FINAL short text for the AIF field (<= 35 words), e.g. 'Computer science: machine learning - sequence models for transaction fraud detection'",
      "dates": "project dates relevant to this FY (start/end, phases)",
      "people": ["Name, role (competent professional)", "..."],
      "baseline_facts": ["5-8 bullets: the state of knowledge/capability at the start of this FY: published or industry methods of the time and their measured limits, the company's own prior results (cite last year's outcome with numbers), why existing approaches fall short"],
      "advance_facts": ["3-6 bullets: the advance sought, with measurable targets and why it is an advance in the field, not just for the company"],
      "uncertainties": [{"uncertainty": "...", "why_not_readily_deducible": "..."}],
      "work_chronology": [{"date": "Month YYYY", "activity": "...", "result": "quantified result, including failures"}],
      "outcome_and_boundary": ["3-5 bullets: what was resolved by year end, what remains open for next year, where R&D stopped and routine/production work began, and what was excluded"],
      "era_notes": "terms the writer should use for this period, and terms to avoid as anachronistic",
      "writer_only_plant": null,
      "writer_only_hard_negative": null
    }
  ]
}
```

## Requirements

- **`overviews`:** all 20 projects in spec rank order. **`aif_briefs`:** ranks 1–10 only. Use the spec's project ids,
  names and values exactly.
- **Enough material for 300–500 words per long AIF field.** Each detailed brief needs:
  - 5–8 baseline facts;
  - 3–6 advance facts;
  - 3–5 uncertainties;
  - 5–9 dated work entries with quantified results;
  - 3–5 outcome bullets.

  Use invented but plausible **numbers** throughout: accuracies, latencies, yields, cycle life, tolerances, sample
  sizes, dates. Keep metrics consistent from year to year.
- **No £ figures in the facts.** The AIF text must not quote money. The `value` field is context only.
- **Era-true** (see the plan's era map): put the period's real public state of the art in `baseline_facts`.
- **`writer_only_plant`:** for any project carrying a spec planted issue, describe precisely how the text should
  embody it **without ever saying so**. Use the spec note and value at risk. Examples:
  - `evergreen_project`: tell the writer to reuse last year's baseline and uncertainties almost word for word, and
    give it last year's bullets.
  - `post_resolution_production`: the work chronology should show the uncertainty resolved early in the year, then
    continue with scale-up, validation batches or line installation described in R&D language.
  - `acquisition_double_count`:
    - Voltaine FY2021: HELIX work runs through December 2021 as Voltaine's own, with no mention of the October sale
      in the project text.
    - Ostmark FY2022: HELIX work from 1 October 2021 is presented as Ostmark's own. The October–December lab work,
      run by Voltaine technicians under the transitional services agreement, appears as Ostmark staff and
      materials.
  - `ai_rebadging`: describe a vendor-model or BAU analytics deployment in confident "AI R&D" language, with
    uncertainties that are really integration, adoption or performance tuning.
  - `cloud_production_costs`: the work describes serving live customers or production inference alongside
    experiments.
  - `overseas_costs_post_2024`: work is done by the Poland engineering centre or an overseas lab, chosen for capacity
    or cost.
  - `contracted_out_double_claim`: the project is delivered for a named customer under a contract that specifies the
    R&D, with the customer owning the outcome.
  - `methodology_drift`: the project is a normal one; the drift shows in the claim-level methodology note, so put it
    in `company_context` as a neutral statement that the time-recording basis changed this year.
- **`writer_only_hard_negative`:** similar guidance for legitimate hard negatives:
  - grant funding mentioned openly;
  - a failed project described honestly;
  - a clean boundary at resolution.
- **Writing quality varies with the adviser:** a methodology-led adviser is specific and measured; a volume-minded
  adviser is expansive and confident. Reflect this in `adviser_style`, not by withholding facts from the brief.

Validate each file parses as JSON and has 20 overviews and 10 AIF briefs. When all ten FYs are done, reply with a
short summary.
