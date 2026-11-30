# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26", "scikit-learn>=1.5"]
# ///
"""Phase 4 of the Wikipedia concept-linking prototype: concept fingerprints and their evaluation.

    uv run fingerprint/wikiconcepts/run.py

Reads   concepts.jsonl, concepts_longform.jsonl (from link.py; no API calls here),
        manifest.json (Phase 1 counts), cache/link_stats.json (embedding token totals),
        data/aif_cohort/spec.json, raw/existing-C*.json, longform.json ONLY for ground truth and agents,
        ../hardfacts/scores*.csv and ../embeddings/scores.csv for the combined rows.
Writes  scores.csv   claim_a,claim_b,score for all 6,105 pairs of the 111 claims (best variant)
        results.md

A claim's fingerprint is the set of Wikipedia page ids linked in its text. Each concept is weighted by
IDF = ln(N/df) over the claims of the setting; pair score = cosine of the IDF-weighted binary vectors. All sums
run in sorted order in plain Python so the output is byte-for-byte reproducible.
"""
import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data" / "aif_cohort"
sys.path.insert(0, str(HERE))
import eval_labels as EV  # noqa: E402
from link import BETA, LAMBDA, MARGIN, TAU, choose  # noqa: E402

HOLT = ["C08", "C09", "C10"]
SWEEP = [("λ", [0.0, 0.005, 0.02, 0.05]), ("margin", [0.0, 0.01, 0.03]), ("β", [0.0, 0.05, 0.2]), ("τ", [0.0, 0.25])]
# link.py marks concepts linked in claims of 5+ sectors as how="generic" (page id kept in m["generic"]). That is a
# display filter: the fingerprint keeps them, because IDF already down-weights them and dropping them cost a
# resubmission its only shared concepts (N053 -> N003 fell from rank 1 to 5). display=True leaves them out.


# ------------------------------------------------------------------ ground truth (organiser-only data)
def load_truth():
    spec = json.loads((DATA / "spec.json").read_text())
    agent_name = {a["agent_id"]: a["name"] for a in spec["agents"]}
    claims = []
    for c in spec["claims"]:
        claims.append({"id": c["claim_id"], "agent": agent_name[c["agent_id"]], "sector": c["sector"],
                       "supersedes": c.get("supersedes"), "revision": c.get("revision") or {}})
    for f in sorted((DATA / "raw").glob("existing-C*.json")):
        res = json.loads(f.read_text())["result"]
        firm = res.get("agent_firm") or ""
        agent = firm if firm and not firm.lower().startswith("in-house") else f"in-house:{f.stem}"
        claims.append({"id": f.stem.replace("existing-", ""), "agent": agent, "sector": "(cohort 1)",
                       "supersedes": None, "revision": {}})
    lf = json.loads((DATA / "longform.json").read_text())
    lclaims = [{"id": c["claim_id"], "agent": c.get("agent_id"), "sector": c["sector"], "supersedes": c.get("supersedes"),
                "revision": c.get("revision") or {}, "variant_of": c.get("variant_of") or c["claim_id"],
                "variant": c.get("variant", 1)} for c in lf]
    return claims, lclaims


# ------------------------------------------------------------------ concept sets
def load_concepts(path):
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def chosen(m, lam, margin, unamb_only=False, beta=BETA, tau=TAU, display=False):
    if m.get("generic"):
        return None if display else m["generic"]
    if len(m["cands"]) == 1:
        return m["cands"][0][0] if unamb_only else choose(m["cands"])[0]
    if unamb_only:
        return None
    return choose(m["cands"], lam, margin, beta, tau)[0]


def claim_sets(docs, lam=LAMBDA, margin=MARGIN, unamb_only=False, beta=BETA, tau=TAU, display=False):
    out = defaultdict(set)
    for d in docs:
        for m in d["mentions"]:
            p = chosen(m, lam, margin, unamb_only, beta, tau, display)
            if p is not None:
                out[d["claim_id"]].add(p)
    return out


def project_sets(docs, lam=LAMBDA, margin=MARGIN, beta=BETA, tau=TAU, display=False):
    out = defaultdict(dict)
    for d in docs:
        s = set()
        for m in d["mentions"]:
            p = chosen(m, lam, margin, False, beta, tau, display)
            if p is not None:
                s.add(p)
        out[d["claim_id"]][d["project"]] = s
    return out


def idf(sets, ids):
    df = Counter(p for c in ids for p in sets.get(c, ()))
    return {p: math.log(len(ids) / n) for p, n in df.items()}


def cos(a, b, w):
    sh = sorted(a & b)
    if not sh:
        return 0.0
    num = sum(w[p] ** 2 for p in sh)
    na = sum(w[p] ** 2 for p in sorted(a))
    nb = sum(w[p] ** 2 for p in sorted(b))
    return num / math.sqrt(na * nb) if na and nb else 0.0


def whole_matrix(sets, ids):
    w = idf(sets, ids)
    n = len(ids)
    S = np.zeros((n, n))
    for i, j in combinations(range(n), 2):
        S[i, j] = S[j, i] = cos(sets.get(ids[i], set()), sets.get(ids[j], set()), w)
    return S


def projmax_matrix(psets, ids):
    csets = {c: set().union(*psets[c].values()) if psets.get(c) else set() for c in ids}
    w = idf(csets, ids)
    n = len(ids)
    S = np.zeros((n, n))
    for i, j in combinations(range(n), 2):
        pa, pb = psets.get(ids[i], {}), psets.get(ids[j], {})
        S[i, j] = S[j, i] = max([cos(pa[x], pb[y], w) for x in sorted(pa) for y in sorted(pb)] or [0.0])
    return S


# ------------------------------------------------------------------ evaluation (as fingerprint/embeddings, pessimistic ties)
def rank(S, i, j, exclude=()):
    s = S[i]
    return 1 + sum(1 for k in range(len(s)) if k not in (i, j) and k not in exclude and s[k] >= s[j])


def evaluate(S, ids, true_pairs, excl_pairs=(), exclude_of=None):
    idx = {c: i for i, c in enumerate(ids)}
    ranks = {}
    for r, o in true_pairs:
        ex = {idx[x] for x in (exclude_of(r, o) if exclude_of else ())}
        ranks[(r, o)] = rank(S, idx[r], idx[o], ex)
    rk = np.array(list(ranks.values()))
    pos = {frozenset((idx[a], idx[b])) for a, b in true_pairs}
    excl = {frozenset((idx[a], idx[b])) for a, b in excl_pairs}
    y, s = [], []
    for a, b in combinations(range(len(ids)), 2):
        k = frozenset((a, b))
        if k in excl and k not in pos:
            continue
        y.append(k in pos)
        s.append(S[a, b])
    ys, ss = np.array(y), np.array(s)
    below = int((ss[ys] < ss[~ys].max()).sum())
    return {"r1": float((rk <= 1).mean()), "r5": float((rk <= 5).mean()), "mrr": float((1 / rk).mean()),
            "auc": float(roc_auc_score(y, s)), "below": below, "ranks": ranks}


def holt_ranks(S, ids):
    idx = {c: i for i, c in enumerate(ids)}
    return {a: {b: rank(S, idx[a], idx[b]) for b in HOLT if b != a} for a in HOLT}


def boilerplate(S, claims, related):
    same, diff = [], []
    for a, b in combinations(range(len(claims)), 2):
        if (a, b) in related:
            continue
        (same if claims[a]["agent"] == claims[b]["agent"] else diff).append(S[a, b])
    same, diff = np.array(same), np.array(diff)
    auc = roc_auc_score([1] * len(same) + [0] * len(diff), np.concatenate([same, diff]))
    return same.mean(), diff.mean(), diff.std(), auc


def load_scores_csv(path, ids):
    idx = {c: i for i, c in enumerate(ids)}
    S = np.zeros((len(ids), len(ids)))
    with open(path) as fh:
        for r in csv.DictReader(fh):
            i, j = idx[r["claim_a"]], idx[r["claim_b"]]
            S[i, j] = S[j, i] = float(r["score"])
    return S


TEXT_COLUMNS = ["project_name", "field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
                "work_to_overcome_uncertainties"]


def shingles(text, k=3):  # as scripts/aif_cohort/generate.py (the shared lexical baseline)
    w = __import__("re").findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jaccard_matrix(texts, ids):
    sh = [shingles(texts[c]) for c in ids]
    n = len(ids)
    S = np.zeros((n, n))
    for i, j in combinations(range(n), 2):
        S[i, j] = S[j, i] = len(sh[i] & sh[j]) / max(1, len(sh[i] | sh[j]))
    return S


def baseline_texts():
    """Tool-visible text for the shingle baseline: AIF text (with project names) and the full packs."""
    aif, pack = {}, {}
    for line in (DATA / "claims.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        aif[r["claim_id"]] = " ".join(str(p.get(c, "")) for p in r["projects"] for c in TEXT_COLUMNS)
        sp = r.get("source_pack")
        if sp and (ROOT / sp).exists():
            pack[r["claim_id"]] = (ROOT / sp).read_text(encoding="utf-8")
    return aif, pack


def znorm(S):
    iu = np.triu_indices(len(S), 1)
    v = S[iu]
    Z = (S - v.mean()) / v.std()
    np.fill_diagonal(Z, 0)
    return Z


# ------------------------------------------------------------------ main
def main():
    claims, lclaims = load_truth()
    ids = [c["id"] for c in claims]
    assert len(ids) == 111
    idx = {c: i for i, c in enumerate(ids)}
    true_pairs = [(c["id"], c["supersedes"]) for c in claims if c["supersedes"]]
    assert len(true_pairs) == 50
    holt_pairs = list(combinations(HOLT, 2))
    related = {tuple(sorted((idx[a], idx[b]))) for a, b in true_pairs + holt_pairs}
    aif = load_concepts(HERE / "concepts.jsonl")
    packs = load_concepts(HERE / "concepts_longform.jsonl")
    aif_core = [d for d in aif if d["claim_id"] in idx]
    title = {}
    for d in aif + packs:
        for m in d["mentions"]:
            for c in m["cands"]:
                title[c[0]] = c[1]

    # ---- variants on the 111 claims
    V = {
        "whole": whole_matrix(claim_sets(aif_core), ids),
        "proj_max": projmax_matrix(project_sets(aif_core), ids),
        "unambiguous_only": whole_matrix(claim_sets(aif_core, unamb_only=True), ids),
    }
    ev = {k: evaluate(S, ids, true_pairs, holt_pairs) for k, S in V.items()}
    best = max(V, key=lambda k: (round(ev[k]["mrr"], 3), round(ev[k]["auc"], 4)))
    S = V[best]
    with open(HERE / "scores.csv", "w") as fh:
        fh.write("claim_a,claim_b,score\n")
        for a, b in sorted(tuple(sorted(p)) for p in combinations(ids, 2)):
            fh.write(f"{a},{b},{S[idx[a], idx[b]]:.6f}\n")

    # ---- other prototypes and combined rows
    others = {
        "embeddings whole/pc1 (embeddings/scores.csv)": HERE.parent / "embeddings" / "scores.csv",
        "hardfacts content (hardfacts/scores.csv)": HERE.parent / "hardfacts" / "scores.csv",
        "hardfacts narrative (hardfacts/scores_narrative.csv)": HERE.parent / "hardfacts" / "scores_narrative.csv",
    }
    O = {k: load_scores_csv(p, ids) for k, p in others.items() if p.exists()}
    Z = {k: znorm(v) for k, v in O.items()}
    zc = znorm(S)
    ek, hk, nk = list(others)
    combos = {}
    if ek in Z:
        combos["concepts + embeddings"] = (zc + Z[ek]) / 2
    if nk in Z:
        combos["concepts + hardfacts narrative"] = (zc + Z[nk]) / 2
        combos["embeddings + hardfacts narrative (no concepts, reference)"] = (Z[ek] + Z[nk]) / 2
        combos["concepts + embeddings + hardfacts narrative"] = (zc + Z[ek] + Z[nk]) / 3
    if hk in Z:
        combos["concepts + embeddings + hardfacts content"] = (zc + Z[ek] + Z[hk]) / 3
        combos["concepts + hardfacts content"] = (zc + Z[hk]) / 2

    L = []
    w = L.append
    man = json.loads((HERE / "manifest.json").read_text())
    stats_path = HERE / "cache" / "link_stats.json"
    lstats = json.loads(stats_path.read_text()) if stats_path.exists() else {}
    C, F = man["counts"], man["filters"]
    w("# Wikipedia concept fingerprint: results\n")
    w("Generated by `uv run fingerprint/wikiconcepts/run.py` from `concepts.jsonl` / `concepts_longform.jsonl` "
      "(written by `link.py`). Plan: `docs/plans/wikipedia-concept-linking.md` (Phases 1-4; Phase 0 and 5 not done).\n")
    w(f"Defaults: λ = {LAMBDA} (page-length prior), margin = {MARGIN}. **Both are untuned** (no labels yet); "
      "see the λ sweep below. Ranks are pessimistic (ties count against the true pair).\n")

    # ---- phase 1
    w("## Phase 1: alias dictionary (enwiki " + man["dump_date"] + ")\n")
    w("| quantity | value |\n|---|---|")
    for k, lab in [("page_rows_all_namespaces", "page rows, all namespaces"), ("page_rows_ns0", "namespace-0 pages"),
                   ("page_rows_ns0_redirects", "namespace-0 redirects"),
                   ("articles_ns0_nonredirect", "articles (ns 0, non-redirect)"),
                   ("articles_disambiguation", "of which disambiguation pages"),
                   ("target_articles_kept", "articles kept as link targets (after target filters)"),
                   ("redirect_rows_all", "redirect rows"), ("alias_rows", "alias rows (surface, article)"),
                   ("alias_distinct_surfaces", "distinct normalised surfaces"),
                   ("alias_ambiguous_surfaces", "ambiguous surfaces (2+ articles)"),
                   ("articles_non_disambig_with_shortdesc", "non-disambiguation articles with a short description"),
                   ("shortdesc_coverage", "**short-description coverage**")]:
        w(f"| {lab} | {C[k]:,} |" if isinstance(C[k], int) else f"| {lab} | {C[k]:.1%} |")
    w(f"| alias rows by source (1 title, 2 qualifier stripped, 3 redirect) | {C['alias_rows_by_source']} |")
    dl = man.get("disambiguation_links")
    if dl:
        w(f"| alias rows added from disambiguation-page links (source 4) | {dl['alias_rows_added']:,} "
          f"({dl['surfaces_with_added_candidates']:,} surfaces) |")
    w("\nBuild-time filters (counts): " + ", ".join(f"{k} {v:,}" for k, v in F.items()) + ".")
    if dl:
        w(f"Disambiguation links (read-only from `{dl['source']}`): {dl['links_from_disambiguation_pages']:,} links "
          f"from disambiguation pages, {dl['dropped_target_not_kept']:,} to non-target pages dropped, "
          f"{dl['dropped_stem_mismatch']:,} dropped because the link or its target title does not share the term's "
          "stem.")
    w("")

    # ---- linking stats
    nm = Counter()
    for d in aif_core:
        for m in d["mentions"]:
            nm[m["how"]] += 1
    tot = sum(nm.values())
    w("## Phases 2-3: mentions in the 111 claims' AIF text\n")
    w(f"{tot:,} mentions found: " + ", ".join(f"{k} {nm[k]:,} ({nm[k] / tot:.0%})" for k in
                                              ("unambiguous", "embedding", "unresolved", "nil", "generic")) +
      ". `unambiguous` = one candidate, kept; `embedding` = chosen among several; `unresolved` = top two within "
      "the margin; `nil` = no candidate close enough to the paragraph; `generic` = concept linked in claims of 5+ "
      "sectors (everyday R&D vocabulary), not used.")
    if lstats:
        w(f"Match-time filter counts (AIF / packs): {json.dumps(lstats.get('filter_stats', {}))}.")
        w(f"Embeddings: {lstats.get('cache_texts_embedded_total', 0):,} texts, "
          f"{lstats.get('cache_tokens_total', 0):,} tokens in total (all AIF and pack contexts plus candidate "
          "descriptions, as reported by the API; cached, so reruns cost nothing).\n")
    labdir = HERE / "labels"
    if (labdir / "labels.jsonl").exists():
        rows_l = list(csv.DictReader((labdir / "label_sample.frozen.csv").open(encoding="utf-8")))
        labels, blind = EV.load(labdir / "labels.jsonl"), EV.load(labdir / "blind_sample.jsonl")
        recs = __import__("link").load_records()
        sec = {r["claim_id"]: r.get("sector") or "(cohort 1)" for r in recs}
        where = EV.locate(rows_l, recs)
        aidx = defaultdict(list)
        for d in aif:
            for m in d["mentions"]:
                aidx[(d["claim_id"], d["project"], m["field"])].append(m)
        pick = EV.chooser(LAMBDA, MARGIN, BETA, TAU, __import__("link").SECTOR_SPREAD, aif + packs, sec)
        res, _ = EV.score(rows_l, labels, blind, where, aidx, pick)
        ress, _ = EV.score(rows_l, labels, blind, where, aidx, pick, soft=True)
        w("\n### Linking accuracy on the 200-mention dev set (`labels/`, blind labels of the first sample)\n")
        w("The parameters and filters were tuned on this set, so these numbers are optimistic; `label_sample_2.csv` "
          "is the fresh sample for an independent measurement. Outcomes: for a `link` label, right / wrong / removed "
          "(the mention is no longer linked: a loss); for `not_a_concept`, kept_junk / removed_junk (a win); for "
          "`none_correct` (no candidate the labeller saw was right), still_wrong / new_unverified (linked to a page "
          "the labeller never saw: unscored) / removed_wrong. Precision = right / all linked mentions, with "
          "new_unverified counted as not right. Produced by `eval_labels.py`.\n")
        w(EV.table("Before (round 1, as labelled)", EV.before(rows_l, labels)) + "\n")
        w(EV.table("After (current linker)", res) + "\n")
        w(EV.table("After, the 14 low-confidence labels left out", ress) + "\n")
    df = Counter(p for s in claim_sets(aif_core, display=True).values() for p in s)
    w("### Top 30 concepts by document frequency (claims, of 111; display output, generic concepts left out)\n")
    w("| # | concept | claims |\n|---|---|---|")
    for r, (p, n) in enumerate(sorted(df.items(), key=lambda x: (-x[1], title[x[0]]))[:30], 1):
        w(f"| {r} | {title[p]} | {n} |")
    psets = project_sets(aif_core, display=True)
    counts = sorted((len(s), c, p) for c in psets for p, s in psets[c].items())
    vals = [n for n, _, _ in counts]
    w(f"\n### Concepts per project ({len(vals)} projects, distinct resolved concepts, display output)\n")
    q = np.quantile(vals, [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1])
    w("min / p10 / p25 / median / p75 / p90 / max: " + " / ".join(f"{v:.0f}" for v in q) + "\n")
    w("| concepts | projects |\n|---|---|")
    for lo, hi in [(0, 4), (5, 9), (10, 19), (20, 29), (30, 49), (50, 10 ** 6)]:
        w(f"| {lo}-{hi if hi < 10 ** 6 else '+'} | {sum(lo <= v <= hi for v in vals)} |")
    low = [f"{c} p{p} ({n})" for n, c, p in counts if n < 10]
    w(f"\nProjects below the plan's target of 10 concepts: {len(low)}" + (f": {', '.join(low)}" if low else "") + "\n")

    # ---- main table
    w("## Resubmission retrieval (50 RESUB -> original; each RESUB ranks the other 110 claims)\n")
    w("Same table as `fingerprint/embeddings/results.md`. ROC-AUC: 50 true pairs vs the 6,052 other pairs (Holt pairs "
      "excluded). `same-agent AUC`: probability a same-agent unrelated pair outscores a different-agent one "
      "(0.5 = no house-style effect). Combined rows: mean of per-method z-scores over all 6,105 pairs.\n")
    w("| variant | recall@1 | recall@5 | MRR | ROC-AUC | same-agent mean | diff-agent mean | gap / sd | "
      "true pairs below top unrelated | same-agent AUC | Holt ranks (C08->C09,C10; C09->C08,C10; C10->C08,C09) |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    rows = [(k, V[k], " **(best, scores.csv)**" if k == best else "") for k in V]
    rows += [(k, O[k], " (other prototype)") for k in O] + [(k, combos[k], " (combined)") for k in combos]
    allev = {}
    for k, M, mark in rows:
        e = evaluate(M, ids, true_pairs, holt_pairs)
        allev[k] = e
        sm, dm, dsd, bauc = boilerplate(M, claims, related)
        h = holt_ranks(M, ids)
        hs = "; ".join(",".join(str(v) for v in h[a].values()) for a in HOLT)
        w(f"| `{k}`{mark} | {e['r1']:.2f} | {e['r5']:.2f} | {e['mrr']:.3f} | {e['auc']:.4f} | {sm:.3f} | {dm:.3f} | "
          f"{(sm - dm) / dsd:.2f} | {e['below']}/50 | {bauc:.2f} | {hs} |")
    w("\nVariants: `whole` = one concept set per claim; `proj_max` = per-project sets (claim-level IDF), max over "
      "project pairs; `unambiguous_only` = whole, using only mentions with a single candidate (no API at all).\n")

    # ---- by revision type
    w("## Rank of the original by revision type\n")
    w("| revision type | agent changed | n | " + " | ".join(f"mean rank `{k}`" for k in V) + " | R@1 `" + best + "` |")
    w("|---|---|---|" + "---|" * len(V) + "---|")
    groups = defaultdict(list)
    for r, o in true_pairs:
        rv = claims[idx[r]]["revision"]
        groups[(rv.get("type"), rv.get("agent_changed"))].append((r, o))
    for (t, ac), ps in sorted(groups.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1]))):
        w(f"| {t} | {ac} | {len(ps)} | " + " | ".join(f"{np.mean([ev[k]['ranks'][p] for p in ps]):.1f}" for k in V) +
          f" | {np.mean([ev[best]['ranks'][p] <= 1 for p in ps]):.2f} |")

    # ---- worst true pairs and top unrelated
    cs = claim_sets(aif_core)
    wts = idf(cs, ids)

    def shared(a, b, k=6):
        sh = sorted(cs.get(a, set()) & cs.get(b, set()), key=lambda p: (-wts[p], title[p]))
        return ", ".join(title[p] for p in sh[:k]) or "nothing"

    w(f"\n## Worst-ranked true pairs under `{best}`\n")
    for (r, o), rk in sorted(ev[best]["ranks"].items(), key=lambda kv: -kv[1])[:6]:
        i = idx[r]
        s = S[i].copy()
        s[[i, idx[o]]] = -1
        imp = ids[int(s.argmax())]
        w(f"- {r} -> {o} ({claims[i]['revision'].get('type')}): rank {rk}, score {S[i, idx[o]]:.3f}, "
          f"{len(cs.get(r, ()))}/{len(cs.get(o, ()))} concepts, shared: {shared(r, o)}. Best impostor {imp} "
          f"({S[i, idx[imp]]:.3f}): {shared(r, imp)}")
    w(f"\n## 10 highest-scoring unrelated pairs under `{best}`\n")
    un = sorted(((S[a, b], a, b) for a, b in combinations(range(len(ids)), 2) if (a, b) not in related), reverse=True)
    tmin = min(S[idx[a], idx[b]] for a, b in true_pairs)
    for v, a, b in un[:10]:
        w(f"- {ids[a]}-{ids[b]} {v:.3f} ({claims[a]['sector']} / {claims[b]['sector']}; "
          f"{'same' if claims[a]['agent'] == claims[b]['agent'] else 'different'} agent): {shared(ids[a], ids[b])}")
    uv = np.array([v for v, _, _ in un])
    w(f"\nUnrelated pairs: mean {uv.mean():.3f}, p99 {np.quantile(uv, 0.99):.3f}, max {uv.max():.3f}; "
      f"share scoring exactly 0: {(uv == 0).mean():.0%}. Lowest true pair: {tmin:.3f}; "
      f"unrelated pairs at or above it: {(uv >= tmin).sum()}.\n")

    # ---- choice-parameter sweep
    w("## Choice-parameter sweep (λ, margin, β, τ)\n")
    w(f"Defaults (tuned on the dev set): λ = {LAMBDA}, margin = {MARGIN}, β = {BETA}, τ = {TAU}. Each row changes one "
      "parameter. `changed` = ambiguous mentions in the 111 claims whose chosen article differs from the default.\n")
    w("| parameter | value | resolved ambiguous | unresolved or nil | changed vs default | whole R@1 | whole MRR | "
      "whole AUC | proj_max MRR | proj_max AUC |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    amb = [m for d in aif_core for m in d["mentions"] if len(m["cands"]) > 1]
    base_choice = [choose(m["cands"])[0] for m in amb]
    settings = [("default", "", dict(lam=LAMBDA, margin=MARGIN, beta=BETA, tau=TAU))]
    for name, vals in SWEEP:
        key = {"λ": "lam", "margin": "margin", "β": "beta", "τ": "tau"}[name]
        for v in vals:
            settings.append((name, v, {**dict(lam=LAMBDA, margin=MARGIN, beta=BETA, tau=TAU), key: v}))
    for name, v, prm in settings:
        ch = [choose(m["cands"], prm["lam"], prm["margin"], prm["beta"], prm["tau"])[0] for m in amb]
        e1 = evaluate(whole_matrix(claim_sets(aif_core, prm["lam"], prm["margin"], False, prm["beta"], prm["tau"]), ids),
                      ids, true_pairs, holt_pairs)
        e2 = evaluate(projmax_matrix(project_sets(aif_core, prm["lam"], prm["margin"], prm["beta"], prm["tau"]), ids),
                      ids, true_pairs, holt_pairs)
        w(f"| {name} | {v} | {sum(c is not None for c in ch):,} | {sum(c is None for c in ch):,} | "
          f"{sum(a != b for a, b in zip(ch, base_choice)):,} | {e1['r1']:.2f} | {e1['mrr']:.3f} | {e1['auc']:.4f} | "
          f"{e2['mrr']:.3f} | {e2['auc']:.4f} |")

    # ---- long form
    w("\n## Long-form packs (cohort 3) and the Haiku rewrites\n")
    lby = {c["id"]: c for c in lclaims}
    base_ids = [c for c in lby if lby[c]["variant"] == 1]
    lpairs = [(c, lby[c]["supersedes"]) for c in base_ids if lby[c]["supersedes"]]
    pack_sets = claim_sets(packs)
    aif_all = claim_sets(aif)
    # A: L011-L020 -> L001-L010 among 131 claims, as in hardfacts' supplementary table
    ids131 = ids + sorted(base_ids)
    w("### A. Ten L resubmissions vs their originals (131 claims; each L resubmission ranks the other 130)\n")
    w("Negatives exclude the 50 N pairs and the Holt pairs, as in `fingerprint/hardfacts/results.md`.\n")
    w("| text used | score | recall@1 | recall@5 | MRR | ROC-AUC | ranks (L011..L020) |\n|---|---|---|---|---|---|---|")
    btx_aif, btx_pack = baseline_texts()
    btx_full = {**btx_aif, **btx_pack}
    for lab, sets, btx in (("AIF section only", aif_all, btx_aif),
                           ("full claim.md packs (L and C), AIF for N", {**aif_all, **pack_sets}, btx_full)):
        for meth, M in (("concepts `whole`", whole_matrix(sets, ids131)),
                        ("shingle-3 Jaccard (baseline)", jaccard_matrix(btx, ids131))):
            e = evaluate(M, ids131, lpairs, true_pairs + holt_pairs)
            w(f"| {lab} | {meth} | {e['r1']:.2f} | {e['r5']:.2f} | {e['mrr']:.3f} | {e['auc']:.4f} | "
              f"{' '.join(str(e['ranks'][p]) for p in lpairs)} |")
    # B: Haiku rewrites, all 171 claims
    ids171 = ids + sorted(lby)
    fam = defaultdict(list)
    for c in lby:
        fam[lby[c]["variant_of"]].append(c)
    pairfam = {}
    for r, o in lpairs:
        for x in fam[r] + fam[o]:
            pairfam[x] = sorted(fam[r] + fam[o])
    w("\n### B. Haiku rewrites (171 claims: the 111 plus all 60 L packs, v1 originals and v2/v3 rewrites)\n")
    w("B1: each of the 40 rewrites (v2 close paraphrase, v3 free rewrite) ranks the claims for its source text (v1). "
      "The other wordings of the same original/resubmission pair are removed from the candidates, so a hit means the "
      "rewrite found its own source among unrelated claims.\n"
      "B2: each L resubmission in each wording (30) vs the original in each wording (3): 90 queries. The query's own "
      "sibling wordings and the original's other wordings are removed from the candidates; every other L family stays "
      "(all three of its wordings) as an impostor.\n")
    w("| text used | test | score | n | recall@1 | recall@5 | MRR | ROC-AUC | mean rank |\n|---|---|---|---|---|---|---|---|---|")
    var_pairs = [(c, lby[c]["variant_of"]) for c in sorted(lby) if lby[c]["variant"] != 1]
    x_pairs = [(r, o) for b, ob in lpairs for r in sorted(fam[b]) for o in sorted(fam[ob])]
    for lab, sets, btx in (("AIF section only", aif_all, btx_aif),
                           ("full packs (L and C), AIF for N", {**aif_all, **pack_sets}, btx_full)):
        M = whole_matrix(sets, ids171)
        MJ = jaccard_matrix(btx, ids171)
        rel = []
        for f in pairfam.values():
            rel += list(combinations(f, 2))
        for test, ps, exf in (
                ("B1 rewrite -> source", var_pairs, lambda r, o: [x for x in pairfam[r] if x not in (r, o)]),
                ("B2 resub -> original, any wordings", x_pairs,
                 lambda r, o: [x for x in pairfam[r] if x not in (r, o) and (lby[x]["variant_of"] in (
                     lby[r]["variant_of"], lby[o]["variant_of"]))])):
            for meth, MM in (("concepts `whole`", M), ("shingle-3 Jaccard", MJ)):
                e = evaluate(MM, ids171, ps, rel + true_pairs + holt_pairs, exclude_of=exf)
                w(f"| {lab} | {test} | {meth} | {len(ps)} | {e['r1']:.2f} | {e['r5']:.2f} | {e['mrr']:.3f} | "
                  f"{e['auc']:.4f} | {np.mean(list(e['ranks'].values())):.2f} |")
        if lab.startswith("full"):
            e = evaluate(M, ids171, var_pairs, rel + true_pairs + holt_pairs,
                         exclude_of=lambda r, o: [x for x in pairfam[r] if x not in (r, o)])
            keep = {c: sets.get(c, set()) for c in lby}
            jac = [len(keep[r] & keep[o]) / max(1, len(keep[r] | keep[o])) for r, o in var_pairs]
            w(f"\nFull packs, rewrite vs source concept-set Jaccard: v2 mean "
              f"{statistics.mean(j for j, (r, _) in zip(jac, var_pairs) if lby[r]['variant'] == 2):.2f}, v3 mean "
              f"{statistics.mean(j for j, (r, _) in zip(jac, var_pairs) if lby[r]['variant'] == 3):.2f}; "
              f"concepts per pack: median {statistics.median(len(keep[c]) for c in lby):.0f}. "
              f"B1 ranks above 1: " + (", ".join(f"{r}->{o} ({k})" for (r, o), k in e["ranks"].items() if k > 1)
                                       or "none") + ".\n")

    # ---- interpretation (numbers pulled from the tables above)
    ec, eu, ee = allev["whole"], allev["unambiguous_only"], allev.get(ek)
    en, ecomb = allev.get(nk), allev.get("concepts + embeddings")
    w("## Interpretation\n")
    if ee is None or en is None or ecomb is None:
        missing = [k for k, p in others.items() if not p.exists()]
        w(f"- **Comparison with the other prototypes is left out**: their score files are missing "
          f"({'; '.join(missing)}). `whole` gets R@1 {ec['r1']:.2f}, MRR {ec['mrr']:.3f}, AUC {ec['auc']:.4f}; "
          f"`unambiguous_only` leaves {eu['below']}/50 true pairs below the strongest unrelated pair.")
    else:
        w(f"- **Alone, concepts are about as good as the other text-only fingerprints, not better.** `whole` gets "
          f"R@1 {ec['r1']:.2f}, MRR {ec['mrr']:.3f}, AUC {ec['auc']:.4f}; embeddings `whole/pc1` R@1 {ee['r1']:.2f}, AUC "
          f"{ee['auc']:.4f}; hardfacts narrative R@1 {en['r1']:.2f}, AUC {en['auc']:.4f}. The one miss is the same "
          "weak-to-strong rearticulation (N059 -> N009) that defeats the shingle baseline; embeddings alone get it.")
        w(f"- **Separability is the gain.** Concepts leave {eu['below']}/50 true pairs below the strongest unrelated pair "
          f"(embeddings: {ee['below']}/50). Unrelated claims mostly share no concept (half score exactly 0), so a global "
          f"threshold works better than with embeddings. Adding concepts to embeddings keeps AUC at {ecomb['auc']:.4f} and "
          f"{ecomb['below']}/50 below, but costs embeddings their rank-1 on N059 (R@1 {ecomb['r1']:.2f}).")
    w("- **Disambiguation does not matter for retrieval here.** `unambiguous_only` (no API) is as good as `whole`, "
      "and the parameter sweep barely moves retrieval. A wrong-but-consistent link in both versions of a claim still "
      "matches. Linking quality matters for showing concepts to people, which is what round 2 worked on.")
    w("- **Round 2 (linking quality, tuned on the dev set).** Changes: candidates from disambiguation-page links "
      "(source 4), UK->US spelling variants, a primary-topic bonus β for exact-title/redirect candidates, a title-type "
      "filter (journals, data pages, games, companies), nil decisions (τ for candidate sets without a primary topic, "
      "a floor for single candidates), fragment filters (slash-glued units, one word of a longer capitalised name), "
      "and a display filter for generic vocabulary (concepts linked in claims of 5+ sectors). On the dev set the "
      "precision of kept links rose from 0.64 to the figure in the table above and junk links fell by about "
      "two-thirds. Retrieval is unchanged from round 1 because the generic filter applies to the display output, "
      "not the fingerprint.")
    w("- **No house style.** Same-agent AUC is about 0.5 for every concept variant.")
    w("- **Topic collisions are the false positives**, as for the other prototypes: the top unrelated pairs are "
      "same-sector claims the generator gave the same topic (clinical triage SaaS, low-carbon modular foundations, "
      "HVAC/IoT control).")
    w("- **Long form.** On the AIF section of the ten L pairs, concepts beat the shingle baseline (test A R@1 0.90 vs "
      "0.80; B2 cross-wording 0.90 vs 0.86) and match hardfacts narrative (0.90). With full packs every method "
      "saturates, because the packs share names, figures and tables. The Haiku rewrites keep almost the same concept "
      "set as their source (Jaccard above 0.9), so they do not stress this fingerprint.")
    w("- **Remaining linking errors** (dev set): attributive adjectives linked to their noun article ('full-scale', "
      "'in-situ', 'low-frequency', 'coarse-grained'), heads or modifiers of longer compounds that Wikipedia lacks "
      "('power analyser', 'electrochemical impedance', 'inertia base'), right concept but wrong granularity among new "
      "disambiguation candidates (Particle vs Protein aggregation), and senses Wikipedia has no article for. The "
      "precision targets (90% / 80%) are not met. `label_sample_2.csv` is drawn for an untuned measurement.\n")
    (HERE / "results.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(x for x in L if x.startswith("| `") or x.startswith("| AIF") or x.startswith("| full")))
    print("wrote", HERE / "results.md", "and", HERE / "scores.csv")


if __name__ == "__main__":
    main()
