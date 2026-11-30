# Lumarch (n=6) Phase 3 brief status

- **Complete and validated:** FY2016, 2017, 2018, 2019 and 2020 `data/large_cohort/companies/lumarch/<fy>/brief.json`.
  Each parses, has 20 overviews (100-200 words) and 10 AIF briefs with the required bullet counts, uses spec ids,
  names and values, and has no £ in the facts. FY2019 carries the `failed_project` hard-negative guidance on LUM-2018-004.
- **Missing:** FY2021 to FY2025 (not started).
- **Builder:** `/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/lumarch_p3/`
  - `build.py`: reads `spec.json`, imports `yNNNN.py`, validates, writes `brief.json`;
  - `ppl.py`: people strings, with the renames applied;
  - `y2016.py` to `y2020.py`: per-year content.
  - The scratchpad is temporary and shared with other agents, so copy these files somewhere durable before resuming.
    The rebuilt `brief.json` files are the durable record if they are lost.
- **To resume:** write `y2021.py` and the later years in the same format (CONTEXT, ERA, OV, AIF), then run `python3 build.py 2021`.
  - Baselines follow the bible's programme tables in `bible.md` section 3.
  - FY2024 must put `properly_stopped` guidance (the `hn` key) on LUM-2023-001: the ORRERY-3 R&D boundary is 31 Jan 2024.
- **Note:** spec.json has a `subcontract` cost category in every year, but bible.md says university collaboration costs
  are not claimed. Reconcile this, for example by treating it as subcontracted R&D with qualifying bodies.
