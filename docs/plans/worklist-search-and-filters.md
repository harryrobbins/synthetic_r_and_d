# Plan: advanced search and better filtering for the worklist

Status: plan, not started (2026-12-01). Builds on the caseworker site (`kg/export.py`, `caseworker/templates/worklist.html`,
`caseworker/static/app.js`) and the concept data (`kg/concept_view.py`, `fingerprint/wikiconcepts/explorer/data/`).

## Goal

A caseworker can narrow 259 returns (and, later, thousands) to the ones that matter for a question in a few
seconds, say what they are looking for in their own words, and get back to the same view tomorrow. Every filter
and every search result explains itself: why a return matched, linked to the evidence.

## What exists

| | Today |
|---|---|
| Text box | Substring of claim id, company or agent (`data-text` on each row) |
| Filters | One challenge, highest severity, population (SME / large) |
| Sort | Qualifying expenditure, relief, score |
| Data | `site/data/worklist.json` (14 fields per return); everything else is only in the case pages and the graph |
| Phone | Table scrolls sideways; no card layout |

Gaps a caseworker hits: no filter by rule, scheme, sector, SIC code, agent (except by typing), technology area,
period, size of claim or amendment; one challenge at a time; no search inside the return's text or findings; no
way to save or share a view; no way to say "returns like this one".

## Design

### 1. Filter panel (facets)

A GOV.UK "filter a list" pattern: a left column (a drawer on phones) of facets, each showing how many returns
match with the other filters applied, and a summary of active filters as removable tags above the list.

| Facet | Type | Source in the graph |
|---|---|---|
| Challenge | multi-select, any/all toggle | `rdt:addresses` of fired rules |
| Rule | multi-select, grouped by challenge | `rdt:rule/rdt:ruleId` |
| Highest severity | radio | `rdt:severity` |
| Scheme | multi-select | `rdt:scheme` (labels from `SCHEME_LABEL`) |
| Population, size band | multi-select | cohort, `rdt:sizeBand` |
| Sector, SIC section, SIC code | tree (section > division > code) | `rdt:registeredActivity` + ONS hierarchy |
| Fit with registered activity | radio: good / typical / loose / poor | `rdt:IndustryFit` |
| Technology area | multi-select with share threshold (e.g. AI and data ≥ 30%) | concept area mix |
| Agent | searchable multi-select | `rdt:preparedBy` |
| Accounting period end | date range | `rdt:periodEnd` |
| Qualifying expenditure, relief claimed, value in question | range sliders (log scale) | figures + `rdt:valueAtStake` |
| R&D intensity (ERIS) | range | Q08 figures |
| Version | first claim / amended / amends another | `rdt:supersedes` |
| Connected to another return | yes / no, and "in the same group as …" | D01 `rdt:linkedCompany`, R01–R07 |
| Has claim pack | yes / no | packs |
| Case status (mine) | not started / in progress / closed | browser storage (see 5) |

Counts update as filters change. A facet with nothing to offer is collapsed, not hidden. Everything is computed
in the browser from a build-time index (see Architecture), so it works on the static site and on a phone.

### 2. Search box with operators

One box, plain words by default, with optional field operators shown as suggestions while typing:

- plain words: id, company, agent, project names, findings' messages, the AIF text (ranked, with snippets);
- `company:holt`, `agent:"quorlane"`, `rule:R14`, `sic:62012`, `sic:62*`, `area:"AI and data"`, `fy:2022`,
  `qe:>500000`, `score:>=10`, `has:pack`, `is:amended`;
- `concept:` with a **sense picker**: typing `concept:transformer` lists the Wikipedia senses found in the corpus
  (Transformer (deep learning model), Transformer (electrical)) with counts, from `disambig.json`. This is the
  disambiguation work turned into a search feature: matching by concept, not by word, so a search for the ML
  sense never returns a power-electronics claim.
- quoted phrases match exactly; `-word` excludes.

Results show *why* each return matched: the matching field and a highlighted snippet, linked with `#q=` to the
passage on the case page (the evidence-link mechanism that already exists).

### 3. "Like this" (semantic) search

- From a case page: "Find returns like this one" opens the worklist sorted by similarity to it (claim
  embeddings and concept cosine already computed in `claims.json`), with the reason (shared concepts, score
  band).
- Free text: "cloud-based site diary for groundworks" is embedded on the server (`/api/embed`, same model as
  the corpus, cached) and ranked against project embeddings. Works only when `serve.py` is running; the static
  site hides it.

### 4. The list itself

- Column chooser (score, relief, QE, value in question, scheme, SIC fit, agent, period, top reasons); default as now.
- Group by: none / agent / company group / SIC section / challenge.
- Linked returns shown as a nested row ("Holt group: C08, C09, C10").
- Pagination at 50 with "show all"; sort by any column.
- Phones: a card per return instead of a table row (id, company, score tag, top two reasons).
- Export the filtered list as CSV, with the active filters in the first line.

### 5. Saved views

- All filter and search state lives in the URL query string, so any view can be bookmarked or sent.
- "Save this view" stores a name + URL in localStorage; a "Saved views" list sits above the facets.
- Starter views shipped with the site: "Validity first" (R23–R25), "Possible double counting", "Large claims
  with a poor SIC fit", "Amended claims that raise costs", "Agent portfolios with templated text".
- Case status (not started / in progress / closed) and notes stay in localStorage, as case notes do now, and
  become filters. No server-side state in this prototype.

### 6. Show the query

As elsewhere in the site, a "How this list was made" box shows the SPARQL equivalent of the current filters
(generated from the filter state) with a link that runs it in the query console. Filtering is done from the
index for speed, but the SPARQL is the definition, and a test checks the two agree.

## Architecture

- `kg/export.py` writes `site/data/search_index.json`: one record per return with every facet value, the text
  fields (project names, AIF text, finding messages, trade description), concept ids with sense labels, and
  precomputed numbers. About 3–4 MB raw, under 1 MB gzipped (`serve.py` already gzips JSON).
- Full-text: MiniSearch (MIT, ~25 kB, vendored like GOV.UK Frontend; no CDN) with field boosts and prefix/fuzzy
  matching; the index is built in the browser from the JSON on first load (~100 ms for 259 returns) or, at scale,
  prebuilt at export.
- Facet counts: plain JS over the records (bitsets if the corpus grows past ~10k).
- `caseworker/static/search.js` (new) for the worklist; `app.js` keeps the case page.
- `serve.py`: `GET /api/embed?q=` (read-only, cached in sqlite, rate-limited) for semantic search.
- No change to the graph or rules.

## Accessibility and GOV.UK patterns

Filter a list pattern, checkboxes with counts in the label, "Apply filters" button kept for no-JS and screen
readers (live-region count otherwise), removable filter tags as buttons with visually hidden "Remove filter …".

## Tests (light, end to end)

- Every facet value in the index matches the graph (sample of returns against SPARQL).
- The generated SPARQL for five starter views returns the same returns as the in-browser filter.
- `concept:` with a chosen sense returns no return that only uses the word in another sense (use "pruning",
  "leakage" from `disambig.json`).
- A saved view URL round-trips: open it, same filters and same rows.
- Phone width: no horizontal scroll; the facet drawer opens and filters apply.

## Phases

| # | Step | Size |
|---|---|---|
| 1 | Search index at export; MiniSearch vendored; search box with snippets and `#q=` links | 1 day |
| 2 | Facet panel with counts, active-filter tags, URL state | 1.5 days |
| 3 | Operators and the concept sense picker | 1 day |
| 4 | List: columns, grouping, pagination, phone cards, CSV | 1 day |
| 5 | Saved and starter views, case status | 0.5 day |
| 6 | "Like this" search (case page link; free text via `/api/embed`) | 1 day |
| 7 | "How this list was made" SPARQL, tests, UX review at phone and desktop | 1 day |

About a week in all; phases 1–2 alone already change the experience.

## Decisions (2026-12-01)

1. Static: the index and filters run in the browser; semantic search is optional and appears only when
   `serve.py` is running (`/api/embed`).
2. Case status and saved views stay in the browser (localStorage).
3. Build this first: the agent's search tools reuse `search_index.json`.

## Decisions needed (answered above)

1. Keep everything static (index in the browser), with semantic search only when `serve.py` runs, as proposed?
2. Case status in the browser only, or worth a small server-side store (sqlite) so it is shared across devices?
