# Arkwell Phase 3 briefs: status (stopped for budget)

- **No FY brief.json files are written yet (2016–2025 all missing).** Nothing under companies/arkwell/<fy>/.
- Per-project fragments (key "PID|FY" -> overview + AIF brief), validated for counts, word bands, no £, no weapons terms, new names:
  A (composites/AM, 42 entries), B (propulsion, 28), C (radar, 32), E (aerothermal/SAF, 32), F (autonomy/avionics, 33): done.
- **Missing: fragment D** (ARK-P03 digital twins + ARK-P09 power/thermal): ARK-2018-001/-002/-003/-005/-006, ARK-2019-002, ARK-2020-003, ARK-2023-003 (per-year list in the D task spec below). A fork was writing D.json when work stopped; it may still be running and should be stopped by the main session.
- Everything is copied to `data/large_cohort/companies/arkwell/_phase3_fragments/` (fragments, h.py helper, B/C/E/F builders, bible builder). Original scratchpad copy: /tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/p3/.
- `assemble.py` builds all ten brief.json files from spec.json + fragments A–F (ranks, names, values from spec), adds per-year company_context and adviser_style, applies renames, and checks 20 overviews / 10 AIF briefs, hard-negative guidance, £, banned and anachronistic terms. It has not been run.
- To resume: write D.json in the same format (use h.py: ov()/aif()/save("D")), covering every top-20 slot of D's projects (AIF where rank <= 10; ARK-2018-003 2021 carries grant_funded_rdec guidance), then `python3 assemble.py` in the fragments folder and fix any PROBLEM lines.
- D slots: 2018-001 AIF 2018–23; 2018-002 ov 2018–19, AIF 2020; 2018-003 AIF 2018–22, ov 2023; 2018-005 ov 2018,2019,2022, AIF 2020–21; 2018-006 ov 2019–21; 2019-002 ov 2019, AIF 2020–23; 2020-003 ov 2021–22; 2023-003 ov 2023,2025, AIF 2024.
- bible.md line 67 still has one leftover "Ingham" (should be Dunstable).
