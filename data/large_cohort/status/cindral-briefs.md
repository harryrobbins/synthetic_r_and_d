# Cindral (n=1) Phase-3 year briefs: status (stopped for budget)

- **Complete and validated:** `companies/cindral/{2016,2017,2018,2019}/brief.json`. Each has 20 overviews and 10 AIF briefs, uses the renamed programmes, has no £, and passes the era checks. The FY2017 failed_project hard negative is on CIN-2017-001 and the FY2019 methodology_drift plant is on CIN-2018-001 (the basis change is stated neutrally in company_context).
- **Partial:** `companies/cindral/2020/brief.json` is written and all 10 AIF briefs pass. 11 overviews are under 100 words (CIN-2019-003, 2018-004, 2020-005, 2020-004, 2019-004, 2017-008, 2019-008, 2020-008, 2020-010, 2020-011, 2020-013), so each needs 1-3 more sentences.
- **Missing:** FY2021-2025, none started. Plant to come: FY2024 ai_rebadging on CIN-2024-001.
- **Builder scripts:** these are in the session scratchpad and may be cleared:
  - `/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3/`
  - `cin_common.py` is the shared `build()` with validation. It takes ids, names, ranks and values from spec.json and checks word bands, bullet counts, era terms, old names and £.
  - `y2016.py` to `y2020.py` hold the per-year content.
  - `patch_ov.py` appends sentences to short overviews.
- **To resume:**
  - Run `python3 y2020.py` after lengthening the short overviews.
  - Write `y2021.py` to `y2025.py` in the same pattern. Carry forward the metrics from bible.md section 3 and from the 2020 outcome bullets. For example, graph mule recall reached 52% in 2020 and is 67% in 2021; the spoof miss rate was 18%; the synthetic-data generator's train-on-synthetic, test-on-real AUC was 0.79 at epsilon 4; active-active exposure stayed within bound in 97% of tests; Assay reason-code flips were 9%; the differential-privacy budget lasted 19 days.
  - Note that the helper bans "agent(s)" before FY2024 and "LLM" before FY2023.
  - If the scratchpad has been cleared, the 2016-2019 brief.json files show the format to follow.
