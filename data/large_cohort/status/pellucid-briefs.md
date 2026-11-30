# Pellucid (n=5): Phase 3 brief status

- **Complete and validated:** FY2016, FY2017, FY2018, FY2019 and FY2020, in `data/large_cohort/companies/pellucid/<fy>/brief.json`. Each parses and has 20 overviews and 10 AIF briefs. Field counts and word bands pass, there are no £ signs, the renames are applied, and the plant and hard-negative flags match the spec.
  - Plants in these years: evergreen_project on PEL-2016-001 in FY2017 and FY2018 (reuses the FY2016 baseline and uncertainties). The failed_project hard negative is PEL-2019-001 in FY2020.
- **Missing:** FY2021 to FY2025, with no files and no fragments yet.
  - FY2023 carries cloud_production_costs on PEL-2020-001 (rank 1, value at risk 24.3% of the project). Keep the production cloud spend in the software line, as the coordinator decided.
- **Builder:** `data/large_cohort/companies/pellucid/_phase3_builder/`. A copy is also in the agent scratchpad (`.../scratchpad/p3/`).
  - `pel_common.py` reads spec.json and bible.json, merges each year module, validates, and writes brief.json.
  - `pel_<fy>.py` holds CONTEXT, ERA, EXTRA (overview text for each of the 20 projects) and AIF (top 10 project ids mapped to field, dates, people, baseline, advance, unc, chron, outcome, plus plant or hn where needed).
- **To resume:**
  - Write `pel_2021.py` to `pel_2025.py` in the same shape, then run `cd _phase3_builder && python3 pel_common.py 2021 ... 2025`.
  - Each year's baseline is the previous year's `outcome` in `pel_<fy-1>.py`. The bible's projects_by_year summaries give the metric path. For example, SONAR runs 12% simulated, then 7% live on 600 cells, then 9% on 4,000 cells. The 5G core p99 was 290 ms at the end of FY2020 and is fixed by CPU pinning in FY2021.
- **Quality note:** the last few AIF briefs in each year have shorter "why not deducible" texts. FY2020 ranks 3–5 and 7–9 are the thinnest and could be expanded.
