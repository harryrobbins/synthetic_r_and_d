# Plan: advanced search and better filtering for the worklist

Status: built, phases 1-7 (2026-12-01); see "Log" and "Search index schema" at the end. Builds on the caseworker site (`kg/export.py`, `caseworker/templates/worklist.html`,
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

## Search index schema (`site/data/search_index.json`)

Written by `kg/export.py` through `kg/search_index.py`. Everything comes from the graph (SPARQL over `kg/out/store`)
or the concept explorer's data (`fingerprint/wikiconcepts/explorer/data/`); no ground truth is read. The projects'
text is in a second file, `search_text.json`, so the page loads fast on a phone (1.2 MB raw / 0.3 MB gzipped for
the index, 9 MB / 2.5 MB for the text, fetched on the first word search). Both also exist as `.js`
(`window.SEARCH_INDEX`, `window.SEARCH_TEXT`) for a site opened from disk.

```text
{
  "schema": "rdcase-search-index/1", "built": ISO time, "n": 259, "text_file": "search_text.json",
  "labels": {                       # display names for coded values
    "challenges": {key: label},     # DoubleCounting, NotRD, ... (export.CHALLENGES order)
    "schemes": {code: label}, "severity": {"0".."3": label}, "fit": {band: label}, "size": {band: label},
    "version": {"original"|"amended"|"amendment"|"amendment-up": label}, "cohort": {"sme"|"large": label},
    "areas": [9 technology area names; index = position in each return's "areas"],
    "fields": {aif_field_key: label}},
  "fit_bands": {"good_max": 10, "typical_max": 11, "loose_below": 218},  # on rdt:registeredCodeRank
  "link_rules": ["R01", "R03".."R07"],  # rules whose rdt:relatedClaim makes two returns "linked"
  "rules": {rid: {"title", "challenge", "severity"}},
  "concepts": {wikipedia_page_id: [title, area_index (-1 if none)]},   # those the returns mention
  "senses": {word: [page_id, ...]},  # words with several meanings in the corpus (disambig.json), for concept:
  "groups": {"G1": {"label": "Holt group", "members": [cid, ...]}},  # connected components of linked returns
  "starter_views": [{"id", "name", "description", "query": URL query string for index.html}],
  "returns": [{
    "cid", "company", "agent" (label of rdt:preparedBy or null),
    "start", "end" (period, ISO dates), "fy" (year the period ends),
    "scheme" (rdt:schemeCode), "cohort" ("sme"|"large"), "size" (rdt:sizeBand or null),
    "sector", "sic", "sic_title", "sic_section", "sic_division" (registered activity; null if none),
    "fit" (good|typical|loose|poor|null), "fit_rank" (rdt:registeredCodeRank of 731 codes),
    "qe", "benefit", "value_in_question" (sum of distinct rdt:valueAtStake, capped at qe; null if none),
    "eris_intensity" (rdt:rdIntensity as stated, 0-1, or null),
    "score", "high", "medium", "note" (findings by severity), "max_severity" (0-3),
    "challenges": [key], "rules": [rid], "reasons": [top three rids],
    "version": ["original"] or some of ["amendment", "amendment-up", "amended"],
    "amends" (cid this one supersedes), "qe_change" (rdt:qeChangePct), "amended_by": [cid],
    "linked": [cid], "group": "G1"|null, "pack": bool (has a long-form claim pack),
    "areas": [share of the return's concepts per technology area, aligned with labels.areas],
    "concepts": [wikipedia_page_id]  (every rdt:mentions in the return's AIF statements),
    "projects": [{"index", "name", "code", "spend"}],   # text in search_text.json
    "findings": [{"rule", "severity", "message", "anchor"}],  # case/<cid>.html#<anchor> shows it
    "trade": the company's own description of its trade (quote from the claim pack) or null,
    "like": [{"cid", "text" (wording similarity), "concepts" (concept cosine), "shared": [page_id]}]  # claims.json similar
  }]
}
search_text.json: {"schema": "rdcase-search-text/1", "fields": {key: label},
                   "returns": {cid: [{"index": project index, "fields": {aif_field_key: text}}]}}
```

Links into a case page: `case/<cid>.html#<anchor>` for a finding, `#q=<exact text>` for a passage (highlighted),
`#project-<index>` for a project. Vectors for `/api/embed_search` are in `search_vectors.bin` (float16, rows =
projects then claims, 512 dims, unit length) with `search_vectors.json` naming the rows.

## How it works (as built)

- `kg/search_index.py` builds the index at export (2 s); `caseworker/static/search.js` does the rest in the browser;
  MiniSearch 7.2.0 is vendored in `caseworker/static/vendor/minisearch/` (UMD build and MIT licence from the npm tarball).
- URL parameters: `q` (search box), `ch` + `chm=all`, `rule`, `sev`, `scheme`, `pop`, `size`, `sec`, `sic`, `fit`, `area`
  + `areamin`, `agent`, `pe_from`/`pe_to`, `qe_min`/`qe_max`, `ben_min`/`ben_max`, `vq_min`/`vq_max`, `eris_min`/`eris_max`
  (percent), `ver`, `conn`, `pack`, `status`, `sort`, `group`, `cols`, `page`, `all`, `like` (cid), `sem` (free text).
  Lists are comma-separated. The old `?challenge=` still works.
- Search operators: `cid:`, `company:`, `agent:`, `rule:` (comma list), `challenge:`, `sev:`, `sic:` (`62*`), `fit:`,
  `area:`, `concept:`, `fy:`, `qe:`/`relief:`/`vq:`/`score:` (`>`, `>=`, `<`, `<=`, `a..b`, `500k`, `1.5m`),
  `has:pack`, `is:amended|amendment|amendment-up|original|linked`, `status:`, `group:<cid>`; `-` negates any of them.
  A bare claim id opens that return's row.
- `concept:<word>`: if the word has several meanings (`senses`), the page asks which one, with counts; the choice is
  written back as `concept:"<article title>"`, which matches only returns whose text was linked to that article.
- Facet counts are "with the other filters applied" (each facet ignores its own selection).
- "How this list was made" writes SPARQL from the same state: every facet and operator that is in the graph is a
  `FILTER(EXISTS {...})`; word search, technology areas, case status, "like this" and meaning search are listed as
  comments ("applied in the browser only"). A test runs it for the five starter views and nine other mixes.
- Semantic search: `kg/search_api.py` registers `GET /api/embed_search?q=&k=` with `serve.py`; the page asks
  `/api/status` and shows "Describe the work in your own words" only when the route is there. The query is embedded
  with `openai/text-embedding-3-small` (LiteLLM proxy), cached in `kg/cache/embeddings.sqlite` with build.py's key,
  rate-limited (20 new queries a minute), and ranked against project vectors (best project per return).
  No numpy, because serve.py's environment has only pyoxigraph.

## Log

- 2026-12-01. Built phases 1-7 in one pass.
  - **Index and search.** `kg/search_index.py` writes the index, the text and the vectors at export. This adds about
    2 s to the export, and every one of the 5,739 field vectors came from the build cache. MiniSearch 7.2.0 is
    vendored; its sha512 was checked against the npm registry. `search.js` provides:
    - the search box, with snippets that link to the passage (`#q=`) or to the finding's anchor;
    - 19 facets with counts, removable filter tags and URL state;
    - operators, with suggestions while typing, and the `concept:` sense picker;
    - column chooser, group by, pagination at 50 with "Show all", phone cards and CSV export;
    - saved views and five starter views;
    - case status on the case page, which the worklist can filter by;
    - "Find returns like this one", which uses the `similar` list in claims.json;
    - meaning search through `/api/embed_search`;
    - "How this list was made".
  - **Why the text is a second file.** A single index was 10 MB, or 3 MB gzipped, so the project text moved into
    `search_text.json`. Wide screens fetch it straight away. Phones fetch it only on their first word search.
  - **Known limits.**
    - Range facets are From/To boxes, not log sliders. They are easier to use on a phone and with a screen reader.
    - "Technology area" and "My case status" are not in the graph, so the SPARQL lists them as browser-only
      comments.
    - The plan named `/api/embed`; the route is `/api/embed_search`.
  - **Tests.** Nine new end-to-end tests in `tests/test_e2e.py`:
    - index against the graph;
    - SPARQL against the browser for the five starter views and nine other mixes;
    - the senses of "pruning" and "leakage";
    - saved view round-trip;
    - snippet link highlighting the passage;
    - "like this";
    - phone layout and drawer;
    - case status;
    - the embedding search, run only against a cached query.

    `test_browser_smoke` now ticks the Challenge facet where it used to pick from the old select. Its link click is
    now scoped to the table, because the filter tag also contains the text "C09".
