# /// script
# requires-python = ">=3.11"
# dependencies = ["duckdb>=1.2", "numpy>=1.26", "scipy>=1.11", "umap-learn>=0.5.6"]
# ///
"""Data for the claim concept explorer (explorer/): layouts, claims placed on them, similarity.

    uv run fingerprint/wikiconcepts/explore.py build [--relayout]   write explorer/data/graph.json and claims.json
    uv run fingerprint/wikiconcepts/explore.py serve [--host H] [--port P]   static server for explorer/

Needs graph.py all to have run (the graph lives in ~/data/wikipedia/20261101/claimgraph/).

Layouts (3-D UMAP, fixed seed, cached in the claimgraph folder): "meaning" from the node embeddings
("title: short description"), "links" from the spectral embedding of the link graph. Only each node's strongest
BACKBONE_K links are drawn, where a link is stronger if it is mutual and joins two pages that are not hubs
((1 + mutual) / sqrt(deg_u * deg_v), degree within this graph).

Claims. Every claim, project and AIF field (a "section") gets:
  - its concepts: the articles its mentions link to, weighted by mention count x IDF over the 171 claims
    (generic concepts at a fifth of the weight);
  - a position in both layouts: the weighted mean of its concepts' vectors, placed by the fitted UMAP's transform,
    so it sits among the articles it is about;
  - spread: the weighted mean cosine distance of its concepts from that centre, and the concepts furthest out;
  - an area mix (share of concept weight per technology area);
  - related concepts: the top of a personalised PageRank seeded on its concepts, leaving out the seeds;
  - closest articles to its own text: cosine between the text embedding and every node's embedding.
Similarity between claims (and between projects of different claims):
  - semantic: cosine of text embeddings (mean of the field embeddings), corpus-centred with the top principal
    component removed, as the best variant of fingerprint/embeddings;
  - concepts: cosine of IDF-weighted concept vectors (as run.py's `whole`).
The page shows numbers computed in these spaces, never distances measured on the map.
"""
from __future__ import annotations

import argparse
import json
import math
import pickle
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import graph as G  # noqa: E402
import link as L  # noqa: E402

OUT = HERE / "explorer"
BACKBONE_K = 6
GENERIC_WEIGHT = 0.2
FIELD_LABEL = {"field_science_technology": "Field of science or technology", "knowledge_at_start": "Knowledge at the start",
               "advance_sought": "Advance sought", "uncertainties": "Uncertainties",
               "work_to_overcome_uncertainties": "Work to overcome the uncertainties"}
UMAP = dict(n_components=3, metric="cosine", random_state=7, compatibility_layout=True)  # pinned: identical rebuilds


def r2(x):
    return round(float(x), 2)


def unit(X):
    return X / np.maximum(np.linalg.norm(X, axis=-1, keepdims=True), 1e-12)


def pc1(X):
    Z = unit(X) - unit(X).mean(0)
    _, _, vt = np.linalg.svd(Z, full_matrices=False)
    return unit(Z - np.outer(Z @ vt[0], vt[0]))


def frame(xyz):
    med = np.median(xyz, 0)
    scale = np.percentile(np.linalg.norm(xyz - med, axis=1), 99) / 100
    return med, scale


def fit_layout(name, Z, n_neighbors, min_dist, relayout):
    """Fitted 3-D UMAP model and node positions, cached in the claimgraph folder."""
    path = G.WORK / f"{name}_umap.pkl"
    if relayout or not path.exists():
        import umap

        t0 = time.time()
        model = umap.UMAP(n_neighbors=n_neighbors, min_dist=min_dist, **UMAP).fit(Z)
        path.write_bytes(pickle.dumps(model))
        print(f"layout {name}: fitted ({time.time() - t0:.0f}s)")
    model = pickle.loads(path.read_bytes())
    return model, np.asarray(model.embedding_, dtype=float)


def cmd_build(a):
    t0 = time.time()
    con = G.duck(read_only=True)
    nodes = con.execute("""
        SELECT s.row, n.id, m.title, m.description, n.gen, n.generic, g.area, g.cluster, s.community, s.pagerank,
               m.page_len
        FROM struct s JOIN node n USING (id) JOIN meta m USING (id) JOIN meaning g ON g.row = s.row
        ORDER BY s.row""").fetchall()
    n = len(nodes)
    ids = [r[1] for r in nodes]
    idx = {x: i for i, x in enumerate(ids)}
    V = np.load(G.NODE_EMB).astype(np.float32)
    Zs = np.load(G.STRUCT_EMB).astype(np.float32)

    # ---- links (undirected, mutual flag, weight) and backbone
    E = con.execute("SELECT src, dst, mutual FROM edge").fetchnumpy()
    s = np.array([idx[x] for x in E["src"]]); d = np.array([idx[x] for x in E["dst"]])
    mu = E["mutual"].astype(bool)
    lo, hi = np.minimum(s, d), np.maximum(s, d)
    key, first = np.unique(lo.astype(np.int64) * n + hi, return_index=True)
    lo, hi, mu = lo[first], hi[first], mu[first]
    deg = np.bincount(np.concatenate([lo, hi]), minlength=n).astype(float)
    w = (1 + mu) / np.sqrt(np.maximum(deg[lo], 1) * np.maximum(deg[hi], 1))
    keep = np.zeros(len(lo), bool)
    ends = np.concatenate([lo, hi])
    eid = np.concatenate([np.arange(len(lo))] * 2)
    order = np.lexsort((-np.concatenate([w, w]), ends))
    es = ends[order]
    starts = np.searchsorted(es, np.arange(n))
    rank = np.arange(len(order)) - starts[es]
    keep[eid[order[rank < BACKBONE_K]]] = True
    print(f"{n:,} nodes, {len(lo):,} undirected links, backbone {keep.sum():,}")

    # ---- layouts
    m_model, m_xyz = fit_layout("meaning", V, 15, 0.05, a.relayout)   # tighter islands than wikiwalk's 30 / 0.1
    l_model, l_xyz = fit_layout("links", Zs, 25, 0.1, a.relayout)
    m_med, m_sc = frame(m_xyz)
    l_med, l_sc = frame(l_xyz)
    MX = (m_xyz - m_med) / m_sc
    LX = (l_xyz - l_med) / l_sc

    # ---- claims, sections, mentions
    recs = L.load_records()
    cid = [r["claim_id"] for r in recs]
    ci_of = {c: i for i, c in enumerate(cid)}
    conc = [json.loads(x) for x in (HERE / "concepts.jsonl").open(encoding="utf-8")]
    ment = defaultdict(list)          # (claim, project) -> [(field_k, start, end, node, how)]
    for o in conc:
        for m in o["mentions"]:
            pid = m["page_id"] if m["how"] in ("unambiguous", "embedding") else m.get("generic") if m["how"] == "generic" else None
            if pid in idx:
                ment[(o["claim_id"], o["project"])].append((m["para"], m["span"][0], m["span"][1], idx[pid],
                                                            "generic" if m["how"] == "generic" else m["how"]))
    df = Counter()
    for c in cid:
        seen = {x[3] for (cc, _), ms in ment.items() if cc == c for x in ms}
        df.update(seen)
    NC = len(cid)
    idf = {u: max(0.1, math.log(NC / k)) for u, k in df.items()}

    def weights(ms):
        cnt = Counter(x[3] for x in ms)
        gen = {x[3] for x in ms if x[4] == "generic"}
        return {u: c * idf[u] * (GENERIC_WEIGHT if u in gen else 1) for u, c in cnt.items()}

    sections = []   # {key, claim, project, field, weights}
    for r in recs:
        c = r["claim_id"]
        allm = [x for p in range(len(r["projects"])) for x in ment[(c, p)]]
        sections.append({"key": c, "claim": c, "project": None, "field": None, "w": weights(allm)})
        for p in range(len(r["projects"])):
            sections.append({"key": f"{c}/{p}", "claim": c, "project": p, "field": None, "w": weights(ment[(c, p)])})
            for k in range(len(L.FIELDS)):
                sections.append({"key": f"{c}/{p}/{k}", "claim": c, "project": p, "field": k,
                                 "w": weights([x for x in ment[(c, p)] if x[0] == k])})
    # weighted concept centroids -> positions, spread, outliers, area mix
    area = np.array([r[6] for r in nodes])
    n_areas = con.execute("SELECT count(*) FROM area").fetchone()[0]
    cents_m, cents_s, has = [], [], []
    for sec in sections:
        if not sec["w"]:
            has.append(False); cents_m.append(np.zeros(V.shape[1])); cents_s.append(np.zeros(Zs.shape[1])); continue
        us = np.array(list(sec["w"])); ws = np.array(list(sec["w"].values()))
        cm = (V[us] * ws[:, None]).sum(0); cs = (Zs[us] * ws[:, None]).sum(0)
        cents_m.append(cm / np.linalg.norm(cm)); cents_s.append(cs / max(np.linalg.norm(cs), 1e-12)); has.append(True)
        cos = V[us] @ (cm / np.linalg.norm(cm))
        sec["spread"] = float((ws * (1 - cos)).sum() / ws.sum())
        sec["far"] = [int(us[j]) for j in np.argsort(cos)[:3] if cos[j] < 0.55] if len(us) >= 4 else []
        mix = np.bincount(np.where(area[us] >= 0, area[us], n_areas), weights=ws, minlength=n_areas + 1)
        sec["mix"] = [r2(x) for x in mix / mix.sum()]
    has = np.array(has)
    CM, CS = np.array(cents_m, np.float32), np.array(cents_s, np.float32)
    pos_m = np.full((len(sections), 3), np.nan); pos_l = np.full((len(sections), 3), np.nan)
    pos_m[has] = (m_model.transform(CM[has]) - m_med) / m_sc
    pos_l[has] = (l_model.transform(CS[has]) - l_med) / l_sc
    print(f"placed {has.sum():,} of {len(sections):,} sections ({time.time() - t0:.0f}s)")

    # ---- personalised PageRank (restart 0.2) over the whole induced graph, for claims and projects
    from scipy import sparse

    Wm = sparse.coo_matrix((np.concatenate([w, w]), (np.concatenate([lo, hi]), np.concatenate([hi, lo]))), shape=(n, n)).tocsr()
    rs = np.asarray(Wm.sum(1)).ravel()
    Pt = (sparse.diags(1 / np.maximum(rs, 1e-12)) @ Wm).T.tocsr()
    ppr_secs = [j for j, sec in enumerate(sections) if sec["field"] is None and sec["w"]]
    X0 = np.zeros((n, len(ppr_secs)))
    for k, j in enumerate(ppr_secs):
        for u, wt in sections[j]["w"].items():
            X0[u, k] = wt
    X0 /= X0.sum(0, keepdims=True)
    X = X0.copy()
    for _ in range(40):
        X = 0.2 * X0 + 0.8 * (Pt @ X)
    # related: among the 300 pages the walk reaches most, the 15 closest in meaning to the section's concepts
    # (PageRank alone favours well-linked but off-topic pages such as Stakeholder (corporate))
    for k, j in enumerate(ppr_secs):
        sc = X[:, k].copy()
        sc[list(sections[j]["w"])] = -1
        top = np.argsort(-sc)[:300]
        top = top[sc[top] > 0]
        cos = V[top] @ CM[j]
        sections[j]["related"] = [int(u) for u in top[np.argsort(-cos)[:15]]]
    print(f"PageRank for {len(ppr_secs)} claims and projects ({time.time() - t0:.0f}s)")

    # ---- text embeddings: one per field; claims and projects use the mean of their fields
    cache = L.EmbedCache(G.GRAPH_CACHE)
    texts, owner = [], []
    for r in recs:
        for p, pr in enumerate(r["projects"]):
            for k, f in enumerate(L.FIELDS):
                t = L.norm_text(str(pr.get(f) or ""))
                if t.strip():
                    texts.append(t); owner.append((r["claim_id"], p, k))
    TV = unit(cache.get(texts).astype(np.float32))
    print(f"text embeddings: {len(texts):,} fields, {cache.api_calls} API calls, {cache.tokens_this_run:,} tokens")
    by_claim = defaultdict(list); by_proj = defaultdict(list)
    for j, (c, p, k) in enumerate(owner):
        by_claim[c].append(j); by_proj[(c, p)].append(j)
        sec = sections[sec_index(sections, f"{c}/{p}/{k}")]
        sec["about"] = [int(u) for u in np.argsort(-(V @ TV[j]))[:8]]
    CT = unit(np.array([TV[by_claim[c]].mean(0) for c in cid]))
    pkeys = sorted(by_proj, key=lambda x: (ci_of[x[0]], x[1]))
    PT = unit(np.array([TV[by_proj[k]].mean(0) for k in pkeys]))
    for c, v in zip(cid, CT):
        sections[sec_index(sections, c)]["about"] = [int(u) for u in np.argsort(-(V @ v))[:10]]
    for k, v in zip(pkeys, PT):
        sections[sec_index(sections, f"{k[0]}/{k[1]}")]["about"] = [int(u) for u in np.argsort(-(V @ v))[:10]]
    sem = pc1(CT) @ pc1(CT).T
    psem = pc1(PT) @ pc1(PT).T
    # concept cosine (IDF-weighted, whole claim)
    Cv = np.zeros((NC, n))
    for i, c in enumerate(cid):
        for u, wt in sections[sec_index(sections, c)]["w"].items():
            Cv[i, u] = wt
    Cv = unit(Cv)
    ccos = Cv @ Cv.T

    # ---- similar claims and projects
    def shared(c1, c2, k=8):
        w1, w2 = sections[sec_index(sections, c1)]["w"], sections[sec_index(sections, c2)]["w"]
        both = sorted(set(w1) & set(w2), key=lambda u: -min(w1[u], w2[u]))
        return both[:k], len(set(w1) & set(w2))

    similar = {}
    for i, c in enumerate(cid):
        order = [j for j in np.argsort(-sem[i]) if j != i][:12]
        rows = []
        for j in order:
            sh, nsh = shared(c, cid[j])
            rows.append({"c": cid[j], "sem": r2(sem[i, j]), "con": r2(ccos[i, j]), "n": nsh, "shared": [int(u) for u in sh]})
        similar[c] = rows
    psim = {}
    for i, k in enumerate(pkeys):
        order = [j for j in np.argsort(-psem[i]) if pkeys[j][0] != k[0]][:8]
        psim[f"{k[0]}/{k[1]}"] = [{"p": f"{pkeys[j][0]}/{pkeys[j][1]}", "sem": r2(psem[i, j])} for j in order]
    # semantic similarity distribution: where does a score sit among all claim pairs
    tri = sem[np.triu_indices(NC, 1)]
    pct = [r2(np.percentile(tri, q)) for q in (50, 90, 95, 99, 99.9)]

    # ---- write graph.json
    labels = {k: {} for k in ("meaning", "community")}
    for kind, c, lab, size in con.execute("SELECT kind, id, label, size FROM cluster_label").fetchall():
        labels[kind][str(c)] = {"label": lab, "size": size}
    areas = [{"name": nm, "about": ab, "outside": bool(out)}
             for _, nm, ab, out in con.execute("SELECT * FROM area ORDER BY id").fetchall()]
    dfa = np.zeros(n, int)
    for u, k in df.items():
        dfa[u] = k
    cols = ["title", "desc", "gen", "generic", "area", "mc", "lc", "pr", "df", "lx", "ly", "lz", "mx", "my", "mz", "id"]
    prs = np.array([r[9] for r in nodes])
    prn = np.log10(prs / np.median(prs))
    graph = {
        "built": time.strftime("%Y-%m-%d"), "cols": cols,
        "nodes": [[r[2], r[3], r[4], bool(r[5]), int(r[6]), int(r[7]), int(r[8]), r2(prn[i]), int(dfa[i]),
                   *[r2(x) for x in LX[i]], *[r2(x) for x in MX[i]], r[1]] for i, r in enumerate(nodes)],
        "edges": np.stack([lo[keep], hi[keep], mu[keep].astype(int)], 1).ravel().tolist(),
        "n_links": int(len(lo)), "clusters": labels, "areas": areas,
    }
    OUT.joinpath("data").mkdir(parents=True, exist_ok=True)
    write(OUT / "data" / "graph.json", graph)

    # ---- write claims.json
    claims = []
    for r in recs:
        c = r["claim_id"]
        projects = []
        for p, pr in enumerate(r["projects"]):
            ms = ment[(c, p)]
            projects.append({
                "name": pr.get("project_name") or f"Project {p + 1}",
                "fields": [L.norm_text(str(pr.get(f) or "")) for f in L.FIELDS],
                # mentions: field, start, end, node, how (u unambiguous, e embedding-chosen, g generic)
                "m": [[x[0], x[1], x[2], x[3], x[4][0]] for x in sorted(ms)],
            })
        claims.append({
            "id": c, "company": r.get("company_name"), "sector": r.get("sector") or "Sector not given",
            "scheme": r.get("scheme"), "period": [r.get("accounting_period_start"), r.get("accounting_period_end")],
            "employees": r.get("employees"), "turnover": r.get("turnover"),
            "qe": r.get("total_qualifying_expenditure"), "benefit": r.get("claimed_benefit"), "costs": r.get("costs"),
            "agent_firm": r.get("agent_firm"), "projects": projects, "similar": similar[c],
        })
    secs = {}
    for j, sec in enumerate(sections):
        o = {"w": {str(u): r2(x) for u, x in sorted(sec["w"].items(), key=lambda t: -t[1])}}
        if has[j]:
            o["m"] = [r2(x) for x in pos_m[j]]; o["l"] = [r2(x) for x in pos_l[j]]
            o["spread"] = r2(sec["spread"]); o["far"] = sec["far"]; o["mix"] = sec["mix"]
        for k in ("related", "about"):
            if k in sec:
                o[k] = sec[k]
        if sec["field"] is None and sec["project"] is not None:
            o["similar"] = psim.get(sec["key"], [])
        secs[sec["key"]] = o
    write(OUT / "data" / "claims.json", {
        "fields": [FIELD_LABEL[f] for f in L.FIELDS], "claims": claims, "sections": secs,
        "sem_pct": dict(zip(["p50", "p90", "p95", "p99", "p999"], pct)),
        "sem": [[int(round(x * 100)) for x in row] for row in sem],
    })
    print(f"done in {time.time() - t0:.0f}s")


_SEC_INDEX = {}


def sec_index(sections, key):
    if len(_SEC_INDEX) != len(sections):
        _SEC_INDEX.clear()
        _SEC_INDEX.update({s["key"]: j for j, s in enumerate(sections)})
    return _SEC_INDEX[key]


def write(path, obj):
    path.write_text(json.dumps(obj, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    print(f"wrote {path.relative_to(HERE)} ({path.stat().st_size / 1e6:.1f} MB)")


def cmd_serve(a):
    import functools
    import http.server

    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    print(f"explorer: http://{a.host}:{a.port}/")
    http.server.ThreadingHTTPServer((a.host, a.port), h).serve_forever()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--relayout", action="store_true", help="refit the 3-D layouts (a few minutes)")
    s = sub.add_parser("serve")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8767)
    a = ap.parse_args()
    {"build": cmd_build, "serve": cmd_serve}[a.cmd](a)


if __name__ == "__main__":
    main()
