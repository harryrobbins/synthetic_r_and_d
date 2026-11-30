# Plan: cohort 2 – 100 synthetic AIF claims with resubmissions

**Organiser-only.** This plan describes the ground truth of the generated cohort.
Status: draft, awaiting answers to the open questions at the end.

## Goal

Generate 100 synthetic UK R&D claims for the data-science work, using a cheap model:

- 50% from one focus sector, 50% from a spread of other sectors.
- 50% are **resubmissions** of another claim in the cohort, typically filed by a different agent. A
  resubmission stays broadly similar to its original but varies in text and figures. The text changes are
  linked to the figure changes: some revisions are legitimate, others come from an aggressive agent
  pushing a less legitimate claim.

## Starting point

- A colleague's generator (kept locally in `scratch/`, git-ignored because it names an internal
  endpoint) produces **AIF-level rows**: six short text fields per project (project name, field, baseline,
  advance, uncertainties, work done) plus company/claim metadata. Python generates the figures; the LLM
  writes only text. It has a basic resubmission prompt, but:
  - resubmission figures are re-drawn at random, so they have no link to the text change;
  - change types (split / new material / restructured / removed-and-added) carry no legitimacy label;
  - the scheme is random (`SME`/`RDEC`), not derived from the period, intensity and profit/loss;
  - UTRs are random 10-digit numbers that could collide with real ones.
- This repo has 11 long-form packs with deliberately invalid identifiers (`ZZ` company numbers,
  `99999…` UTRs, `ZZ` postcodes) and correct relief logic in `scripts/costs.py` (`benefit()`, `nic()`).

**Decision (recommended):** generate AIF-level records in the colleague's schema (extended), not
full packs. That keeps the two datasets mergeable, suits a data-science dataset, and costs a few
pounds. 100 full packs would cost roughly 30× more for mostly noise.

## 1. Cohort design

### Focus sector: software & AI (SIC 62012 / 62020 / 62090 / 58290)

This is the sector to learn the most from: largest sector by claim count, the most contested routine-vs-R&D
boundary in the DSIT guidelines, cloud and data costs qualifying since April 2023 (a new inflation vector),
and easy "we added an LLM" rebranding.
Sub-niches are varied so the text isn't 50 copies of one story: fintech, healthtech SaaS, cyber
security, data platforms, ML/LLM products, games, edtech.

Other sectors (50%): pharma/biotech, advanced manufacturing, automotive, energy/clean tech,
food & agritech, construction.

### Pairs

- 50 originals + 50 resubmissions, one per original.
- Originals: 25 software, 25 other. Each resubmission inherits its original's sector, so both 50/50
  splits hold exactly.
- A resubmission has the same UTR and accounting period, a `supersedes_ref` to the original, and a
  filing date inside the amendment window.
- The agent changes in about 85% of pairs. In the other 15% the same agent amends its own claim, as a control.
- About 12 agents. Two or three are "aggressive agents" that file several resubmissions in a shared
  house style. This gives an agent-level signal, like the Quorlane boilerplate in cohort 1. Not every
  shared agent is aggressive: include a red herring, like Vantrell.
- Accounting periods start 2023–2025, so AIF rules apply. The scheme and benefit are derived properly
  (SME/ERIS vs merged, profit vs loss, 30% intensity) using `scripts/costs.py`.
- Identifiers follow the repo convention: `ZZ` company numbers, `99999…` UTRs, `ZZ` postcodes.

## 2. Resubmission types

For each type, Python applies a **defined figure change**. The LLM receives that change as a
structured list plus a matching text instruction. This is what links the text changes to the figures.

| Class | Type | Figures | Text |
|---|---|---|---|
| **Legitimate (~25)** | Arithmetic correction | ±1–5% (NIC, pension, apportionment errors) | Almost unchanged |
| | Missed cost added | One category goes from £0 to a modest amount (e.g. contractors, consumables) | The original text already mentions it (planted in the original); the resubmission describes it properly |
| | Ineligible cost removed | Down 5–30% (capital, overseas, production) | Scope tightened |
| | Better wording only | About the same | Rewritten more specifically: sharper baseline and uncertainties |
| | Scheme correction | Intensity recalculated; claim moves between ERIS and merged | Brief rationale |
| **Aggressive (~20)** | Higher apportionment | Staff R&D share up (e.g. 55% → 90%) | Broader, vaguer scope ("the whole platform") |
| | Scope creep | Extra routine projects added (UI, migration, compliance) | Uncertainties about business or UX, not technology |
| | Cost category stuffing | Cloud/software/data costs up 2–5× | Text barely changes: an unexplained uplift |
| | ERIS threshold gaming | Denominator cut to push intensity just over 30% | Nothing in the text supports it |
| | Boilerplate rewrite | Total up 20–60% | Heavy DSIT buzzwords, specificity down |
| **Mixed (~5)** | Legitimate fix plus padding | One justified change plus one unjustified one | Partly supports the changes |

About 20% of originals carry a **planted omission**, so the "missed cost added" resubmissions are
justified by the original. The 25 / 20 / 5 split can be changed.

## 3. Pipeline (`scripts/aif_cohort/`, seeded and resumable)

1. **`spec.py`** (no LLM): companies, periods, staff tables, costs, projects, scheme and benefit
   (via `costs.benefit()`), the pair assignments, revision types and exact figure changes.
   Output: `data/aif_cohort/spec.json`.
2. **`generate.py`**: one LLM call per original (all projects in one JSON response), then one per
   resubmission. The resubmission call gets the original text, the figure-change list, the type
   instruction and the new agent's style persona. Each response is cached to `raw/<id>.json`, so
   reruns are cheap and idempotent. Calls run about 8 at a time.
3. **`validate.py`**:
   - The JSON matches the schema.
   - No "synthetic", "aggressive" or meta language appears.
   - Original↔resubmission text similarity falls within a band per type (e.g. arithmetic correction
     > 0.8, boilerplate rewrite 0.3–0.6). Anything outside the band is regenerated.
   - Optionally, a cheap LLM judge confirms the text supports the changes it should, and only those.
4. **`features.py`**: the feature table (section 4).
5. **Outputs** (`data/aif_cohort/`):
   - `claims.csv`: one row per project, using the colleague's columns plus `company_number`,
     `company_name`, `agent_id`, `supersedes_ref`, `turnover`, `profit_loss`, `rd_intensity`,
     `scheme` (derived) and `claimed_benefit`.
   - `claims.jsonl`: nested per claim.
   - `ground_truth.csv`: for each pair, the revision type and class, the change to each figure,
     which text change justifies which figure change, and the correct QE and benefit.
   - `README.md`: a data card.

### Model and cost

- Model: `litellm_proxy/fast` via the self-hosted LiteLLM proxy. Test runs use
  `litellm_proxy/deepseek/deepseek-v4-flash`.
- About 150 calls, under 1M tokens in total: roughly £1–3.
- Needs a new virtual key for this project (budget + expiry) in `.env`, which is not committed.
  WSL may need the SSH tunnel to reach the proxy.

## 4. Features

Per pair (resubmission vs original), plus per-claim features:

- **Linkage:** days between filings, whether the agent changed, the agent's prior rate of aggressive
  filings (computed out-of-fold so the label doesn't leak), change in project count.
- **Figure changes:** total QE % change, change per cost category, categories going from £0 to a
  value, cost-mix shift (Jensen–Shannon distance), changes in staff R&D share, whether intensity
  crosses 30%, change in benefit.
- **Text changes:**
  - Embedding similarity and TF-IDF/MinHash overlap per field.
  - Length changes.
  - New terms introduced.
  - A specificity score (numbers, dates, named methods).
  - Buzzword and boilerplate density.
  - Whether the uncertainties are technological or business/UX.
  - Similarity to the agent's other filings (house-style fingerprint).
- **Coherence (text ↔ figures):**
  - For each category whose cost changed, whether the new text adds matching content (cloud up →
    compute or training; contractors up → contractors).
  - An "unexplained uplift" ratio: cost change ÷ new text.
  - Change in scope breadth vs change in apportionment.

## 5. Delivery steps

1. Build `spec.py` and review the spec summary (sector, type and agent counts).
2. Test run of 4 pairs on DeepSeek Flash. Review text quality and the similarity bands.
3. Full run on `/fast`, then validate and regenerate any failures.
4. Build the features, write the data card, commit.

## Open questions

1. **Format:** AIF-level records only (recommended), or also a technical summary of about 600 words
   per claim?
2. **Focus sector:** is software & AI right?
3. **Existing packs:** should any resubmissions target the 11 existing packs, or keep the new cohort
   self-contained (recommended)?
