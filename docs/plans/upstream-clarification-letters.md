# Upstream checks and clarification letters

Status: plan, 30 November 2026. Prototype to be built in `letters/` and `ui/`.

## Aim

Run cheap automatic checks on every submission before any caseworker sees it. Where a check
fires, draft a letter asking the claimant to clarify. A person reviews each draft: they drop
clauses they disagree with, add clauses that narrowly missed the threshold, and then approve
the letter for sending or reject it.

The letter is a request for clarification, not a compliance check and not a finding. Every
clause states two facts from the claimant's own submissions and asks an open question.

## The cheap design

No language model runs per submission. Three things make that possible.

1. **The figures are structured.** Cost categories, staff, scheme, intensity and benefit are
   fields in the AIF, so comparing them is arithmetic.
2. **Shared wording is enough to say "the text stayed the same".** The fingerprint work found
   that three-word-phrase overlap ranks the right original first for 49 of 50 resubmissions.
   Its weakness is full rewrites, and a full rewrite is by definition not "text unchanged".
3. **Letter wording comes from approved templates.** Each rule owns one clause template with
   slots for the figures. Fixed wording is cheaper, consistent between claimants, and can be
   signed off once by policy and legal.

Cost per submission is therefore a few milliseconds of CPU. A language model is optional and
only at two points, both off by default: the statement-level diff from `changereport/` for
claims a reviewer opens, and a rewording aid in the letter editor.

## Pipeline

```
claims.jsonl ──► pair with earlier submission (company number + UTR + period)
             ├─► single-submission rules ─┐
             └─► versus-earlier rules ────┴─► clauses (score, threshold, evidence)
                                               └─► draft letter JSON ──► review UI ──► decision
```

- **Input:** `data/aif_cohort/claims.jsonl` only (what a tool under test may see).
- **Pairing:** company number, UTR and accounting period, ordered by submission date. This
  matched 60 of 60 pairs in the change-report work.
- **Reuse:** the figures diff and cost bridge in `changereport/run.py` (no model needed), and
  the shared-wording measure from `scripts/aif_cohort/generate.py`.
- **Output:** `letters/drafts/<claim_id>.json`, one per submission with at least one clause
  at or near threshold. Submissions with nothing to ask get no draft.

## Rules

Each rule returns a score, and the config gives it a threshold and a near-miss band. A clause
at or above threshold is **suggested** (ticked by default). A clause inside the band below
threshold is a **near miss** (shown unticked, so the reviewer can add it). Thresholds, bands
and clause wording live in one config file, `letters/rules.toml`, so policy can change them
without touching code.

Starting set. The builder should drop any rule the export's fields cannot support and say so.

### Compared with the earlier submission

| Id | Fires when | Clause asks |
|---|---|---|
| R1 | Total claim changed by at least 5% and £5,000, and the project text is at least 80% the same | Your total claim changed from X to Y but the project description is unchanged. What changed? |
| R2 | One cost category changed materially and the text does not mention that kind of cost any more than before | Category C changed from X to Y. What does the change cover? |
| R3 | The share of external costs (subcontractors plus externally provided workers) moved by 10 points or more | The split between your own staff and external workers changed from A% to B%. Why? |
| R4 | R&D intensity crossed a scheme threshold, or the scheme changed | Your R&D intensity moved from A% to B%, which changes the scheme. Which figures changed? |
| R5 | A project was added or removed | Project P is new in this submission. When did the work take place and why was it left out before? |
| R6 | Staff costs changed but the staff table did not (or the reverse) | Staff costs changed from X to Y with the same staff listed. What changed? |
| R7 | The text was substantially rewritten and every figure is identical | The description has been rewritten but no figure changed. What prompted the amendment? |
| R8 | The agent changed and the benefit rose | Internal note only (see below). |

### On a single submission

| Id | Fires when | Clause asks |
|---|---|---|
| S1 | Cost categories do not add up to the stated total, or project spend does not add up to qualifying expenditure | The figures in sections A and B differ by D. Which is correct? |
| S2 | R&D intensity is within 2 points above a scheme threshold | Please confirm how total relevant expenditure was calculated. |
| S3 | Staff costs are out of line with the staff listed (salaries × R&D share) | Staff costs of X compare with about Y implied by the staff listed. Please explain the difference. |
| S4 | A large cost category has no matching activity in the text (for example cloud or software) | You claim X for C. Which project activity used it? |
| S5 | A required AIF answer is missing or very short | Please describe the uncertainty the project faced. |
| S6 | External share is unusually high against claims in the same sector | Internal note only. |
| S7 | The text shares most of its wording with another company's claim | Internal note only. |

**Internal notes** never go into a letter, because they concern other taxpayers or are
inferences, not facts about this claim. The reviewer sees them beside the draft as context.

## Draft letter format

```
{ claim_id, earlier_claim_id | null, company, period, agent,
  figures: { before, after },              # for the reviewer's side panel
  clauses: [ { rule, status: suggested | near_miss, score, threshold,
               text, evidence: [ {label, before, after} ], impact_gbp } ],
  internal_notes: [ { rule, text, evidence } ],
  opening, closing }                       # fixed template text
```

Clauses are ordered by pound impact. A letter is capped at five clauses by default; the rest
stay available to the reviewer.

## Review interface

A fifth page in the existing `ui/` shell.

- **Queue:** drafts sorted by total pound impact, with status (to review, approved,
  rejected) and filters.
- **Letter:** a live preview of the letter exactly as it would be sent.
- **Clauses:** a checklist beside the preview. Suggested clauses are ticked; near misses are
  listed below, unticked, each showing how far it fell short ("score 4.2%, threshold 5%").
  Each clause shows its evidence, and its wording can be edited and reset.
- **Reviewer's own clause:** a free-text clause can be added.
- **Decision:** approve for sending, or reject with a reason. Approval is blocked with no
  clauses ticked. Both can be undone.
- **Context:** figures before and after, internal notes, and links into the change report
  and fingerprint explorers for the same claim.
- **Record:** every decision keeps who, when, which clauses were kept, dropped, added or
  edited, and the final letter text.

For the prototype the page is static, decisions are kept in the browser, and they can be
exported and re-imported as a JSON file. A shared multi-reviewer queue needs a small backend
and is phase 3.

## How we will know it works

Measured against the organiser ground truth, which the pipeline never reads:

- **Letter rate:** share of submissions that get a draft. Too high and reviewers ignore it.
- **Clause precision:** share of suggested clauses that correspond to a planted change, and
  the share raised on revisions the generator marked as justified by the text.
- **Coverage:** share of aggressive revisions that get at least one suggested clause.
- **Near-miss value:** share of near-miss clauses that correspond to a planted change. If it
  is close to the suggested rate, the threshold is too high.
- **Controls:** the 20 same-facts rewording pairs should produce no figure clauses.

Reviewer decisions are the long-run measure: a rule whose clauses are usually dropped needs
a higher threshold or better wording, and the exported decisions give exactly that data.

## Phases

1. **Rules and drafts** — `letters/run.py`, `letters/rules.toml`, `letters/drafts/`,
   `letters/eval.py`, `letters/results.md`. Deterministic, no model calls.
2. **Review page** — `ui/dist/letters.html` built by `ui/build.py`.
3. **Later, not in this prototype** — shared queue with a backend and sign-in, sending and
   tracking replies, threshold tuning from reviewer decisions, optional model-assisted
   rewording, wording sign-off by policy and legal.

## Risks

- **Legitimate amendments get letters.** Corrections that reduce a claim look the same to
  arithmetic as inflation. Default: clauses about decreases are near misses, not suggestions.
- **Wording that reads as an accusation.** Clauses state figures and ask; they never say
  "unsupported" or "unjustified".
- **Disclosure.** Nothing derived from another company's claim may appear in a letter.
- **Synthetic artefacts.** Resubmissions here copy their tables and identity, which makes
  pairing and R1 easier than they will be on real claims.
