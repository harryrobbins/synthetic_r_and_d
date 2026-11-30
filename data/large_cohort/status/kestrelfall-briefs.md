# Kestrelfall phase-3 briefs: status (stopped on budget)

- Done, validated (build.py passes: 20 overviews, 10 AIF briefs, counts, no £, era check, plants/HNs): FY2016-FY2021 -> data/large_cohort/companies/kestrelfall/<fy>/brief.json
- FY2022: source written (fy2022.py) but not built; build fails only on 8 overviews (ranks 11-20) at 83-99 words (need >=100). Pad those and rerun.
- FY2023, FY2024, FY2025: missing (no source).
- Sources (scratchpad, volatile; not in git): /tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/kf_p3/
  - build.py: builder/validator; `python3 build.py <fy> ...` merges spec ranks/values/names and writes brief.json
  - LEDGER.md: binding year-end metrics per project, the DAS evergreen bullets, and plant notes
  - fy2016.py - fy2022.py: per-year data (CONTEXT, ADVISER_STYLE, OVERVIEWS, AIF); fy2016.py/fy2021.py are the templates
- To resume: pad fy2022 overviews; write fy2023 (clean; Thermal stops at closure), fy2024 (KFI-2024-002 Muse ai_rebadging, value at risk 5,714,000) and fy2025 (Muse 7,771,000 + KFI-2025-001 5,901,000 ai_rebadging), following LEDGER.md and bible.md section 6.
- Renames applied throughout: Lewandowicz (was Wierzbicki), Raghunathan (was Venkataraman).
