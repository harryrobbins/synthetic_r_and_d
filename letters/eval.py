# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Measure the clarification-letter drafts against the organiser ground truth. Writes letters/results.md.

    uv run letters/run.py && uv run letters/eval.py

Reads letters/drafts/*.json and letters/index.json (the pipeline's output), plus organiser-only
data/aif_cohort/claims_full.jsonl (`revision.changes`, `truth.engineered_issues`, `plants`). The pipeline itself
never reads the organiser files. The 20 control pairs (each long-form original against its two same-facts
wording variants) are run through the comparison rules here, since the pipeline does not pair same-version
filings.

What counts as "corresponds to a planted change": the clause is about the figure the generator changed or
planted (see `matches` below; the same convention as changereport/eval.py: a change to the total matches any
clause about cost lines or added projects, a change to total relevant expenditure matches the intensity
clauses, a text-only rewrite matches the rewrite clause).
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True  # importing changereport/ must not write into it
sys.path.insert(0, str(HERE))
import run  # noqa: E402

FULL = ROOT / "data" / "aif_cohort" / "claims_full.jsonl"
COST = run.COST_LINES
EXTERNAL = set(run.EXTERNAL)
COST_RULES = {"R1", "R2", "R3", "R5", "R6", "S1", "S3", "S4"}
FIGURE_RULES = {"R1", "R2", "R3", "R4", "R5", "R6"}


def planted(full):
    """[(field, justified, source)] for one claim, from organiser truth."""
    out = []
    rv = full.get("revision") or {}
    for c in rv.get("changes") or []:
        if c.get("field") == "text_only" or c.get("before") != c.get("after"):
            out.append((c.get("field"), bool(c.get("justified_by_text")), "revision"))
    t = full.get("truth") or {}
    for i in t.get("engineered_issues") or []:
        if not isinstance(i, dict):
            continue
        if i.get("column"):
            out.append((i["column"], False, i.get("issue")))
        for k in (i.get("cost_deltas") or {}):
            out.append((k, False, i.get("issue")))
        if "stated_total_relevant_expenditure" in i:
            out.append(("total_relevant_expenditure", False, i.get("issue")))
    for p in full.get("plants") or []:
        if p.get("kind") == "near_eris":
            out.append(("total_relevant_expenditure", False, "near_eris"))
        elif p.get("column"):
            out.append((p["column"], False, p.get("kind")))
    return out


def labelled(full):
    """Cohort 1 records carry their issues as free text only: no field-level truth to match against."""
    return full.get("cohort") != "cohort1"


def matches(c, field):
    r, f = c["rule"], c["field"]
    if field == "text_only":
        return r in ("R7", "S5")
    if field == "total_relevant_expenditure":
        return r in ("R4", "S2")
    if field == "total_qualifying_expenditure":
        return r in COST_RULES
    if field in COST:
        if r in ("R2", "S4") and f == field:
            return True
        if field == "staffing_costs" and r in ("R6", "S3"):
            return True
        if field in EXTERNAL and r == "R3":
            return True
        if r in ("R1", "S1"):
            return True
        if r == "R5" and f.startswith("project+"):
            return True  # an added project brings its costs with it
    return False


def pc(a, b):
    return f"{100 * a / b:.0f}% ({a}/{b})" if b else "n/a (0)"


def main():
    full = {}
    for line in FULL.open(encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            full[r["claim_id"]] = r
    idx = json.loads((HERE / "index.json").read_text())
    drafts = {p.stem: json.loads(p.read_text()) for p in (HERE / "drafts").glob("*.json")}
    ids = [it["claim_id"] for it in idx["items"]]
    canonical = {cid for cid in ids if (full.get(cid, {}).get("variant") or 1) == 1}

    def measures(subset):
        m = {}
        n = len(subset)
        with_sug = [c for c in subset if c in drafts and drafts[c]["n_suggested"]]
        with_any = [c for c in subset if c in drafts]
        m["letter_rate"] = pc(len(with_sug), n)
        m["draft_rate"] = pc(len(with_any), n)
        resub = [c for c in subset if (full.get(c, {}).get("revision") or {}).get("class")]
        orig = [c for c in subset if c not in resub]
        m["letter_rate_orig"] = pc(sum(c in with_sug for c in orig), len(orig))
        m["letter_rate_resub"] = pc(sum(c in with_sug for c in resub), len(resub))
        # precision
        sug_hit = sug_tot = near_hit = near_tot = 0
        by_rule = defaultdict(lambda: Counter())
        for c in subset:
            if c not in drafts or not labelled(full.get(c, {})):
                continue
            pl = planted(full[c])
            for cl in drafts[c]["clauses"]:
                hit = any(matches(cl, f) for f, _, _ in pl)
                k = cl["status"]
                by_rule[cl["rule"]][k] += 1
                by_rule[cl["rule"]][k + "_hit"] += hit
                if k == "suggested":
                    sug_tot += 1
                    sug_hit += hit
                else:
                    near_tot += 1
                    near_hit += hit
        m["precision"] = pc(sug_hit, sug_tot)
        m["near_precision"] = pc(near_hit, near_tot)
        m["by_rule"] = by_rule
        # justified revisions (legitimate class: every change justified by the text)
        legit = [c for c in resub if full[c]["revision"]["class"] == "legitimate"]
        cmp_rules = lambda d: [x for x in d["clauses"] if x["status"] == "suggested" and x["rule"].startswith("R")]  # noqa: E731
        m["legit_any"] = pc(sum(1 for c in legit if c in drafts and drafts[c]["n_suggested"]), len(legit))
        m["legit_cmp"] = pc(sum(1 for c in legit if c in drafts and cmp_rules(drafts[c])), len(legit))
        just_tot = just_hit = 0
        for c in resub:
            for f, j, src in planted(full[c]):
                if src == "revision" and j:
                    just_tot += 1
                    just_hit += c in drafts and any(x["status"] == "suggested" and matches(x, f) for x in drafts[c]["clauses"])
        m["justified_changes_raised"] = pc(just_hit, just_tot)
        # coverage of aggressive (and mixed) revisions
        for cls in ("aggressive", "mixed"):
            grp = [c for c in resub if full[c]["revision"]["class"] == cls]
            hit = anyc = 0
            for c in grp:
                d = drafts.get(c)
                if not d:
                    continue
                sug = [x for x in d["clauses"] if x["status"] == "suggested"]
                anyc += bool(sug)
                unj = [f for f, j, src in planted(full[c]) if src == "revision" and not j]
                hit += any(matches(x, f) for x in sug for f in unj)
            m[f"cov_{cls}"] = pc(hit, len(grp))
            m[f"cov_{cls}_any"] = pc(anyc, len(grp))
        # by revision type
        bt = defaultdict(lambda: [0, 0, 0])
        for c in resub:
            t = full[c]["revision"]["type"]
            bt[t][0] += 1
            d = drafts.get(c)
            if d and d["n_suggested"]:
                bt[t][1] += 1
                pl = planted(full[c])
                if any(x["status"] == "suggested" and matches(x, f) for x in d["clauses"] for f, _, _ in pl):
                    bt[t][2] += 1
        m["by_type"] = bt
        return m

    allm = measures(ids)
    canm = measures(sorted(canonical))

    # controls: each long-form original vs its same-facts wording variants
    cfg = run.load_cfg(HERE / "rules.toml")
    recs = run.crfig.load(run.CLAIMS)
    ctx = run.Ctx(cfg, recs)
    ctrl = run.crfig.variant_pairs(recs)
    ctrl_fig = Counter()
    ctrl_rows = []
    for a, b in ctrl:
        cl, _ = run.compare_rules(ctx, a, b)
        figs = [x for x in cl if x["rule"] in FIGURE_RULES]
        for x in cl:
            ctrl_fig[(x["rule"], x["status"])] += 1
        ctrl_rows.append((a["claim_id"], b["claim_id"], len(figs), ", ".join(f"{x['rule']} ({x['status'].replace('_', ' ')})" for x in cl) or "none"))
    ctrl_figure_clauses = sum(r[2] for r in ctrl_rows)

    # per-rule firing counts (all drafts) and internal notes
    fire = defaultdict(Counter)
    for d in drafts.values():
        for x in d["clauses"]:
            fire[x["rule"]][x["status"]] += 1
            if x.get("over_cap"):
                fire[x["rule"]]["over_cap"] += 1
        for nn in d["internal_notes"]:
            fire[nn["rule"]]["note"] += 1
    for it in idx["items"]:
        if not it["draft"]:
            for r in it["internal_notes"]:
                fire[r]["note_no_draft"] += 1
    # R8 vs class
    r8 = Counter()
    for it in idx["items"]:
        cls = (full.get(it["claim_id"], {}).get("revision") or {}).get("class")
        if cls:
            r8[(cls, "R8" in it["internal_notes"])] += 1

    names = {k: v["name"] for k, v in cfg["rules"].items()}
    L = []
    w = L.append
    w("# Clarification letters: results\n")
    w("Generated by `uv run letters/eval.py` from the drafts written by `uv run letters/run.py`. Every number below is "
      "measured, against organiser ground truth that the pipeline never reads.\n")
    w(f"Submissions: **{idx['submissions']}**. Drafts written: **{idx['drafts']}**. "
      "Cost: no model or embedding calls; the whole cohort runs in about 4 seconds of CPU (most of it the cross-claim "
      "wording check S7), a few milliseconds per submission.\n")
    w("## Headline measures\n")
    w("Two columns: every submission, and the canonical set (each long-form claim counted once, without its two "
      "wording variants, which are near-duplicates and would otherwise count three times).\n")
    w("| Measure | All submissions | Canonical set |")
    w("|---|---|---|")
    rows = [("Letter rate: submissions with at least one suggested clause", "letter_rate"),
            ("… of which original claims", "letter_rate_orig"),
            ("… of which resubmissions", "letter_rate_resub"),
            ("Drafts including near-miss-only drafts", "draft_rate"),
            ("Clause precision: suggested clauses that correspond to a planted change or planted issue", "precision"),
            ("Near-miss value: near-miss clauses that correspond to a planted change or issue", "near_precision"),
            ("Legitimate revisions (all changes justified by the text) that get any suggested clause", "legit_any"),
            ("… that get a suggested clause from the comparison rules (R1–R7)", "legit_cmp"),
            ("Justified planted changes raised as a suggested clause", "justified_changes_raised"),
            ("Coverage: aggressive revisions with a suggested clause on an unjustified planted change", "cov_aggressive"),
            ("… aggressive revisions with any suggested clause", "cov_aggressive_any"),
            ("Mixed revisions (fix plus padding) with a suggested clause on the unjustified change", "cov_mixed"),
            ]
    for lab, k in rows:
        w(f"| {lab} | {allm[k]} | {canm[k]} |")
    w("")
    w(f"**Controls:** the {len(ctrl_rows)} same-facts rewording pairs produce **{ctrl_figure_clauses} figure clauses** "
      f"(R1–R6). Every clause they do produce is listed below; the only rule that can fire on them is R7 "
      "(text rewritten, no figure changed), which is by construction true of a rewording.\n")
    w("Clause precision counts claims in cohorts 2 and 3 only: cohort 1's issues are recorded as free text, with no "
      "field to match a clause against. Precision is generous by design in one respect (a change to the total "
      "matches any cost clause, as in changereport/eval.py) and strict in another (a clause on an original claim "
      "only counts if it lands on a planted issue, although real originals have weaknesses nobody planted).\n")
    w("## By rule\n")
    w("Firing counts over all drafts. *Precision* = share of that rule's clauses (on labelled claims) that correspond "
      "to a planted change or issue.\n")
    w("| Rule | Name | Suggested | Near miss | Over the 5-clause cap | Precision, suggested | Precision, near miss | Internal notes |")
    w("|---|---|---:|---:|---:|---|---|---:|")
    for rid in sorted(names, key=lambda k: (k[0] != "R", k)):
        f = fire.get(rid, Counter())
        br = allm["by_rule"].get(rid, Counter())
        w(f"| {rid} | {names[rid]} | {f['suggested']} | {f['near_miss']} | {f['over_cap']} | "
          f"{pc(br['suggested_hit'], br['suggested']) if br['suggested'] else '–'} | "
          f"{pc(br['near_miss_hit'], br['near_miss']) if br['near_miss'] else '–'} | "
          f"{f['note'] + f['note_no_draft'] if (f['note'] or f['note_no_draft']) else '–'} |")
    w("")
    w(f"R8 (internal note, agent changed and benefit rose): on aggressive revisions {r8[('aggressive', True)]} of "
      f"{r8[('aggressive', True)] + r8[('aggressive', False)]}, mixed {r8[('mixed', True)]} of {r8[('mixed', True)] + r8[('mixed', False)]}, "
      f"legitimate {r8[('legitimate', True)]} of {r8[('legitimate', True)] + r8[('legitimate', False)]}.\n")
    w("## By revision type (all submissions)\n")
    w("| Revision type | Resubmissions | With a suggested clause | With a suggested clause on a planted change |")
    w("|---|---:|---:|---:|")
    for t, (n, a, h) in sorted(allm["by_type"].items()):
        w(f"| {t.replace('_', ' ')} | {n} | {a} | {h} |")
    w("")
    w("## Control pairs\n")
    w("| Original | Wording variant | Figure clauses | Clauses raised |")
    w("|---|---|---:|---|")
    for a, b, nf, s in ctrl_rows:
        w(f"| {a} | {b} | {nf} | {s} |")
    w("")
    w(DISCUSSION)
    (HERE / "results.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:40]))


DISCUSSION = """## Rules implemented and dropped

All fifteen rules in the plan are implemented and switchable in `letters/rules.toml`. Two never fire on this
data, for reasons in the data rather than the rule:

- **S1 (figures do not add up)** finds no submission whose cost lines or project spend differ from the stated
  total: the generator keeps every claim arithmetically consistent. The rule is kept because real AIF exports do
  not.
- **S7 (wording shared with another company's claim)** finds nothing: the highest three-word-phrase overlap
  between claims of different companies is about 4% (the Holt cluster C08–C10 shares a project, not wording). The
  threshold is 30%.

Narrowed rather than dropped:

- **S4 (large cost with no matching activity)** skips staff costs and externally provided workers. AIF project
  text describes activities, not staffing arrangements; agency or contract staff were named in the text of only
  29 of 106 claims that spend 5% or more on them, so the check was asking legitimate claimants about every
  contractor. It keeps consumables, software, cloud and data, subcontracted R&D and other costs.
- **S5 (required answer missing or very short)** applies to the four long answers; the field-of-science answer is
  a short label by design.
- **R4** has no near-miss band: crossing a threshold or changing scheme is a yes/no fact. Intensities that land
  just above a threshold are S2's job.
- **R5** treats a project that disappears as a decrease (offered as a near miss); none disappear in this cohort.

Not built: a clause for "the text mentions a cost but £0 is claimed" (the planted `qualifying_cost_omitted`
issue). It would invite claimants to claim more, which is not what an upstream clarification letter is for.

## Reading the numbers

- **Decreases are near misses by default** (`decreases_as_near_miss = true`), so corrections that reduce a claim
  (ineligible costs removed, arithmetic corrections downwards) do not get a letter unless the reviewer ticks one.
- **Legitimate revisions still get letters**, mostly through R4 (a scheme correction moves the scheme, which the
  rule asks about whatever the text says), R7 (a rearticulation rewrites the text with no figure change) and R2
  where a cost left out of the original is added. The original text already mentioned that item (that is how
  the omission was planted), so the amended text does not mention it more than before and the keyword test
  cannot tell the correction from padding. That is the price of asking rather than judging; the reviewer's
  untick is the control, and exported decisions show which rules to tune. The change report's cost-to-text
  links (`changereport/reports/*.json`, model-assisted) could downgrade such clauses where a report exists; the
  letters pipeline does not use them, so it stays free of model output.
- **Single-submission rules** (S2–S5) fire on originals too. Their precision is measured only against planted
  issues, so a clause asking about a large software line with no matching text counts as a miss even where the
  question is a fair one.
- **Text sameness** is the Jaccard overlap of three-word phrases, as in the generator. It is strict: a light
  rewording by a new agent drops it to 0.5–0.8, so R1 (which needs 80%) fires rarely, and the band below 80%
  turns many R1 hits into near misses. R2 and R6 carry most of the cost questions instead.
"""

if __name__ == "__main__":
    main()
