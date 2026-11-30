# Status: Wikipedia concept linking and visualisation

**Organiser-only.** Written 2026-11-30 15:25. A handover note; update or delete it when the work lands.

## Where things stand (updated 2026-11-30 16:10)

| Item | State |
|---|---|
| Linking plan, `docs/plans/wikipedia-concept-linking.md` | Written, committed, pushed |
| Embedding model finding, `docs/findings/embedding-model-choice.md` | Written, committed, pushed |
| Visualisation plan, `docs/plans/wikipedia-concept-visualisation.md` | Written, committed, pushed; awaiting decisions, nothing built |
| Linking pipeline round 1, `fingerprint/wikiconcepts/` | Built, run, committed, pushed |
| Blind labels for the first 200-mention sample, `labels/labels.jsonl` | Done by a separate agent |
| Linking pipeline round 2 (quality fixes) | **In progress**, same Opus subagent; uncommitted |

## Round 1 results

- **Retrieval** of the original for the 50 resubmissions: recall@1 0.98, ROC-AUC 0.9996. That ties the shingle
  baseline and is just behind whole-claim embeddings (1.00). The gain is separation: 2–3 of 50 true pairs score
  below the strongest unrelated pair, against 7 for embeddings. Full tables are in
  `fingerprint/wikiconcepts/results.md`.
- **Disambiguation made no difference to retrieval.** The version using only unambiguous mentions, with no API
  calls, scores the same.
- **Linking accuracy missed its targets** on the blind labels: 68 of 100 unambiguous and 59 of 100 ambiguous
  mentions were linked to the right article (targets 90 and 80). 38 of 200 should not have been linked at all,
  and for 25 the right article was not among the candidates.
- Measured: 7,260,699 articles, 17.3M aliases, 89.3% short-description coverage, 756,735 tokens embedded.

## Round 2: stopped part-way, moved to ms (2026-11-30 16:40)

The work moved from the laptop to ms so it can continue with the laptop closed. Round 2 is committed as work in
progress. `fingerprint/wikiconcepts/ROUND2_NOTES.md` is the detailed handover: what changed per file, which
error patterns are fixed, and the exact next steps. Read it first.

Dev-set numbers so far (the first 200 labelled mentions, now a tuning set): precision of kept links went from
0.64 to 0.75, junk links kept fell from 38 to 15, and retrieval is unchanged from round 1.

**To continue on ms** (clone at `~/containers/r_and_d`):

1. Check the data is in place (see "Data on ms" below).
2. Follow "Next steps" in `ROUND2_NOTES.md`: rerun `link.py`, `eval_labels.py`, draw `label_sample_2.csv`,
   rerun `run.py`, then the reproducibility check.
3. Blind-label `label_sample_2.csv` with a fresh agent that has not seen the pipeline's choices (the method is in
   the linking plan, Phase 3; the blinding script used for the first sample was inline, so rebuild it from
   `labels/blind_sample.jsonl` as the format to copy). That gives the final accuracy figure.
4. Commit and push as work lands.
5. The visualisation plan is not started and still awaits Harry's go-ahead and decisions.

## Progress on ms (2026-11-30 evening)

Next steps 1–4 and the blind labelling of sample 2 are done; see "Progress on ms" in `ROUND2_NOTES.md`. **Final
untuned linking precision: 0.70** (unambiguous 0.72, ambiguous 0.69; targets 0.90 / 0.80), with 16.5% of kept
links not a concept. Retrieval is unchanged (recall@1 0.98). Reproducibility check done: the alias rebuild is identical; with the embedding
cache, reruns are exact with 0 API calls; from a clean cache `scores.csv` is identical, but 3 of 9,801 mention decisions
flip because the embedding API is not bit-deterministic. `results.md` has its comparison rows again. Round 2 is
finished; what remains is optional quality work (see `ROUND2_NOTES.md`, step 6) and the visualisation decisions.

## Visualisation: claim concept map (2026-11-30, built)

Harry asked for a fuller graph (claim concepts plus one or two generations of linked articles) shown like the
wikiwalk explorer, for an assessor. Built in `fingerprint/wikiconcepts/`: `graph.py` (graph, structure, embeddings,
clusters, areas), `explore.py` (layouts, claim placement, similarity, data export) and `explorer/` (the page; see
its README). 21,408 articles: 1,408 named, 12,000 one step out, 8,000 two steps out. This settles the
visualisation plan's decisions as: copy and adapt (decision 1), straight to the explorer (2), context nodes
included (3), claim on the map, compare, text and similar views (4), local or Tailscale only (5). The static report,
paths view and Phase E (do the graph measures add signal?) are not done.

Served on ms over Tailscale: http://100.83.50.97:8767/ (tmux session `claimmap`).

## Data on ms

Nothing heavy is in git. On ms the same paths are used as on the laptop:

| Path | What | How it got there |
|---|---|---|
| `~/data/enwiki-20261101/*.sql.gz` | Dumps: page, redirect, page_props, linktarget, pagelinks | Downloading on ms in tmux session `wikidumps` (`get.sh` there); `sha1check.log` appears when finished and verified |
| `~/data/wikipedia/20261101/aliases.sqlite` | Built alias database, 2.1 GB | Copied from the laptop |
| `fingerprint/wikiconcepts/cache/embeddings.sqlite` | Embedding cache, 146 MB | Copied from the laptop, so reruns make no API calls |
| `~/data/enwiki-20261101/enwiki.duckdb` | Link tables used for disambiguation-page candidates and, later, the graph | Copied from the laptop if the copy finished; otherwise rebuild on ms with `uv run tools/wikiwalk.py load-dumps --dumps ~/data/enwiki-20261101` in `~/containers/company-names` once the dumps are down (about 30 minutes) |
| `.env` | Proxy key and base URL | Copied from the laptop; not in git |

Check each of these exists and is complete before relying on it; the copies were started as the laptop was about
to close.

## Waiting on Harry

- Spot-check 20 labels in `fingerprint/wikiconcepts/labels/spot_check.csv` (optional, about five minutes).
- The five decisions at the end of the visualisation plan, and a go-ahead to build the explorer.

## Other things noticed

- `fingerprint/` as a whole is still untracked, including the three earlier prototypes (`embeddings`, `hardfacts`,
  `claimcard`). They are not part of this work and have been left alone.
- Another session is working in this repo on cohort 4 (`changereport/`, cohort 4 commits). Its files have not
  been touched.
