# Ostmark (n=3) Phase 3 status

- COMPLETE: FY2016-FY2025 brief.json at data/large_cohort/companies/ostmark/<fy>/brief.json. All ten passed validation:
  - each parses as JSON, with 20 overviews and 10 AIF briefs;
  - ids, names and values match spec.json in rank order;
  - per-brief counts are in range, no £ appears, overviews are 100-200 words, and the context is 150-250 words.
- Plants and hard negatives:
  - FY2019: failed_project (hard negative) on OAS-2016-011.
  - FY2022: acquisition_double_count on OAS-HELIX-2022-001 and -002. Built on the TSA and Ashbury facts plus the coordinator's T2S (October 2021) and 800 cycles at 91% retention (November 2021).
  - FY2025: overseas_costs_post_2024 on OAS-2023-001 and OAS-2023-007 (Wroclaw recharges; the location is explained by talent and timescale).
- HELIX bible alignment: done in bible.md and bible.json. The coordinator's renames (KESTREL to SWIFTCURRENT, Ramanathan to Subramaniam, Kelbridge to Kelstone) are present; none of the old names appear in any brief.
- Builder: /tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/ostmark_p3_x7/ (common.py plus y2016.py to y2025.py). Run with `python3 yNNNN.py` from that directory. The scratchpad is temporary; copy it somewhere durable if it may be needed again.
- Do NOT re-run scratchpad/ostmark_build.py (Phase 1). It would overwrite bible.json and lose the HELIX edits and the renames.
- Overviews under 120 words get a sentence appended automatically, naming the programme, status and rank (and the lead, if still short). This padding is never applied to the FY2025 Wroclaw projects.
