# Veltrane phase-3 year briefs — status

- **Complete and validated: all ten.** `data/large_cohort/companies/veltrane/<fy>/brief.json` for FY2016–FY2025.
- Each file: 20 overviews (ranks 1–20, 109–174 words each) and 10 `aif_briefs` (ranks 1–10). Per detailed brief:
  5–8 baseline facts, 3–6 advance facts, 3–5 uncertainties, 5–9 dated work entries with quantified results
  (including failures), 3–5 outcome/boundary bullets, era notes, `field_science_technology` under 35 words.
  About 115,000 words of brief material in total.
- Validated programmatically: JSON parses; counts in band; every `project_id`, `name` and `value` matches
  `spec.json` rank for rank; `period` matches the spec; no `£` anywhere in the AIF fact fields.
- Plants and hard negatives match the spec exactly: FY2022 `post_resolution_production` on VEL-2020-003
  (rank 5) with `writer_only_plant`; hard negatives FY2018 VEL-2016-002 (failed project), FY2020 VEL-2020-001
  (grant-funded RDEC), FY2023 VEL-2020-004 (properly stopped). No stray plants on any other row.
- FY2022 plant: the brief keeps the legitimate residue visible (the Q2 2022 raw-material substitution strand,
  re-deriving a purification step's parameter–attribute relationship) alongside the transfer, qualification,
  verification and in-design-space yield work, and tells the writer never to mention the 24 November 2021
  design-space sign-off or the 3 December 2021 characterisation report.
- Renamed programmes used throughout: TAMARISK, BULWARK (BULWARK-19), OSPREYLINE, CANDLEWICK, KINGFISHER.
  `grep` confirms no occurrence of the old names in any brief.
- Builder and content fragments (scratchpad, session-local, not durable):
  `/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/` —
  `build_veltrane.py` (reads spec.json + bible.json, writes and validates all ten files) and content modules
  `vel_mod1.py`, `vel_mod1b.py` (2016–2019 small molecule/respiratory + ARDENT-1 clinical), `vel_mod2.py`
  (biologics chain), `vel_mod3.py` (process, vaccine, antiviral), `vel_mod4.py` (conjugates, engager, KINGFISHER),
  `vel_mod5.py` (overview-only stage notes).
- To resume or amend: edit the relevant module and re-run `python3 -I .../build_veltrane.py` from the repo root;
  it rewrites and re-validates every year. If the scratchpad has been cleared, the briefs on disk are complete
  and self-contained, but regeneration would need the modules rewritten.

**Warning for the coordinator:** `data/large_cohort/companies/veltrane/_phase3_builder/` (build.py, context.py,
f2_*/f4_*/f5_* modules, parts/) was written by some other process between 15:37 and 15:51 — not by me. All ten
`brief.json` files currently on disk are from my builder (rewritten 15:51, validated). If a second agent is also
building Veltrane phase-3 briefs, the two will overwrite each other; please stop one before further runs. I have
left `_phase3_builder/` untouched.
