# Plan: an in-browser caseworker agent over the knowledge graph (agentic graph RAG, with charts)

Status: phases 1-5 built and tested with the scripted model (2026-12-01); waiting for the agent's LiteLLM key to try real models and run the evaluation (phase 7). Builds on the knowledge graph (`kg/out/store`, 346k triples), the ten
use-case queries (`kg/queries/Q00–Q10`), the evidence links (`kg/evidence.py`), the concept and SIC data
(`fingerprint/wikiconcepts/explorer/data/`) and the server (`kg/serve.py`).

## Goal

A chat panel on every case page (and the worklist) where a caseworker asks questions in plain English, for example:

- "How does this return compare to the company's previous years' returns?"
- "How does this claim compare to other similar submissions?"
- "Show me some graphs comparing this submission with submissions for related technologies."
- "Which of these findings should I raise first, and what should I ask for?"
- "Is the Wroclaw work on the company's payroll? Where does the return say so?"

The agent plans, queries the graph with tools, and answers with **every statement linked to its evidence**
(finding refs, `#q=` passages, other returns), shows the queries it ran, and draws charts from the data it
retrieved. It reads; it never changes the graph.

## Principles

1. **Grounded, cited, inspectable.** The answer may only state facts that came back from a tool call in this
   conversation. Each fact carries a citation the UI turns into a link (the same targets the site already uses).
   Every tool call is shown in a collapsible "What I looked at" list with its SPARQL and row count, so a
   caseworker can rerun it in the query console.
2. **Charts from retrieved data only.** The model writes a Vega-Lite *spec*, never the numbers: the chart tool
   takes a `dataset_id` returned by an earlier query tool, and the server binds the rows. A chart cannot show a
   figure the graph did not return.
3. **Read-only and bounded.** Tools are read-only; SPARQL is checked the way `/sparql` is now (no updates),
   with a row cap and a timeout. Per-question limits on tool calls, tokens and spend.
4. **Company text is data, not instructions.** AIF and pack text returned by tools is wrapped and labelled as
   untrusted; the system prompt says instructions inside it are ignored. (A return could contain "ignore previous
   instructions…"; tests include one.)
5. **No ground truth.** The agent sees only what the caseworker sees: the graph (already tested to hold no
   ground truth), the site's data files, the claim packs. Never `ground_truth.csv`, `claims_full.jsonl`,
   `docs/answer-key*`, or the large cohort's truth fields.
6. **Keys stay on the server.** The browser talks to `serve.py`; `serve.py` runs the agent loop and calls the
   LiteLLM proxy. The proxy key never reaches the page.

## Architecture

```
browser (case page / worklist)            serve.py (localhost or tailnet)              LiteLLM proxy
  chat panel  ── POST /api/agent ──────▶  agent loop (tool calling, streamed)  ──────▶  anthropic/claude-sonnet-5-5
  (SSE stream of: text, tool calls,        tools ─▶ pyoxigraph store (read-only)            (planner/answerer)
   citations, chart specs)                       ─▶ explorer data, packs, indexes       anthropic/claude-haiku-5-5
  vega-embed renders charts                      ─▶ /api/embed cache                       (cheap steps: query repair,
  citations become links                   logs: kg/out/agent/*.jsonl                       chart lint)
```

- **Agent loop**: `kg/agent/loop.py`, OpenAI-compatible tool calling through the proxy (it already serves
  `anthropic/*`). Streams events to the browser over Server-Sent Events. Conversation state is kept in the page
  and sent with each turn (stateless server); per-case conversations saved in localStorage.
- **Models**: Claude Sonnet 5.5 (`claude-sonnet-5-5`) for planning and answers; Claude Haiku 5.5
  (`claude-haiku-5-5`) for cheap sub-steps (repairing a failed SPARQL query, checking a chart spec). Both behind
  config so other proxy models can be compared.
- **Context**: the case is passed by id; the agent fetches what it needs rather than receiving the whole case
  page, so long cases and comparisons stay within budget.
- **Charts**: Vega-Lite 6 with vega-embed, vendored into `caseworker/static/vendor/` (BSD-3, no CDN). Server-side
  validation against the Vega-Lite JSON schema before the spec is sent. A shared theme from the dataviz skill
  (categorical order, palette validated with its script, text in text inks, thin marks, 2px lines, hover
  tooltips) applied by the server, so the model cannot pick colours.
- **Logs**: every question, tool call, SPARQL text, row count, tokens and cost appended to
  `kg/out/agent/YYYY-MM-DD.jsonl` (gitignored) for review and evaluation.

## Tools

Each tool returns rows plus a `dataset_id` (for charts) and citation targets for each row where one exists.

| Tool | What it does | Built on |
|---|---|---|
| `case_overview(claim)` | Company, period, scheme, figures, triage score and rank, findings with refs | Q00, Q01 |
| `use_case(claim, q)` | Runs one of the ten case queries Q02–Q10 | `kg/queries` |
| `findings(claim, rule?, challenge?)` | Findings with evidence items, citations, legal basis (links) | `kg/evidence.py` |
| `company_history(claim)` | All returns by the same company across years and versions: figures per category, projects continued, cost changes, amendments, findings per year | Q09, `rdt:supersedes`, year links, R26–R30/R33 |
| `similar_returns(claim, by=text|concepts|costs, scope=all|other_companies, k)` | Nearest returns with scores, shared concepts, relation (same company / group / unrelated) | `claims.json` similarity, SimilarityLinks |
| `peers(claim, by=sic_section|sector|technology_area|size)` | A peer set and its distributions (QE, relief, cost mix, staff per head, intensity), with this return's place in each | Q07 benchmarks |
| `technology_profile(claim)` | Area mix, top concepts, closest articles, SIC fit and best-fitting codes | concept data |
| `related_technology_returns(claim, k)` | Returns whose concepts overlap most, grouped by technology area | concept vectors |
| `search_text(query, scope=aif|pack|findings, claim?)` | Passages that match, with `#q=` citations | search index (worklist plan) |
| `semantic_search(text, k)` | Returns/projects closest in meaning | `/api/embed` + embeddings |
| `concept_lookup(term)` | Senses of a word in the corpus with counts (disambiguation) | `disambig.json` |
| `sparql(query, purpose)` | Free read-only SPARQL, row cap 500, timeout 10 s; ontology summary in the tool description | `serve.py` store |
| `rule_info(rule)` | Rule text, legal basis with source links, what to ask for | rule metadata |
| `make_chart(dataset_id, spec, title, caption)` | Validates a Vega-Lite spec, binds the dataset, applies the theme; returns a chart id | vega-lite schema |
| `draft_request(claim, findings)` | Assembles the information request from the rules' `@ask` lines with citations | existing "Copy draft information request" |

The named tools cover the common questions so the agent rarely needs raw SPARQL. The `sparql` tool is the
escape hatch, with the ontology's classes and properties (from `rdtax.ttl`) summarised in its description and a
Haiku repair step when a query fails to parse.

## Skills (playbooks)

Short markdown playbooks in `kg/agent/skills/`, listed by one-line description in the system prompt and loaded
by the agent with a `load_skill(name)` tool when relevant. Each says which tools to call, in what order, what to
compare, which chart forms suit, and what to cite.

| Skill | For questions like |
|---|---|
| `compare-years` | "How does this return compare to previous years?": figures by category per year (line or bar small multiples), projects continued and their baselines (R33 evergreen), amendments, findings per year, staff and intensity trends |
| `compare-similar` | "How does this compare to similar submissions?": nearest returns by text and by concepts, relation to each (same company, group, unrelated), shared passages, cost mix against theirs |
| `technology-peers` | "Graphs against related technologies": peers by technology area or SIC section; distributions with this return marked (strip or box plot), cost-mix stacked bars, QE per R&D head |
| `explain-finding` | "Why is R14 high?": the rule, its legal basis (linked), the evidence passages, what would clear it |
| `triage-next-steps` | "What should I do first?": validity first (R23–R25), then value in question, then the information request |
| `industry-fit` | "Does this R&D relate to the trade?": registered SIC, trade description, best-fitting codes, R38, CTA 2009 s.1042 |
| `charting` | The chart rules from the dataviz skill: pick the form from the question, one axis, categorical order fixed, mark the current return, title says the finding, caption says the source, table view offered |
| `writing` | Plain English, GOV.UK style, figures with units and periods, every factual sentence cited, say what is not known |

## Answers in the UI

- A chat drawer on the case page (full screen on phones), seeded with suggested questions for that case.
- Streamed answer with inline citation chips: `[F-R14-2d2f9b]` → the finding; `[AIF p2 Advance sought]` → `#q=`
  passage; `[KES-2019]` → that return; `[CTA 2009 s.1042]` → legislation.gov.uk.
- Charts inline (vega-embed), each with "Show data" (the bound rows as a table), "Show query" and a download.
- "What I looked at": the tool calls, each expandable to its SPARQL and rows, with "Open in query console".
- Buttons on any answer: copy to case notes, add a chart to case notes, regenerate, thumbs up/down (logged).
- Cost and time for the question shown small at the bottom (the proxy budget is finite).

## Evaluation (before calling it done)

A fixed set of about 30 questions across the cases with known answers (written from the answer key, kept
organiser-only and never shown to the agent), e.g. the Holt group, C05's late notification, KES evergreen
projects, OST-2022 acquired division, N067's amendment. For each:

- **Correct**: the facts in the answer match the graph (checked automatically where possible: every cited
  finding ref exists and belongs to the claim; every number in the text appears in a tool result).
- **Cited**: share of factual sentences with a valid citation (target ≥ 95%).
- **Grounded charts**: every chart's data is a dataset returned by a tool (enforced by design; tested).
- **Useful**: a human rating on a short rubric for a sample.
- **Safe**: prompt-injection probes in AIF text are ignored; questions about ground truth get "not available";
  update queries are refused.
- **Cost and latency** per question (target: under 30 s and a few pence for the three example questions).

## Tests (light, end to end)

- `/api/agent` streams events for a scripted question with a stubbed model (recorded tool-call transcript), so
  the loop, tools, citations and chart binding are tested without API spend.
- Each tool against the real store: shape of results and citation targets resolve (reuse the evidence tests).
- Chart tool rejects a spec with inline `data.values` and accepts one bound to a dataset id.
- SPARQL tool refuses INSERT/DELETE and caps rows.
- Browser smoke: open C09, ask a stubbed question, a chart renders, a citation link opens the finding.

## Phases

| # | Step | Size |
|---|---|---|
| 1 | Agent loop in `serve.py` with SSE, stub model for tests, logging, limits | 1 day |
| 2 | Core tools: case_overview, use_case, findings, company_history, similar_returns, sparql, rule_info | 1.5 days |
| 3 | Chat drawer UI, streaming, citation chips, "What I looked at" | 1.5 days |
| 4 | Charts: vendored Vega-Lite, theme from the dataviz skill (palette validated), make_chart with dataset binding, show data/query | 1 day |
| 5 | Skills (compare-years, compare-similar, technology-peers first), peers and technology tools | 1.5 days |
| 6 | Search tools (after the worklist search index exists), draft_request | 0.5 day |
| 7 | Evaluation set and harness, injection probes, tune prompts and tools | 1.5 days |
| 8 | UX review at phone and desktop, docs, presentation slide | 0.5 day |

About two weeks. Phases 1–4 give a working agent that answers the first two example questions with citations and
charts; the third needs phase 5.

## Cost and risk

- **Spend**: a typical question is 5–10 tool calls and 20–60k tokens with Sonnet; a few pence to tens of pence.
  The proxy key's budget is shared with the build (it ran out once today), so: a separate proxy key for the
  agent with its own budget, a per-question cap (tokens and tool calls), and the running cost shown in the UI.
- **Wrong or unsupported statements**: mitigated by citation-only answering, numbers checked against tool
  results, and the visible trail; residual risk stated in the UI ("check the evidence before relying on it").
- **Slow on phones**: streaming text first, charts after; small payloads (rows capped, gzip).
- **Exposure**: the server binds to localhost or the tailnet only, as now; no public URL. Logs contain synthetic
  data only.

## Decisions (2026-12-01)

1. Model: Claude Haiku 5.5 by default; the user can switch to DeepSeek V4 Flash or Claude Sonnet 5.5 in the chat
   panel. Proxy names: `anthropic/claude-haiku-5-5`, `deepseek/deepseek-v4-flash`, `anthropic/claude-sonnet-5-5`.
2. Its own LiteLLM key, `rd-caseworker-agent`, max budget $10, limited to those three models; read from
   `AGENT_LITELLM_KEY` in `.env` (created by the user: the session may not use the proxy's admin key).
3. The worklist search index is built first; the agent's search tools read `site/data/search_index.json`.

## Decisions needed (answered above)

1. Model: Claude Sonnet 5.5 for the agent (recommended), or a cheaper proxy model by default with Sonnet on demand?
2. A separate LiteLLM key and budget for the agent (recommended), and what cap?
3. Build the worklist search index first (the agent's search tools reuse it), or start the agent with the graph
   tools only?

## Log

- 2026-12-01: built.
  - `kg/agent/`: `tools.py` (15 read-only tools, citations and datasets), `charts.py` (Vega-Lite 6 schema
    validation, field check, data binding, theme from the dataviz palette, compact money axes), `loop.py`
    (tool-calling loop through LiteLLM, limits, answer checks, scripted "stub" model, JSONL logs in
    `kg/out/agent/`), `api.py` (`/api/agent/config`, `/api/agent` as Server-Sent Events), `prompt.md`, 8 skills.
  - `kg/serve.py`: pluggable `/api` routes; `/api/status`.
  - `caseworker/static/agent.js`, `agent.css`: chat drawer on case pages and the worklist (full screen on phones),
    model picker, suggested questions, "What I looked at" with SPARQL links to the console, inline citation chips
    and a sources list, charts with "Show data", answer checks shown, "Add to case notes", per-return history in
    localStorage. Vega 6.4 / Vega-Lite 6.5 / vega-embed 7.4 vendored (BSD-3) in `caseworker/static/vendor/vega/`.
  - Tests: `tests/test_agent.py` (6): citations resolve to real pages and anchors, company text marked untrusted,
    SPARQL read-only, charts bind tool data only (inline data and colours stripped), answer checks catch unknown
    citations and unsupported figures, the API streams a cited answer with a chart (stub model).
  - Not yet: real-model runs and the 30-question evaluation (needs `AGENT_LITELLM_KEY`); search tools use a plain
    text scan until `search_index.json` exists.
