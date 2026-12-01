# /// script
# requires-python = ">=3.11"
# dependencies = ["duckdb>=1.2", "numpy>=1.26", "scipy>=1.11", "umap-learn>=0.5.6", "scikit-learn>=1.4"]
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
import link_more as LM  # noqa: E402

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
    recs = L.load_records() + LM.large_records()
    cid = [r["claim_id"] for r in recs]
    ci_of = {c: i for i, c in enumerate(cid)}
    conc = [json.loads(x) for f in ("concepts.jsonl", "concepts_large.jsonl") for x in (HERE / f).open(encoding="utf-8")]
    ment = defaultdict(list)          # (claim, project) -> [(field_k, start, end, node, how)]
    # SIC codes and trade descriptions: documents of their own, keyed "SIC:62012" / "T:C08", project None
    other = [json.loads(x) for f in ("concepts_sic.jsonl", "concepts_trade.jsonl") if (HERE / f).exists()
             for x in (HERE / f).open(encoding="utf-8")]
    for o in other:
        o["claim_id"] = o["claim_id"] if o["source"] == "sic" else "T:" + o["claim_id"]
    for o in conc + other:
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
    sic_ids = [o["claim_id"] for o in other if o["source"] == "sic"]
    trade_ids = [o["claim_id"] for o in other if o["source"] == "trade"]
    for c in sic_ids:   # document frequency over claims and SIC codes together, so "Manufacturing" weighs little
        df.update({x[3] for x in ment[(c, None)]})
    ND = NC + len(sic_ids)
    idf = {u: max(0.1, math.log(ND / k)) for u, k in df.items()}

    def weights(ms):
        cnt = Counter(x[3] for x in ms)
        gen = {x[3] for x in ms if x[4] == "generic"}
        return {u: c * idf.get(u, math.log(ND)) * (GENERIC_WEIGHT if u in gen else 1) for u, c in cnt.items()}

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
    for c in sic_ids + trade_ids:
        sections.append({"key": c, "claim": None, "project": None, "field": None,
                         "w": weights(ment[(c, None)])})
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
    Pt = Pt.astype(np.float32)
    for c0 in range(0, len(ppr_secs), 300):   # in chunks: claims, projects, SIC codes and trades are ~2,500 seeds
        chunk = ppr_secs[c0:c0 + 300]
        X0 = np.zeros((n, len(chunk)), np.float32)
        for k, j in enumerate(chunk):
            for u, wt in sections[j]["w"].items():
                X0[u, k] = wt
        X0 /= X0.sum(0, keepdims=True)
        X = X0.copy()
        for _ in range(40):
            X = 0.2 * X0 + 0.8 * (Pt @ X)
        # related: among the 300 pages the walk reaches most, the 15 closest in meaning to the section's concepts
        # (PageRank alone favours well-linked but off-topic pages such as Stakeholder (corporate))
        for k, j in enumerate(chunk):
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

    # ---- SIC codes and trade descriptions: text embeddings, closest articles, fit with each claim
    sic = {x["code"]: x for x in json.loads((L.ROOT / "data/sic/sic2007.json").read_text())}
    sic_codes = sorted(sic)
    # Companies House status codes (non-trading, dormant, residents' management) describe no activity: never a "best fit"
    no_activity = np.array([c in ("74990", "98000", "99999") for c in sic_codes])
    trade = {p.stem: json.loads(p.read_text()) for p in sorted((L.ROOT / "kg/data/trade").glob("*.json"))}
    trade = {k: v for k, v in trade.items() if v.get("trade") and k in ci_of}
    ST = unit(cache.get([sic_text(sic[c]) for c in sic_codes]).astype(np.float32))
    TT = unit(cache.get([L.norm_text(trade[k]["trade"]) for k in trade]).astype(np.float32)) if trade else np.zeros((0, V.shape[1]), np.float32)
    print(f"SIC and trade embeddings: {cache.api_calls} API calls so far, {cache.tokens_this_run:,} tokens")
    for key, v in list(zip(["SIC:" + c for c in sic_codes], ST)) + list(zip(["T:" + k for k in trade], TT)):
        j = sec_lookup(sections, key)
        if j is not None:
            sections[j]["about"] = [int(u) for u in np.argsort(-(V @ v))[:10]]
    # text fit: both sides centred on their own corpus mean (claims and SIC notes are different genres)
    CTc, STc = unit(CT - CT.mean(0)), unit(ST - ST.mean(0))
    TTc = unit(TT - CT.mean(0)) if len(TT) else TT
    tfit = CTc @ STc.T                       # claims x SIC
    trfit = TTc @ STc.T if len(TT) else None   # trades x SIC
    best_t = np.where(no_activity, -9, tfit)   # for ranking the best codes only; the registered code keeps its own score
    best_tr = np.where(no_activity, -9, trfit) if trfit is not None else None
    # concept fit: IDF-weighted concept vectors (shared concepts are the explanation)
    def cvec(key):
        v = np.zeros(n, np.float32)
        j = sec_lookup(sections, key)
        if j is not None:
            for u, wt in sections[j]["w"].items():
                v[u] = wt
        return v
    SCv = unit(np.array([cvec("SIC:" + c) for c in sic_codes]))
    cfit = unit(Cv.astype(np.float32)) @ SCv.T if len(sic_codes) else None
    # word fit: TF-IDF over plain words, the baseline that knows nothing of meaning
    from sklearn.feature_extraction.text import TfidfVectorizer
    ctext = {r["claim_id"]: " ".join(L.norm_text(str(pr.get(f) or "")) for pr in r["projects"] for f in L.FIELDS) for r in recs}
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
    tv = TfidfVectorizer(stop_words=sorted(ENGLISH_STOP_WORDS | {"company", "companies", "ltd", "limited", "plc"}), sublinear_tf=True, min_df=2, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]+\b")
    tv.fit([ctext[c] for c in cid] + [sic_text(sic[c]) for c in sic_codes])
    Wc, Ws = tv.transform([ctext[c] for c in cid]), tv.transform([sic_text(sic[c]) for c in sic_codes])
    wfit = (Wc @ Ws.T).toarray()
    best_w = np.where(no_activity, -9, wfit)
    vocab = np.array(tv.get_feature_names_out())

    def word_drivers(i, k, top=5):
        prod = Wc[i].multiply(Ws[k]).tocoo()
        order = np.argsort(-prod.data)[:top]
        return [str(vocab[prod.col[o]]) for o in order]

    surf = surfaces_by_doc(conc + other, idx)   # doc key -> {word: {node}} and {node: {word}}

    def word_sense(a_key, b_key):
        """Words both texts use whose linked senses differ, and concepts both name in different words."""
        (aw, an), (bw, bn) = surf.get(a_key, ({}, {})), surf.get(b_key, ({}, {}))
        clash = [[w, sorted(aw[w])[0], sorted(bw[w])[0]] for w in sorted(set(aw) & set(bw)) if not (aw[w] & bw[w])]
        hidden = [[u, sorted(an[u])[0], sorted(bn[u])[0]] for u in sorted(set(an) & set(bn)) if not (an[u] & bn[u])]
        return clash[:8], hidden[:8]

    def fit_row(i, k, trade_key=None):
        a_key = cid[i] if trade_key is None else trade_key
        shared = sorted(set(sections[sec_lookup(sections, a_key)]["w"]) & set(sections[sec_lookup(sections, "SIC:" + sic_codes[k])]["w"]),
                        key=lambda u: -min(sections[sec_lookup(sections, a_key)]["w"][u], sections[sec_lookup(sections, "SIC:" + sic_codes[k])]["w"][u]))
        clash, hidden = word_sense(a_key, "SIC:" + sic_codes[k])
        return {"code": sic_codes[k], "text": r2(tfit[i, k] if trade_key is None else trfit[list(trade).index(trade_key[2:]), k]),
                "con": r2(cfit[i, k]) if trade_key is None else None, "shared": [int(u) for u in shared[:8]],
                "clash": clash, "hidden": hidden}

    fits = {}
    reg_ranks = []
    for i, c in enumerate(cid):
        r = recs[i]
        order = np.argsort(-best_t[i])
        o = {"best": [fit_row(i, k) for k in order[:5]],
             "words": [{"code": sic_codes[k], "w": r2(wfit[i, k]), "drivers": word_drivers(i, k)} for k in np.argsort(-best_w[i])[:3]]}
        reg = r.get("sic_code")
        if reg in sic:
            k = sic_codes.index(reg)
            o["reg"] = fit_row(i, k)
            o["reg"]["rank"] = int((tfit[i] > tfit[i, k]).sum()) + 1
            o["reg"]["word_rank"] = int((wfit[i] > wfit[i, k]).sum()) + 1
            reg_ranks.append(o["reg"]["rank"])
        if c in trade:
            t = list(trade).index(c)
            tord = np.argsort(-best_tr[t])
            o["trade"] = {"quote": trade[c]["trade"], "sic_stated": trade[c].get("sic_stated"),
                          "best": [fit_row(i, k, "T:" + c) for k in tord[:3]]}
            # how the claim fits the trade description itself
            tv_ = TTc[t]
            o["trade"]["claim_fit"] = r2(float(CTc[i] @ tv_))
            o["trade"]["claim_fit_pct"] = r2(float((CTc @ tv_ < CTc[i] @ tv_).mean()))
            if "T:" + c in surf:
                cl, hd = word_sense(c, "T:" + c)
                o["trade"]["clash"], o["trade"]["hidden"] = cl, hd
        fits[c] = o
    rr = np.array(reg_ranks)
    rank_pct = {q: int(np.percentile(rr, q)) for q in (50, 75, 90, 95)} if len(rr) else {}
    print(f"SIC fit: registered code's rank among {len(sic_codes)}: median {rank_pct.get(50)}, p90 {rank_pct.get(90)}")
    # claims nearest each SIC code (for the SIC panel)
    sic_claims = {c: [cid[i] for i in np.argsort(-tfit[:, k])[:6]] for k, c in enumerate(sic_codes)}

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
            "cohort": "large" if r.get("cohort") == "large" else "sme", "sic": r.get("sic_code"), "fit": fits[c],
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
        "sic_rank_pct": rank_pct, "n_sic": len(sic_codes),
    })
    wd = json.loads((L.ROOT / "data/sic/wikidata_nace.json").read_text()) if (L.ROOT / "data/sic/wikidata_nace.json").exists() else {}
    title_node = {r[2]: i for i, r in enumerate(nodes)}
    reg_count = Counter(r.get("sic_code") for r in recs)
    write(OUT / "data" / "sic.json", {"codes": [{
        "code": c, "title": sic[c]["title"], "section": (sic[c].get("section") or {}).get("title"),
        "division": (sic[c].get("division") or {}).get("title"), "class": (sic[c].get("class") or {}).get("title"),
        "includes": (sic[c].get("includes") or "")[:1200], "excludes": (sic[c].get("excludes") or "")[:600],
        "index": (sic[c].get("index_entries") or [])[:40], "n_reg": reg_count.get(c, 0), "near": sic_claims[c],
        "wikidata": [{"title": x["title"], "route": x["route"], "via": x["via"], "level": x["level"],
                      "node": title_node.get(x["title"])} for x in wd.get(c, [])][:12],
    } for c in sic_codes]})
    write(OUT / "data" / "disambig.json", build_disambig(conc + other, recs, sic, trade, idx, nodes))
    print(f"done in {time.time() - t0:.0f}s")


_SEC_INDEX = {}


def build_disambig(objs, recs, sic, trade, idx, nodes):
    """Corpus view of what linking to Wikipedia adds, with no change to any company's text.
    words:    a word the documents use in two or more linked senses (each sense with examples in context);
              ranked by how many documents use each sense and whether the senses fall in different areas.
    concepts: a concept reached from three or more different wordings (synonyms, spellings, abbreviations)."""
    text = {}
    for r in recs:
        for p, pr in enumerate(r["projects"]):
            for k, f in enumerate(L.FIELDS):
                text[(r["claim_id"], p, k)] = L.norm_text(str(pr.get(f) or ""))
    for d in LM.sic_docs():
        for k, (_, t) in enumerate(d["paras"]):
            text[(d["claim_id"], None, k)] = t
    for c, t in trade.items():
        text[("T:" + c, None, 0)] = L.norm_text(t["trade"])
    senses = defaultdict(lambda: defaultdict(list))    # word -> node -> [(doc, project, para, span)]
    forms = defaultdict(lambda: defaultdict(set))     # node -> word -> {doc}
    for o in objs:
        for m in o["mentions"]:
            if m["how"] in ("unambiguous", "embedding") and m["page_id"] in idx:
                w, u = word_key(m["surface"]), idx[m["page_id"]]
                senses[w][u].append((o["claim_id"], o["project"], m["para"], m["span"], m["how"]))
                forms[u][w].add(o["claim_id"])

    def snippet(doc, p, k, span, width=90):
        t = text.get((doc, p, k), "")
        a, b = span
        lo, hi = max(0, a - width), min(len(t), b + width)
        return [("…" if lo else "") + t[lo:a], t[a:b], t[b:hi] + ("…" if hi < len(t) else "")]

    words = []
    for w, by in senses.items():
        docs = {u: {x[0] for x in xs} for u, xs in by.items()}
        if len(by) < 2 or sum(len(d) >= 2 for d in docs.values()) < 2:
            continue   # a second sense used once may be a linking slip; need two senses each in 2+ documents
        areas = {int(nodes[u][6]) for u in by}
        sens = []
        for u, xs in sorted(by.items(), key=lambda t: -len(docs[t[0]])):
            ex, seen = [], set()
            for doc, p, k, span, how in xs:
                if doc not in seen and len(ex) < 3:
                    seen.add(doc)
                    ex.append({"doc": doc, "p": p, "k": k, "s": snippet(doc, p, k, span), "how": how[0]})
            sens.append({"node": int(u), "docs": len(docs[u]), "ex": ex,
                         "sic": sorted({d for d in docs[u] if d.startswith("SIC:")})[:5]})
        score = sum(sorted((len(d) for d in docs.values()), reverse=True)[:2]) * (2 if len(areas) > 1 else 1)
        words.append({"w": w, "senses": sens[:5], "cross_area": len(areas) > 1, "score": score})
    words.sort(key=lambda x: -x["score"])
    concepts = []
    for u, ws in forms.items():
        if len(ws) >= 3:
            docs = set().union(*ws.values())
            concepts.append({"node": int(u), "forms": sorted(([w, len(d)] for w, d in ws.items()), key=lambda t: -t[1])[:10],
                             "docs": len(docs)})
    concepts.sort(key=lambda x: -(len(x["forms"]) * x["docs"]))
    return {"words": words[:150], "concepts": concepts[:150],
            "n_words_multi": len(words), "n_concepts_multi": len(concepts)}


def sec_lookup(sections, key):
    """Index of the section with this key, or None."""
    try:
        return sec_index(sections, key)
    except KeyError:
        return None


def sic_text(x):
    """What a SIC code is about: its title, the explanatory note's 'includes' text and the ONS index entries.
    The 'excludes' text is left out: it describes other codes' activities."""
    parts = [x["title"]]
    if x.get("includes"):
        parts.append(x["includes"])
    if x.get("index_entries"):
        parts.append("Index: " + "; ".join(x["index_entries"]))
    return L.norm_text(". ".join(parts))[:L.MAX_CHARS]


def word_key(surface):
    w = surface.lower().replace("-", " ").strip()
    return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w


def surfaces_by_doc(objs, idx):
    """doc key -> ({word: {node}}, {node: {word}}) over linked (not generic) mentions. Claims aggregate projects."""
    out = {}
    for o in objs:
        wd, nd = out.setdefault(o["claim_id"], (defaultdict(set), defaultdict(set)))
        for m in o["mentions"]:
            if m["how"] in ("unambiguous", "embedding") and m["page_id"] in idx:
                w, u = word_key(m["surface"]), idx[m["page_id"]]
                wd[w].add(u)
                nd[u].add(w)
    return out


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
