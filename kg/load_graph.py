# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph>=0.4"]
# ///
"""Rebuild the knowledge-graph store from the committed dump, without rerunning the build.

    uv run kg/load_graph.py [--force]

kg/out/graph.nq.gz (in git, ~9 MB) is the whole graph as N-Quads, written by kg/build.py. The pyoxigraph store
kg/out/store/ (~200 MB of RocksDB files) is not in git; this loads it from the dump in under a minute. serve.py
calls load() itself when the store is missing.
"""
import gzip
import shutil
import sys
import time
from pathlib import Path

import pyoxigraph as ox

ROOT = Path(__file__).resolve().parents[1]
DUMP = ROOT / "kg" / "out" / "graph.nq.gz"
STORE = ROOT / "kg" / "out" / "store"


def load(force=False):
    if STORE.exists() and any(STORE.iterdir()) and not force:
        return False
    if not DUMP.exists():
        sys.exit(f"no {DUMP.relative_to(ROOT)}: run `uv run kg/build.py` to build the graph")
    t0 = time.time()
    if STORE.exists():
        shutil.rmtree(STORE)
    store = ox.Store(str(STORE))
    with gzip.open(DUMP, "rb") as fh:
        store.bulk_load(fh, format=ox.RdfFormat.N_QUADS)
    store.optimize()
    n = len(store)
    store.flush()
    del store
    print(f"loaded {n:,} quads from {DUMP.name} into {STORE} in {time.time() - t0:.0f}s")
    return True


if __name__ == "__main__":
    load(force="--force" in sys.argv)
