# Status: Wikipedia concept linking and visualisation

**Organiser-only.** Written 2026-11-30 15:25. A handover note; update or delete it when the work lands.

## Where things stand

| Item | State |
|---|---|
| Linking plan, `docs/plans/wikipedia-concept-linking.md` | Written, committed, pushed |
| Embedding model finding, `docs/findings/embedding-model-choice.md` | Written, committed, pushed |
| Visualisation plan, `docs/plans/wikipedia-concept-visualisation.md` | Written, committed, pushed; awaiting decisions, nothing built |
| Linking pipeline, `fingerprint/wikiconcepts/` | **In progress**, being built by an Opus subagent; uncommitted |

## The pipeline build, as of 15:23

- Scripts written but not yet reviewed: `build_aliases.py`, `link.py`, `run.py`.
- `build_aliases.py` is running. It has verified the dump checksums and parsed `page`, `redirect` and
  `page_props`; it is now writing `~/data/wikipedia/20261101/aliases.sqlite.tmp` (608 MB so far). Log:
  `~/data/wikipedia/20261101/build.log`.
- Counts so far from the `page` dump: 19,359,520 pages in the article namespace, of which 12,098,821 are
  redirects, leaving about 7.26M articles.
- Not yet run: mention scanning, disambiguation, scoring. No `concepts.jsonl`, `scores.csv`, `results.md`,
  `manifest.json` or `label_sample.csv` yet. No embedding calls made yet, as far as the files show.

## Decisions taken for the build

- Phases 1–4 only. No DBpedia Spotlight baseline, no full-Wikipedia embed.
- `openai/text-embedding-3-small` through the LiteLLM proxy, lazy: only candidates seen in the claims are embedded.
  The subagent stops and reports if it would send more than about 5M tokens.
- Dumps are read in place from `~/data/enwiki-20261101/` (dump date 20261101, shared with the
  `excelcion/company-names` wikiwalk project; read-only). Built artefacts go to `~/data/wikipedia/20261101/`.
- The subagent does not commit. Its work is to be reviewed, then `fingerprint/wikiconcepts/` committed on its own.

## If the subagent's session is lost

The scripts are on disk, so nothing needs redesigning.

1. Check whether `build_aliases.py` finished: `aliases.sqlite` exists without the `.tmp` suffix and `build.log`
   ends cleanly. If not, rerun `uv run fingerprint/wikiconcepts/build_aliases.py` (about 20–30 minutes).
2. Read the three scripts against the linking plan before trusting them; they have not been reviewed.
3. Run `link.py`, then `run.py`. Look at the most frequent linked concepts for common-word leakage before
   believing any score.
4. Check that a second run makes no API calls and reproduces `scores.csv` exactly.

## Waiting on Harry

- Nothing on labelling: the 200-mention sample will be labelled by a separate agent that sees each mention, its
  context and the candidate articles but not the pipeline's choice. Harry may spot-check about 20 of its labels.
  Until that is done the page-length prior weight is untuned and linking accuracy is unmeasured.
- The five decisions at the end of the visualisation plan.

## Other things noticed

- `fingerprint/` as a whole is still untracked, including the three earlier prototypes (`embeddings`, `hardfacts`,
  `claimcard`). They are not part of this work and have been left alone.
- Another session is working in this repo on cohort 4 (`changereport/`, cohort 4 commits). Its files have not
  been touched.
