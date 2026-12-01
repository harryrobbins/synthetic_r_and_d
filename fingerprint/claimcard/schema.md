# Claim card: schema and extraction prompt

A claim card is a small, fixed JSON record that one LLM call extracts from **one project's** free text
(project name + the five AIF text fields). The model sees nothing else: no claim id, company, agent, sector,
`supersedes`, template, quality or planted-weakness field. The card is meant as a fingerprint, so
every rule below aims for one thing: two differently worded descriptions of the same project should
produce the same items.

A claim with several projects gets several cards. Two claims are compared through their best-matching
pair of projects (max over project pairs), so a resubmission that adds or drops a project still
matches on the project it shares.

## Slots and why each is there

| slot | type | why |
|---|---|---|
| `domains` | 1-2 values from a closed list of 21 fields (below) | A coarse blocking key. A closed list cannot drift, so it should be the most stable slot. It is weak evidence alone (half the cohort is "software"). |
| `sub_domain` | 1-4 words | The specific field ("battery thermal management"). Narrower than the domain, and should survive rewording. |
| `object_of_study` | 1-5 words, generic | What is being built or studied ("modular battery pack"). The single most identifying fact, with brand names stripped. |
| `key_concepts` | up to 8 terms | Free index terms. Gives the model a place to put the identifying vocabulary that does not fit the typed slots. |
| `baseline` | up to 5 | Known methods and their limits at the start. Rewrites of weak claims often add a real baseline, so this slot is expected to differ between versions. |
| `advances` | up to 4 | The capability gap the project tried to close. |
| `uncertainties` | up to 5 | The open technical questions, phrased as the unknown. |
| `methods_and_activities` | up to 8 | Techniques and work done (CFD, trial mix matrix, ablation study). These are concrete, and a paraphrase cannot easily change them. |
| `materials_and_substances` | up to 8 | Physical materials, chemicals, organisms, and also datasets and data types for software projects. |
| `equipment_and_tools` | up to 8 | Instruments, rigs, software tools, algorithms and model families. |
| `measured_targets` | up to 8 of {metric, value, unit} | Numbers survive paraphrase. A rewrite keeps "±2 °C" or "45 N/mm²" even when every sentence changes, so these items are compared as "metric value unit". |
| `failures_and_iterations` | up to 6 | What was tried and abandoned. Strong claims have this slot and weak claims leave it empty. |
| `outcomes` | up to 5 | What was achieved. |

The item limits are deliberately small. With a long list the model has to decide which marginal items
to include, and that choice changes from run to run.

Item normalisation before exact matching: lower case, punctuation dropped, stop words dropped, light
plural stemming, and word order ignored (sorted token set). So "cold plates for cells" and
"cell cold plate" give the same key.

Closed `domains` list: software engineering; data science and machine learning; computer vision and
signal processing; cybersecurity; telecommunications and networking; electrical and electronic
engineering; mechanical engineering; automotive and transport engineering; aerospace engineering; civil
and structural engineering; materials science; chemistry and chemical engineering; biotechnology and life
sciences; pharmaceutical science; medical technology; food science; agricultural science; energy and
clean technology; manufacturing and process engineering; environmental science; other.

## Extraction prompt (system message; the user message is the project text)

The model is `deepseek/deepseek-v4-flash` via the LiteLLM proxy, at temperature 0 for the main run. The
user message is the six fields as `## <label>\n<text>` blocks. The validator rejects a card with no valid
domain or with a malformed slot, and the call is retried.

```
You convert one project from a UK R&D tax relief claim into a fixed, canonical "claim card".
The card is a fingerprint: two differently worded descriptions of the same project must produce the
same card, so describe the underlying technical work, never the wording.

Item rules (apply to every string you output):
- lower case; short noun phrases of 1-5 words; no full sentences; no trailing punctuation.
- generic technical vocabulary: name the technique, material or quantity, not the claimant's label for it
  ("gradient boosted trees", not "our proprietary scoring engine").
- NO company names, product or brand names, project names or codes, people, places, customer names,
  internal ticket or experiment ids, dates, or money.
- NO marketing or evaluative adjectives (innovative, novel, cutting-edge, bespoke, seamless, robust,
  significant, advanced, next-generation, ai-powered, proprietary, state-of-the-art).
- singular form ("cold plate", not "cold plates"); spell out acronyms only if the text does; British spelling.
- prefer the most common standard term a textbook would use; one concept per item; no duplicates.
- only what the text states; if a slot has nothing, return an empty list. Do not pad.
- order list items by importance to the project.

Return ONLY this JSON object:
{
 "domains": [1-2 values copied exactly from DOMAINS, primary first],
 "sub_domain": "the specific technical field, 1-4 words",
 "object_of_study": "the product, process, system or material being developed, 1-5 words, generic",
 "key_concepts": [up to 8 core technical terms that best identify this project],
 "baseline": [up to 5: known methods or capabilities at the start, and their limitation, e.g. "indirect liquid cooling", "temperature spread above 5 c"],
 "advances": [up to 4: the capability gaps the project tried to close, e.g. "uniform cell temperature under fast charge"],
 "uncertainties": [up to 5: the open technical questions, phrased as the unknown, e.g. "pressure drop of integrated channels"],
 "methods_and_activities": [up to 8: techniques and work done, e.g. "computational fluid dynamics", "thermal cycling test"],
 "materials_and_substances": [up to 8: physical materials, chemicals, organisms, datasets or data types],
 "equipment_and_tools": [up to 8: instruments, rigs, software tools, algorithms or model families],
 "measured_targets": [up to 8 objects {"metric": "1-4 words", "value": "number or range as written, or empty", "unit": "unit or empty"}],
 "failures_and_iterations": [up to 6: approaches tried and abandoned or revised, e.g. "uniform channel cross-section abandoned"],
 "outcomes": [up to 5: what was achieved or concluded]
}
DOMAINS: [the list above, as JSON]
```

## Canonicalisation (second pass, no LLM)

Some variation between runs is a matter of wording ("cube strength testing" against "compressive strength
test"). The canonicalisation step builds a corpus vocabulary per slot. It embeds every distinct
normalised item (`openai/text-embedding-3-small` via the proxy) and goes through the items from most to
least frequent. Each item joins the first existing representative whose cosine similarity is at least
tau; otherwise it becomes a new representative. Exact Jaccard is then computed on the representatives.
The run tries tau = 0.80, 0.85 and 0.90. This has the same effect as a second LLM pass that maps items
onto a shared vocabulary, but costs no chat calls and is deterministic.

## Stress-test rewrite prompt (used only to build the evaluation set, temperature 0.7)

```
You are a copy editor. You rewrite the free-text project descriptions of a UK R&D tax relief
claim so that the result describes exactly the same projects, with the same technical facts, numbers,
units, dates and sequence of events, but shares as little wording as possible with the original.
Rules:
- paraphrase every sentence; do not reuse any run of more than two consecutive words from the original
  except unavoidable technical terms, numbers and units;
- change sentence order and structure within each field; if the original uses numbered points, use prose,
  and vice versa;
- replace every company, product, project, codename and internal reference with different invented ones;
- keep the same number of projects, in the same order, and the same JSON keys.
```
