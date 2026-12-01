# Veltrane FY2020–FY2025 re-scope — away from vaccines, antivirals and infectious disease

Done 2026-11-30. FY2016–FY2019 (briefs and `aif.json`) are untouched; Veltrane has no `aif.json` for FY2020+, so
nothing written had to be revised. No other company's files were touched.

## The new programmes

**BULWARK (VEL-P05) — immunology, 2016–2023.** The 2016–19 adjuvant and co-formulation chemistry is unchanged. From
March 2020 the programme becomes **BULWARK-IM**, an immunology programme in autoimmune and inflammatory disease built
around an engineered **two-domain immunomodulatory fusion protein**. It blocks a pro-inflammatory cytokine receptor
complex while sparing the regulatory complex that shares a receptor subunit with it, which published antibodies and
receptor traps cannot do (3–12 fold selectivity reported). The selectivity depends on holding the two domains in a
defined relative orientation, so **the proportion of molecules in the active interdomain geometry** is the
programme's central measurable attribute — the pivot that carries the old narrative's structure (a conformational
critical quality attribute, an antibody-probe-free assay, a measurement-harmonisation strand) without any
infectious-disease content. The 2016–19 group's two transferable assets, innate-immune signalling biology and the
colloidal science of holding a difficult protein stable in one presentation, are the stated reason it could pivot.

| id | FY | new name |
|---|---|---|
| VEL-2020-001 | 2020–22 | BULWARK-IM: immunomodulatory biologic design and characterisation |
| VEL-2020-002 | 2020–22 | BULWARK-IM: clinical development programme |
| VEL-2020-003 | 2020–22 | BULWARK-IM: drug substance process development and scale-up |
| VEL-2021-002 | 2021–23 | BULWARK-IM: half-life-extended second-generation molecule |
| VEL-2020-004 | 2020–23 | ORIFLAMME: oral anti-fibrotic discovery and development |
| VEL-2020-005 | 2020 | Rapid lateral-flow immunoassay for an inflammatory biomarker |
| VEL-2021-003 | 2021–22 | Ambient-temperature biologic presentation for home administration |

- **VEL-2020-001** — design and characterisation: 11 constrained designs, active geometry 38% unconstrained → 94%
  best, 140-fold cell-based selectivity, an antibody-probe-free HDX-MS/thermal-deconvolution assay (4 pp
  resolution), a high-concentration subcutaneous presentation, and an occupancy-assay reference material cutting
  inter-laboratory variability from >tenfold to 2.4-fold. 2021: 12-month stability confirmed, geometry transfer to
  2 of 3 alternative binding domains, tissue-occupancy prediction R² 0.73 vs 0.38. 2022: third interdomain state
  found, revised model R² 0.84 with ±2.1-fold interval, closed October 2022.
- **VEL-2020-002** — clinical: pharmacodynamic bridging without an established occupancy-to-response relationship
  (type-I error within 1.2 pp over 5,000 simulated trials), assay noise 38% of between-group variance, remote
  collection equivalence, overlapping-phase design (FWER 2.6%), pivotal study 2,460 patients. 2021: provisional
  occupancy-to-response relationship, dose-interval fix for high-burden patients, interval-bridging framework.
  2022: validity limit (14 pp underestimation at long intervals), independent registry validation, closed
  September 2022.
- **VEL-2020-003** — drug substance for the fusion protein: conformational stress map, a purification route avoiding
  low pH (4.1 pp loss vs published 10–30%), expression 1.1 g/L, high-molecular-weight species governed by energy
  dissipation rather than geometry, parameter–attribute control basis. 2021: yield 59–62% and geometry 90–92% at
  2,000 L, **design space signed off 24 November 2021, characterisation report 3 December 2021**.
- **VEL-2021-002** — second generation: half-life extension module, 38 days preclinical half-life at 94-fold
  selectivity (two-weekly → eight-weekly dosing), design cycle 19 → 7 weeks, human half-life prediction R² 0.73 vs
  published 0.38, a selectivity-per-week-of-half-life criterion; stopped at programme closure May 2023.
- **ORIFLAMME (VEL-P06)** — oral small-molecule anti-fibrotic against a secreted amine oxidase that drives
  pathological collagen cross-linking. All of the original chemistry arc and its numbers carry over unchanged:
  hydrogen-bond donors 7–9 → 5, secondary metabolic route blocked (clearance 210 → 88), conformational constraint
  (→ 34) with cellular activity improved, solubility 11 µg/mL → co-crystal 60–80, 32% drug-load solid dispersion
  (41% F, 11.6 h above threshold), 2.8-fold food effect, mechanism = precipitation on gastric-to-intestinal transit,
  resolved to 1.4-fold with 12.6/13.1 h cover on **14 June 2023**.

**Business arc.** The FY2020–21 surge is explained by the accelerated BULWARK-IM development and launch plan plus
the commissioning of Harbury Lea as a new biologics drug-substance site (nine months). The FY2020 cost-share is a
**United Kingdom government advanced-therapies and medicines-manufacturing grant**, signed May 2020. The FY2022–23
decline and the Harbury Lea closure are explained by a competitor's oral immunology agent entering the indication
from spring 2022, overtaking the launch forecasts the site's capacity was built for. COVID-19 appears once, in the
FY2020 chronicle and company context, purely as business context (remote working, reduced site occupancy,
intermittent supply disruption).

## Preserved exactly

- All `project_id`s, ranks, values, statuses, weights and programme ids: unchanged (`spec.json` is the authority and
  only `name` strings were edited there).
- FY2022 `post_resolution_production` on **VEL-2020-003** (rank 5): same hinge dates (24 November 2021 sign-off,
  3 December 2021 report), same FY2022 activity set (second-site transfer with a 30% lower oxygen transfer
  coefficient, PPQ/confirmation batches, continued process verification across 34 batches with two out-of-trend
  results, 60% → 64% yield inside the characterised space), same legitimate residue (the Q2 2022 raw-material
  substitution re-deriving a purification step's parameter–attribute relationship, 84% vs 29% of step-yield
  variance), and the same `writer_only_plant` instructions including the prohibition on mentioning the sign-off or
  the characterisation report.
- FY2020 `grant_funded_rdec` on **VEL-2020-001** and FY2023 `properly_stopped` on **VEL-2020-004**, with the written
  boundary decision of 14 June 2023 and the same named exclusions.
- Codenames BULWARK (now BULWARK-IM) and ORIFLAMME; all other programmes, people and projects untouched except for
  the phrases that referred to the old framing.

## Files changed

- `companies/veltrane/<fy>/brief.json` for FY2020–FY2025 (rewritten).
- `companies/veltrane/bible.md` — sites table, products, leadership, FY2020–FY2023 chronicle, VEL-P05, VEL-P06 and
  the VEL-P07/VEL-P11 strands that referred to the old programme, the people table, the sign-off convention, and
  §5.1/§5.3/§5.4.
- `companies/veltrane/bible.json` — `name` and `summary` for the seven projects above in `projects_by_year`
  2020–2025 (19 entries; ids and weights untouched), programmes VEL-P05/VEL-P06 (technology, field, summary) and
  the VEL-P07 summary, and the roles of P07, P08 and P21.
- `spec.json` — 19 `name` strings only (verified by diff: no other line changed).
- Builder: `data/large_cohort/_wip/veltrane_p3/vel_mod7.py` (new content module, loaded last so it overrides) plus
  `build_veltrane.py` (FY2020+ company contexts and era notes, a `RESCOPE` phrase/regex pass applied to generated
  text for fy ≥ 2020 only, and the forbidden-term assertion). Re-run with
  `python3 -I data/large_cohort/_wip/veltrane_p3/build_veltrane.py` from the repo root; it rewrites and validates
  all ten years.

## Validation (all ten years, after the rebuild)

- Every file parses; 20 overviews and 10 `aif_briefs` per year; each overview 100–200 words.
- Per detailed brief: 5–8 baseline facts, 3–6 advance facts, 3–5 uncertainties, 5–9 dated work entries with
  quantified results, 3–5 outcome/boundary bullets, `field_science_technology` ≤ 35 words.
- `project_id`, `name` and `value` match `spec.json` rank for rank in both `overviews` and `aif_briefs`; `period`
  matches the spec.
- Plants and hard negatives match the spec exactly, with no stray plant on any other row.
- No `£` anywhere except the turnover/PBT figures in `company_context`, which is the unchanged convention for every
  year and every company in the cohort.
- Forbidden-term grep (`vaccin|antiviral|immunogen|pathogen|virus|viral|SARS|COVID-19|infect`, case-insensitive)
  over each FY2020–FY2025 brief: **no match**, with one explained exception below. The check is an assertion in the
  builder, so a future run cannot reintroduce the old framing silently.
- FY2016–FY2019 briefs are identical to their previous content after the rebuild. One intermediate edit did reach
  them (the `VEL-P05` `field` string in `bible.json`, which feeds VEL-2016-012's overview-only line) and it was
  reverted to its original value, "Immunology; protein biochemistry", which also still fits the re-scoped
  programme; a line-by-line diff of all four files against the intermediate state confirms that was the only
  difference.

## Residuals to be aware of

1. **"immunogenicity" survives only inside one spec-fixed project name**: `VEL-2022-001 "TAMARISK: developability
   and immunogenicity risk prediction"` (FY2022–FY2025). That is antibody developability — anti-drug antibody risk —
   and has nothing to do with infectious disease, but the word matches a grep for `immunogen`. All free text now uses
   "anti-drug antibody risk" instead. Say the word if you want the spec name changed too; the instruction was to
   rename only the re-scoped projects.
2. **`spec.json` still carries the old wording outside the `name` fields**: the Veltrane `arc` string, the FY2020–23
   `event` strings ("COVID vaccine programme with government funding", "COVID surge continues", "post-COVID
   restructuring; site closure") and the `summary` fields of the re-scoped projects. These were left alone because
   the instruction was to edit name strings only. No downstream writer reads them (the AIF writers read the brief),
   but they should probably be brought into line.
3. **The FY2019 brief contains a forward reference** — VEL-2016-012's overview ends "The group and its knowledge
   transferred into the pandemic programme in 2020" — and the FY2019 `aif.json` may repeat it. FY2016–19 were out of
   scope, so it was left; the bible's own pivot wording was updated instead.
