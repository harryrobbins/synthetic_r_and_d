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

## Round 2, under way

Link quality now matters because the next use is showing concepts to people. The subagent is fixing junk links
(fragments, everyday adjectives, invented names), missing senses (adding candidates from disambiguation pages),
plain titles losing to odd qualified pages, and UK/US spelling variants. The first sample is now a tuning set.
It will draw a fresh 200 (`label_sample_2.csv`) for the final accuracy figure, to be blind-labelled by a new
agent that has not seen the pipeline's choices.

## If the subagent's session is lost

Round 1 is in git. Round 2 changes are in the working tree under `fingerprint/wikiconcepts/`; diff them against
the last commit, and rerun `link.py` then `run.py` (reruns make no API calls for cached texts).

## Waiting on Harry

- Spot-check 20 labels in `fingerprint/wikiconcepts/labels/spot_check.csv` (optional, about five minutes).
- The five decisions at the end of the visualisation plan.

## Other things noticed

- `fingerprint/` as a whole is still untracked, including the three earlier prototypes (`embeddings`, `hardfacts`,
  `claimcard`). They are not part of this work and have been left alone.
- Another session is working in this repo on cohort 4 (`changereport/`, cohort 4 commits). Its files have not
  been touched.
