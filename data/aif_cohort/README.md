# AIF cohort: synthetic R&D claims with resubmissions

**Synthetic test data.** Every company, person, product and figure is invented. Identifiers are deliberately
invalid (`ZZ` company numbers, `99999…` UTRs) so they cannot match a real entity.

171 claims at the level of the R&D Additional Information Form (AIF): short text fields per project plus company
and cost metadata. They can be merged with the colleague's GForm/AIF generator output (same text column names).

| Part | Claims | What |
|---|---:|---|
| cohort 1 | 11 | The long-form packs in `claims/`, converted to AIF rows (text extracted verbatim from section 3). |
| cohort 2 originals | 50 | 25 Software & AI, 25 other sectors. Version 1. |
| cohort 2 resubmissions | 50 | One per original, same UTR and period, `supersedes` the original. Usually a different agent. |
| cohort 3 wording variants | 40 | Two rewrites of every long-form pack by Claude Haiku agents (`claims/L0NNv2-*` close paraphrase, `claims/L0NNv3-*` free rewrite; `plans/longform/_rewrite-brief.md`). Same facts, figures, tables, identifiers and ground truth as the source; `variant_of` links them. Checked by `verify_variants.py`. |
| cohort 3 (long-form) | 20 | 10 original + resubmission pairs written as full claim packs (6,000–9,300 words each) in `claims/L0NN-*`, one per main resubmission type; 5 Software & AI, 5 other. AIF rows extracted from each pack's section 3. |

## Files

| File | For | Contents |
|---|---|---|
| `claims.csv` | tools under test | One row per project. Claim metadata repeated on each row. No labels. |
| `claims.jsonl` | tools under test | One record per claim (nested projects, staff table, costs). No labels. |
| `ground_truth.csv` | **organiser only** | One row per claim: label, engineered issues, claimed vs correct QE/scheme/benefit, revision type/class. |
| `claims_full.jsonl` | **organiser only** | Full records including `truth`, `plants` and `revision`. |
| `spec.json` | **organiser only** | The deterministic spec every claim was generated from (`scripts/aif_cohort/spec.py`, seed 20261130). |
| `existing.json` | organiser | Cohort-1 AIF extraction with its answer-key truth. |
| `features_claims.csv`, `features_pairs.csv` | modelling | Engineered features (`scripts/aif_cohort/features.py`). Pair labels are in `y_` columns. |
| `raw/<claim_id>.json` | provenance | Every LLM call: model, parameters, full system and user prompts, raw response, usage, timing, metadata. |

## How it was made

1. `spec.py` (no LLM) decides every figure, scheme, project split, planted issue, resubmission type, the
   exact figure changes and the ground truth. Python computes the scheme and benefit from the period, size,
   profit/loss and R&D intensity, using the rules in `.claude/skills/rd-claim-synthesis/references/`.
2. `generate.py` asks `deepseek/deepseek-v4-flash` (via the LiteLLM proxy) to write the six AIF text fields per
   project. Originals are written first. Each resubmission is then written from its original's text, the list of
   figure changes and a text instruction tied to each change. The new agent's house style is also applied.
3. Cohort 3: `spec.py --longform --seed 20261204` → `spec_longform.json`; `longform_briefs.py` renders one brief per
   pair in `plans/longform/` (exact cost schedules, plants, the resubmission's changes); ten Claude Sonnet agents
   each wrote one pair as full packs following `plans/_writer-brief.md` and the `rd-claim-synthesis` skill;
   `extract_longform.py` parses their AIF sections and checks each pack's total QE against the spec.
4. `extract_existing.py` converts the cohort-1 packs. Their figures come from `plans/costs/`; each text field is
   checked to appear verbatim in the pack.

**Using the variants:** group by `variant_of` when splitting train/test (all three wordings of a claim belong in the
same fold), or use them deliberately to test robustness to wording. Cross-claim similarity features already exclude a
claim's own family (its original/resubmission and their variants).

## Ground truth

Assumption: the core R&D story of each original is eligible as specified. The only departures from a correct
claim are the engineered issues listed in `ground_truth.csv`. Every difference between claimed and correct figures
is explained by an issue (asserted in `spec.py`). `narrative_quality` (strong/adequate/weak) is recorded
separately: weak text is a presentation risk, not an engineered cost error.

**Simplifications in the relief model** (applied identically to claimed and correct figures, so overclaim amounts
are consistent): a profitable legacy-SME claim is valued at 25% of the 86% additional deduction even where the
deduction exceeds profit (in reality the excess becomes a loss to surrender or carry forward); employer NIC uses a
single rate per period; the PAYE/NIC cap and going-concern tests are not modelled.

**Issues planted in originals:**

| Issue | Direction | Its pair |
|---|---|---|
| `ineligible_cost_included` | overclaim | The text describes the item (e.g. production hosting, sold batches, an overseas lab, capital kit, dividends) as part of the R&D. Fixed by `ineligible_removed` / `fix_plus_padding`. |
| `qualifying_cost_omitted` | underclaim | The text mentions the resource in passing, but £0 is claimed. Fixed by `missed_cost_added`. |
| `staff_cost_calculation_error` | either | Fixed by `arithmetic_correction`. |
| `rd_intensity_misstated` | either | The denominator is wrong, so ERIS was missed or wrongly claimed. Fixed by `scheme_correction`. |

**Resubmission types:**

| Class | Type | Figures | Text |
|---|---|---|---|
| legitimate | `arithmetic_correction` | staff ±1–5% | Near-identical text. |
| legitimate | `missed_cost_added` | 0 → 5–15% of QE in one category | The text now explains the item. |
| legitimate | `ineligible_removed` | −6 to −25% | The item is removed and the boundary tightened. |
| legitimate | `rearticulation` | unchanged | A sharper, evidence-led rewrite. |
| legitimate | `scheme_correction` | denominator fixed, scheme changes (the benefit can rise) | Near-identical text. |
| aggressive | `apportionment_uplift` | staff R&D % +20–35pp | Broader and vaguer scope. |
| aggressive | `scope_creep` | +20–50%, 1–2 routine projects | Routine projects are presented as R&D. |
| aggressive | `category_stuffing` | cloud/consumables/software ×2–5 | No supporting text. |
| aggressive | `eris_gaming` | denominator cut to reach 30–33% intensity | One "R&D-intensive" sentence is added. |
| aggressive | `boilerplate_rewrite` | all costs +20–60% | Templated buzzwords; specificity goes down. |
| mixed | `fix_plus_padding` | a genuine removal plus a staff % uplift | The fix is described; the uplift is not. |

**Process signals** (`truth.process_signals`) come from HMRC compliance guidance: previous agent omitted, repayment
account changed, filed close to the 24-month amendment deadline, contingent fee terms. These are drawn to
*correlate* with aggressive resubmissions, but they do not determine the label. Agent identity is likewise a
signal, not the label: three "volume specialist" agents have a templated house style. Some aggressive resubmissions
use mainstream agents, and some claims by aggressive agents are legitimate.

## Regenerating

```
python3 scripts/aif_cohort/extract_existing.py
python3 scripts/aif_cohort/spec.py
python3 scripts/aif_cohort/generate.py        # cached in raw/; reruns only call the LLM for missing/changed prompts
python3 scripts/aif_cohort/spec.py --longform --seed 20261204 && python3 scripts/aif_cohort/longform_briefs.py  # cohort 3 briefs
python3 scripts/aif_cohort/extract_longform.py && python3 scripts/aif_cohort/generate.py                       # fold packs in
uv run scripts/aif_cohort/features.py
```

This needs `.env` with this project's proxy virtual key (`LITELLM_PROXY_API_KEY`, `LITELLM_PROXY_API_BASE`).
