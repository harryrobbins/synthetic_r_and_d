# Plan: map claim text to Wikipedia concepts (a fourth fingerprint)

**Organiser-only.** Status: draft, awaiting go-ahead (see "Decisions needed").

## Goal

Turn the free text of a claim into a set of Wikipedia articles ("concepts") quickly and cheaply, and test whether
that set works as a fingerprint that survives rewording. It sits beside the three existing prototypes in
`fingerprint/` (`embeddings`, `hardfacts`, `claimcard`) and is scored on the same ground truth, so the four can be
compared directly.

Why it might help: a resubmission can change every sentence, but it still has to talk about "iridium",
"proton-exchange membrane" and "ISO 13485". Linking those to canonical articles also merges synonyms that the
hard-fact and Jaccard methods treat as different ("PEM electrolyser", "polymer electrolyte membrane
electrolysis"), because redirects point to one article.

## Approach in one paragraph

Find candidate mentions with a plain string dictionary built from Wikipedia titles and redirects (Aho-Corasick,
one pass, no API calls). Use embeddings only to choose between candidates when a mention is ambiguous: embed the
paragraph once and compare it with the "title: short description" vectors of that mention's few candidates. Score
claim pairs by IDF-weighted overlap of their concept sets, as `hardfacts` does for facts.

## Design principles

1. **Strings first, vectors second.** Exact matching finds names better and cheaper than vector search. Embeddings
   are used for disambiguation and, later, for topics the text never names.
2. **Embed lazily first.** Only articles that turn up as candidates in our corpus get embedded and cached. For 111
   claims that is thousands of articles, costing pennies. The full 7M-article build is a later phase, done only if
   the results justify it.
3. **Heavy data stays out of git.** Dumps and built indexes live outside the repo (see Decisions). The repo holds
   scripts, small outputs (`scores.csv`, `results.md`, per-claim concept lists) and a manifest recording which
   dump date was used.
4. **Same conventions as the other fingerprints.** `uv run` single-file scripts with inline dependencies,
   embeddings through the LiteLLM proxy (`openai/text-embedding-3-small`, as `fingerprint/embeddings/run.py`
   already does), every API result cached on disk so reruns are free.
5. **The tool sees only project text.** No claim id, company, agent or `supersedes`, as with the claim card.

## Inputs

From `https://dumps.wikimedia.org/enwiki/latest/` (sizes are rough and need checking at download):

| File | Used for | Approx. size |
|---|---|---|
| `enwiki-latest-page.sql.gz` | page id → title, namespace, is-redirect flag, page length | ~2 GB |
| `enwiki-latest-redirect.sql.gz` | redirect page id → target title | ~0.2 GB |
| `enwiki-latest-page_props.sql.gz` | short descriptions (`wikibase-shortdesc`), disambiguation-page flag | ~0.5 GB |

Not needed for v1: the full article dump (~25 GB) and `pagelinks`. They come in only if Phase 5 is triggered.

Claim text: `data/aif_cohort/raw/*.json` and `spec.json` (111 claims, 210 projects, five AIF text fields each),
and `data/aif_cohort/longform.json` (60 long-form packs, including the Haiku wording variants).

## Phases

### Phase 0: baseline with an off-the-shelf linker (half a day)

Run DBpedia Spotlight in Docker over the 111 claims and score its output with the Phase 4 harness. If it is
already good enough, Phases 1–3 shrink to "tune Spotlight", and the rest of this plan is mostly unnecessary. If
it is poor on technical vocabulary, the numbers say what our own pipeline has to beat.

### Phase 1: alias dictionary

`fingerprint/wikiconcepts/build_aliases.py`: stream-parse the three SQL dumps (stdlib, no database) and write a
SQLite file with two tables.

- `article(page_id, title, short_desc, page_len, is_disambig)`: namespace 0, non-redirects. About 7M rows.
- `alias(surface, page_id, source)`: one row per (normalised surface form, target article). About 18M rows.
  Sources: the title itself, the title with a trailing "(qualifier)" removed, and each redirect.

Normalisation: Unicode NFKC, lower case, underscores to spaces, collapsed whitespace. Keep the original casing in
a second column, because case separates "SAP" from "sap" at match time.

Filters applied when building, each counted in the manifest:

- Drop surfaces that are a single common English word (a top-20k word list), unless the text has them capitalised
  mid-sentence. This removes "Work", "Project", "Team" and similar.
- Drop surfaces under 3 characters, pure numbers, dates and list/index pages ("List of …", "2019 in …").
- Drop disambiguation pages as targets. Their titles still act as surfaces whose candidates are the
  qualifier-stripped articles of the same base name.

Report from this phase: counts of articles, aliases, ambiguous surfaces, and **short-description coverage**. If
coverage is low, fall back to the Wikidata description, or to the first sentence of the article in Phase 5.

### Phase 2: mention scanning

`fingerprint/wikiconcepts/link.py`, step one. Build a `pyahocorasick` automaton from the alias table (pickled
after the first build, a few GB of RAM) and scan each project field.

- Match on word boundaries, keep the longest match at each position, no overlaps.
- Output per mention: field, character span, surface, candidate page ids.
- Mentions with one candidate are resolved here. Expect most technical terms to fall in this group.

### Phase 3: disambiguation

`link.py`, step two, only for mentions with two or more candidates.

- Embed each paragraph once (context vector). Embed each candidate as `"{title}: {short_desc}"`. Both are cached
  by SHA-1 of model + text, as in `fingerprint/embeddings/run.py`.
- Score = cosine(context, candidate) + λ · log(page_len). Page length is a free, crude stand-in for how likely
  an article is to be the intended one. λ is tuned on the labelled sample below.
- Keep the top candidate if it beats the runner-up by a margin; otherwise mark the mention unresolved and leave it
  out of the fingerprint. An optional last step sends unresolved mentions to `litellm_proxy/fast` with the
  candidates listed. It is off by default.

Output: `concepts.jsonl`, one line per project: `[{page_id, title, surface, field, span, score, how}]`.

**Linking accuracy check.** Label 200 mentions sampled across sectors (100 unambiguous, 100 ambiguous) as
right, wrong or not-a-concept. The labeller is a separate agent, not the one that built the pipeline, and it
labels blind: it sees the mention, its context and the candidate articles, and picks the right one without being
shown the pipeline's choice. A person spot-checks about 20 of those labels to confirm the labeller is reliable.

### Phase 4: concept fingerprint and evaluation

`fingerprint/wikiconcepts/run.py`, modelled on `fingerprint/hardfacts/run.py`.

- A claim's fingerprint is its set of page ids. Weight each by IDF = ln(N/df) over the 111 claims, so a concept
  every claim mentions weighs nothing.
- Pair score = cosine of the IDF-weighted vectors. Variants: whole claim; per project with max over project
  pairs; unambiguous mentions only (no API at all).
- Write `scores.csv` (`claim_a,claim_b,score`, all 6,105 pairs) and `results.md` with the same table as the other
  prototypes: recall@1, recall@5, MRR, ROC-AUC on the 50 RESUB→original pairs, Holt cluster ranks, same-agent AUC,
  and the breakdown by revision type.
- Repeat on the long-form packs and their Haiku rewrites.
- Add one combined row: this score averaged with the best `hardfacts` and `embeddings` scores, to see whether
  concepts add anything the others miss.

### Phase 5 (only if Phase 4 shows value): full build

- **Embed all ~7M articles** (`title: short_desc`) at 512 dimensions, stored as float16 memory-mapped NumPy,
  about 7 GB. Roughly 100M tokens.
- **Topic search.** FAISS index over those vectors, queried with paragraph embeddings, to add concepts the text is
  about but never names. Scored as a separate variant, because it is a different signal from mentions.
- **Better prior.** Parse the full article dump for anchor text and link counts, giving P(article | surface) and
  the share of a surface's occurrences that are linked. This replaces the page-length prior and the common-word
  filter. Worth doing only if the Phase 3 labels show errors caused by the prior.
- Heavy parsing can run on the desktop against a clone; outputs are copied back.

## Cost and time

| Item | Estimate |
|---|---|
| Downloads | ~3 GB, one-off |
| Phase 1 build | 20–40 minutes CPU, ~3–4 GB SQLite |
| Phase 2 scan of all claims | seconds, after a one-off automaton build of a few minutes |
| Phase 3 embeddings (lazy) | under 2M tokens, a few pence |
| Phase 5 full embed | ~100M tokens, about $2 at list price; 3,500 requests of 2,048 inputs |
| Build effort | Phases 0–4: about two days |

These are estimates from dump sizes and list prices, not measurements.

## Validation targets

- Linking precision on the 200 labelled mentions: at least 90% on unambiguous, at least 80% on ambiguous.
- Fewer than 5% of kept mentions are "not a concept" (common-word leaks).
- Each project yields at least 10 concepts after filtering; report the distribution and the projects below it.
- Resubmission retrieval: recall@1 of at least 0.9 alone, and the combined row no worse than the best existing
  prototype (`whole/pc1` embeddings: recall@1 1.00, ROC-AUC 0.9987).
- Same-agent AUC near 0.5, meaning the fingerprint is not picking up an agent's house style.
- Rerunning with a warm cache makes no API calls and reproduces `scores.csv` exactly.

## Risks

- **Invented names do not link.** Companies, products and people are fictional by design, so only the technical
  vocabulary links. That is the intended signal, but thin claims (boilerplate, grade E) may yield too few
  concepts to fingerprint. The per-project concept count shows this early.
- **Sector vocabulary dominates.** Two unrelated battery claims share many concepts. IDF reduces this; the
  unrelated-pair score distribution in `results.md` shows whether it is enough.
- **Short-description coverage** may be lower than assumed, weakening disambiguation. Measured in Phase 1.
- **Page length is a weak prior.** Accepted for v1; Phase 5 has the fix.

## Decisions needed

1. **Lazy or full embedding first:** embed only candidates seen in our corpus (recommended; pennies, proves the
   idea), or build the full 7M-article embedding set up front (~$2 and ~7 GB, needed anyway if this is to run on
   documents beyond this dataset)?
2. **Where the heavy data lives:** `~/data/wikipedia/<dump-date>/` on the laptop (recommended; ~8 GB, outside
   git), or on the desktop with only the built SQLite copied back?
3. **Phase 0:** run the DBpedia Spotlight baseline first (recommended), or go straight to our own pipeline?
4. **Proxy key budget:** the lazy path fits the current key. The full embed needs the project's virtual key to
   allow about $2–5 of embedding spend in one run.
