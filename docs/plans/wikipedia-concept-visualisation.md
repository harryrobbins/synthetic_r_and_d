# Plan: visualising claims in the Wikipedia concept graph

**Organiser-only.** Status: draft, awaiting go-ahead (see "Decisions needed"). Depends on the output of
`docs/plans/wikipedia-concept-linking.md` (`fingerprint/wikiconcepts/concepts.jsonl`), which is being built.

## Goal

Show where each claim sits in Wikipedia: which concepts it mentions, where those concepts lie in the link graph
and in meaning space, where the claim's centre is, how spread out it is, and how two claims (an original and its
resubmission, or the three Holt companies) overlap. The same numbers that drive the pictures are also tested as
features, so the work is not only decorative.

## What already exists to build on

`/var/web/excelcion/company-names` has a working Wikipedia graph explorer (`tools/wikiwalk_viz.py`,
`research/wikiwalk/explorer/`). The parts worth reusing:

| Piece | What it does | Reuse |
|---|---|---|
| `~/data/enwiki-20261101/` | Dumps including `pagelinks` and `linktarget`, plus a 5 GB `enwiki.duckdb` staging database | Read in place for link data; nothing to download |
| `wikiwalk.py build` | Induced link graph over a chosen set of pages, in DuckDB | Same approach, seeded from claim concepts |
| `wikiwalk_label.py structure` | PageRank, Leiden communities, spectral structural embedding (igraph, leidenalg, scipy) | Same code path |
| `wikiwalk_viz.py build` | Display backbone (each page's strongest links), two 3-D UMAP layouts: "links" and "meaning" | Same; its notes record that force layouts gave a featureless ball on a graph this dense |
| `wikiwalk_viz.py serve` | FastAPI read-only API: neighbours, shortest paths | Same, plus claim endpoints |
| `explorer/` (three.js, vendored) | 3-D WebGL view of 32k pages plus 200k overlay points, works from static JSON | Start from this front end, strip the naming-specific parts |

That explorer handles 32,119 pages and 2.44M links in memory with DuckDB behind it and no graph database.

## Graph database: not needed for this

Recommendation: stay with DuckDB and igraph. Our graph is the concepts found in 111 claims plus some context,
tens of thousands of nodes at most. PageRank, communities, shortest paths and personalised PageRank on that size
take seconds in memory. Memgraph would add a Docker service that has to stay running, for no gain here.

It becomes worth it in one case: interactive multi-hop queries over the whole of Wikipedia (about 7M pages and
several hundred million links), for example the shortest path between any two articles, not only those in our
subgraph. If a view needs that, try igraph on the desktop first, then Memgraph.

## The graph

- **Core nodes:** every article linked from at least one claim.
- **Context nodes:** articles that link to or from at least two core nodes, ranked by how many, capped so the
  total stays under about 30k. Without context the core is too sparse to lay out or to find paths through.
- **Edges:** the induced `pagelinks` among those nodes, resolved through `linktarget` and redirects, with a
  mutual-link flag. Edge weight as in wikiwalk: (1 + mutual) / sqrt(deg_u × deg_v).
- **Node data:** page id, title, short description, core or context, PageRank, Leiden community, document
  frequency across claims, IDF.
- **Embeddings:** `title: short description` for every node, `text-embedding-3-small`, cached. About 30k short
  strings, a few pence.

## Centre and spread of a claim

A graph has no mean, so "centroid" needs defining. Compute all of these per claim and per project:

| Measure | Definition | Shown as |
|---|---|---|
| Meaning centroid | IDF-weighted mean of the claim's concept embeddings | A marker placed in the meaning layout by UMAP `transform` |
| Nearest article | The node whose embedding is closest to the meaning centroid | Label on the marker ("this claim is about …") |
| Graph medoid | The node minimising the IDF-weighted sum of shortest-path distances to the claim's concepts | A marker in the links layout |
| Centre of gravity | Top nodes by personalised PageRank seeded on the claim's concepts | A glow or heat over the graph; often names concepts the claim never mentions |
| Spread | IDF-weighted mean distance of concepts from the centroid (meaning), and mean pairwise path length (graph) | A halo radius, and a number |
| Outliers | Concepts far from the centroid | Flagged; candidates for wrong links, or for unrelated work bundled into a claim |

## Views

1. **Claim on the map.** The 3-D explorer with a claim picker. The claim's concepts light up, sized by mention
   count × IDF, with the centroid, medoid and spread halo. Both layouts (links and meaning). Click a concept for
   its description, the sentences that mention it, and the other claims that share it.
2. **Compare two claims.** Concepts coloured shared / only A / only B, both centroids and the distance between
   them. This is the main view for resubmissions: a reworded resubmission should sit on top of its original; a
   scope-creep one should show a new island.
3. **Corpus map.** Every claim as one point at its meaning centroid, coloured by sector, grade, agent or cohort,
   with lines joining true resubmission pairs and the Holt cluster. Shows at a glance whether related claims
   land together and whether an agent's house style pulls claims together.
4. **Text view.** A claim's text with linked mentions highlighted and coloured by how they were resolved
   (unambiguous, disambiguated, margin). Click a mention to fly to its node. Doubles as the tool for
   hand-labelling the 200-mention sample.
5. **Paths.** The smallest subgraph connecting a claim's concepts, or the shortest path between two concepts,
   to explain why two differently worded claims are close.
6. **Static report.** A self-contained HTML file with no server: 2-D meaning map of the corpus, a claim × claim
   similarity heatmap ordered by cluster, and a small-multiple of each claim's footprint. This can be opened from
   a file or attached to a write-up.

## Phases

### Phase A: graph build (half a day)

`fingerprint/wikiconcepts/graph.py build`: read `concepts.jsonl`, select core and context nodes, pull induced
links from `~/data/enwiki-20261101/enwiki.duckdb` (read-only; check its schema first, and fall back to parsing
the `pagelinks` and `linktarget` dumps if it lacks what is needed), write `graph.duckdb` outside git and
`nodes.csv` / `edges.csv.gz` for git. Then structure (PageRank, Leiden, spectral embedding) and node embeddings.

### Phase B: claim measures (half a day)

`graph.py measures`: the table above for every claim and project, written to `claim_measures.csv`, plus the
personalised PageRank vector per claim (sparse, top 200 nodes).

### Phase C: static report (half a day)

View 6. It is the cheapest useful output and checks the data before any interactive work. Follow the `dataviz`
skill for the charts.

### Phase D: explorer (two days)

Copy the wikiwalk explorer front end and `wikiwalk_viz.py` into `fingerprint/wikiconcepts/explorer/` and adapt:
remove the naming features (pairs, redirects, terms, `.com`, scores), add the claim picker, compare mode, corpus
map, centroid and halo markers, and the text panel. `build` writes static JSON so views 1–3 work without a
server; `serve` adds neighbours, paths and sentence lookups. Started only when in use, never left running.

### Phase E: do the graph measures add signal? (half a day)

- **Smoothed fingerprint:** compare claims by cosine of their personalised PageRank vectors, which credits
  related concepts as well as identical ones. Score with the existing harness and add a row to
  `fingerprint/wikiconcepts/results.md`.
- **Centroid distance** as a pair score, same harness.
- **Spread against grade:** do boilerplate or padded claims (grades D and E, and claims with ineligible work
  bundled in) have wider spread or more outliers than clean ones? Report the distributions; no claim is made
  in advance that they do.

## Cost and time

| Item | Estimate |
|---|---|
| Downloads | None; dumps are already on the laptop |
| Graph build and layouts | Minutes; UMAP in 3-D for 30k nodes took a few minutes in wikiwalk |
| Embeddings | About 30k short strings, a few pence |
| Build effort | About four days for everything; one and a half days to reach the static report |

Estimates, not measurements.

## Validation targets

- Every concept in `concepts.jsonl` appears as a core node; counts match.
- The graph is mostly one connected component (report the share of core nodes outside it).
- For the 50 resubmission pairs, the centroid of a resubmission is closer to its original's centroid than to
  any unrelated claim's in at least 90% of cases. If not, the picture will not show what view 2 promises.
- The explorer loads from static JSON in a few seconds and stays smooth while orbiting with all nodes shown.
- A rebuild from the same `concepts.jsonl` gives identical layouts (fixed seeds, cached).

## Risks

- **Thin claims have too few concepts** for a centre or spread to mean anything. Show the concept count beside
  every measure, and grey out claims below a threshold.
- **Sector islands dominate.** Claims in the same sector will sit together whatever their relationship. The
  compare view and IDF weighting are the answer; the corpus map alone will not separate them.
- **Wrong links distort the picture.** A badly disambiguated mention appears as an outlier. That is useful for
  finding them, but the linking accuracy check in the linking plan should be done first.
- **UMAP positions are not distances.** Nearness on the map is suggestive only. All numbers shown (centroid
  distance, spread) are computed in the original embedding or graph space, never from map coordinates.
- **Copying the explorer forks it.** Fixes will not flow between the two repos. Accepted for now; see decision 1.

## Decisions needed

1. **Explorer code:** copy and adapt the wikiwalk explorer into this repo (recommended; quick, no coupling
   between a naming project and this one), or extract a shared explorer both repos use?
2. **Order:** static report first, then the explorer (recommended), or go straight to the explorer?
3. **Context nodes:** include up to about 30k context articles (recommended; needed for paths and layout), or
   show claim concepts only?
4. **Which views first** in the explorer: claim on the map and compare two claims (recommended), with corpus
   map, text view and paths after?
5. **Sharing:** local only (recommended; the data is organiser-only), or deployable like the wikiwalk explorer
   on ms behind a tunnel?
