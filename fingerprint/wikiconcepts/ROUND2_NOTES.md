# Round 2 (linking quality): hand-over notes

Stopped mid-way on 2026-11-30 at the coordinator's request. Nothing is committed. Round 1 is commit cf66e94.

## Progress on ms (2026-11-30, from 16:45)

- Data check: `aliases.sqlite` copied whole (`quick_check` ok; 18,525,911 alias rows = manifest's 17,324,979 + 1,200,932
  disambiguation links). `cache/embeddings.sqlite` copied whole (`quick_check` ok). Dumps page, redirect, page_props
  and linktarget match `sha1sums.txt`; pagelinks was still downloading. `enwiki.duckdb` was **not** copied, so it must
  be rebuilt on ms before a full `build_aliases.py` run.
- Steps 1–4 done. `link.py` made one API call: 2 new texts, 14 tokens (cache now 1,340,758 tokens), not 0 as
  expected; the GaN fix brought in new texts to embed. GaN is back: dev set right 120 → 122, removed correct
  10 → 8, precision of kept links 0.75 → 0.76 (0.78 without low-confidence labels; unamb. 0.80, amb. 0.71).
  Retrieval as before: `whole` 0.98 / 0.987 / 0.9997, `unambiguous_only` 0.98 / 0.987 / 0.9998, long form 0.90.
- `label_sample_2.csv` drawn after the GaN fix (an earlier draw was discarded because it came before the fix).
  It has 200 rows (100 unambiguous, 100 ambiguous), 147 distinct surfaces and no overlap with the first sample's
  surfaces. No tuning after the draw.
- `labels/make_blind_sample_2.py` writes `labels/blind_sample_2.jsonl` (same format as `blind_sample.jsonl`; candidates
  sorted by title so the choice is not signalled). A fresh agent labelled it blind into `labels/labels_2.jsonl` (it read only the blind file).
- **Final, untuned accuracy (sample 2)**, from `eval_labels.py --labels labels/labels_2.jsonl --sample label_sample_2.csv
  --blind labels/blind_sample_2.jsonl`: precision of kept links **0.70** (unambiguous 72/100, ambiguous 69/100);
  0.73 leaving out low-confidence labels. Of 200 kept links: 141 right, 5 wrong among candidates, 21 with no
  correct candidate, 33 not a concept (16.5%; target under 5%). Targets (90% / 80%) not met. Dev set was 0.76, so
  the tuning overfits a little. Labeller's judgement calls: units (kHz, kPa) marked not_a_concept; broader
  articles accepted at medium confidence (Potency (pharmacology) ×7, Extrusion, Alkali, Orchestration (computing)).
- **Reproducibility check (step 5), done:**
  - `enwiki.duckdb` rebuilt on ms with `wikiwalk.py load-dumps` (20 min; 19,359,520 pages, 862,974,490 ns0 links;
    all five dumps sha1-verified).
  - Full `build_aliases.py --out-dir ~/data/wikipedia/20261101-rebuild` (11 min): every manifest count is identical;
    only timings, file sizes and the output path differ. The tables `alias`, `article` and `common_word` and the schema hash
    identically to the laptop-built `aliases.sqlite`.
  - Clean-cache `link.py` (against the rebuild) and `run.py`: `scores.csv` identical, `label_sample*.csv` identical.
    `concepts*.jsonl` and `results.md` are **not** identical: the embedding API is not bit-deterministic (cosines
    moved by up to 0.012 on AIF and 0.024 on long-form text), which flipped 3 of 9,801 AIF mention decisions (hierarchies, radii,
    pruning; all to nil/unresolved) and 30 of 34,910 long-form ones. A fresh cache costs 1,308,300 tokens.
    So exact reproduction needs the embedding cache; it is kept at `~/data/wikipedia/embeddings.sqlite.warm-backup`
    (the clean-run cache is at `embeddings.sqlite.clean-run`).
  - The committed outputs keep the warm (original) cache. Two warm reruns of `link.py` + `run.py`: 0 API calls,
    identical sha1 for `scores.csv`, `concepts*.jsonl`, `results.md` and `label_sample*.csv`, and `concepts*.jsonl` and
    `scores.csv` are unchanged from the committed versions.
- ~~The sibling prototypes `fingerprint/embeddings` and `fingerprint/hardfacts` are not on ms~~ (copied over at 16:59;
  `results.md` has its comparison rows again). Original note: (untracked, laptop
  only). `run.py` now skips the comparison bullets when their score files are missing, and the `results.md`
  committed from ms therefore has **no "other prototype" or "combined" rows**. Copy those two folders' `scores*.csv`
  (or the folders) to ms and rerun `run.py` to restore them.

## State of files on disk

| file | matches the scripts on disk? |
|---|---|
| `link.py` | Last edit at 16:31: the part-of-name rule now only applies to Capitalised words (`text_toks[0][1:].islower()`), so mixed-case acronyms such as "GaN" are no longer dropped. Syntax checked. |
| `concepts.jsonl`, `concepts_longform.jsonl` | **Stale by that one edit only.** Written at 16:30 by the previous `link.py`, so the two dev mentions of "GaN" (m142, m182) are missing. Rerunning `link.py` should make no API calls, because the embedding cache is intact. |
| `results.md`, `scores.csv` | Consistent with the 16:30 `concepts*.jsonl`, so stale by the same GaN edit. |
| `manifest.json` | Matches `~/data/wikipedia/20261101/aliases.sqlite` (16:20, built with `--disambig-only` after the last `build_aliases.py` edit). |
| `label_sample_2.csv` | **Deleted on purpose.** It was drawn before the GaN fix and must be redrawn (see next steps). |
| `label_sample.csv` | Untouched; frozen (sha1 5681e778...). |
| `cache/embeddings.sqlite` | Intact, about 1.34M tokens embedded in total. Includes about 6.7k tokens from a one-off dev analysis. |

An attempted full rebuild of `aliases.sqlite` was killed during the page-dump parse. Its partial `aliases.sqlite.tmp` was deleted, and the existing `aliases.sqlite` was not touched.

## Changes per file

- **`build_aliases.py`**
  - Adds a new alias source 4: the outgoing links of disambiguation pages (`add_disambig_links`).
  - A link is kept only if both the link title and the article it resolves to share the first 5 letters of the term's head word. This drops "JSON_Schema" → JSON, for example.
  - Records the details in `manifest.json` under `disambiguation_links`.
  - `common_word` now has a `rank` column (this was added at the end of round 1).
  - New flags: `--duckdb PATH` and `--disambig-only` (reruns just the source-4 step, in about 1 minute).
- **`link.py`**
  - New filters:
    - UK→US spelling-variant lookups (`us_variant`).
    - Slash-glued unit pieces (`drop_slash_compound`: "mm2" in "N/mm2").
    - A title-qualifier type filter (`TYPE_QUALIFIER`: journal, data page, games, companies and similar).
    - The non-concept description pattern now also catches postcode areas and games.
    - One word of a longer capitalised name (`drop_part_of_name`).
  - Candidates are now ranked so that primary candidates come first, with `MAX_CANDS` 25.
  - Candidates now carry a `primary` flag (reached by exact title or redirect).
  - New `choose()`: score = cos + λ·ln(len) + β·primary, plus "nil" decisions:
    - τ applies when no candidate is primary.
    - `TAU_SINGLE` is a floor for single candidates, which are now embedded too.
  - `mark_generic()`: concepts linked in claims of 5 or more sectors become `how="generic"`, with the page id kept in `m["generic"]`. This is a display filter.
  - `--draw-sample-2` writes `label_sample_2.csv`: seed 20261201, first-sample surfaces excluded, only if the file is absent.
  - Tuned defaults: λ 0.01, margin 0.02, β 0.1, τ 0.3, `TAU_SINGLE` 0.12, `SECTOR_SPREAD` 5.
- **`run.py`**
  - The fingerprint keeps generic concepts. Dropping them cost N053 → N003 its rank (1 → 5).
  - Display views (the top-30 list and concepts per project) leave generic concepts out.
  - New dev-set tables (via `eval_labels.py`), a sweep over λ, margin, β and τ, and an updated interpretation.
- **`eval_labels.py`** (new)
  - Scores any `concepts.jsonl` against `labels/`, re-choosing from stored cosines with no API calls.
  - Flags: `--grid`, `--list`, and parameter flags.

## The five error patterns

| # | pattern | status |
|---|---|---|
| 1 | junk links | Half done. Fixed: slash units, postcode codes, game/book types, "Project Stratus"-type names, generic vocabulary (by sector spread). Remaining: attributive adjectives ("full-scale", "in-situ", "low-frequency"), heads or modifiers of longer compounds ("power analyser", "inertia base"), "reused", "robustness". |
| 2 | missing senses | Done for candidate generation (disambiguation links). The choice is only half right: "conductivity" → Thermal conductivity is right, but "aggregation" picks Particle rather than Protein aggregation and "schema" picks Schema.org. |
| 3 | plain title losing to an odd qualified page | Done: type filter plus β. Two cases remain: "Heuristic" vs "Heuristic (engineering)" (the label wants the qualified page) and "mica" → Micathermic heater. |
| 4 | spelling variants | Done. "Electrolyser" cannot be fixed because "Electrolyzer" is a redirect to Electrolysis in this dump. |
| 5 | tuning λ, margin, β, τ | Done on the dev set. The grid is flat near the optimum. |

## Dev-set numbers (200 labelled mentions; measured just before the GaN edit)

| | right | wrong | removed correct | kept junk | removed junk | still wrong | new, unverified | removed wrong | precision of kept links |
|---|---|---|---|---|---|---|---|---|---|
| before | 127 | 10 | 0 | 38 | 0 | 25 | 0 | 0 | 0.64 (unamb. 0.68, amb. 0.59) |
| after | 120 | 7 | 10 | 15 | 23 | 6 | 11 | 8 | 0.75 (unamb. 0.80, amb. 0.71) |

- Leaving out the 14 low-confidence labels gives 0.78.
- The GaN fix should move 2 rows from "removed correct" back to "right".
- My own judgement of the 11 unverified new links (not labels): about 3 right (Thermal conductivity, Enteric coating, Container spreader), 2 partly right (Compaction of ceramic powders, Data compaction) and the rest wrong.

Retrieval matches round 1:
- `whole`: recall@1 0.98, MRR 0.987, AUC 0.9997 (round 1: 0.9996).
- `unambiguous_only`: 0.98 / 0.987 / 0.9998.
- Long-form AIF test: 0.90.

## Dependencies outside the repo

- `~/data/enwiki-20261101/enwiki.duckdb`: read-only, about 5 GB, from another project. It supplies the tables `pagelinks(src, lt)`, `linktarget(lt, title)` and `lt_canon(lt, id)`. `build_aliases.py` exits with an error if it is missing, and checks that its page count equals the dumps' namespace-0 page count.
  - If it is missing, rebuild it from `enwiki-20261101-pagelinks.sql.gz` and `-linktarget.sql.gz` in the same folder, or pass `--duckdb`.
- `~/data/enwiki-20261101/enwiki-20261101-{page,redirect,page_props}.sql.gz` plus `-sha1sums.txt`: read-only dumps.
- `~/data/wikipedia/20261101/aliases.sqlite`: built output. Rebuild with `uv run fingerprint/wikiconcepts/build_aliases.py`; the full build takes about 25 minutes.
- On another machine, copy or rebuild both `~/data` items. The embedding cache is gitignored, so a fresh run costs about 1.3M tokens.

## Next steps

1. `uv run fingerprint/wikiconcepts/link.py`. Expect 0 API calls on this machine's cache.
2. `uv run fingerprint/wikiconcepts/eval_labels.py`. Check that GaN is back and record the final dev numbers.
3. `uv run fingerprint/wikiconcepts/link.py --draw-sample-2` writes `label_sample_2.csv`. Check its format only and do not tune afterwards. The previous draw was discarded because of the GaN fix, so say so in the report.
4. `uv run fingerprint/wikiconcepts/run.py`, then confirm the retrieval numbers above.
5. Reproducibility check, not yet done for round 2:
   - Full `build_aliases.py` rebuild. Compare `manifest.json` ignoring `build_seconds` and `disambiguation_links.seconds`.
   - Clean-cache `link.py` and `run.py`.
   - Warm rerun: 0 API calls and identical `sha1sum` for `scores.csv`, `concepts*.jsonl`, `results.md`, `label_sample*.csv`.
6. Optional further quality work:
   - The attributive-adjective and compound-fragment junk needs a POS/chunk signal; spaCy was considered but not tried.
   - Wrong granularity among disambiguation candidates (Particle vs Protein aggregation).
