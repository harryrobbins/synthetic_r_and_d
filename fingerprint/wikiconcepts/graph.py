# /// script
# requires-python = ">=3.11"
# dependencies = ["duckdb>=1.2", "numpy>=1.26", "scipy>=1.11", "scikit-learn>=1.4", "python-igraph>=0.11",
#   "leidenalg>=0.10", "umap-learn>=0.5.6", "pyyaml>=6", "httpx>=0.27"]
# ///
"""The claim concept graph: the Wikipedia articles the claims mention, plus one or two generations of linked
articles, with structure, meaning, layouts and labels. Feeds explorer/ (see explore.py).

    uv run fingerprint/wikiconcepts/graph.py select      core + generation 1 + generation 2 (pagelinks)
    uv run fingerprint/wikiconcepts/graph.py structure   induced links, PageRank, Leiden communities, spectral embedding
    uv run fingerprint/wikiconcepts/graph.py embed       "title: short description" for every node (cached)
    uv run fingerprint/wikiconcepts/graph.py cluster     meaning clusters (UMAP + HDBSCAN) and technology areas (areas.yaml)
    uv run fingerprint/wikiconcepts/graph.py name        short labels for clusters and communities (the proxy's 'fast' model)
    uv run fingerprint/wikiconcepts/graph.py areas       each meaning cluster to one area (the 'fast' model; embeddings as fallback)
    uv run fingerprint/wikiconcepts/graph.py all         every step in order

Reads   concepts*.jsonl (core = every article a claim, SIC code or trade description links to; generic flagged)
        data/sic/wikidata_nace.json (articles Wikidata links to industry codes, also core)
        ~/data/enwiki-20261101/enwiki.duckdb (pagelinks, linktarget, lt_canon; read-only)
        ~/data/wikipedia/20261101/aliases.sqlite (article titles, short descriptions, page lengths)
Writes  ~/data/wikipedia/20261101/claimgraph/graph.duckdb plus .npy files (not in git; rebuilt by this script)

Selection. A link counts in both directions (a core page links to x, or x links to a core page). The strength of
a link between u and v is (1 + mutual) / sqrt(deg_u * deg_v) with deg the page's whole-Wikipedia degree, so
links to hubs (ISBN, United States) count for little. Generation 1: articles with links to at least G1_MIN core
pages, ranked by the summed strength of those links, best G1_CAP kept. Generation 2: the same around core plus
generation 1 (at least G2_MIN links), best G2_CAP kept. Lists, glossaries, indexes, disambiguation pages, date
pages, and people, places, works and identifiers (by short description) are never added as context.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import link as L  # noqa: E402  (shares the embedding cache, model and NONCONCEPT filter)
from build_aliases import TARGET_FILTERS  # noqa: E402

DUMPS = Path.home() / "data/enwiki-20261101/enwiki.duckdb"
ALIASES = Path.home() / "data/wikipedia/20261101/aliases.sqlite"
WORK = Path.home() / "data/wikipedia/20261101/claimgraph"
GDB = WORK / "graph.duckdb"
GRAPH_CACHE = HERE / "cache" / "graph_embeddings.sqlite"   # separate from link.py's cache, whose totals results.md reports
NODE_EMB = WORK / "node_emb.npy"
STRUCT_EMB = WORK / "node_struct.npy"
G1_MIN, G1_CAP = 2, 12000
G2_MIN, G2_CAP = 3, 8000
# context pages that are reference apparatus, not concepts
APPARATUS = re.compile(r"identifier|database of|online (library|archive|database)|academic search engine|"
                       r"bibliographic|citation index|digital library|preprint|wikipedia|authority control|"
                       r"cataloging|catalogue number|publisher|academic journal|scientific journal|"
                       r"encyclopedia|dictionary\b", re.I)


def duck(read_only=False):
    import duckdb

    WORK.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(GDB), read_only=read_only)
    return con


CONCEPT_FILES = ["concepts.jsonl", "concepts_large.jsonl", "concepts_sic.jsonl", "concepts_trade.jsonl"]


def core_pages():
    """page_id -> generic flag, for every article a document links to: the AIF claims (concepts.jsonl), the
    large-company returns, the UK SIC 2007 codes and the companies' trade descriptions (link_more.py), where
    present, plus the Wikipedia articles Wikidata links to NACE codes (data/sic/wikidata_nace.json)."""
    core = {}
    for name in CONCEPT_FILES:
        if not (HERE / name).exists():
            continue
        for line in (HERE / name).open(encoding="utf-8"):
            for m in json.loads(line)["mentions"]:
                if m["how"] in ("unambiguous", "embedding") and m["page_id"]:
                    core[m["page_id"]] = core.get(m["page_id"], False)
                elif m["how"] == "generic" and m.get("generic"):
                    core.setdefault(m["generic"], True)
    for pid in wikidata_pages().values():
        core.setdefault(pid, False)
    return core


def wikidata_pages():
    """Title -> page_id for the articles Wikidata links to NACE / ISIC codes (redirects followed)."""
    p = L.ROOT / "data/sic/wikidata_nace.json"
    if not p.exists():
        return {}
    titles = sorted({x["title"] for rows in json.loads(p.read_text()).values() for x in rows})
    db = sqlite3.connect(f"file:{ALIASES}?mode=ro", uri=True)
    out = {}
    for t in titles:   # the alias table is indexed on norm; a title is an alias of its own article (or a redirect)
        rows = db.execute("SELECT orig, page_id, source FROM alias WHERE norm = ?", (t.lower(),)).fetchall()
        hit = [pid for orig, pid, src in sorted(rows, key=lambda r: r[2]) if orig == t]
        if hit:
            out[t] = hit[0]
    return out


def articles():
    db = sqlite3.connect(f"file:{ALIASES}?mode=ro", uri=True)
    return db


def ok_context(title, desc):
    t = title.replace("_", " ")
    if any(rx.search(t) for _, rx in TARGET_FILTERS):
        return False
    if re.match(r"^(Glossary|Index|Outline|List|Lists|Comparison|Timeline|History) of ", t):
        return False
    d = desc or ""
    return not (L.NONCONCEPT.search(d) or L.TYPE_QUALIFIER.search(t) or APPARATUS.search(d))


# ------------------------------------------------------------------ select
def neighbour_scores(con, seed_table, exclude_table, min_links):
    """Strength-summed links from the pages in seed_table (id, deg) to every other article."""
    con.execute(f"""
        CREATE OR REPLACE TEMP TABLE nb AS
        WITH outl AS (SELECT l.src AS s, k.id AS x FROM w.pagelinks l JOIN w.lt_canon k USING (lt)
                      WHERE l.src IN (SELECT id FROM {seed_table})),
             inl AS (SELECT k.id AS s, l.src AS x FROM w.pagelinks l JOIN w.lt_canon k USING (lt)
                     WHERE k.id IN (SELECT id FROM {seed_table})),
             both_ AS (SELECT s, x, count(*) AS dirs FROM (SELECT DISTINCT s, x FROM outl UNION ALL
                                                           SELECT DISTINCT s, x FROM inl) GROUP BY s, x)
        SELECT x, s, dirs FROM both_ WHERE x <> s AND x NOT IN (SELECT id FROM {exclude_table})""")
    con.execute(f"""CREATE OR REPLACE TEMP TABLE cand AS
        SELECT x AS id, count(*) AS nlinks FROM nb GROUP BY x HAVING count(*) >= {min_links}""")
    degree(con, "cand")
    return con.execute(f"""
        SELECT nb.x, count(*) AS nlinks, sum(nb.dirs / sqrt(sd.deg * cd.deg)) AS strength
        FROM nb JOIN {seed_table} sd ON sd.id = nb.s JOIN deg cd ON cd.id = nb.x
        WHERE nb.x IN (SELECT id FROM cand) GROUP BY nb.x ORDER BY strength DESC""").fetchall()


def degree(con, table):
    """Whole-Wikipedia degree (distinct in + out neighbours, ns0) of the pages in table, added to deg."""
    con.execute("CREATE TABLE IF NOT EXISTS deg (id BIGINT PRIMARY KEY, deg DOUBLE)")
    con.execute(f"""
        INSERT OR IGNORE INTO deg
        WITH ids AS (SELECT id FROM {table} WHERE id NOT IN (SELECT id FROM deg)),
             o AS (SELECT l.src AS id, count(*) AS n FROM w.pagelinks l WHERE l.src IN (SELECT id FROM ids) GROUP BY 1),
             i AS (SELECT k.id, count(*) AS n FROM w.pagelinks l JOIN w.lt_canon k USING (lt)
                   WHERE k.id IN (SELECT id FROM ids) GROUP BY 1)
        SELECT ids.id, greatest(1, coalesce(o.n, 0) + coalesce(i.n, 0)) FROM ids LEFT JOIN o USING (id) LEFT JOIN i USING (id)""")


def pick(rows, art, cap, gen):
    out = []
    dropped = 0
    for x, nlinks, strength in rows:
        a = art.execute("SELECT title, short_desc, is_disambig FROM article WHERE page_id = ?", (x,)).fetchone()
        if not a or a[2] or not ok_context(a[0], a[1]):
            dropped += 1
            continue
        out.append((x, gen, nlinks, strength))
        if len(out) >= cap:
            break
    return out, dropped


def cmd_select(a):
    t0 = time.time()
    con = duck()
    con.execute(f"ATTACH '{DUMPS}' AS w (READ_ONLY)")
    art = articles()
    core = core_pages()
    con.execute("CREATE OR REPLACE TABLE node (id BIGINT PRIMARY KEY, gen INTEGER, generic BOOLEAN, nlinks INTEGER, strength DOUBLE)")
    con.executemany("INSERT INTO node VALUES (?, 0, ?, NULL, NULL)", [(i, g) for i, g in core.items()])
    con.execute("DROP TABLE IF EXISTS deg")
    degree(con, "node")
    con.execute("CREATE OR REPLACE TEMP TABLE seed AS SELECT n.id, d.deg FROM node n JOIN deg d USING (id)")
    rows = neighbour_scores(con, "seed", "node", a.g1_min)
    g1, d1 = pick(rows, art, a.g1_cap, 1)
    print(f"core {len(core):,} pages; gen 1: {len(rows):,} candidates with >= {a.g1_min} links, {d1:,} filtered, "
          f"{len(g1):,} kept ({time.time() - t0:.0f}s)")
    con.executemany("INSERT INTO node VALUES (?, ?, false, ?, ?)", g1)
    if a.g2_cap:
        con.execute("CREATE OR REPLACE TEMP TABLE seed AS SELECT n.id, d.deg FROM node n JOIN deg d USING (id)")
        rows = neighbour_scores(con, "seed", "node", a.g2_min)
        g2, d2 = pick(rows, art, a.g2_cap, 2)
        print(f"gen 2: {len(rows):,} candidates with >= {a.g2_min} links, {d2:,} filtered, {len(g2):,} kept "
              f"({time.time() - t0:.0f}s)")
        con.executemany("INSERT INTO node VALUES (?, ?, false, ?, ?)", g2)
    # titles and descriptions
    meta = [(i, *art.execute("SELECT title, coalesce(short_desc, ''), page_len FROM article WHERE page_id = ?",
                             (i,)).fetchone()) for (i,) in con.execute("SELECT id FROM node").fetchall()]
    con.execute("CREATE OR REPLACE TABLE meta (id BIGINT PRIMARY KEY, title VARCHAR, description VARCHAR, page_len BIGINT)")
    con.executemany("INSERT INTO meta VALUES (?, ?, ?, ?)", meta)
    for g, n in con.execute("SELECT gen, count(*) FROM node GROUP BY 1 ORDER BY 1").fetchall():
        sample = [r[0] for r in con.execute(f"""SELECT m.title FROM node n JOIN meta m USING (id) WHERE gen = {g}
                                                ORDER BY strength DESC NULLS LAST LIMIT 25""").fetchall()]
        print(f"  gen {g}: {n:,}  e.g. {'; '.join(sample)}")


# ------------------------------------------------------------------ structure
def cmd_structure(a):
    import igraph as ig
    import leidenalg
    from scipy import sparse
    from sklearn.utils.extmath import randomized_svd

    t0 = time.time()
    con = duck()
    con.execute(f"ATTACH '{DUMPS}' AS w (READ_ONLY)")
    con.execute("""CREATE OR REPLACE TABLE edge AS
        WITH e AS (SELECT DISTINCT l.src, k.id AS dst FROM w.pagelinks l JOIN w.lt_canon k USING (lt)
                   WHERE l.src IN (SELECT id FROM node) AND k.id IN (SELECT id FROM node) AND l.src <> k.id)
        SELECT e.src, e.dst, EXISTS (SELECT 1 FROM e r WHERE r.src = e.dst AND r.dst = e.src) AS mutual FROM e""")
    ids = [r[0] for r in con.execute("SELECT id FROM node ORDER BY gen, strength DESC NULLS FIRST, id").fetchall()]
    idx = {x: i for i, x in enumerate(ids)}
    E = con.execute("SELECT src, dst FROM edge").fetchnumpy()
    s = np.array([idx[x] for x in E["src"]]); d = np.array([idx[x] for x in E["dst"]])
    n = len(ids)
    print(f"structure: {n:,} nodes, {len(s):,} directed links ({time.time() - t0:.0f}s)")
    g = ig.Graph(n=n, edges=list(zip(s.tolist(), d.tolist())), directed=True)
    pr = np.array(g.pagerank(directed=True))
    lo, hi = np.minimum(s, d), np.maximum(s, d)
    key, cnt = np.unique(lo.astype(np.int64) * n + hi, return_counts=True)   # mutual pairs count 2
    ul, uh = (key // n).astype(int), (key % n).astype(int)
    u = ig.Graph(n=n, edges=list(zip(ul.tolist(), uh.tolist())), directed=False)
    u.es["weight"] = cnt.astype(float).tolist()
    part = leidenalg.find_partition(u, leidenalg.RBConfigurationVertexPartition, weights="weight",
                                    resolution_parameter=a.resolution, seed=7, n_iterations=-1)
    comm = np.array(part.membership)
    A = sparse.coo_matrix((cnt.astype(float), (ul, uh)), shape=(n, n)).tocsr()
    A = A + A.T
    k = np.asarray(A.sum(1)).ravel()
    C = sparse.csr_matrix((np.ones(n), (np.arange(n), comm)))
    kc = (A @ C).toarray()
    with np.errstate(divide="ignore", invalid="ignore"):
        partic = 1 - np.nansum((kc / k[:, None]) ** 2, axis=1)
    partic[k == 0] = 0
    dinv = sparse.diags(1 / np.sqrt(np.maximum(k, 1)))
    Z, S, _ = randomized_svd(dinv @ A @ dinv, n_components=64, random_state=7)
    Z = Z * np.sqrt(S)
    Z /= np.linalg.norm(Z, axis=1, keepdims=True) + 1e-12
    np.save(STRUCT_EMB, Z.astype(np.float32))
    con.execute("""CREATE OR REPLACE TABLE struct (id BIGINT PRIMARY KEY, row INTEGER, pagerank DOUBLE, community INTEGER,
                   participation DOUBLE, degree INTEGER)""")
    con.executemany("INSERT INTO struct VALUES (?, ?, ?, ?, ?, ?)",
                    [(x, i, float(pr[i]), int(comm[i]), float(partic[i]), int(k[i])) for i, x in enumerate(ids)])
    sizes = np.bincount(comm)
    iso = int((k == 0).sum())
    comps = u.connected_components()
    print(f"  {len(sizes)} communities, largest {sorted(sizes)[-8:][::-1]}; {iso} isolated nodes; "
          f"largest component {max(comps.sizes()):,} of {n:,} ({time.time() - t0:.0f}s)")


# ------------------------------------------------------------------ embed
def node_text(title, desc):
    return L.cand_text((title, desc, 0))


def cmd_embed(a):
    con = duck()
    rows = con.execute("SELECT s.row, m.title, m.description FROM struct s JOIN meta m USING (id) ORDER BY s.row").fetchall()
    cache = L.EmbedCache(GRAPH_CACHE)
    V = cache.get([node_text(t, d) for _, t, d in rows]).astype(np.float32)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    np.save(NODE_EMB, V.astype(np.float16))
    print(f"embedded {len(rows):,} nodes: {cache.api_calls} API calls, {cache.tokens_this_run:,} tokens")


# ------------------------------------------------------------------ cluster + areas
def cmd_cluster(a):
    import umap
    import yaml
    from sklearn.cluster import HDBSCAN

    t0 = time.time()
    con = duck()
    V = np.load(NODE_EMB).astype(np.float32)
    red = umap.UMAP(n_components=10, n_neighbors=30, min_dist=0.0, metric="cosine", random_state=7).fit_transform(V)
    lab = HDBSCAN(min_cluster_size=a.min_cluster, min_samples=5).fit_predict(red)
    weak = lab < 0
    if weak.any() and (~weak).any():
        cents = np.array([red[lab == c].mean(0) for c in range(lab.max() + 1)])
        lab[weak] = np.argmin(((red[weak, None, :] - cents[None]) ** 2).sum(-1), axis=1)
    # technology areas: each meaning cluster joins the area its centroid is closest to
    spec = yaml.safe_load((HERE / "areas.yaml").read_text())
    cache = L.EmbedCache(GRAPH_CACHE)
    Av = cache.get([f"{x['name']}: {x['about']}" for x in spec]).astype(np.float32)
    Av /= np.linalg.norm(Av, axis=1, keepdims=True)
    area = np.full(len(V), -1)
    for c in np.unique(lab):
        sel = (lab == c) & ~weak
        if not sel.any():
            sel = lab == c
        cent = V[sel].mean(0)
        sims = Av @ (cent / np.linalg.norm(cent))
        area[lab == c] = int(sims.argmax()) if sims.max() >= a.floor else -1
    # a weak page with a clear area of its own takes it
    S = V @ Av.T
    top2 = np.sort(S, 1)[:, -2:]
    clear = (top2[:, 1] - top2[:, 0] >= 0.03) & (top2[:, 1] >= a.floor)
    area[weak & clear] = S.argmax(1)[weak & clear]
    con.execute("CREATE OR REPLACE TABLE meaning (row INTEGER PRIMARY KEY, cluster INTEGER, weak BOOLEAN, area INTEGER)")
    con.executemany("INSERT INTO meaning VALUES (?, ?, ?, ?)",
                    [(i, int(lab[i]), bool(weak[i]), int(area[i])) for i in range(len(V))])
    con.execute("CREATE OR REPLACE TABLE area (id INTEGER, name VARCHAR, about VARCHAR, outside BOOLEAN)")
    con.executemany("INSERT INTO area VALUES (?, ?, ?, ?)", [(k, x["name"], x["about"], bool(x.get("outside")))
                                                             for k, x in enumerate(spec)])
    print(f"cluster: {lab.max() + 1} meaning clusters, {weak.sum():,} weak ({time.time() - t0:.0f}s)")
    for k, x in [(-1, {"name": "(none)"})] + list(enumerate(spec)):
        print(f"  {x['name']}: {(area == k).sum():,}")


# ------------------------------------------------------------------ name
def cmd_name(a):
    import asyncio
    import os

    import httpx

    L.load_env()
    base, key = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/"), os.environ["LITELLM_PROXY_API_KEY"]
    con = duck()
    jobs = []
    for kind, q in (("community", "SELECT s.community, list(m.title ORDER BY s.pagerank DESC)[1:30], count(*) "
                                  "FROM struct s JOIN meta m USING (id) GROUP BY 1 HAVING count(*) >= 3"),
                    ("meaning", "SELECT g.cluster, list(m.title ORDER BY s.pagerank DESC)[1:30], count(*) FROM meaning g "
                                "JOIN struct s USING (row) JOIN meta m USING (id) GROUP BY 1 HAVING count(*) >= 3")):
        for c, titles, size in con.execute(q).fetchall():
            jobs.append((kind, c, titles, size))
    sem = asyncio.Semaphore(8)
    out, failed = {}, []

    async def one(client, kind, c, titles):
        prompt = ("These Wikipedia article titles form one cluster in a map of science and technology:\n"
                  + "; ".join(titles) + "\n\nGive the cluster a short, plain label of 2 to 4 words that a technical "
                  "assessor would recognise (e.g. 'battery chemistry', 'computer vision', 'concrete and cement'). "
                  "Reply with the label only, in sentence case.")
        async with sem:
            for attempt in range(5):
                try:
                    r = await client.post(f"{base}/v1/chat/completions", headers={"Authorization": f"Bearer {key}"},
                                          json={"model": "fast", "max_tokens": 800,
                                                "messages": [{"role": "user", "content": prompt}]})
                    r.raise_for_status()
                    txt = (r.json()["choices"][0]["message"]["content"] or "").strip().strip(".'\"")
                    if txt:
                        out[(kind, c)] = txt
                        return
                    raise RuntimeError("empty reply")
                except Exception:  # noqa: BLE001
                    await asyncio.sleep(2 ** attempt)
            failed.append((kind, c))
            out[(kind, c)] = "; ".join(titles[:2])

    async def run():
        async with httpx.AsyncClient(timeout=60) as client:
            await asyncio.gather(*(one(client, k, c, t) for k, c, t, _ in jobs))

    asyncio.run(run())
    con.execute("CREATE OR REPLACE TABLE cluster_label (kind VARCHAR, id INTEGER, label VARCHAR, size INTEGER)")
    con.executemany("INSERT INTO cluster_label VALUES (?, ?, ?, ?)",
                    [(k, c, out.get((k, c), ""), size) for k, c, _, size in jobs])
    print(f"name: labelled {len(out) - len(failed)} clusters; {len(failed)} fell back to their top titles")


def chat_many(prompts, max_tokens=800):
    """Send prompts to the proxy's 'fast' model, 8 at a time. Returns replies ('' where every retry failed)."""
    import asyncio
    import os

    import httpx

    L.load_env()
    base, key = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/"), os.environ["LITELLM_PROXY_API_KEY"]
    sem = asyncio.Semaphore(8)
    out = [""] * len(prompts)

    async def one(client, i, prompt):
        async with sem:
            for attempt in range(5):
                try:
                    r = await client.post(f"{base}/v1/chat/completions", headers={"Authorization": f"Bearer {key}"},
                                          json={"model": "fast", "max_tokens": max_tokens,
                                                "messages": [{"role": "user", "content": prompt}]})
                    r.raise_for_status()
                    txt = (r.json()["choices"][0]["message"]["content"] or "").strip()
                    if txt:
                        out[i] = txt
                        return
                except Exception:  # noqa: BLE001
                    pass
                await asyncio.sleep(2 ** attempt)

    async def run():
        async with httpx.AsyncClient(timeout=90) as client:
            await asyncio.gather(*(one(client, i, p) for i, p in enumerate(prompts)))

    asyncio.run(run())
    return out


# ------------------------------------------------------------------ areas (by the model, per meaning cluster)
def cmd_areas(a):
    """Assign each meaning cluster to one area of areas.yaml, asking the model with the cluster's label and its
    30 best-connected titles. Clusters it cannot place keep the embedding assignment from `cluster`."""
    import yaml

    con = duck()
    spec = yaml.safe_load((HERE / "areas.yaml").read_text())
    menu = "\n".join(f"{k + 1}. {x['name']}: {x['about']}" for k, x in enumerate(spec))
    rows = con.execute("""SELECT g.cluster, any_value(l.label), list(m.title ORDER BY s.pagerank DESC)[1:30]
                          FROM meaning g JOIN struct s USING (row) JOIN meta m USING (id)
                          LEFT JOIN cluster_label l ON l.kind = 'meaning' AND l.id = g.cluster
                          GROUP BY g.cluster ORDER BY g.cluster""").fetchall()
    prompts = [f"A cluster of Wikipedia articles, labelled '{lab}', contains: {'; '.join(t)}.\n\n"
               f"Which ONE of these areas does the cluster belong to?\n{menu}\n\nReply with the number only."
               for _, lab, t in rows]
    replies = chat_many(prompts)
    moved = kept = 0
    for (c, lab, _), rep in zip(rows, replies):
        m = re.search(r"\d+", rep)
        k = int(m.group()) - 1 if m else -1
        if 0 <= k < len(spec):
            moved += con.execute("SELECT count(*) FROM meaning WHERE cluster = ? AND area <> ?", [c, k]).fetchone()[0]
            con.execute("UPDATE meaning SET area = ? WHERE cluster = ?", [k, c])
        else:
            kept += 1
    print(f"areas: {len(rows) - kept} clusters assigned by the model ({moved:,} pages moved), {kept} kept the "
          "embedding assignment")
    for k, x in enumerate(spec):
        n = con.execute("SELECT count(*) FROM meaning WHERE area = ?", [k]).fetchone()[0]
        print(f"  {x['name']}: {n:,}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["select", "structure", "embed", "cluster", "name", "areas", "all"])
    ap.add_argument("--g1-min", type=int, default=G1_MIN)
    ap.add_argument("--g1-cap", type=int, default=G1_CAP)
    ap.add_argument("--g2-min", type=int, default=G2_MIN)
    ap.add_argument("--g2-cap", type=int, default=G2_CAP, help="0 = one generation only")
    ap.add_argument("--resolution", type=float, default=1.0, help="Leiden resolution")
    ap.add_argument("--min-cluster", type=int, default=25, help="HDBSCAN minimum meaning-cluster size")
    ap.add_argument("--floor", type=float, default=0.15, help="minimum cosine for a cluster to join an area")
    a = ap.parse_args()
    steps = ["select", "structure", "embed", "cluster", "name", "areas"] if a.cmd == "all" else [a.cmd]
    for s in steps:
        {"select": cmd_select, "structure": cmd_structure, "embed": cmd_embed, "cluster": cmd_cluster,
         "name": cmd_name, "areas": cmd_areas}[s](a)


if __name__ == "__main__":
    main()
