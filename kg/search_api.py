"""Free-text "like this" search for the worklist: GET /api/embed_search?q=<words>[&k=40]

Loaded by serve.py (API_MODULES). The query is embedded with the same model as the corpus
(openai/text-embedding-3-small via the LiteLLM proxy in .env) and ranked against the project vectors that export.py
writes to site/data/search_vectors.{bin,json}. Corpus texts are never re-embedded: their vectors come from
kg/cache/embeddings.sqlite (filled by build.py), and each query is cached in the same table with the same key as
build.py's Embedder, so asking the same thing twice costs nothing. New queries are rate-limited.

No numpy: serve.py's environment has only pyoxigraph, and 1,200 dot products of 512 numbers are quick in Python.

Reply: {"query": q, "model": ..., "results": [{"cid", "score", "project", "pname", "rank"}], "cached": bool}
"""
import hashlib
import json
import math
import os
import re
import sqlite3
import threading
import time
import urllib.request
from array import array
from pathlib import Path

import sys

send_json = getattr(sys.modules.get("__main__"), "send_json", None)   # serve.py run as a script
if send_json is None:
    try:
        from serve import send_json
    except Exception:  # noqa: BLE001  (imported on its own)
        def send_json(handler, obj, status=200):
            out = json.dumps(obj).encode()
            handler.send_response(status)
            handler.send_header("Content-Type", "application/json")
            handler.send_header("Content-Length", str(len(out)))
            handler.end_headers()
            handler.wfile.write(out)

MODEL = "openai/text-embedding-3-small"
MAX_QUERY = 400            # characters
RATE = (20, 60.0)          # at most 20 new (uncached) queries a minute
ROOT = Path(__file__).resolve().parents[1]
S = {"root": ROOT, "vecs": None, "mtime": None}
_lock = threading.Lock()
_calls = []


def _env():
    env = dict(os.environ)
    p = S["root"] / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$", line)
            if m and m.group(1) not in env:
                env[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return env


def _vectors():
    """Load (and reload after a new export) the float16 vectors: rows are projects, then claims."""
    data = S["root"] / "caseworker" / "site" / "data"
    meta_p, bin_p = data / "search_vectors.json", data / "search_vectors.bin"
    mt = bin_p.stat().st_mtime
    if S["vecs"] is None or S["mtime"] != mt:
        meta = json.loads(meta_p.read_text())
        flat = memoryview(bin_p.read_bytes()).cast("e")
        d = meta["dim"]
        rows = [flat[i * d:(i + 1) * d].tolist() for i in range(len(flat) // d)]
        S["vecs"] = (meta, rows[:len(meta["projects"])])
        S["mtime"] = mt
    return S["vecs"]


def _embed(text):
    """The query's vector (float list) and whether it came from the cache."""
    k = hashlib.sha1((MODEL + "\n" + text).encode()).hexdigest()
    db = sqlite3.connect(S["root"] / "kg" / "cache" / "embeddings.sqlite", timeout=10)
    try:
        db.execute("CREATE TABLE IF NOT EXISTS e (k TEXT PRIMARY KEY, v BLOB)")
        row = db.execute("SELECT v FROM e WHERE k = ?", (k,)).fetchone()
        if row:
            a = array("f")
            a.frombytes(row[0])
            return a.tolist(), True
        with _lock:
            now = time.time()
            _calls[:] = [t for t in _calls if now - t < RATE[1]]
            if len(_calls) >= RATE[0]:
                raise RuntimeError("too many new searches in the last minute; try again shortly")
            _calls.append(now)
        env = _env()
        base = env["LITELLM_PROXY_API_BASE"].rstrip("/")
        req = urllib.request.Request(base + "/embeddings", data=json.dumps({"model": MODEL, "input": [text]}).encode(),
                                     headers={"Authorization": "Bearer " + env["LITELLM_PROXY_API_KEY"],
                                              "Content-Type": "application/json"})
        v = json.loads(urllib.request.urlopen(req, timeout=60).read())["data"][0]["embedding"]
        db.execute("INSERT OR REPLACE INTO e VALUES (?, ?)", (k, array("f", v).tobytes()))
        db.commit()
        return v, False
    finally:
        db.close()


def search(text, k=40):
    meta, P = _vectors()
    v, cached = _embed(text)
    v = v[:meta["dim"]]
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    v = [x / n for x in v]
    best = {}
    for (cid, i, name), row in zip(meta["projects"], P):
        s = sum(a * b for a, b in zip(v, row))
        if cid not in best or s > best[cid][0]:
            best[cid] = (s, i, name)
    ranked = sorted(best.items(), key=lambda t: -t[1][0])[:k]
    return {"query": text, "model": MODEL, "cached": cached,
            "results": [{"cid": cid, "score": round(s, 4), "project": i, "pname": name, "rank": j + 1}
                        for j, (cid, (s, i, name)) in enumerate(ranked)]}


def embed_search(handler, query, body):
    q = re.sub(r"\s+", " ", (query.get("q") or "")).strip()
    if not q:
        return send_json(handler, {"error": "give some words to search for, e.g. ?q=site diary for groundworks"}, 400)
    if len(q) > MAX_QUERY:
        return send_json(handler, {"error": f"keep the description under {MAX_QUERY} characters"}, 400)
    try:
        k = max(1, min(int(query.get("k") or 40), 259))
    except ValueError:
        k = 40
    try:
        return send_json(handler, search(q, k))
    except RuntimeError as e:
        return send_json(handler, {"error": str(e)}, 429)


def init(store, root):
    S["root"] = Path(root)
    _vectors()   # fail now (and stay unregistered) if the export has not written the vectors


ROUTES = {("GET", "/api/embed_search"): embed_search}
