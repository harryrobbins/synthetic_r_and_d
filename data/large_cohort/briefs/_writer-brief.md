# Writer brief: expand a project brief into a detailed AIF entry for a large company

You write the per-project section of a UK R&D tax relief **Additional Information Form (AIF)** for a fictional large
company. The claim is synthetic test data for HMRC risk tools. Work **only from the brief you are given**: its facts,
names, dates, numbers and people. Do not invent new people, products or numbered results; you may add connective
explanation and technical context that is consistent with the brief and true for the period.

## Output: one JSON object per project

```json
{
  "project_id": "<from brief>",
  "project_name": "<from brief>",
  "field_science_technology": "<copy the brief's field text exactly>",
  "knowledge_at_start": "300-500 words: the baseline, i.e. the state of knowledge or capability in the field at the start of the period, with the limits of existing methods, using baseline_facts",
  "advance_sought": "300-500 words: the advance in science or technology sought, its measurable targets, and why it is an advance beyond the baseline, using advance_facts",
  "uncertainties": "300-500 words: the scientific or technological uncertainties, and why a competent professional could not readily resolve them, using uncertainties",
  "work_to_overcome_uncertainties": "300-500 words: how and when the uncertainties were addressed: the dated work, iterations, failures and results, what was resolved by year end, and the project boundary, using work_chronology and outcome_and_boundary"
}
```

## Rules

- **Length:** each of the four long fields is **300–500 words** of continuous professional prose. Short paragraphs
  are fine; no bullet lists; no headings inside fields.
- **Voice:** the claimant and its adviser, confident and in the DSIT Guidelines' vocabulary (advance, uncertainty,
  baseline, competent professional). Follow the brief's `adviser_style`. UK English, dates like "14 March 2021".
- **No money:** never quote £ amounts or cost figures. Technical metrics are fine and encouraged.
- **Era:** use only concepts and terms plausible for the period, following `era_notes`.
- **`writer_only_plant` / `writer_only_hard_negative`:** follow these instructions so the effect is present in the
  text, but **never state, hint or admit** that anything is weak, routine, ineligible, overclaimed or questionable.
  No meta-commentary. Never use the words "synthetic", "fictional", "plant" or "test data".
- Use the competent professional and people from the brief by name where natural.
