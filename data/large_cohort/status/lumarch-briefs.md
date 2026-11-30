# Lumarch (n=6) Phase 3 brief status

- **Complete and validated: all ten FYs, 2016 to 2025.** The files are `data/large_cohort/companies/lumarch/<fy>/brief.json`.
- **What each file has:**
  - it parses;
  - 20 overviews of 100-200 words, in spec rank order;
  - 10 AIF briefs with the required bullet counts;
  - a field of science of 35 words or fewer;
  - no £ in the facts;
  - a company context of 150-250 words.
- **Checked against spec.json:** project ids, names, values, ranks and claim ids all match.
- **Hard-negative guidance (`writer_only_hard_negative`):**
  - FY2019, LUM-2018-004 (FATHOM, `failed_project`): stopped 15 Feb 2019.
  - FY2024, LUM-2023-001 (ORRERY-3, `properly_stopped`): R&D boundary 31 Jan 2024, later work excluded.
  - No plants: Lumarch is a clean company, so `writer_only_plant` is null throughout.
- **Builder:** a durable copy is in `data/large_cohort/_wip/lumarch_p3/`.
  - `build.py` reads `spec.json`, imports the year modules, validates and writes each brief.
  - `ppl.py` holds the people strings, with the renames applied.
  - `y2016.py` to `y2025.py` hold the content for each year.
  - To rebuild, run `python3 build.py [fy ...]` in that folder. It writes straight into `companies/lumarch/`.
- **Open note:** every year of spec.json has a `subcontract` cost category, but bible.md says university collaboration
  costs are not claimed. The briefs never mention subcontracting. Reconcile this in the bible or the data card if needed.
