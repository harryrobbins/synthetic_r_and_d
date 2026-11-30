# Cindral (n=1) Phase-3 year briefs: status

- **All complete and validated:** `companies/cindral/{2016..2025}/brief.json`. Each file:
  - has 20 overviews of 100-200 words and 10 AIF briefs with the required counts of baseline, advance, uncertainty, chronology and outcome entries;
  - takes ids, names, ranks and values from spec.json;
  - uses the renamed programmes, contains no £ signs and passes the era-term checks.
- **Planted issues and hard negatives:**
  - FY2017 failed_project hard negative on CIN-2017-001.
  - FY2019 methodology_drift on CIN-2018-001. The writer brief carries the plant, and company_context states neutrally that the basis changed to squad allocation using delivery-tool data.
  - FY2024 ai_rebadging on CIN-2024-001.
- **Builder scripts** are in the session scratchpad, which may be cleared: `/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3/`.
  - `cin_common.py` holds the shared `build()` and its validation.
  - `y2016.py` to `y2025.py` hold the per-year content.
  - `patch_ov.py` lengthens overviews.
  - Rerunning `y<fy>.py` rewrites that year deterministically.
