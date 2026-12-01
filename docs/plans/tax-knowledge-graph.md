# Plan: an R&D tax knowledge graph and a caseworker UI

**Organiser-only.** Status: **first version complete** (2026-12-01). This file is the live plan; the status column is
kept up to date.

## Goal

Show that a knowledge graph, built on an ontology grounded in UK R&D tax law and the Frascati Manual, makes the
main R&D tax risks in this dataset quick to find and easy to explain:

- the same work claimed twice (duplicate and connected-company claims, contracted-out R&D claimed by both sides,
  staff claimed at more than 100%);
- ideas that are not original or not R&D (routine work, a business or product "advance", the same project rolled
  forward every year with an unchanged baseline);
- inflated or ineligible costs (wrong categories for the period, overseas work, capital items, dividends,
  production costs, cost mixes far from the sector's, uplifts in amended claims);
- scheme and procedural errors (ERIS intensity gaming, late or missing claim notification).

There are three deliverables:

1. **The knowledge graph.** An OWL ontology, an RDF graph built from the tool-visible data, and ten SPARQL queries.
2. **The caseworker UI.** Static pages in GOV.UK Design System style. A caseworker opens one AIF return and sees what
   the ten queries found about it, with the evidence and the legal basis.
3. **A presentation site.** It shows how the UI deals with each key challenge, using real outputs from the graph.

The evaluation against ground truth is organiser-only and never appears in the UI.

## Data in scope

| Source | Claims | What the graph uses |
|---|---:|---|
| `data/aif_cohort/claims.jsonl` | 171 | Company, people, agent, period, costs, staff table, projects (AIF text), `supersedes`, process fields |
| `data/large_cohort` (spec without truth + `aif.json`) | 88 company-years | Year-by-year claims for 9 large companies: projects with persistent ids and programmes, costs, adviser |
| `fingerprint/wikiconcepts/concepts.jsonl` + `areas.yaml` + explorer `graph.json` | 171 | Wikipedia concepts per project field, technology areas |
| `fingerprint/hardfacts/fingerprints.jsonl` | 171 | Codes, standards, named people and organisations found in text |
| Embeddings (`text-embedding-3-small`, cached) | all | Per-field project vectors, so projects can be compared across claims, companies and years |

The graph is built only from tool-visible fields. `ground_truth.csv`, `claims_full.jsonl` (`truth`, `plants`) and
the large cohort's `truth` / `plant` fields are read only by `kg/evaluate.py`.

## Architecture

```
kg/
  ontology/rdtax.ttl        OWL ontology (classes, properties, rules as annotations, legal citations)
  ontology/README.md        design notes, mapping to CTA 2009 / DSIT Guidelines / Frascati / CIRD
  build.py                  data -> RDF (pyoxigraph store + kg/out/graph.nq.gz), embeddings and similarity edges
  rules.py                  derived facts: SPARQL INSERT rules that add rdt:Finding nodes, with evidence links
  queries/Q01..Q10.rq       the ten use-case queries (shown in the UI under "How this was found")
  export.py                 runs the queries -> caseworker/site/data/*.json + static HTML (Jinja2)
  serve.py                  static site + read-only /sparql endpoint (for the query console page)
  evaluate.py               organiser-only: findings vs ground truth -> docs/findings/kg-evaluation.md
caseworker/                 GOV.UK-style case worker UI (generated site in caseworker/site/)
presentation/               HTML presentation site
tests/                      light end-to-end tests (pytest + Playwright)
```

Choices:

- **RDF and SPARQL (pyoxigraph).** It is a real, standards-based knowledge graph. The ontology is OWL. The ten use
  cases are ten readable SPARQL queries that a caseworker can open and audit. At this scale (hundreds of
  thousands of triples) it is in-memory and fast, so no database service is needed.
- **Rules as SPARQL.** Each risk rule is a SPARQL `INSERT`. It writes an `rdt:Finding` node that holds the rule id,
  the legal basis, its severity, and links to the nodes that are its evidence. The UI and the evaluation read
  the findings back from the graph.
- **Static UI.** Pages are generated from the query results, so they open from disk and are easy to test.
  `serve.py` adds a live SPARQL console. The GOV.UK Frontend CSS and JS are vendored (MIT). There is no crown,
  no GOV.UK logotype and no GDS Transport font. A "Prototype: synthetic data" phase banner is shown on every page.

## The ontology (`rdt:`)

It is grounded in these sources:

- **CTA 2009 Part 13** (SME, ERIS) and **Part 3 Chapter 6A** (RDEC and the merged scheme from 1 April 2024).
- **The DSIT/BEIS Guidelines on the Meaning of R&D for Tax Purposes:** the advance, the uncertainty, the competent
  professional, project boundaries, and qualifying indirect activities.
- **HMRC's CIRD manual**, and the claim notification and AIF requirements in Finance (No. 2) Act 2023 and FA 2022.
- **The OECD Frascati Manual 2015:** its five criteria (novel, creative, uncertain, systematic,
  transferable/reproducible), the three types of R&D, and the FORD fields.

The legal basis is researched and written up in `docs/kg/legal-basis.md`, with citations.

Core classes:

- Parties: `Company`, `Person`, `Role` (director, senior officer, competent professional), `TaxAgent`, `Address`,
  `ConnectedGroup`
- Claim: `RDClaim` (`SMEClaim`, `ERISClaim`, `RDECClaim`, `MergedSchemeClaim`), `AccountingPeriod`,
  `ClaimNotification`, `AdditionalInformationForm`, `ClaimVersion`, linked by `supersedes`
- Project: `RDProject`, `Programme`, and the AIF statements as nodes (`Baseline`, `AdvanceSought`,
  `TechnologicalUncertainty`, `SystematicWork`, `FieldOfScienceTechnology`, mapped to FORD)
- Costs: `QualifyingExpenditure` subclasses per CTA 2009 (staffing, EPW, contracted-out/subcontracted, consumables,
  software, data licences, cloud computing, clinical volunteers), with the date rules on each; `StaffAllocation`
  (role, salary, R&D %)
- Knowledge: `Concept` (Wikipedia, as `skos:Concept`) with a technology area and FORD field; `SimilarityLink` (score
  and method)
- Findings: `Finding` → `RiskIndicator` (rule id, challenge, severity, `legalBasis`, `evidence`)

## The ten queries and views (use cases)

| # | Use case | Question for the caseworker | Main signals | Challenge |
|---|---|---|---|---|
| Q1 | **Triage worklist** | Which returns should I open first, and why? | All findings, weighted by severity and value at stake | all |
| Q2 | **Connected parties** | Who else is behind this claim? | Shared directors, addresses, agents, staff, codes and identifiers; a network view | double counting |
| Q3 | **Same work claimed twice** | Is this R&D also claimed by another company? | Cross-company project similarity (embeddings, shared concepts, shared codes); subcontracted or contracted-out links; staff claimed at more than 100% across claims | double counting |
| Q4 | **Is it R&D?** | Does each project meet the DSIT and Frascati tests? | The stated field against the concepts actually used, a non-S&T (business, arts, social) share, uncertainty wording, competent professional, systematic work | not R&D |
| Q5 | **Is the advance original?** | Has this advance been claimed before, or is it established? | Earlier claims seeking the same advance (embedding nearest neighbours), common and generic concepts, a baseline that matches another company's | un-original |
| Q6 | **Cost eligibility** | Are the costs allowed for this period and type? | Cloud and data before April 2023, overseas costs after April 2024, capital, dividends, production and sold items named in the text, staff table recomputation, costs mentioned in the text but £0 claimed | inflated costs |
| Q7 | **Cost benchmarking** | Are the costs out of line with peers? | Cost mix and cost per R&D head against sector and size peers (robust z-scores) | inflated costs |
| Q8 | **Scheme and procedure** | Is it the right scheme, filed on time? | R&D intensity against the 30% ERIS threshold, scheme for the period, claim notification, recomputed benefit | scheme/procedure |
| Q9 | **History: amendments and earlier years** | What changed between versions or years, and is it explained? | Figure changes against text changes; evergreen projects with an unchanged baseline; acquisition overlap | inflated costs, un-original |
| Q10 | **Agent portfolio** | Is the agent's portfolio templated or high-risk? | House-style similarity, process signals (contingent fee, agent change, near the deadline, repayment account change) | boilerplate |

## Phases and status

| # | Phase | Who | Status |
|---|---|---|---|
| 0 | Survey the repo and write this plan | me | done |
| 1 | Legal and standards research → `docs/kg/legal-basis.md` | research subagent | done; citations corrected in the rules and ontology |
| 2 | Ontology `rdtax.ttl`, `ford.ttl` (Frascati FORD + area mapping) | me | done (README pending) |
| 3 | `extract_packs.py` (parties from 71 packs), `assess_aif.py` (machine reading, 259 claims), `build.py` | me | done |
| 4 | 36 rules (SPARQL INSERT) + derivation D01; calibrated; ten queries (`kg/queries`) | me | done |
| 5 | `evaluate.py` → `docs/findings/kg-evaluation.md` | me | done (rerun after each build) |
| 6 | Caseworker UI: `kg/export.py`, `caseworker/templates`, `kg/serve.py` | me | done (first version) |
| 7 | Presentation `presentation/index.html` (18 slides, live screenshots via `make_screenshots.py`) | subagent, then my review | done |
| 8 | End-to-end tests `tests/test_e2e.py` (14 tests, ~4 s) | me | done |
| 9 | UX review (`docs/kg/ux-review.md`, 17 issues) and fixes | subagent, then me | done: all P1, most P2, P3 14 and 17 |

## Validation targets

- **Holt cluster (C08–C10):** Q2 links all three. Q3 flags the shared project and staff over 100%.
- **C05 and C06:** Q8 flags the late or missing claim notification.
- **C07:** Q8 flags the R&D intensity as near the threshold or inconsistent.
- **C04–C06:** Q10 shows the shared agent boilerplate.
- **Cohort 2:** the aggressive resubmission types show in Q9 (figure changes without a textual reason), and the
  ineligible cost plants in Q6.
- **Large cohort:** the evergreen and acquisition double-count plants show in Q9 and Q3.
- `evaluate.py` reports precision and recall honestly, including misses.

## Decisions taken (defaults; revisit if wanted)

- **Pyoxigraph, not Neo4j or Memgraph.** There is no service to keep running, and SPARQL is a standard.
- **GOV.UK look without the protected identity.** This is a prototype on synthetic data. It is not published as a
  claude.ai artifact because it is styled like a government service; it is kept as local files.
- **Large-cohort Wikipedia concepts.** Not linked in the first pass; embeddings cover cross-year comparison.

## Log

- 2026-12-01: plan written. Data surveyed. The large cohort has 88 `aif.json` files (STATUS.md was out of date):
  9 companies with data, Veltrane none.
- 2026-12-01: rules calibrated on the first build. Name-only person matches were mostly writer name reuse
  ("Priya Venkataraman" in 7 unrelated packs), so person matches now need a corroborating company link
  (D01: address, bank, owner, supplier, employer, references, corporate event). Ofcom drama-range phones dropped.
  Embedding similarity alone does not separate Holt (0.80-0.83) from same-topic edtech claims (0.84), so R07 needs
  overlapping periods plus a company link. Evergreen threshold set from data (baseline 3-gram overlap 0.14-0.20 for
  planted vs <0.08 otherwise). First evaluation: 149/169 planted issues found.
- Known misses, kept honest: planted staff arithmetic errors are not visible (the staff table was generated to
  match the stated figure); methodology drift in CIN-2019 is hidden by headcount growth; C07's intensity gaming is
  only in the pack's prose. The generator allowed cloud costs in large-company periods beginning before 1 April 2023
  (by expenditure date); R16 flags them, which is right in law (s.1125(1)(aa)-(ab) is by period start).
- 2026-12-01: UI built. Q02 (network) took 18 s per case because property-path alternations ran with both ends
  unbound; rewritten with a subquery and VALUES predicates (0.08 s). Identifiers with the same neighbours collapse
  into one node. Findings are grouped by rule. Evaluation now: triage ROC-AUC 0.89, top-20% precision 0.94,
  151/169 planted issues found. Tests: 14 passing. The generated site (38 MB) is gitignored; rebuild with export.py.
- 2026-12-01: UX review fixes:
  - **Case page:** a validity banner (late or missing notification) shown first; challenges ordered by severity;
    "What to ask for" from a new `@ask` on every rule, plus a draft information request; expenditure in question.
  - **Wording:** Q4 tags read "No concern found" or "Concern", not "Met"; plain scheme labels and UK dates;
    benchmark ratios formatted as ratios.
  - **Cost table:** supplier rows split from cost lines, with a reconciliation total.
  - **Accessibility:** heading order, captions and link context fixed.
  - **Worklist:** a relief column, sorting, and links to amended and related returns.
  - **Legal citations corrected:** the project is DSIT para 19; dividends are an inference from s.1123(2) "earnings";
    ss.1127-1132A; the legacy 40% intensity test applies to periods ending on or after 1 April 2023, with the
    s.1044(2A)(b) grace; R25 now respects the three-year exemption.
  - **False positives:** shared VAT/PAYE numbers (reused in the test data) need corroboration and no longer link
    companies on their own. R22 shows only where intensity matters.
  - **Re-scoped rules:** R36 is now a severity-1 question. Shared passages are split into R32 (different agents,
    note, with sample passages shown) and R37 (same agent, medium). R34 sits under "Who is entitled to claim".
  - **Result:** ROC-AUC 0.90; precision in the top fifth 0.88 overall and 0.97 for the AIF cohorts; 151/169 found.
    The clean C01 ranks below the median.
