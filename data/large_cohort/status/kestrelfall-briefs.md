# Kestrelfall phase-3 briefs: status (complete)

- All ten FYs are complete and validated: data/large_cohort/companies/kestrelfall/<fy>/brief.json for FY2016-FY2025.
- Checks passed by build.py: 20 overviews (100-200 words), 10 AIF briefs with the required item counts, context 150-250 words, field <= 35 words, no £ in context or AIF facts, era-term check, and plant/hard-negative flags matching spec.json.
- Plants: evergreen KFI-2016-002 in FY2019-21 reuses the FY2018 baseline and uncertainty bullets verbatim; ai_rebadging on KFI-2024-002 (FY2024, FY2025) and KFI-2025-001 (FY2025). Hard negative: failed project KFI-2018-001 (FY2018).
- Sources: data/large_cohort/_wip/kf_p3/ (build.py, LEDGER.md, fy2016.py-fy2025.py), mirrored from the session scratchpad. Rebuild with `cd data/large_cohort/_wip/kf_p3 && python3 build.py 2016 ... 2025`.
- Renames applied throughout: Lewandowicz (was Wierzbicki), Raghunathan (was Venkataraman).
- Known limits:
  - In FY2022-FY2025, AIF briefs for continuing projects are lighter (shorter facts) than in FY2016-FY2021, but they still meet the minimum counts.
  - Many overviews at ranks 11-20 sit just above the 100-word floor.
