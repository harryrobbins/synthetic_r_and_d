# Cohort 4 status: paused 2026-11-30 (budget)

The plan is in `docs/plans/cohort4-large-company-claims.md`. Each agent's own status note is in `status/`.

## Done

- **Phase 0, skeleton** (`skeleton.json`).
- **Phase 1, company bibles:** all 10 written by Opus agents, with name collisions removed
  (`scripts/large_cohort/rename_collisions.py`).
- **Phase 2, figures:** `spec.json`, every figure fixed. Writer assignment is 5 Haiku / 5 DeepSeek per company.
- **Ferngrove:** complete. 10 briefs and 10 `aif.json` files, all passing `check_aif.py`.
- **Voltaine:** 10 briefs.
  - The DeepSeek years (2016, 2018, 2022, 2023, 2024) were left running as a script.
  - The Haiku years (2017, 2019, 2020, 2021, 2025) were stopped mid-way; see `status/voltaine-*-haiku.md`.

## Briefs, as counted when paused

The Opus agents' status notes give the final position.

| Company | brief.json files |
|---|---|
| amberlay | 5/10 |
| arkwell | 0/10 |
| cindral | 4/10 |
| kestrelfall | 6/10 |
| lumarch | 5/10 |
| ostmark | 6/10 (HELIX alignment with Voltaine requested; check `status/ostmark-briefs.md`) |
| pellucid | 4/10 |
| veltrane | 0/10 |

## To resume

1. Finish the missing `brief.json` files.
   - Follow `briefs/_phase3-year-briefs.md`, with Opus (or Sonnet to save cost).
   - Give the agent the company's bible, `spec.json`, and the previous year's brief, so baselines carry forward.
   - Companies keep the renamed names now in their bibles.
2. For each company-year with a brief:
   - DeepSeek years: `python3 scripts/large_cohort/write_deepseek.py --only <slug>`. It is cached and idempotent.
   - Haiku years: spawn one Haiku agent per year, with the same prompt used for Ferngrove (read `_writer-brief.md`
     and the brief, write `aif.json`, pass `check_aif.py` with an absolute path, write `writer.json`).
3. Run `python3 scripts/large_cohort/check_aif.py` (all files), then `python3 scripts/large_cohort/build_dataset.py`.
4. Rerun `spec.py` and diff it against `spec.json` before writing, in case any bible's weights were edited after
   the spec (Ostmark's HELIX alignment).
