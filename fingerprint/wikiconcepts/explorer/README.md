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

## Known limits

- Linking errors show up as concepts (e.g. "capacitive" → Capacitor, "handover" → Handover of Hong Kong). Linking
  precision is about 0.70 on the held-out sample (`../ROUND2_NOTES.md`). The spread outliers and the text view,
  which shows every link in context, are the way to spot them.
- No ground truth (labels, grades, `supersedes`) is in the page: it shows only what an assessor would have.
