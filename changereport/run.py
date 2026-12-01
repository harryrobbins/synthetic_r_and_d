# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Resubmission change report: what changed between an original R&D claim and its amendment.

One command, from the repo root:

    uv run changereport/run.py                 # every original/amendment pair in data/aif_cohort/claims.jsonl
    uv run changereport/run.py --pair N051     # one pair, named by the amended claim's id
    uv run changereport/run.py --limit 5       # the first five pairs
    uv run changereport/run.py --offline       # no LLM: figures, projects and rule-based text diff only
    uv run changereport/run.py --controls      # also diff each original against its same-facts wording variant
                                               #   (noise test; written to reports/controls/)

Reads ONLY data/aif_cohort/claims.jsonl (the tool-visible export). Claims are paired on company number + UTR +
accounting period, ordered by submission date and version; `supersedes` and organiser files are never read.

Layers: 1 figures (figures.py, deterministic) -> 2 projects (projects.py, token cosine) -> 3 narrative (narrative.py,
one LLM call per changed project pair, verbatim quotes verified) -> 4 link and rank (linkrank.py) -> render.py.

LLM: the LiteLLM proxy in the repo's .env (model AIF_MODEL, or CHANGEREPORT_MODEL), concurrency <= 8,
every response cached in changereport/cache/ by prompt hash, so reruns are free.

Writes changereport/reports/<amended_id>.json and .md, and changereport/index.md.
"""
import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import figures  # noqa: E402
import linkrank  # noqa: E402
import llm  # noqa: E402
import narrative  # noqa: E402
import projects  # noqa: E402
import render  # noqa: E402

ROOT = HERE.parent
CLAIMS = ROOT / "data" / "aif_cohort" / "claims.jsonl"
OUT = HERE / "reports"
MAX_WORKERS = 8


def project_pairs(old, new, rows):
    po, pn = old.get("projects") or [], new.get("projects") or []
    out = []
    for r in rows:
        o = po[r["old_index"]] if r["old_index"] is not None else None
        n = pn[r["new_index"]] if r["new_index"] is not None else None
        out.append({"row": r, "old_project": o, "new_project": n})
    return out


def analyse(old, new):
    fig = figures.figures_layer(old, new)
    rows = projects.align(old, new)
    pps = project_pairs(old, new, rows)
    for pp in pps:
        pp["prep"] = narrative.prepare(pp)
    return {"old": old, "new": new, "fig": fig, "rows": rows, "pps": pps}


def run_llm(analyses, offline=False):
    jobs = []
    for a in analyses:
        for pp in a["pps"]:
            pp["llm_results"], pp["llm_errors"] = [], []
            for u in pp["prep"]["users"]:
                jobs.append((pp, u))
    todo = [j for j in jobs if llm.cached(narrative.SYSTEM, j[1]) is None]
    print(f"narrative: {len(jobs)} LLM prompts, {len(jobs) - len(todo)} cached, {len(todo)} to call"
          + (" (offline: skipped)" if offline else ""), file=sys.stderr)

    def one(job):
        pp, u = job
        try:
            return pp, llm.call_json(narrative.SYSTEM, u, check=narrative.check_result(pp["prep"], u),
                                     meta={"pair": pp.get("pair_id"), "project": (pp["new_project"] or pp["old_project"] or {}).get("project_name")},
                                     offline=offline), None
        except Exception as e:  # keep going: uncovered sentences fall back to rule-based items
            return pp, None, str(e)[:300]

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(one, j) for j in jobs]
        for k, f in enumerate(as_completed(futs), 1):
            pp, res, err = f.result()
            if res is not None:
                pp["llm_results"].append(res)
            if err:
                pp["llm_errors"].append(err)
                print(f"  LLM error ({pp.get('pair_id')}): {err}", file=sys.stderr)
            if k % 10 == 0 or k == len(jobs):
                print(f"  {k}/{len(jobs)} done ({time.time() - t0:.0f}s)", file=sys.stderr)


def build_report(a):
    old, new, fig, rows = a["old"], a["new"], a["fig"], a["rows"]
    all_items, statement_diff, qstats = [], [], {}
    hidden = {"unchanged": 0, "reworded": 0}
    llm_status = {"calls_needed": 0, "llm_errors": 0}
    for pp in a["pps"]:
        prep = pp["prep"]
        llm_status["calls_needed"] += len(prep["users"])
        llm_status["llm_errors"] += len(pp.get("llm_errors") or [])
        merged = {"items": [it for res in (pp.get("llm_results") or []) if isinstance(res, dict) for it in (res.get("items") or [])]}
        items, qs = narrative.finish(prep, merged)
        for k, v in qs.items():
            qstats[k] = qstats.get(k, 0) + v
        r = pp["row"]
        pname = r["new_name"] or r["old_name"]
        for it in items:
            it["project"] = pname
            it["align_status"] = r["status"]
        hidden["unchanged"] += sum(d["unchanged"] for d in prep["fields"].values())
        hidden["reworded"] += sum(1 for it in items if it["label"] == "reworded" and not it.get("numbers_changed"))
        all_items += items
        for f in figures.TEXT_FIELDS:
            vis = [it for it in items if it["field"] == f and it in linkrank.visible(items)]
            statement_diff.append({"project": pname, "align_status": r["status"], "field": f,
                                   "sentences_before": prep["fields"][f]["n_old"], "sentences_after": prep["fields"][f]["n_new"],
                                   "unchanged": prep["fields"][f]["unchanged"],
                                   "items": [{k: v for k, v in it.items() if k not in ("old_sentences", "new_sentences", "project", "align_status")}
                                             for it in vis]})
    cands, links, triage, triage_np = linkrank.build(old, new, fig, rows, all_items)
    b = fig["bridge"]
    bo, bn = old.get("claimed_benefit"), new.get("claimed_benefit")
    filing = [p for p in fig["process"] if p["kind"] != "agent_changed"]
    header = {
        "company": new.get("company_name") or old.get("company_name"), "company_number": new.get("company_number"),
        "utr": new.get("utr"), "period": f"{new.get('accounting_period_start')} to {new.get('accounting_period_end')}",
        "original_id": old["claim_id"], "amended_id": new["claim_id"],
        "version_before": old.get("version"), "version_after": new.get("version"),
        "filed_before": old.get("submission_date"), "filed_after": new.get("submission_date"),
        "agent_before": figures.agent_label(old), "agent_after": figures.agent_label(new),
        "scheme_before": old.get("scheme"), "scheme_after": new.get("scheme"),
        "qe_before": b["qe_before"], "qe_after": b["qe_after"],
        "intensity_before": old.get("rd_intensity"), "intensity_after": new.get("rd_intensity"),
        "benefit_before": bo, "benefit_after": bn, "benefit_change": (bn or 0) - (bo or 0),
        "filing_notes": "; ".join(c["headline"].replace("Filing circumstances: ", "") for c in cands if c["type"] == "process"),
    }
    top = [c for c in cands if c["type"] != "process"][:5]
    rest = [c for c in cands if c not in top]
    return {
        "header": header, "triage_score": triage, "triage_score_without_filing_signals": triage_np,
        "items_to_decide": top, "other_flags": rest, "cost_bridge": b, "links": links,
        "figures": {k: fig[k] for k in ("fields", "staff", "implied_staff_cost", "thresholds", "process")},
        "projects": rows, "statement_diff": statement_diff, "hidden_counts": hidden,
        "counts": {"listed_statement_changes": sum(len(s["items"]) for s in statement_diff),
                   "by_label": _count(all_items)},
        "quote_verification": qstats, "llm": llm_status,
    }


def _count(items):
    out = {}
    for it in items:
        out[it["label"]] = out.get(it["label"], 0) + 1
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pair", help="amended claim id(s), comma-separated (e.g. N051 or N051,N059); default all pairs")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--offline", action="store_true", help="no LLM calls; uncached project pairs use rule-based items")
    ap.add_argument("--controls", action="store_true", help="also run original-vs-wording-variant control pairs")
    ap.add_argument("--claims", default=str(CLAIMS))
    args = ap.parse_args()

    records = figures.load(args.claims)
    pairs = figures.pair_claims(records)
    if args.pair:
        want = set(args.pair.split(","))
        pairs = [p for p in pairs if p[1]["claim_id"] in want]
        if not pairs:
            raise SystemExit(f"no pair with amended claim {args.pair}")
    if args.limit:
        pairs = pairs[:args.limit]
    controls = figures.variant_pairs(records) if args.controls else []
    offline = args.offline or not llm.available()
    if not llm.available():
        print("No proxy credentials found: running deterministic layers only.", file=sys.stderr)
    print(f"{len(pairs)} pairs" + (f" + {len(controls)} control pairs" if controls else "") + f"; model {llm.model_name()}", file=sys.stderr)

    analyses = []
    for old, new in pairs + controls:
        a = analyse(old, new)
        a["control"] = (old, new) in controls
        for pp in a["pps"]:
            pp["pair_id"] = new["claim_id"]
        analyses.append(a)
    run_llm(analyses, offline=offline)

    OUT.mkdir(exist_ok=True)
    (OUT / "controls").mkdir(exist_ok=True)
    index_rows = []
    for a in analyses:
        rep = build_report(a)
        rid = a["new"]["claim_id"]
        d = OUT / "controls" if a["control"] else OUT
        (d / f"{rid}.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False, default=str))
        (d / f"{rid}.md").write_text(render.report_md(rep))
        if not a["control"]:
            h = rep["header"]
            top = rep["items_to_decide"][0] if rep["items_to_decide"] else None
            index_rows.append({**{k: h[k] for k in ("amended_id", "original_id", "company", "benefit_before", "benefit_after", "benefit_change")},
                               "triage": rep["triage_score"],
                               "top": f"{render.TYPE_LABEL.get(top['type'], top['type'])}: {top['headline']}" if top else "—"})
    if not args.pair and not args.limit:
        index_rows.sort(key=lambda r: -r["triage"])
        (HERE / "index.md").write_text(render.index_md(index_rows))
    s = llm.STATS
    print(f"LLM this run: {s['calls']} calls, {s['cache_hits']} cache hits, {s['failures']} failed attempts, "
          f"{s['prompt_tokens']} prompt + {s['completion_tokens']} completion tokens", file=sys.stderr)


if __name__ == "__main__":
    main()
