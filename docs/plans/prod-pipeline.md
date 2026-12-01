# Plan: running the caseworker knowledge graph on real data in prod

Status: proposed, 2026-12-01. Nothing below is built yet.

## Goal

An operator, or an agent, can take a folder of real R&D claim submissions (CSV, Markdown, JSONL, XLSX, and later
DOCX/PDF), run one documented command, and get the caseworker site with its risk findings. Every external dependency
is set by environment variables: the LLM endpoint and models, the embeddings model, and the Wikipedia dump. A health
page says what works, what doesn't, and how to fix each problem.

## What exists today, and what stops it running on real data

The pipeline works end to end on the synthetic cohorts (`kg/README.md`), but it is wired to them:

| Problem | Where |
|---|---|
| Inputs are hard-coded to two synthetic layouts (`data/aif_cohort/claims.jsonl` and `data/large_cohort/spec.json` + `companies/*/*/aif.json`). There's no ingest step and no schema. | `kg/build.py:222` `load_claims()` |
| Model names are constants: `gemini/gemini-3.7-flash` in three extractors, `openai/text-embedding-3-small` in two places, the proxy alias `fast` in `graph.py`. | `kg/extract_packs.py:31`, `kg/assess_aif.py:40`, `kg/extract_trade.py:23`, `kg/build.py:164`, `fingerprint/wikiconcepts/link.py:79`, `graph.py:347,388` |
| The endpoint is read from `LITELLM_PROXY_API_*`, through three separate `.env` loaders. The embeddings path also differs: `build.py` posts to `base + /embeddings`, `link.py` to `base + /v1/embeddings`. | `build.py:210`, `link.py:354`, `scripts/aif_cohort/common.py` |
| The Wikipedia paths are hard-coded to `~/data/enwiki-20261101` and `~/data/wikipedia/20261101`, and the dump date `20261101` is a default in four scripts. | `build_aliases.py:200`, `link.py:539`, `link_more.py:99`, `graph.py:47-49` |
| LLM caches and outputs sit in the repo (`kg/data/*_raw`, `fingerprint/wikiconcepts/cache`). That's fine for synthetic data, but real taxpayer text must never be committed. | `kg/data/`, `kg/cache/` |
| Some checks are synthetic-only: the `ZZ` company-number check, and `evaluate.py` against planted truth. | `kg/extract_packs.py:90`, `kg/evaluate.py` |
| There's no record of what ran, when, or on what. `serve.py` is a stdlib server at `/` with no health endpoint. | `kg/serve.py` |

## Assumptions (confirm; see open questions)

- **Prod is the airgapped Posit Connect environment** (see the `posit-connect` skill). At runtime the only outbound
  call allowed is the organisation's OpenAI-compatible chat-completions endpoint. Dependencies come from Artifactory.
  There's no node. The CSP is strict and same-origin.
- The batch pipeline runs as a scheduled or manual job, on a Connect-scheduled Python/Quarto document or a separate
  job host. It writes to a data directory that the Connect web app reads. The web app itself never calls the LLM
  during page loads, except for the optional caseworker agent and search APIs.
- Real data is sensitive. It lives only under `RDKG_DATA_DIR`, outside the git checkout.

## Design

### 1. One configuration module: `rdkg/config.py`

This is a single typed settings object (pydantic-settings, or a plain dataclass with no new dependency). It reads, in
order of priority: the process environment, then `.env`, then the defaults. Every script imports it, and the three
`.env` loaders are deleted. `rdkg config` prints the resolved values with secrets masked and shows where each value came
from (env, `.env` or default).

| Variable | Default (keeps current results) | Notes |
|---|---|---|
| `RDKG_DATA_DIR` | `./var` (gitignored) | Holds inputs, canonical data, caches, run records, the store and the site. |
| `RDKG_INPUT_DIR` | `$RDKG_DATA_DIR/inbox` | Where submission files are dropped. |
| `RDKG_MAPPING` | auto-detect | The input mapping to use (see §2). |
| `RDKG_LLM_BASE_URL` | falls back to `LITELLM_PROXY_API_BASE` | OpenAI-compatible base. Normalised: a trailing slash is stripped and `/v1` is added once. |
| `RDKG_LLM_API_KEY` | falls back to `LITELLM_PROXY_API_KEY` | Masked everywhere. |
| `RDKG_LLM_MODEL` | `gemini/gemini-3.7-flash` | Used for party, trade and project-assessment extraction. |
| `RDKG_LLM_MODEL_LABELS` | `$RDKG_LLM_MODEL` | Used for the concept-graph cluster names and areas (currently `fast`). |
| `RDKG_EMBED_BASE_URL` / `RDKG_EMBED_API_KEY` | same as the LLM | The embeddings endpoint can be a different one. |
| `RDKG_EMBED_MODEL` | `openai/text-embedding-3-small` | Already part of the cache key, so changing it invalidates the cache correctly. |
| `RDKG_EMBED_PROVIDER` | `api` | `api`, `local` (sentence-transformers from Artifactory) or `off`. |
| `RDKG_LLM_CONCURRENCY`, `RDKG_LLM_TIMEOUT`, `RDKG_LLM_TOKEN_BUDGET`, `RDKG_LLM_EXTRA_HEADERS` | 8, 120 s, 5M, none | Extra headers cover org gateways that need them. |
| `RDKG_CA_BUNDLE` | system | For corporate TLS interception; exported to `SSL_CERT_FILE`. |
| `RDKG_OFFLINE` | `0` | `1` means cache only: any step that would make a network call fails loudly. |
| `RDKG_WIKI_DUMP_BASE_URL` | `https://dumps.wikimedia.org/enwiki/` | Point it at an internal mirror in prod. |
| `RDKG_WIKI_DUMP_DATE` | `20261101` | |
| `RDKG_WIKI_DIR` | `$RDKG_DATA_DIR/wikipedia/$DATE` | Holds `aliases.sqlite` (2 GB) and `enwiki.duckdb` (4.7 GB pagelinks). |
| `RDKG_WIKI_BUNDLE_URL` | unset | For airgapped prod: a prebuilt bundle (§4) to fetch instead of the raw dump. |
| `RDKG_FEATURES` | `concepts,similarity,agent` | Lets an operator turn off a whole stage, such as concepts when there's no Wikipedia. Pages and rules that depend on it hide themselves and say why. |
| `RDKG_COMPANY_NUMBER_RE` | `^(\d{8}|[A-Z]{2}\d{6})$` | Replaces the synthetic `ZZ` check. |
| `RDKG_HOST`, `RDKG_PORT`, `RDKG_ROOT_PATH` | 127.0.0.1, 8768, auto | `ROOT_PATH` follows the Connect base-URL rules. |

`.env.example` and `docs/configuration.md` are **generated** from the settings definitions by `rdkg config --docs`,
and a test fails if they drift.

### 2. Ingest: adapters → canonical schema → validation

```
inbox/*.csv|.md|.jsonl|.xlsx ──adapter + mapping──▶ canonical/claims.jsonl + canonical/texts/<claim_id>/*.md
                                                   └▶ rejected/<file>.json (record, field, reason)
                                                   └▶ runs/<run_id>/ingest.json (counts, warnings)
```

- **The canonical schema** (`rdkg/schema.py`, with a JSON Schema exported to `docs/schema/claim.json`) is a
  formalised version of what `load_claims()` builds now. Required fields: claim id, company name and number, period
  start and end, scheme, costs by statutory category, claimed benefit, and projects (name, field, baseline, advance,
  uncertainty, how resolved). Optional fields: agent, version and previous claim id, turnover, headcount, SIC,
  address, and long-form pack text. The code depends only on this schema, never on an input layout.
- **Adapters** cover the file *shape*:
  - `csv`/`xlsx`: either wide (one row per claim) or long (one row per project, joined on a claim key).
  - `md`/`txt`: one file per submission, with YAML front matter for metadata. Without front matter, an optional
    LLM step extracts the metadata. It reuses the existing `extract_packs.py` approach, where every value must be
    quoted verbatim from the text.
  - `jsonl`.
  - `docx`/`pdf` come later, as text extraction followed by the md adapter.
- **Mappings** (`ingest/mappings/<name>.yaml`) cover the *names and formats*: which column is which field, cost
  category synonyms ("Staff costs", "Staffing", "EPW"), money parsing (`£1,234`, `(1,234)`, `1.2m`), date formats,
  scheme names, and the keys for project rows. **A new input format usually means a new YAML file and no new code.**
  The escape hatch is a Python adapter at `ingest/adapters/<name>.py` that exposes `read(path) -> Iterable[dict]`.
- **The synthetic cohorts become two mappings** (`synthetic-aif`, `synthetic-large`). That proves the design, and
  gives a golden regression test: the synthetic build must produce the same triples and finding counts before and
  after the refactor.
- **Validation** never stops the whole run because of one bad record. Bad records go to `rejected/` with the field and
  the reason. Warnings, such as costs not summing to the total or a missing SIC, ride along with the record and also
  show on the health page.
- `rdkg ingest --dry-run --sample 20` prints the mapped records and the validation report without writing anything.
  The skill (§6) iterates with this.
- Identity: `claim_id` comes from the source if present. If not, it's a stable hash of company number, period and
  version. Resubmissions link on company number + period.

### 3. Stages and one CLI

The existing scripts stay where they are. They are wrapped as stages with explicit inputs and outputs under
`RDKG_DATA_DIR`:

| Stage | Wraps | Needs |
|---|---|---|
| `ingest` | new | inbox |
| `extract` | `extract_packs.py`, `extract_trade.py`, `assess_aif.py` | LLM |
| `concepts` | `fingerprint/wikiconcepts/link.py` (+ `link_more.py` for SIC and trade) | Wikipedia aliases, embeddings |
| `conceptgraph` | `graph.py all`, `explore.py` | Wikipedia pagelinks, embeddings, LLM (labels) |
| `build` | `kg/build.py` (graph + D/R rules) | embeddings (or `--no-embed`) |
| `export` | `kg/export.py` | |
| `serve` | `kg/serve.py` | |

- `rdkg run [stage…|--all] [--from stage]`, `rdkg status`, `rdkg doctor`, `rdkg config`, and `rdkg wiki
  fetch|build|bundle|import`.
- Each stage writes `runs/<run_id>/<stage>.json` with: the hash of its inputs, its outputs, counts, LLM calls and
  tokens, warnings, errors, the duration, the git SHA, and the config fingerprint. Stages skip when their inputs
  haven't changed. The existing content-hash caches already make reruns cheap.
- Steps that only make sense on synthetic data (`evaluate.py`, cohort generators) are skipped automatically unless a
  truth file is present.
- `rdkg run --all` is also the Connect scheduled job. A second process can't run against the same data dir at the same
  time, because of a lock file.

### 4. Wikipedia data in an airgapped prod

There are two routes, and config chooses between them:

1. **Connected:** `rdkg wiki fetch` downloads the three `.sql.gz` files and the pagelinks from
   `$RDKG_WIKI_DUMP_BASE_URL/$DATE/`, verifies the SHA-1s (the logic already in `build_aliases.py` / `manifest.json`),
   then `rdkg wiki build`.
2. **Airgapped (expected for prod):** the bundle is built once on the desktop. `rdkg wiki bundle` writes a versioned,
   checksummed tarball of `aliases.sqlite` plus the pagelinks DuckDB, about 7 GB, with its manifest. It goes into the
   organisation's artifact store, and `rdkg wiki import` (from `RDKG_WIKI_BUNDLE_URL`, or a path) installs it. The
   concept graph is recomputed per cohort in prod, because its core is the claims' own concepts, so it needs pagelinks
   and not just aliases.

If neither is available, `RDKG_FEATURES` without `concepts` builds everything else. R38 and the Concepts pages say
"not configured", rather than breaking.

### 5. Health and info page

`rdkg/health.py` is one implementation used in two places: by `rdkg doctor` (CLI, exit code ≠ 0 on failure) and by
the server (`GET /health` as JSON, 200 or 503, for monitoring; `GET /info.html` as a GOV.UK-style page). Each check
returns an id, a status (`ok` / `warn` / `fail` / `disabled`), a measured value, a message, and **a "how to fix" line
linking to the troubleshooting section of the runbook** that matches that id.

| Area | Checks |
|---|---|
| Config | Every setting, its value (masked) and source. Required settings that are missing. Paths that exist and are writable. Free disk space. |
| LLM | DNS and TLS to the base URL (catches CA bundle problems). Auth (`/v1/models` gives 401 or 200). The configured model is listed. An on-demand 1-token completion that also tests JSON output, with latency. It runs only when the button is pressed or with `doctor --live`, so page loads cost nothing. |
| Embeddings | The endpoint returns a vector. Its dimension matches the cached vectors. Cache hit rate for the current inputs. |
| Wikipedia | `aliases.sqlite` and the pagelinks DB are present and open, with the dump date, manifest checksums and row counts. Whether the date matches `RDKG_WIKI_DUMP_DATE`. |
| Data | Inbox file count. When the last ingest ran, how many records it accepted and rejected, and the top rejection reasons with links to the records. Whether the inputs are newer than the last build (stale). |
| Stages | For each stage: last run, status, duration, counts, errors, LLM tokens spent. |
| Graph | The store opens. Triple count. Rule hit counts against the expected ranges recorded in config, which flags a rule that has gone silent or explodes on new data. Rule parse or execution errors. |
| Runtime | Git SHA, Python and package versions, enabled features, whether the Connect base URL was detected. |

On Connect, `serve.py` moves from the stdlib server to a small ASGI app (Starlette or FastAPI, whichever Artifactory
has), which Connect can host. It follows the `posit-connect` skill: `<base href>` injection, relative URLs, no CDN, and
`connect-check.mjs` run in CI-equivalent local checks. The info page shows config but never secrets. It can be
restricted to an admin group through `RStudio-Connect-Credentials`.

### 6. Agent skill: `.claude/skills/rdkg-ingest/`

`SKILL.md` and helper scripts let an agent take "here is a new drop of submissions" through to a working site:

1. Preflight: `git fetch && git status`, then `rdkg doctor`. If it isn't green, fix the environment first, using the
   troubleshooting table.
2. Profile the new files with `scripts/sniff.py <file>`, which reports encoding, delimiter, header row, column stats,
   sample values, money and date formats, and front matter. Only the profile goes into the conversation, not whole
   records.
3. Pick an existing mapping, or copy the closest one and adapt it. Then iterate `rdkg ingest --dry-run` until
   rejections are explained. **Fixes go in the mapping or an adapter, never into the raw files.**
4. `rdkg run --all`, then read `rdkg status` and `/health`. For each failure, apply the troubleshooting entry, rerun
   from that stage, and repeat.
5. Report: records in, accepted and rejected (with reasons), stages run, tokens spent, findings by rule against the
   previous run, and anything left open.
6. Commit the new mapping or adapter, plus a fixture made from **synthetic** rows in the same shape, and push. Never
   commit anything from `RDKG_DATA_DIR`.

Guardrails written into the skill:

- Use only the configured endpoint.
- No test models against real data.
- Stay inside the token budget.
- Don't quote taxpayer records in chat beyond what's needed to diagnose a problem.
- Never weaken validation to make a file pass; add a mapping rule and record why.

The skill's evals use deliberately messy synthetic files: Windows-1252 encoding, `;` delimiters, merged headers,
£ formatting, a long project layout, and md files without front matter.

### 7. Docs

- `docs/RUNBOOK.md`: a fresh clone to a running site in prod and on a laptop, with install from Artifactory,
  setting env vars, the Wikipedia bundle, the first run, scheduled runs, upgrades, and rollback by pointing to the
  previous run's store. It ends with **a troubleshooting table keyed by health check id**: symptom, cause, fix.
- `docs/ingest-formats.md`: the canonical schema, a worked example of writing a mapping, and the adapter interface.
- `docs/configuration.md` and `.env.example`, both generated.
- Update `kg/README.md` to point at these and drop the hard-coded paths.

### 8. Data safety

- `RDKG_DATA_DIR` sits outside the repo by default in prod. `.gitignore`, plus a pre-commit hook, refuse anything
  under it and any `*_raw/` cache that isn't in the synthetic paths.
- LLM provenance caches (full prompts and responses) move under `RDKG_DATA_DIR/cache`, because they contain taxpayer
  text. The synthetic ones stay committed where they are.
- Logs record ids and counts, never record text.

## Milestones

| # | Deliverable | Proves |
|---|---|---|
| 1 | `rdkg/config.py` used by every script. One HTTP client for chat and embeddings (fixing the `/embeddings` vs `/v1/embeddings` split). `rdkg config`. Generated `.env.example`. | Everything is configurable by env vars, and the synthetic build is unchanged (golden test). |
| 2 | Canonical schema, the csv/md/jsonl adapters, YAML mappings, the synthetic cohorts as mappings, `rejected/`, `--dry-run`. | A new format is a YAML file. |
| 3 | Stage runner, run records, `RDKG_DATA_DIR` layout, `rdkg run/status`, feature flags. | One command, rerunnable and incremental. |
| 4 | `health.py`, `rdkg doctor`, `/health`, `/info.html`. Stub-endpoint tests for each failure mode (401, 404 from a double slash, unknown model, TLS, dimension mismatch, missing wiki). | Every failure is named and has a fix. |
| 5 | `rdkg wiki fetch/build/bundle/import`. | Concepts work airgapped. |
| 6 | ASGI server, Connect compatibility (connect-check), offline-dependency check. | It deploys to prod. |
| 7 | RUNBOOK, ingest-formats, troubleshooting. The `rdkg-ingest` skill with evals. | Someone else, or an agent, can run it. |

Milestones 1–4 are the core. After them the pipeline runs on real CSV and Markdown with a health page. Each milestone is
checked locally from a fresh clone before it's pushed. The repo is private, so there's no CI on push.

## Open questions

1. Is prod the airgapped Posit Connect, and where can a 30–90 minute batch job run: a Connect scheduled document,
   Workbench, or a VM?
2. Does the organisation's endpoint serve **embeddings**, and which model? If it doesn't, the choice is a local
   sentence-transformers model from Artifactory (`RDKG_EMBED_PROVIDER=local`, about 1 GB of model and CPU time) or
   running without similarity and concepts.
3. Can prod download from `dumps.wikimedia.org` or an internal mirror, or must a ~7 GB bundle be carried in through the
   artifact store?
4. What do the real submissions look like? Even one header row or a redacted sample per format would be enough to
   write the first mappings against.
5. Will prod volumes be around this cohort (259 returns) or much larger? That decides whether the in-process numpy
   nearest-neighbour step and the oxigraph store need changing.
