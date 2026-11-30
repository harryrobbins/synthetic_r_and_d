# Claim concept map

**Organiser-only.** An interactive 3-D map of the Wikipedia concepts the R&D claims name, plus the articles linked
to them one or two steps out, with every claim placed among its concepts. Built for an assessor: where does a
claim (or one project or AIF field of it) sit technologically, what is it about, which claims are like it, and
how two claims differ.

## Run it

```bash
uv run fingerprint/wikiconcepts/explore.py serve                        # http://127.0.0.1:8767/
uv run fingerprint/wikiconcepts/explore.py serve --host 100.83.50.97    # on ms, over Tailscale only
```

It is a static page (`index.html`, `app.js`, `style.css`, `vendor/three.js`, `data/*.json`), so any static
server works. The data files are committed; no server-side code runs.

## Rebuild the data

```bash
uv run fingerprint/wikiconcepts/graph.py all          # about 6 minutes; needs enwiki.duckdb and aliases.sqlite
uv run fingerprint/wikiconcepts/explore.py build      # about 1 minute; --relayout refits the 3-D layouts
```

`graph.py` writes to `~/data/wikipedia/20261101/claimgraph/` (not in git). Its embeddings use
`cache/graph_embeddings.sqlite`, kept apart from `link.py`'s cache so `results.md`'s token totals stay put.
With the caches warm, a rebuild makes no API calls and writes byte-identical `data/*.json`.

## What is in the graph (built 2026-11-30)

| | articles | how chosen |
|---|---|---|
| Named | 1,408 | every article a claim links to in `concepts.jsonl` (18 of them flagged generic) |
| +1 step | 12,000 | linked to or from at least 2 named articles; ranked by summed link strength (1 + mutual) / sqrt(deg_u · deg_v), whole-Wikipedia degree, so hubs count little |
| +2 steps | 8,000 | the same around named + step 1, at least 3 links |

Lists, glossaries, indexes, disambiguation and date pages, and people, places, works, identifiers and
journals are never added as context. 1,276,996 links among the 21,408 articles; 21,391 are in one component.

- **Areas** (colour): 8 technology areas and one grey class for business, law and society
  (`../areas.yaml`). Each of 160 meaning clusters (UMAP + HDBSCAN on the embeddings) is assigned an area by the
  proxy's `fast` model from its label and top titles.
- **Layouts**: *Meaning*, a 3-D UMAP of `text-embedding-3-small` vectors of "title: short description";
  *Links*, a 3-D UMAP of a spectral embedding of the link graph. Only each article's six strongest links are
  drawn, and the overview hides the longer half of those.

## What is computed per claim, project and AIF field

- **Concepts it names**, weighted by mentions × IDF over the 171 claims (generic ones at a fifth).
- **Position**: the weighted mean of its concepts' vectors, placed with the fitted UMAP's `transform`.
- **Technology areas**: share of concept weight per area.
- **Closest articles to its text**: cosine between the text's embedding and every article's.
- **Nearby concepts it doesn't name**: the 300 articles a personalised PageRank from its concepts reaches most,
  re-ranked by closeness in meaning to its concepts, top 15.
- **Spread**: weighted mean cosine distance of its concepts from their centre; the furthest concepts are listed
  as possible wrong links or unrelated work.
- **Similar claims**: cosine of the claims' text embeddings (mean of their field embeddings), corpus-centred with
  the top principal component removed, the best variant in `fingerprint/embeddings`. Concept overlap (IDF-weighted
  cosine) and shared concepts are shown beside it. Checked against `ground_truth.csv`: for 79 of the 80
  resubmissions the most similar claim is the original or another version of it; the miss is N059 → N009, the
  rewording every text method misses.

Scores are computed in the full embedding or graph space, never from distances on the map.

## For the assessor (UX review, 2026-11-30)

A review in the role of an HMRC R&D compliance caseworker led to these additions:

- **Copy case note**: a plain-text summary of the current view: facts, area shares, the stated field against the
  work described, the main and outlying concepts, the most similar claims and how their companies relate, the
  assessor's own notes (kept in the browser's localStorage), a link back, and the linking-precision caveat.
  **Copy link** copies the URL of the current view, and pasting a link into the same tab opens it.
- **Similar claims**: plain-English bands from the corpus percentiles (p99, almost the same text; p95, substantial
  shared wording). Each similar claim is labelled same company, similar company name, or different company.
  Versions that are identical apart from the claim id are shown as one card. **Compare** shows the two texts side
  by side, field by field. It highlights sentences that appear in both (word-trigram Jaccard ≥ 0.5) and reports
  the share of claim A's sentences that are shared.
- **Where it sits**:
  - Area shares for the Advance sought and Uncertainties fields alone.
  - The grey (outside S&T) concepts behind the warning.
  - The stated field of S&T compared with the other four fields. It warns only when the stated field's main area
    makes up under 15% of the work described, so one concept in the wrong area doesn't trigger it.
  - "How focused" as a rank among the claims.
  - The concepts that don't fit, each with the sentence it comes from.
- **Claim list**: shows the active sort's value per claim, and badges (≈ id) for claims that are very close to
  another claim. New sorts: *most like another claim* and *most like another company's claim*.
- Fixed:
  - The claim's lines are drawn from its ring. They used to start from the previous marker position.
  - Labels for two compared claims at the same spot are merged into one.
  - Forced labels are kept on screen.
  - At laptop widths the toolbar wraps.
  - In the light theme, the "claims naming it" colours now run from light to dark.

## Known limits

- Linking errors show up as concepts (e.g. "capacitive" → Capacitor, "handover" → Handover of Hong Kong). Linking
  precision is about 0.70 on the held-out sample (`../ROUND2_NOTES.md`). The spread outliers and the text view,
  which shows every link in context, are the way to spot them.
- No ground truth (labels, grades, `supersedes`) is in the page: it shows only what an assessor would have.
- Some context articles are people. The context filter misses descriptions like "German computer scientist":
  about 290 of the 20,000 context articles. A few concepts are in the wrong area because of their meaning
  cluster; for example, Triage falls in "Reliability and maintenance" (Mechanical). Both would need a `graph.py`
  rerun to fix.
