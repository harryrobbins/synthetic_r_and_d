# Ostmark (n=3) Phase 3 status

- Done and validated (parses; 20 overviews, 10 AIF briefs, per-brief counts, no £): FY2016-FY2022 at data/large_cohort/companies/ostmark/<fy>/brief.json.
- FY2022 holds the acquisition_double_count plant guidance on OAS-HELIX-2022-001/-002, with the coordinator's T2S electrolyte (Oct 2021) and 800 cycles at 91% retention (Nov 2021) facts.
- Not started: FY2023, FY2024, FY2025. FY2025 must carry the overseas_costs_post_2024 plant on OAS-2023-001 and OAS-2023-007 (Wroclaw recharges; the s1138A narrative cites talent availability).
- HELIX bible alignment: done in bible.md and bible.json. About 430 staff stay on Voltaine payroll under the TSA at Ashbury Cell Centre ZZ58 9RT until 31 Dec 2021; state at completion is Ni90 214 mAh/g, 15% SiOx, 60 Ah pouch at 300 Wh/kg, 4.3 V electrolyte.
- Builder: /tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/ostmark_p3_x7/ (common.py plus y2016.py to y2022.py). Run with `python3 yNNNN.py` from that directory. The scratchpad is temporary; copy it somewhere durable before resuming.
- Warning: do NOT re-run scratchpad/ostmark_build.py (Phase 1). It would overwrite bible.json and lose the HELIX edits and the renames.
- To resume: write y2023.py to y2025.py in the same pattern. Take each year's starting baseline from the previous brief's outcomes and the bible.json projects_by_year summaries, and ranks and values from spec.json.
- The old shared folder scratchpad/p3/ contains other companies' files; ignore it.
