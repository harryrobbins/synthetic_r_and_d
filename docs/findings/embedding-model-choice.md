# Finding: embedding model choice for Wikipedia concept linking

**Organiser-only.** Recorded 2026-11-30. Relates to `docs/plans/wikipedia-concept-linking.md`.

## Decision

Use `openai/text-embedding-3-small` (through the LiteLLM proxy) for the prototype, Phases 1–4 of the plan.
Revisit before the full 7M-article build in Phase 5.

## Why 3-small for now

- It is already wired in and cached in `fingerprint/embeddings/run.py`, so there is no new key or setup.
- Cost is not a factor at this scale: the lazy path costs pennies and a full 7M-article embed about $2
  ($0.02 per million tokens, list price from memory).
- The task is easy for an embedding model: choosing between a handful of candidate articles by comparing a
  paragraph with "title: short description" strings.
- It can be truncated to 512 dimensions, which keeps a full build to about 7 GB as float16.

## It is no longer competitive on benchmarks

The model dates from January 2024. Web search on 2026-11-30 found:

| Model | Type | Reported standing |
|---|---|---|
| `text-embedding-3-small` | API, $0.02/M tokens | About 62 on the original English MTEB (from memory, not re-checked) |
| Qwen3-Embedding-8B | Open weights (Apache 2.0) | 75.2 on MTEB English v2, the leading open model in an October 2026 snapshot |
| Qwen3-Embedding-0.6B | Open weights, small | 64.3 on MTEB Multilingual (model card); among the top sub-1B models |
| EmbeddingGemma (308M) | Open weights, small | Second among sub-1B models on English MTEB, per Google's own paper (September 2025) |
| Jina embeddings v3 | API, $0.02/M tokens | 65.5 MTEB |

Caveats: scores come from different benchmark versions and dates and are not directly comparable. Most sources
were vendor-adjacent blogs. Check the live MTEB leaderboard before committing to a model.

## What to do before Phase 5

1. Run both 3-small and one small open model (Qwen3-Embedding-0.6B or EmbeddingGemma) on the 200 hand-labelled
   mentions from Phase 3 and compare disambiguation accuracy. The cache is keyed by model and text, so this costs
   almost nothing.
2. Switch only if the open model is measurably better on claim text.
3. If this must ever run without an embeddings endpoint, a local model is required regardless of accuracy, because
   new documents must be embedded with the same model as the index. Both small open models run on the desktop GPU
   and support dimension truncation. `BAAI/bge-small-en-v1.5` is already available as the `--local` fallback.

## Sources

- https://awesomeagents.ai/leaderboards/embedding-model-leaderboard-mteb-april-2026/
- https://arxiv.org/abs/2509.20354 (EmbeddingGemma)
- https://huggingface.co/blog/embeddinggemma
- https://dev.to/_6638a39c349d7e9c85ee20/embedding-models-comparison-2026-openai-vs-cohere-vs-bge-vs-jina-for-semantic-search-56kf
- https://frontend.modal.com/blog/mteb-leaderboard-article
