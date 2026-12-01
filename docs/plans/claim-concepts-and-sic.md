# Plan: exploring a claim through concepts, and the company's SIC code against the claim

Status: in progress (2026-12-01). Builds on `docs/plans/tax-knowledge-graph.md` (caseworker UI) and
`fingerprint/wikiconcepts/explorer/` (3-D concept map).

## Goal

From a case page a caseworker can:

1. see what the claim is about as Wikipedia concepts (a small concept map and the claim's own text with each
   linked term explained), without any change to the company's text;
2. zoom out from that to the full interactive map of Wikipedia concepts in embedding space, with the claim, its
   company's registered SIC code and the best-fitting SIC codes placed on it;
3. compare the company's registered activity (SIC code, and its own description of its trade) with the work
   claimed. Legal hook: relevant R&D must be related to the company's trade, or a trade to be derived from it
   (CTA 2009 s1042; CTA 2010 s1042: includes R&D that may lead to or facilitate an extension of the trade). A
   mismatch is a question for the caseworker, never a finding on its own: SIC codes are self-declared and often
   out of date, and a company may legitimately research outside its main activity.
4. see why disambiguation matters: the same word meaning different things in different claims (and in SIC
   descriptions), and different wording meaning the same thing.

## Data

| Source | What | Where |
|---|---|---|
| ONS UK SIC 2007 (OGL v3) | 731 Companies House codes, hierarchy, includes/excludes notes, 15,958 index entries | `data/sic/` (subagent, done) |
| Wikidata (CC0) | NACE Rev. 2 / ISIC Rev. 4 items with enwiki articles, direct or one hop | `data/sic/wikidata_nace.json` (done) |
| Linker on large cohort | 88 large-company returns, 880 projects | `fingerprint/wikiconcepts/concepts_large.jsonl` (done) |
| Linker on SIC texts | title + includes + index entries per code (excludes left out: they name other codes' work) | `concepts_sic.jsonl` (needs API) |
| Company's trade, quoted from packs | 71 packs; cohort 1 (C01-C11) has no SIC code, so this is its only statement of activity | `kg/data/trade/` (needs API) |

Wikidata coverage measured 2026-12-01: 29 of 1,013 NACE items have an English article; one hop (products made,
subclass of, has part, industry …) reaches 287 NACE codes; 554 of 731 SIC codes reach some article through their
class, group or division, only 158 at their own class. The linker and embeddings cover all 731.

## Measures (computed in full embedding / graph space, never from map distances)

Per claim against every SIC code:
- **text fit**: cosine of the claim's text embedding (mean of its fields) with the SIC text embedding
  (title + includes + index entries), corpus-centred; rank of the registered code among the 731;
- **concept fit**: IDF-weighted concept-vector cosine; shared concepts listed (the explainable part);
- **area mix**: technology-area shares of the claim against those of the SIC code;
- **best-fitting codes**: top 5 by text fit, with shared concepts.
- **word fit vs concept fit** (the disambiguation demo): words the claim shares with the SIC text whose linked
  senses differ ("same word, different meaning"), and concepts shared under different wording.

## Steps

| # | Step | Status |
|---|---|---|
| 1 | SIC download (subagent) | done |
| 2 | Wikidata anchors | done |
| 3 | Link large cohort | done |
| 4 | Trade descriptions from packs (`kg/extract_trade.py`) | done: 69 of 71 (L002v3, L011 fail on truncated JSON; both have SIC codes) |
| 5 | Link SIC and trade texts (`link_more.py sic|trade`) | done: 731 codes, ~11k links |
| 6 | Rebuild concept graph (`graph.py all`, `explore.py build --relayout`) | done: 28,982 articles (8,982 named), 3.1M links |
| 7 | Explorer (`app.js`): all 259 returns, SIC diamonds (toggle ◆), Industry tab, SIC panel, SIC search, zoom-in entry from a case (`#c=…&zoom=1&back=…`), back link | code written, untested |
| 8 | Disambiguation analysis (in `explore.py build` → `explorer/data/disambig.json`) | code written |
| 9 | KG: ontology (`rdt:IndustryCode`, `rdt:IndustryFit`, `rdt:registeredActivity`, `rdt:tradeDescription`), `build.py industry_into`, rule R38 | code written |
| 10 | Caseworker: `kg/concept_view.py`, "Concepts and trade" section (mini map, fit, ambiguous words, annotated text, zoom), `concepts.html`, explorer copied into the site | code written |
| 11 | Tests, screenshots, presentation slide | |

Run order once the API works:

```bash
python3 kg/extract_trade.py                              # trade quotes (71 packs)
uv run fingerprint/wikiconcepts/link_more.py sic         # SIC texts
uv run fingerprint/wikiconcepts/link_more.py trade       # trade texts
cp -a ~/data/wikipedia/20261101/claimgraph ~/data/wikipedia/20261101/claimgraph.bak-20261201
uv run fingerprint/wikiconcepts/graph.py all             # graph with the new core
uv run fingerprint/wikiconcepts/explore.py build --relayout
uv run kg/build.py && uv run kg/evaluate.py && uv run kg/export.py
```

## Evidence links (user request, 2026-12-01: "wherever a claim is made link it to the evidence")

- `kg/evidence.py`: every finding lists the facts behind it, each linked to where it can be checked: the quoted
  passage in the return's text (`#q=` highlights it), the passage in the claim pack as submitted
  (`case/<id>-pack.html`, new), the table it comes from, or the other return's project. 609 of 609 finding groups
  have evidence; all 313 quote links find their passage (test `test_every_finding_links_to_evidence`).
- Legal citations on every page link to legislation.gov.uk, the CIRD manual, the DSIT Guidelines or Frascati.
- Concept and SIC statements link to the explorer view or the data file they come from; Wikidata figures link to
  the query that produces them.
- Phone layout fixed (390 px): no page scrolls sideways; wide tables scroll in place. Site served on the tailnet:
  `uv run kg/serve.py --host 100.83.50.97` → http://100.83.50.97:8768/

## Log

- 2026-12-01: proxy key hit its $10 budget during trade extraction (HTTP 422 budget_exceeded). Large-cohort
  linking finished before that. The user asked for the budget to be raised to $15; doing it needs the proxy's
  admin key, which the session was not permitted to use, so the user runs it.
- 2026-12-01: user raised the budget to $20. Full build ran. Registered SIC code's rank for the work: median 11 of
  731, p90 218; R38 fires on 21 returns. Status-only codes (74990, 98000, 99999) excluded from "best fit" (word
  matching picked "Non-trading company" on the word "company"). Ontology page listed FORD fields once per concept
  (GROUP_CONCAT without DISTINCT): fixed, with a test that every GROUP_CONCAT is DISTINCT and the page has no repeats.
- Findings now carry a source citation (AIF project and field, or claim-pack section), provenance (what produced
  the fact), a reference id and a "trace in the graph" link that runs a query for the finding's own triples.
  Summary items link to their finding. Tests: 19 pass.
- Explorer data served gzipped by serve.py (claims.json 14.3 MB -> 4.2 MB).
