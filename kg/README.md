# R&D tax knowledge graph and caseworker UI

**Organiser-only data inside; the UI itself shows only what a caseworker would have.** This is a prototype. It
shows how a knowledge graph, built on an ontology grounded in UK R&D tax law and the Frascati Manual, helps a
caseworker investigate R&D relief returns. The plan and log are in `docs/plans/tax-knowledge-graph.md`.

## Run it

```bash
uv run kg/load_graph.py # fresh checkout: rebuild kg/out/store from the committed kg/out/graph.nq.gz (seconds)
uv run kg/build.py      # graph + 38 risk rules -> kg/out/store (~1-2 min with warm caches)
uv run kg/evaluate.py   # organiser-only: findings vs planted truth -> docs/findings/kg-evaluation.md
uv run kg/export.py     # caseworker site -> caseworker/site/ (~75 s)
uv run kg/serve.py      # site + read-only SPARQL endpoint on http://127.0.0.1:8768/
                        # (--host 100.83.50.97 to reach it from a phone on the tailnet)
uv run --with pytest --with playwright --with pyoxigraph --with numpy --with jinja2 --with markdown pytest -q tests/   # end-to-end tests
```

The site is static: `caseworker/site/index.html` opens from disk. Only the query console needs `serve.py`.

Two LLM steps feed the build. Their outputs are committed in `kg/data/`; rerun them only when the data changes. They
are cached and idempotent, and they use the LiteLLM proxy in `.env`.

```bash
python3 kg/extract_packs.py   # parties from the 71 long-form packs -> kg/data/packs/
python3 kg/assess_aif.py      # machine reading of 259 returns' projects -> kg/data/assess/
```

Embeddings (`text-embedding-3-small`) are cached in `kg/cache/embeddings.sqlite`, committed (~50 MB) so a rebuild makes no API calls for known texts. The graph is committed as `kg/out/graph.nq.gz`; the pyoxigraph store built from it is not (`kg/load_graph.py`, which `serve.py` also runs when the store is missing). Run
`uv run kg/build.py --no-embed` to build offline from the cache.

## Pieces

| Path | What |
|---|---|
| `ontology/rdtax.ttl` | OWL ontology: parties, claim, R&D substance (DSIT and Frascati criteria), money (statutory cost categories), evidence, findings. Classes carry `rdt:legalBasis` and `rdt:frascatiRef`. |
| `ontology/ford.ttl` | Frascati FORD fields (Table 2.2), with the fields outside science for UK tax flagged. Also the 9 technology areas mapped to FORD. |
| `extract_packs.py` | Gemini Flash pulls people, the staff schedule, suppliers, the bank-account ending, references and the notification date from each pack. Company numbers are checked; names not found in the pack are dropped. |
| `assess_aif.py` | Gemini Flash reads each project against the DSIT tests and lists cost-bearing resources with a concern. Every answer needs a verbatim quote, and unverifiable quotes are discarded. |
| `build.py` | Data → RDF. It also writes facts SPARQL is poor at computing: embedding neighbours (project, baseline, advance), shared rare passages, robust cost benchmarks, staff-cost recomputation, year-on-year text repetition, overseas place names, and deadlines. Then it runs `rules/D*.rq` (derivations) and `rules/R*.rq` (risk rules). |
| `extract_trade.py` | Gemini Flash quotes each pack's own description of the company's trade (verified word for word). |
| `concept_view.py` | The "Concepts and trade" case section and the Concepts page, from the concept explorer's data: small concept map, SIC fit, ambiguous words, the return's text with its links. |
| `evidence.py` | Links every finding to its evidence (the passage in the return or claim pack, the table, the other return) and every legal citation to its source. |
| `rules/R01-R38.rq` | Risk rules, each a SPARQL `INSERT` writing `rdt:Finding` nodes. A header holds the id, challenge, severity, use case, legal basis and explanation. |
| `rules/D01_linked_companies.rq` | Links companies by evidence other than a person's name: address, bank, owner, supplier, employer, references, corporate event. Person matches need this corroboration. |
| `queries/Q00-Q10.rq` | The worklist and the ten case-page panels. Each page shows the query behind it. |
| `export.py`, `../caseworker/templates`, `../caseworker/static` | Static site in GOV.UK Frontend style (vendored, MIT). It has no crown, no GOV.UK logotype and no GDS Transport font, and every page carries a prototype banner. |
| `search_index.py` | The worklist's search index (`site/data/search_index.json` + `search_text.json`, schema in `docs/plans/worklist-search-and-filters.md`) and the float16 project vectors for "like this" search. |
| `search_api.py` | `GET /api/embed_search?q=`: free-text search by meaning, loaded by `serve.py`; the worklist shows it only when the server offers it. |
| `serve.py` | Static files plus a read-only `/sparql` endpoint and optional `/api` routes. |
| `evaluate.py` | Organiser-only scoring against `data/aif_cohort/ground_truth.csv` and the large cohort's `truth`. |

## The ten use cases

| | Question for the caseworker | Main rules |
|---|---|---|
| Q1 | Which returns first, and why? (worklist, triage score) | all |
| Q2 | Who else is behind this claim? (network) | R01, R02 |
| Q3 | Is this R&D, or these people, also claimed elsewhere? | R03-R07, R18, R34 |
| Q4 | Does each project meet the DSIT and Frascati tests? | R09, R10, R12 |
| Q5 | Has the advance already been sought, or is it established? | R08, R11 |
| Q6 | Are the costs allowed for this period and of this type? | R13-R17, R19, R36 |
| Q7 | Are the costs out of line with peers? | R20 |
| Q8 | Right scheme, filed in time? | R21-R25 |
| Q9 | What changed between versions and years? | R26-R30, R33, R35 |
| Q10 | Is the agent's portfolio templated or high-risk? | R31, R32, R37 |
| ◆ | Concepts and trade: what is the work about, and does it relate to the company's trade (CTA 2009 s.1042)? | R38 |

The concept and industry data come from `fingerprint/wikiconcepts/` (see its explorer README and
`docs/plans/claim-concepts-and-sic.md`): UK SIC 2007 from ONS in `data/sic/`, linked to Wikipedia with the same
linker as the returns, plus Wikidata's NACE links. The 3-D concept map is copied into the site as `explorer/`.

## Results (synthetic data, planted issues)

Triage ROC-AUC is 0.89. 94% of the top fifth of the queue are true overclaims, and 151 of 169 planted issues are
found. The details and the misses are in `docs/findings/kg-evaluation.md`. Calibration notes are in the plan's log:
- name collisions in the synthetic packs;
- why similarity needs a corroborating company link;
- the evergreen threshold;
- R16 against the generator's cloud-cost dating.
