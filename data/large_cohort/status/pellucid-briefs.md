# Pellucid (n=5): Phase 3 brief status

- **Complete and validated:** all ten briefs, FY2016–FY2025, in `data/large_cohort/companies/pellucid/<fy>/brief.json`.
  - Each parses and has 20 overviews and 10 AIF briefs.
  - Overviews are 100–200 words; company context is 150–250 words.
  - Field counts are within the brief's bands and there are no £ signs in any brief. The renames are applied.
  - Plant and hard-negative flags match the spec's truth.
- **Plants and hard negatives:**
  - FY2017 and FY2018: evergreen_project on PEL-2016-001. The FY2016 baseline and uncertainties are reused verbatim, and the residual genuine work is the FeICIC and NAICS handset studies.
  - FY2020: failed_project hard negative on PEL-2019-001, the free-space optical fronthaul project, abandoned in November 2019.
  - FY2023: cloud_production_costs on PEL-2020-001. Network-wide SONAR inference is framed as "live-network evaluation", and the cost sits in the software line.
- **Contrast years:** FY2024 explicitly tags only R&D cloud tenancies, and FY2025 describes the merged-scheme decision-maker and overseas review.
- **Builder:** `data/large_cohort/companies/pellucid/_phase3_builder/`.
  - `pel_common.py` reads the spec and bible, then merges, validates and writes each brief.
  - `pel_<fy>.py` holds each year's content.
  - To rebuild: `cd _phase3_builder && python3 pel_common.py 2016 ... 2025`.
- **Known weakness:** in some years the lowest-ranked AIF briefs (ranks 8–10) have shorter "why not readily deducible" texts than the top ranks, most noticeably in FY2020–FY2024.
