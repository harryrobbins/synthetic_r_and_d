# Amberlay Phase 3 briefs: status (complete)

- **Complete and validated:** FY2016–FY2025 `companies/amberlay/<fy>/brief.json`. Each parses and has 20 overviews in spec rank order and 10 AIF briefs for ranks 1–10. Ids, names and values are taken from spec.json. Every brief passes the builder's checks:
  - fact counts per section, and a field of 35 words or fewer;
  - plant and hard-negative flags match spec.json;
  - no £ in the AIF briefs and no meta words;
  - overviews of 100–200 words and a context of 150–250 words.
- **Plants and hard negative:**
  - FY2019: `failed_project` on AMB-2018-001.
  - FY2022: `cloud_production_costs` on AMB-2022-002, kept in the software line.
  - FY2023: `ai_rebadging` on AMB-2023-004.
  - FY2024: `cloud_production_costs` on AMB-2023-002 and `ai_rebadging` on AMB-2024-002.
  - FY2025: `contracted_out_double_claim` on AMB-2025-003.
- **Builder:** `scripts/large_cohort/amberlay_p3/build.py`, with data in `y2016.py`–`y2025.py` (also in the session scratchpad `amb_p3_9/`). To rebuild, run `python3 scripts/large_cohort/amberlay_p3/build.py 2016 ... 2025`.
- **bible.md:** the missed rename is fixed (FY2022 "Strand leaves" now reads "Vasquez-Ridley leaves").
- **Known quirk:** the FY2016 overviews for ranks 11–20 start with "Rank N" and also end with a standard sentence giving the rank. This is harmless.
