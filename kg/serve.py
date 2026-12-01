# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph>=0.4", "jsonschema>=4.21", "markupsafe>=2.1", "markdown>=3.5"]
# ///
"""Serve the caseworker site and a read-only SPARQL endpoint over the knowledge graph.

    uv run kg/serve.py [--port 8768] [--host 127.0.0.1]

GET  /...          files from caseworker/site/ (JSON gzipped when the client accepts it)
POST /sparql       body = a SPARQL SELECT/ASK query; returns {"vars": [...], "rows": [...], "truncated": bool}
GET|POST /api/...  optional JSON APIs registered by modules in API_MODULES (semantic search, caseworker agent);
                   a module that fails to import is skipped and its features hide themselves in the page.
Read-only: the store is opened read-only, and UPDATE requests are refused.
"""
import argparse
import json
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pyoxigraph as ox

ROOT = Path(__file__).resolve().parents[1]
if not (ROOT / "kg/out/store").exists():   # a fresh checkout has the dump (graph.nq.gz), not the store
    import sys
    sys.path.insert(0, str(ROOT / "kg"))
    import load_graph
    load_graph.load()
STORE = ox.Store.read_only(str(ROOT / "kg/out/store"))


# /api routes: each module exposes ROUTES = {("GET"|"POST", "/api/name"): fn(handler, query: dict, body: bytes)}
API_MODULES = ["search_api", "agent.api"]
API = {}


def load_api():
    import importlib
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    for name in API_MODULES:
        try:
            mod = importlib.import_module(name)
            mod.init(STORE, ROOT) if hasattr(mod, "init") else None
            API.update(mod.ROUTES)
            print(f"api: {name} -> {', '.join(p for _, p in mod.ROUTES)}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"api: {name} not loaded ({e.__class__.__name__}: {e})", flush=True)


def send_json(handler, obj, status=200):
    out = json.dumps(obj).encode()
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(out)))
    handler.send_header("Cache-Control", "no-store")
    handler.end_headers()
    handler.wfile.write(out)


_GZ = {}   # path -> (mtime, gzipped bytes): the explorer's JSON is 20 MB raw, a few MB gzipped (phones)


class Handler(SimpleHTTPRequestHandler):
    def api(self, method):
        from urllib.parse import parse_qs, urlsplit
        u = urlsplit(self.path)
        fn = API.get((method, u.path))
        if fn is None:
            if u.path == "/api/status":   # which optional features this server offers
                return send_json(self, {"routes": sorted(p for _, p in API)})
            return send_json(self, {"error": "not found"}, 404)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0) or 0)) if method == "POST" else b""
        try:
            return fn(self, {k: v[0] for k, v in parse_qs(u.query).items()}, body)
        except Exception as e:  # noqa: BLE001
            return send_json(self, {"error": f"{e.__class__.__name__}: {e}"}, 500)

    def do_GET(self):
        if self.path.startswith("/api/"):
            return self.api("GET")
        path = Path(self.translate_path(self.path))
        if path.suffix == ".json" and path.is_file() and "gzip" in self.headers.get("Accept-Encoding", ""):
            import gzip
            mt = path.stat().st_mtime
            if _GZ.get(path, (None,))[0] != mt:
                _GZ[path] = (mt, gzip.compress(path.read_bytes(), 6))
            body = _GZ[path][1]
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_POST(self):
        if self.path.startswith("/api/"):
            return self.api("POST")
        if self.path != "/sparql":
            self.send_error(404)
            return
        q = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        try:
            if re.search(r"\b(INSERT|DELETE|LOAD|CLEAR|DROP|CREATE)\b", q, re.I) and not re.search(r"\bSELECT\b", q, re.I):
                raise ValueError("read-only endpoint: updates are not allowed")
            res = STORE.query(q)
            if isinstance(res, bool):
                body = {"vars": ["result"], "rows": [{"result": res}], "truncated": False}
            else:
                vs = [v.value for v in res.variables]
                rows = []
                for i, r in enumerate(res):
                    if i >= 500:
                        break
                    rows.append({v: (r[v].value if r[v] is not None else None) for v in vs})
                body = {"vars": vs, "rows": rows, "truncated": len(rows) == 500}
        except Exception as e:  # noqa: BLE001
            body = {"error": str(e)}
        out = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8768)
    ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    load_api()
    srv = ThreadingHTTPServer((a.host, a.port), partial(Handler, directory=str(ROOT / "caseworker/site")))
    print(f"caseworker site + /sparql on http://{a.host}:{a.port}/", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
