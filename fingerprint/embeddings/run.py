# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26", "scikit-learn>=1.5"]
# ///
"""Claim fingerprint prototype: per-field embeddings.

Regenerate everything (from the repo root):

    uv run fingerprint/embeddings/run.py            # embeddings via the LiteLLM proxy (cached)
    uv run --with sentence-transformers fingerprint/embeddings/run.py --local   # offline fallback, CPU

Reads data/aif_cohort/spec.json + data/aif_cohort/raw/*.json (111 claims: N001-N100 and the 11
existing C claims). Embeds each AIF free-text answer of each project separately, scores every
unordered claim pair under several variants, and writes (in this directory):

    scores.csv   claim_a,claim_b,score for all 6105 pairs, best variant, score in [0,1]
    results.md   evaluation of every variant and the 3-shingle Jaccard baseline

Embeddings are cached in embeddings_cache*.npz here, so reruns make no API calls.
Ground truth: a RESUB's `supersedes` (50 pairs) and the Holt cluster C08/C09/C10.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DATA = ROOT / "data" / "aif_cohort"
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]
SHORT = {"field_science_technology": "field", "knowledge_at_start": "knowledge", "advance_sought": "advance",
         "uncertainties": "uncertainties", "work_to_overcome_uncertainties": "work"}
# a-priori field weights: the field/discipline line is generic within a sector, so it counts for less
WEIGHTS = np.array([0.5, 1.0, 1.0, 1.0, 1.0])
HOLT = ["C08", "C09", "C10"]
MAX_CHARS = 24000  # text-embedding-3-small takes 8191 tokens


# ---------------------------------------------------------------- data
def load_claims():
    spec = json.loads((DATA / "spec.json").read_text())
    agent_name = {a["agent_id"]: a["name"] for a in spec["agents"]}
    claims = []
    for c in spec["claims"]:
        raw = json.loads((DATA / "raw" / f"{c['claim_id']}.json").read_text())
        claims.append({"id": c["claim_id"], "agent": agent_name[c["agent_id"]], "sector": c["sector"],
                       "supersedes": c.get("supersedes"), "template": raw["meta"]["template"],
                       "revision": (c.get("revision") or {}), "projects": raw["result"]["projects"]})
    for f in sorted((DATA / "raw").glob("existing-C*.json")):
        res = json.loads(f.read_text())["result"]
        firm = res.get("agent_firm") or ""
        # in-house claims have no shared agent; give them a unique key
        agent = firm if firm and not firm.lower().startswith("in-house") else f"in-house:{f.stem}"
        claims.append({"id": f.stem.replace("existing-", ""), "agent": agent, "sector": "(cohort 1)",
                       "supersedes": None, "template": "EXISTING", "revision": {}, "projects": res["projects"]})
    return claims


# ---------------------------------------------------------------- lexical baseline
# copied verbatim from scripts/aif_cohort/generate.py (shingles / text_of / jaccard) so the baseline is identical
TEXT_COLUMNS = ["project_name"] + FIELDS


def shingles(text, k=3):
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def text_of(projects):
    return " ".join(str(p.get(c, "")) for p in projects for c in TEXT_COLUMNS)


def jaccard_matrix(claims):
    sh = [shingles(text_of(c["projects"])) for c in claims]
    n = len(claims)
    S = np.zeros((n, n))
    for i, j in combinations(range(n), 2):
        S[i, j] = S[j, i] = len(sh[i] & sh[j]) / max(1, len(sh[i] | sh[j]))
    return S


# ---------------------------------------------------------------- embeddings
def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$", line)
            if m and m.group(1) not in os.environ:
                os.environ[m.group(1)] = m.group(2).strip().strip('"').strip("'")


def embed(texts, local=False):
    model = "BAAI/bge-small-en-v1.5" if local else "openai/text-embedding-3-small"
    cache_path = HERE / ("embeddings_cache_local.npz" if local else "embeddings_cache.npz")
    cache = dict(np.load(cache_path)) if cache_path.exists() else {}
    key = lambda t: hashlib.sha1((model + "\0" + t).encode()).hexdigest()  # noqa: E731
    todo = [t for t in dict.fromkeys(texts) if key(t) not in cache]
    if todo:
        print(f"embedding {len(todo)} new texts with {model}", file=sys.stderr)
        if local:
            from sentence_transformers import SentenceTransformer
            m = SentenceTransformer(model, device="cpu")
            vecs = m.encode(todo, batch_size=16, normalize_embeddings=True, show_progress_bar=False)
            for t, v in zip(todo, vecs):
                cache[key(t)] = np.asarray(v, dtype=np.float32)
        else:
            load_env()
            base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
            for i in range(0, len(todo), 64):
                batch = todo[i:i + 64]
                req = urllib.request.Request(base + "/v1/embeddings", data=json.dumps(
                    {"model": model, "input": [t[:MAX_CHARS] for t in batch]}).encode(), headers={
                    "Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"],
                    "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=300) as r:
                    data = sorted(json.load(r)["data"], key=lambda d: d["index"])
                for t, d in zip(batch, data):
                    cache[key(t)] = np.asarray(d["embedding"], dtype=np.float32)
        np.savez_compressed(cache_path, **cache)
    return model, np.array([cache[key(t)] for t in texts])


def unit(X):
    return X / np.maximum(np.linalg.norm(X, axis=-1, keepdims=True), 1e-12)


# ---------------------------------------------------------------- de-styling (agent house style)
def debias(X, owner, agent_of, mode):
    """X: rows are vectors, owner[r] = claim index owning row r. Returns unit vectors.
    none   : as embedded
    pc1    : centre on corpus mean, then remove the top principal component ("all-but-the-top")
    agent  : subtract the mean of the same agent's OTHER claims' vectors (leave-one-claim-out);
             agents with no other claim fall back to the corpus mean
    """
    X = unit(X)
    if mode == "none":
        return X
    mu = X.mean(0)
    if mode == "pc1":
        Z = X - mu
        _, _, vt = np.linalg.svd(Z, full_matrices=False)
        u = vt[0]
        return unit(Z - np.outer(Z @ u, u))
    if mode == "agent":
        out = np.empty_like(X)
        owner = np.asarray(owner)
        agents = np.array([agent_of[o] for o in owner])
        for r in range(len(X)):
            m = (agents == agents[r]) & (owner != owner[r])
            out[r] = X[r] - (X[m].mean(0) if m.any() else mu)
        return unit(out)
    raise ValueError(mode)


# ---------------------------------------------------------------- variants
def score_variants(claims, local):
    n = len(claims)
    agent_of = [c["agent"] for c in claims]
    # per-project-field texts
    rows = [(ci, pi) for ci, c in enumerate(claims) for pi in range(len(c["projects"]))]
    field_texts = {f: [str(claims[ci]["projects"][pi].get(f, "")) for ci, pi in rows] for f in FIELDS}
    whole_texts = ["\n\n".join(str(p.get(f, "")) for p in c["projects"] for f in FIELDS) for c in claims]
    all_texts = [t for f in FIELDS for t in field_texts[f]] + whole_texts
    model, E = embed(all_texts, local)
    k = len(rows)
    FE = {f: E[i * k:(i + 1) * k] for i, f in enumerate(FIELDS)}
    W = E[len(FIELDS) * k:]
    owner = [ci for ci, _ in rows]
    proj_of = [[r for r, (ci, _) in enumerate(rows) if ci == c] for c in range(n)]

    out = {}
    for mode in ["none", "pc1", "agent"]:
        Wv = debias(W, list(range(n)), agent_of, mode)
        out[f"whole/{mode}"] = Wv @ Wv.T
        F = np.stack([debias(FE[f], owner, agent_of, mode) for f in FIELDS])  # (5, k, d)
        P = np.einsum("frd,fsd->frs", F, F)  # per-field project-pair cosines (5, k, k)
        # claim-level field vectors = mean of its projects' field vectors
        C = unit(np.stack([np.stack([F[fi, proj_of[c]].mean(0) for c in range(n)]) for fi in range(len(FIELDS))]))
        out[f"field_mean/{mode}"] = np.einsum("fad,fbd->ab", C, C) / len(FIELDS)
        Pm = P.mean(0)
        Pw = np.tensordot(WEIGHTS / WEIGHTS.sum(), P, axes=1)
        for name, PP in [("proj_max", Pm), ("proj_max_w", Pw), ("proj_bestmatch_w", Pw)]:
            S = np.zeros((n, n))
            for a, b in combinations(range(n), 2):
                block = PP[np.ix_(proj_of[a], proj_of[b])]
                if name.startswith("proj_max"):
                    s = block.max()
                else:  # symmetric best-match average: every project should find a partner
                    s = 0.5 * (block.max(1).mean() + block.max(0).mean())
                S[a, b] = S[b, a] = s
            out[f"{name}/{mode}"] = S
        out[f"_P/{mode}"] = P  # kept for explanations
    return model, out, rows, proj_of


# ---------------------------------------------------------------- evaluation
def evaluate(S, claims, true_pairs, holt_pairs):
    n = len(claims)
    idx = {c["id"]: i for i, c in enumerate(claims)}
    ranks = {}
    for r, o in true_pairs:
        i, j = idx[r], idx[o]
        s = S[i].copy()
        s[i] = -np.inf
        ranks[r] = int((s > s[j]).sum()) + 1  # pessimistic ties ignored; strict ">"
    rk = np.array(list(ranks.values()))
    pos = {tuple(sorted((idx[a], idx[b]))) for a, b in true_pairs}
    excl = {tuple(sorted((idx[a], idx[b]))) for a, b in holt_pairs}
    y, s = [], []
    for a, b in combinations(range(n), 2):
        if (a, b) in excl:
            continue
        y.append((a, b) in pos)
        s.append(S[a, b])
    ys, ss = np.array(y), np.array(s)
    below = int((ss[ys] < ss[~ys].max()).sum())
    return {"below": below, "r1": float((rk <= 1).mean()), "r5": float((rk <= 5).mean()), "mrr": float((1 / rk).mean()),
            "auc": float(roc_auc_score(y, s)), "ranks": ranks}


def holt_ranks(S, claims):
    idx = {c["id"]: i for i, c in enumerate(claims)}
    res = {}
    for a in HOLT:
        i = idx[a]
        s = S[i].copy()
        s[i] = -np.inf
        res[a] = {b: int((s > s[idx[b]]).sum()) + 1 for b in HOLT if b != a}
    return res


def boilerplate(S, claims, related):
    same, diff = [], []
    for a, b in combinations(range(len(claims)), 2):
        if (a, b) in related:
            continue
        (same if claims[a]["agent"] == claims[b]["agent"] else diff).append(S[a, b])
    same, diff = np.array(same), np.array(diff)
    auc = roc_auc_score([1] * len(same) + [0] * len(diff), np.concatenate([same, diff]))
    return same.mean(), diff.mean(), diff.std(), auc, len(same), len(diff)


def to_unit_interval(S):
    return np.clip((S + 1) / 2, 0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", action="store_true", help="use BAAI/bge-small-en-v1.5 on CPU instead of the proxy")
    args = ap.parse_args()

    claims = load_claims()
    assert len(claims) == 111, len(claims)
    idx = {c["id"]: i for i, c in enumerate(claims)}
    true_pairs = [(c["id"], c["supersedes"]) for c in claims if c["supersedes"]]
    assert len(true_pairs) == 50
    holt_pairs = list(combinations(HOLT, 2))
    related = {tuple(sorted((idx[a], idx[b]))) for a, b in true_pairs + holt_pairs}

    model, V, rows, proj_of = score_variants(claims, args.local)
    J = jaccard_matrix(claims)
    variants = {"jaccard3 (baseline)": J, **{k: v for k, v in V.items() if not k.startswith("_")}}
    ev = {k: evaluate(S, claims, true_pairs, holt_pairs) for k, S in variants.items()}
    emb_keys = [k for k in variants if k != "jaccard3 (baseline)"]
    # best = highest MRR, then least agent bias in either direction (same-agent AUC nearest 0.5), then AUC
    best = max(emb_keys, key=lambda k: (round(ev[k]["mrr"], 3),
                                        -round(abs(boilerplate(variants[k], claims, related)[3] - 0.5), 2), ev[k]["auc"]))
    S = variants[best]
    mode = best.split("/")[1]
    P = V[f"_P/{mode}"]

    # ---- scores.csv
    Su = to_unit_interval(S)
    with open(HERE / "scores.csv", "w") as f:
        f.write("claim_a,claim_b,score\n")
        for a, b in combinations(range(len(claims)), 2):
            f.write(f"{claims[a]['id']},{claims[b]['id']},{Su[a, b]:.6f}\n")

    # ---- results.md
    L = []
    w = L.append
    w("# Claim fingerprint prototype: per-field embeddings\n")
    w(f"Generated by `uv run fingerprint/embeddings/run.py`. Embedding model: `{model}` "
      f"({'local CPU' if args.local else 'via LiteLLM proxy'}). 111 claims, {len(rows)} projects, "
      f"5 AIF fields embedded separately per project (project names and company names are NOT embedded; "
      f"the Jaccard baseline does include project names, as in `scripts/aif_cohort/generate.py`).\n")
    w(f"**Best variant (used for scores.csv): `{best}`.** scores.csv maps cosine to [0,1] as (cos+1)/2, clipped.\n")
    w("## Variants\n")
    w("- `whole`: one vector for all five fields of all projects concatenated; cosine.")
    w("- `field_mean`: per field, the claim's vector is the mean of its projects' vectors; score = mean of the 5 field cosines.")
    w("- `proj_max`: per project pair, mean of the 5 field cosines; claim score = max over project pairs.")
    w(f"- `proj_max_w`: as proj_max but fields weighted {dict(zip([SHORT[f] for f in FIELDS], WEIGHTS.tolist()))}.")
    w("- `proj_bestmatch_w`: weighted project-pair scores; claim score = symmetric mean of each project's best match.")
    w("- suffix `/none`: raw embeddings; `/pc1`: corpus-centred with the top principal component removed (per field); "
      "`/agent`: the leave-one-claim-out mean vector of the same agent's other claims subtracted (per field) - "
      "agents with only one claim fall back to the corpus mean.\n")
    w("## Resubmission retrieval (50 RESUB -> original; each RESUB ranks the other 110 claims)\n")
    w("ROC-AUC: 50 true pairs vs all 6052 other pairs (Holt pairs excluded from negatives). "
      "Boilerplate columns: unrelated pairs only; `same-agent AUC` = probability a same-agent unrelated pair "
      "outscores a different-agent unrelated pair (0.5 = no house-style effect).\n")
    w("| variant | recall@1 | recall@5 | MRR | ROC-AUC | same-agent mean | diff-agent mean | gap / sd | true pairs below top unrelated | same-agent AUC | Holt ranks (C08->C09,C10; C09->C08,C10; C10->C08,C09) |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for k in variants:
        e = ev[k]
        sm, dm, dsd, bauc, ns, nd = boilerplate(variants[k], claims, related)
        h = holt_ranks(variants[k], claims)
        hs = "; ".join(",".join(str(v) for v in h[a].values()) for a in HOLT)
        mark = " **(best)**" if k == best else ""
        w(f"| `{k}`{mark} | {e['r1']:.2f} | {e['r5']:.2f} | {e['mrr']:.3f} | {e['auc']:.4f} | {sm:.3f} | {dm:.3f} | "
          f"{(sm - dm) / dsd:.2f} | {e['below']}/50 | {bauc:.2f} | {hs} |")
    sm, dm, dsd, bauc, ns, nd = boilerplate(S, claims, related)
    w(f"\n({ns} same-agent unrelated pairs, {nd} different-agent unrelated pairs.)\n")

    # rewrite strength: how lexically different are the true pairs?
    w("## How heavily were resubmissions reworded?\n")
    w("3-shingle Jaccard of each RESUB with its original, by revision type (and whether the agent changed):\n")
    w("| revision type | agent changed | n | mean Jaccard | min Jaccard | mean rank (baseline) | mean rank (best) |")
    w("|---|---|---|---|---|---|---|")
    groups = {}
    for r, o in true_pairs:
        rv = claims[idx[r]]["revision"]
        groups.setdefault((rv.get("type"), rv.get("agent_changed")), []).append((r, o))
    for (t, ac), ps in sorted(groups.items(), key=lambda kv: np.mean([J[idx[a], idx[b]] for a, b in kv[1]])):
        js = [J[idx[a], idx[b]] for a, b in ps]
        w(f"| {t} | {ac} | {len(ps)} | {np.mean(js):.3f} | {np.min(js):.3f} | "
          f"{np.mean([ev['jaccard3 (baseline)']['ranks'][a] for a, _ in ps]):.1f} | "
          f"{np.mean([ev[best]['ranks'][a] for a, _ in ps]):.1f} |")
    jt = np.array([J[idx[a], idx[b]] for a, b in true_pairs])
    jn = np.array([J[a, b] for a, b in combinations(range(len(claims)), 2) if (a, b) not in related])
    w(f"\nTrue-pair Jaccard: median {np.median(jt):.3f}, min {jt.min():.3f}. Unrelated-pair Jaccard: max {jn.max():.3f}, "
      f"99.9th pct {np.quantile(jn, 0.999):.3f}.\n")

    # ---- Holt
    w(f"## Holt cluster (C08/C09/C10, one project claimed by three connected companies) under `{best}`\n")
    h = holt_ranks(S, claims)
    hj = holt_ranks(J, claims)
    for a in HOLT:
        w(f"- {a}: " + ", ".join(f"{b} ranked {r} (score {Su[idx[a], idx[b]]:.3f}; Jaccard rank {hj[a][b]}, "
                                  f"J={J[idx[a], idx[b]]:.3f})" for b, r in h[a].items()))
    w("")

    # ---- explanations
    def reason(a, b):
        ca, cb = claims[a], claims[b]
        bits = []
        bits.append(f"same agent ({ca['agent']})" if ca["agent"] == cb["agent"] else "different agents")
        bits.append(f"same sector ({ca['sector']})" if ca["sector"] == cb["sector"] else f"sectors {ca['sector']} / {cb['sector']}")
        block = P[:, proj_of[a]][:, :, proj_of[b]]  # (5, pa, pb)
        pa, pb = np.unravel_index(np.tensordot(WEIGHTS, block, axes=1).argmax(), block.shape[1:])
        fc = block[:, pa, pb]
        top = int(fc.argmax())
        bits.append(f"closest field {SHORT[FIELDS[top]]} ({fc[top]:.2f}); projects "
                    f"'{ca['projects'][pa].get('project_name', '')[:50]}' ~ '{cb['projects'][pb].get('project_name', '')[:50]}'")
        bits.append(f"Jaccard {J[a, b]:.3f}")
        return "; ".join(bits)

    w(f"## 10 highest-scoring unrelated pairs under `{best}`\n")
    pairs = sorted(((S[a, b], a, b) for a, b in combinations(range(len(claims)), 2) if (a, b) not in related), reverse=True)[:10]
    true_scores = sorted(S[idx[a], idx[b]] for a, b in true_pairs)
    for s, a, b in pairs:
        below = sum(t < s for t in true_scores)
        w(f"- {claims[a]['id']}-{claims[b]['id']} score {to_unit_interval(s):.3f} (above {below}/50 true pairs): {reason(a, b)}")
    w("")

    unrelated_max = max(S[a, b] for a, b in combinations(range(len(claims)), 2) if (a, b) not in related)
    w(f"## Worst true pairs under `{best}` (by rank, then by margin over the RESUB's best impostor)\n")
    w(f"Highest unrelated-pair score anywhere: {to_unit_interval(unrelated_max):.3f}; true pairs scoring below it: "
      f"{sum(S[idx[a], idx[b]] < unrelated_max for a, b in true_pairs)}/50 (a single global threshold cannot separate these).\n")

    def margin(r):
        i, j = idx[r], idx[claims[idx[r]]["supersedes"]]
        s = S[i].copy()
        s[[i, j]] = -np.inf
        return S[i, j] - s.max(), int(s.argmax())

    worst = sorted(ev[best]["ranks"], key=lambda r: (-ev[best]["ranks"][r], margin(r)[0]))[:6]
    for r in worst:
        o = claims[idx[r]]["supersedes"]
        i = idx[r]
        m, imp = margin(r)
        rv = claims[i]["revision"]
        w(f"- {r} -> {o}: rank {ev[best]['ranks'][r]} (baseline rank {ev['jaccard3 (baseline)']['ranks'][r]}), "
          f"score {Su[i, idx[o]]:.3f}, margin {m / 2:+.3f} over best impostor {claims[imp]['id']}; revision "
          f"{rv.get('type')}, agent changed {rv.get('agent_changed')}, projects {len(claims[idx[o]]['projects'])}->"
          f"{len(claims[i]['projects'])}, Jaccard {J[i, idx[o]]:.3f}. Impostor: {reason(i, imp)}")
    w("")
    w("## Baseline misses (Jaccard rank > 1)\n")
    for r, rk in sorted(ev["jaccard3 (baseline)"]["ranks"].items(), key=lambda kv: -kv[1]):
        if rk > 1:
            o = claims[idx[r]]["supersedes"]
            w(f"- {r} -> {o}: Jaccard rank {rk} (J={J[idx[r], idx[o]]:.3f}), revision "
              f"{claims[idx[r]]['revision'].get('type')}; rank under `{best}`: {ev[best]['ranks'][r]}")
    w("")
    w("## Interpretation\n")
    w("- The resubmission test set is mostly too easy to separate methods: 3-shingle Jaccard already puts the original "
      "at rank 1 for all but the rearticulation pair(s) listed under 'Baseline misses'. Most RESUBs keep much of the "
      "original wording (see the rewording table). Only the `rearticulation` and `boilerplate_rewrite` types are a "
      "real test of semantic matching, and there are just 7 of them.")
    w("- Ranking and global thresholding disagree. Embeddings rank the original first for every RESUB (best variant), "
      "but different companies in the same sector were given the same topic list by the generator and wrote "
      "near-identical projects (e.g. fermented pea-protein shelf life, modular low-carbon foundations, oral peptide "
      "tablets). Embeddings score those unrelated pairs above several true pairs. Jaccard does not, because it does "
      "not see topic. For a production detector, topic collisions between different companies are a bigger "
      "false-positive risk than agent house style.")
    w("- House style barely registers in these embeddings (same-agent AUC is about 0.5 without de-styling). "
      "Subtracting the agent mean overcorrects: same-agent pairs are then pushed *below* different-agent pairs "
      "(AUC about 0.3), which would hide a same-agent duplicate. Removing the top principal component is the gentler option.")
    w("- Per-field / per-project variants beat the whole-text vector on the global threshold (fewer true pairs below "
      "the top unrelated pair) and handle added projects (scope_creep), but they lose the hardest rearticulation pair "
      "(N059) to same-topic impostors. The whole-text vector wins on rank. For a real system, combine the two: "
      "embedding similarity with a lexical score or a pairing on company/UTR.")
    (HERE / "results.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
