# /// script
# requires-python = ">=3.11"
# dependencies = ["wordfreq>=3.1", "duckdb>=1.1"]
# ///
"""Phase 1 of the Wikipedia concept-linking prototype: the alias dictionary.

    uv run fingerprint/wikiconcepts/build_aliases.py [--dump-dir ~/data/enwiki-20261101] [--out-dir ~/data/wikipedia/20261101]

Reads (untrusted, only parsed; the folder is never written) the three enwiki SQL dumps in <dump-dir>
(default ~/data/enwiki-20261101, shared with another project):
    enwiki-<date>-page.sql.gz, enwiki-<date>-redirect.sql.gz, enwiki-<date>-page_props.sql.gz
Each file's column order is read from its own CREATE TABLE statement, not assumed.

Writes <out-dir>/aliases.sqlite (default ~/data/wikipedia/20261101, outside git) with
    article(page_id, title, short_desc, page_len, is_disambig)     namespace 0, non-redirect pages
    alias(norm, orig, page_id, source)                              normalised surface -> article
        norm   : NFKC, lower case, underscores -> spaces, tokens = \\w+ runs joined by one space
        orig   : the same tokens with the original casing (used for the case check at match time)
        source : 1 = title, 2 = title with trailing "(qualifier)" removed, 3 = redirect,
                 4 = outgoing link of the disambiguation page for that surface (see add_disambig_links)
    common_word(word, rank)                                         wordfreq top-20k English words, 0 = most frequent
and fingerprint/wikiconcepts/manifest.json (dump date, files, sizes, sha1, row and filter counts).

Stdlib parsing, one process. Takes roughly 20-40 minutes on this laptop.

Source 4 needs the disambiguation pages' outgoing links, which are not in the three dumps above. They are read
(read-only) from <dump-dir>/enwiki.duckdb, a staging database of the same dump's pagelinks/linktarget tables
built by another project (tables pagelinks(src, lt), linktarget(lt, title), lt_canon(lt, id) = link target
resolved to a namespace-0 page id through redirects). The build stops with an error if it is missing. Re-run only
this step on an existing aliases.sqlite with --disambig-only.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"\w+")
COMMON_N = 20000

# target-article filters (titles, after underscores -> spaces)
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
TARGET_FILTERS = [
    ("list_or_index_page", re.compile(r"^(List|Lists|Index|Outline|Timeline|Glossary|Bibliography|Deaths) (of|in) ")),
    ("year_in_page", re.compile(r"^\d{1,4}(s)?( BC| BCE| AD| CE)? in ")),
    ("year_or_number_page", re.compile(r"^\d{1,4}(s)?( BC| BCE| AD| CE)?$")),
    ("date_page", re.compile(rf"^(({MONTHS}) \d{{1,2}}|\d{{1,2}} ({MONTHS}))$|^({MONTHS}) \d{{4}}$")),
]
QUALIFIER = re.compile(r"^(.*\S)\s+\([^()]*\)$")
DATE_SURFACE = re.compile(rf"^((\d{{1,2}} )?({MONTHS.lower()})( \d{{1,4}})*|\d+( \d+)*)$")


def norm_tokens(s, lower=True):
    s = unicodedata.normalize("NFKC", s.replace("_", " "))
    return TOKEN.findall(s.lower() if lower else s)


# ------------------------------------------------------------------ SQL dump parsing
def unescape(b):
    """MySQL single-quoted string literal (without quotes) -> str."""
    if b"\\" in b:
        b = re.sub(rb"\\(.)", lambda m: {b"n": b"\n", b"t": b"\t", b"r": b"\r", b"0": b"\0"}.get(m.group(1), m.group(1)), b)
    return b.decode("utf-8", "replace")


def read_schema(fh):
    """Consume lines up to the end of CREATE TABLE; return (table, [(column, kind)])."""
    cols, table, inside = [], None, False
    for line in fh:
        if line.startswith(b"CREATE TABLE"):
            table = re.search(rb"`(\w+)`", line).group(1).decode()
            inside = True
            continue
        if inside:
            m = re.match(rb"\s+`(\w+)`\s+(\w+)", line)
            if m:
                t = m.group(2).lower()
                kind = "int" if b"int" in t else "float" if t in (b"double", b"float", b"decimal") else "str"
                cols.append((m.group(1).decode(), kind))
            elif line.startswith(b")"):
                return table, cols
    raise ValueError("no CREATE TABLE found")


def row_regex(cols):
    piece = {"int": rb"(-?\d+|NULL)", "float": rb"([-+0-9.eE]+|NULL)", "str": rb"('(?:[^'\\]|\\.)*'|NULL)"}
    return re.compile(rb"\(" + rb",".join(piece[k] for _, k in cols) + rb"\)")


def iter_rows(path, want):
    """Yield dicts of the wanted columns for every row of the dump at `path`."""
    with gzip.open(path, "rb") as fh:
        table, cols = read_schema(fh)
        names = [c for c, _ in cols]
        kinds = dict(cols)
        missing = [w for w in want if w not in kinds]
        if missing:
            raise ValueError(f"{path.name}: columns {missing} not in schema {names}")
        rx = row_regex(cols)
        pos = [names.index(w) for w in want]
        for line in fh:  # one row per line in current dumps; findall also copes with many rows per line
            if not line.startswith(b"("):
                continue
            for tup in rx.findall(line):
                out = []
                for w, i in zip(want, pos):
                    v = tup[i]
                    if v == b"NULL":
                        out.append(None)
                    elif kinds[w] == "int":
                        out.append(int(v))
                    elif kinds[w] == "float":
                        out.append(float(v))
                    else:
                        out.append(unescape(v[1:-1]))
                yield out
    print(f"  parsed {path.name}: table `{table}`, columns {names}", file=sys.stderr)


def sha1_of(path):
    h = hashlib.sha1()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ disambiguation-page links (source 4)
def stem_ok(base_norm, link_title):
    """A disambiguation entry is kept as a candidate only if its title contains a word sharing the first five
    letters of the base term's head word ("aggregation" -> Protein aggregation, not Platelet). Checked on the link
    title and on the title of the article the link resolves to."""
    head = base_norm.split(" ")[-1]
    pre = head[:5]
    return any(t.startswith(pre) for t in norm_tokens(link_title))


def add_disambig_links(path, duck_path, manifest):
    import duckdb
    t0 = time.time()
    db = sqlite3.connect(path)
    db.execute("DELETE FROM alias WHERE source = 4")
    keep = {}
    for pid, title in db.execute("SELECT page_id, title FROM article WHERE NOT is_disambig"):
        if not any(rx.search(title) for _, rx in TARGET_FILTERS):
            keep[pid] = title
    dis = dict(db.execute("SELECT page_id, title FROM article WHERE is_disambig").fetchall())
    con = duckdb.connect(str(duck_path), read_only=True)
    con.execute("SET threads = 4")
    n_dpage = con.execute("SELECT count(*) FROM page").fetchone()[0]
    if n_dpage != manifest["counts"]["page_rows_ns0"]:
        sys.exit(f"{duck_path} has {n_dpage} pages, the dumps have {manifest['counts']['page_rows_ns0']} "
                 "namespace-0 pages: not the same dump")
    rows = con.execute("""SELECT pl.src, lt.title, lc.id FROM pagelinks pl
                          JOIN linktarget lt ON lt.lt = pl.lt JOIN lt_canon lc ON lc.lt = pl.lt
                          WHERE pl.src IN (SELECT unnest(?::BIGINT[]))""", [sorted(dis)]).fetchall()
    con.close()
    c = {"links_from_disambiguation_pages": len(rows), "dropped_target_not_kept": 0, "dropped_stem_mismatch": 0}
    out = set()
    for src, ltitle, tid in rows:
        if tid not in keep:
            c["dropped_target_not_kept"] += 1
            continue
        title = dis[src]
        m = QUALIFIER.match(title)
        base = m.group(1) if m else title
        norm = " ".join(norm_tokens(base))
        # both the link as written and the article it resolves to must be about the term
        # ("JSON_Schema" redirects to JSON, which is not a sense of "schema")
        if len(norm) < 3 or not stem_ok(norm, ltitle.replace("_", " ")) or not stem_ok(norm, keep[tid]):
            c["dropped_stem_mismatch"] += 1
            continue
        out.add((norm, " ".join(norm_tokens(base, lower=False)), tid, 4))
    # a (surface, article) pair already reachable by title/qualifier/redirect keeps its better source
    have = set()
    for norm in sorted({o[0] for o in out}):
        for pid, in db.execute("SELECT page_id FROM alias WHERE norm = ?", (norm,)):
            have.add((norm, pid))
    new = sorted(o for o in out if (o[0], o[2]) not in have)
    db.executemany("INSERT INTO alias VALUES (?,?,?,?)", new)
    db.commit()
    db.close()
    c["alias_rows_added"] = len(new)
    c["surfaces_with_added_candidates"] = len({o[0] for o in new})
    manifest["disambiguation_links"] = {
        "source": str(duck_path).replace(str(Path.home()), "~") + " (read-only; tables pagelinks, linktarget, lt_canon)",
        "bytes": duck_path.stat().st_size, "page_count_check": n_dpage, **c, "seconds": round(time.time() - t0)}


# ------------------------------------------------------------------ build
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump-dir", default=str(Path.home() / "data/enwiki-20261101"),
                    help="folder holding the dumps; only read, never written")
    ap.add_argument("--out-dir", default=str(Path.home() / "data/wikipedia/20261101"))
    ap.add_argument("--date", default="20261101")
    ap.add_argument("--duckdb", default=None, help="pagelinks staging DB (default <dump-dir>/enwiki.duckdb)")
    ap.add_argument("--disambig-only", action="store_true", help="only (re)build the source-4 aliases")
    args = ap.parse_args()
    src = Path(args.dump_dir).expanduser()
    ddir = Path(args.out_dir).expanduser()
    ddir.mkdir(parents=True, exist_ok=True)
    date = args.date
    duck = Path(args.duckdb).expanduser() if args.duckdb else src / "enwiki.duckdb"
    if not duck.exists():
        sys.exit(f"missing {duck}: the read-only pagelinks staging database is required for disambiguation-page "
                 "candidates (source 4). Pass --duckdb PATH.")
    if args.disambig_only:
        mpath = HERE / "manifest.json"
        manifest = json.loads(mpath.read_text())
        add_disambig_links(ddir / "aliases.sqlite", duck, manifest)
        mpath.write_text(json.dumps(manifest, indent=2) + "\n")
        print(json.dumps(manifest["disambiguation_links"], indent=2))
        return
    files = {t: src / f"enwiki-{date}-{t}.sql.gz" for t in ("page", "redirect", "page_props")}
    sums = {}
    for line in (src / f"enwiki-{date}-sha1sums.txt").read_text().splitlines():
        h, name = line.split()
        sums[name] = h
    manifest = {"dump_date": date, "source": f"https://dumps.wikimedia.org/enwiki/{date}/", "dump_folder": str(src).replace(str(Path.home()), "~"), "files": {}, "counts": {},
                "filters": {}}
    for t, p in files.items():
        h = sha1_of(p)
        if h != sums[p.name]:
            sys.exit(f"checksum mismatch for {p.name}: {h} != {sums[p.name]}")
        manifest["files"][p.name] = {"bytes": p.stat().st_size, "sha1": h, "sha1_verified": True}
    print("checksums verified", file=sys.stderr)

    out = ddir / "aliases.sqlite"
    tmp = ddir / "aliases.sqlite.tmp"
    if tmp.exists():
        tmp.unlink()
    db = sqlite3.connect(tmp)
    db.executescript("""
        PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; PRAGMA temp_store=FILE; PRAGMA cache_size=-1000000;
        CREATE TABLE page0(page_id INTEGER PRIMARY KEY, title TEXT, is_redirect INT, page_len INT);
        CREATE TABLE redirect0(rd_from INTEGER PRIMARY KEY, target TEXT);
        CREATE TABLE shortdesc(page_id INTEGER PRIMARY KEY, value TEXT);
        CREATE TABLE disambig(page_id INTEGER PRIMARY KEY);
    """)
    C = manifest["counts"]
    t0 = time.time()

    # page: namespace 0 only
    n_all = 0

    def pages():
        nonlocal n_all
        for pid, ns, title, red, ln in iter_rows(files["page"], ["page_id", "page_namespace", "page_title",
                                                                  "page_is_redirect", "page_len"]):
            n_all += 1
            if ns == 0:
                yield pid, title.replace("_", " "), red, ln
    db.executemany("INSERT INTO page0 VALUES (?,?,?,?)", pages())
    C["page_rows_all_namespaces"] = n_all
    C["page_rows_ns0"] = db.execute("SELECT count(*) FROM page0").fetchone()[0]
    C["page_rows_ns0_redirects"] = db.execute("SELECT count(*) FROM page0 WHERE is_redirect=1").fetchone()[0]
    print(f"page done {time.time() - t0:.0f}s {C}", file=sys.stderr)

    n_all = 0

    def redirects():
        nonlocal n_all
        for frm, ns, title, iw in iter_rows(files["redirect"], ["rd_from", "rd_namespace", "rd_title", "rd_interwiki"]):
            n_all += 1
            if ns == 0 and not iw:
                yield frm, title.replace("_", " ")
    db.executemany("INSERT OR IGNORE INTO redirect0 VALUES (?,?)", redirects())
    C["redirect_rows_all"] = n_all
    C["redirect_rows_ns0_target"] = db.execute("SELECT count(*) FROM redirect0").fetchone()[0]
    print(f"redirect done {time.time() - t0:.0f}s", file=sys.stderr)

    n_all = 0
    dis = []

    def pp():
        nonlocal n_all
        for pid, prop, val in iter_rows(files["page_props"], ["pp_page", "pp_propname", "pp_value"]):
            n_all += 1
            if prop == "wikibase-shortdesc":
                yield pid, val
            elif prop == "disambiguation":
                dis.append((pid,))
    db.executemany("INSERT OR IGNORE INTO shortdesc VALUES (?,?)", pp())
    db.executemany("INSERT OR IGNORE INTO disambig VALUES (?)", dis)
    C["page_props_rows_all"] = n_all
    C["page_props_shortdesc_rows"] = db.execute("SELECT count(*) FROM shortdesc").fetchone()[0]
    C["page_props_disambiguation_rows"] = len(dis)
    print(f"page_props done {time.time() - t0:.0f}s", file=sys.stderr)

    # ---- article table
    db.executescript("""
        CREATE TABLE article(page_id INTEGER PRIMARY KEY, title TEXT, short_desc TEXT, page_len INT, is_disambig INT);
        INSERT INTO article
          SELECT p.page_id, p.title, s.value, p.page_len, d.page_id IS NOT NULL
          FROM page0 p LEFT JOIN shortdesc s USING(page_id) LEFT JOIN disambig d USING(page_id)
          WHERE p.is_redirect = 0;
        CREATE INDEX page0_title ON page0(title);
    """)
    C["articles_ns0_nonredirect"] = db.execute("SELECT count(*) FROM article").fetchone()[0]
    C["articles_disambiguation"] = db.execute("SELECT count(*) FROM article WHERE is_disambig").fetchone()[0]
    C["articles_non_disambig"] = C["articles_ns0_nonredirect"] - C["articles_disambiguation"]
    C["articles_non_disambig_with_shortdesc"] = db.execute(
        "SELECT count(*) FROM article WHERE NOT is_disambig AND short_desc IS NOT NULL AND short_desc != ''").fetchone()[0]
    C["articles_non_disambig_shortdesc_none"] = db.execute(
        "SELECT count(*) FROM article WHERE NOT is_disambig AND lower(short_desc) = 'none'").fetchone()[0]
    C["shortdesc_coverage"] = round(C["articles_non_disambig_with_shortdesc"] / C["articles_non_disambig"], 4)
    print(f"article done {time.time() - t0:.0f}s coverage {C['shortdesc_coverage']}", file=sys.stderr)

    # ---- target filters
    F = manifest["filters"]
    keep = {}
    F["target_dropped_disambiguation"] = 0
    for k, _ in TARGET_FILTERS:
        F["target_dropped_" + k] = 0
    for pid, title, dis in db.execute("SELECT page_id, title, is_disambig FROM article"):
        if dis:
            F["target_dropped_disambiguation"] += 1
            continue
        for k, rx in TARGET_FILTERS:
            if rx.search(title):
                F["target_dropped_" + k] += 1
                break
        else:
            keep[pid] = title
    C["target_articles_kept"] = len(keep)

    # ---- aliases
    common_list = __import__("wordfreq").top_n_list("en", COMMON_N)
    common = set(common_list)
    for k in ("surface_dropped_short", "surface_dropped_number_or_date", "surface_dropped_no_letters",
              "surface_flagged_single_common_word", "redirect_unresolved_target", "redirect_to_dropped_target",
              "redirect_double_hop_followed"):
        F[k] = 0
    db.execute("CREATE TABLE alias_raw(norm TEXT, orig TEXT, page_id INT, source INT)")
    buf = []

    def add(surface, pid, source):
        toks = norm_tokens(surface)
        norm = " ".join(toks)
        if len(norm) < 3:
            F["surface_dropped_short"] += 1
            return
        if not any(ch.isalpha() for ch in norm):
            F["surface_dropped_no_letters"] += 1
            return
        if DATE_SURFACE.match(norm):
            F["surface_dropped_number_or_date"] += 1
            return
        if len(toks) == 1 and norm in common:
            F["surface_flagged_single_common_word"] += 1
        buf.append((norm, " ".join(norm_tokens(surface, lower=False)), pid, source))
        if len(buf) >= 200000:
            db.executemany("INSERT INTO alias_raw VALUES (?,?,?,?)", buf)
            buf.clear()

    for pid, title in keep.items():
        add(title, pid, 1)
        m = QUALIFIER.match(title)
        if m:
            add(m.group(1), pid, 2)
    print(f"title aliases done {time.time() - t0:.0f}s", file=sys.stderr)
    # redirects: source title from page0 (by rd_from), target resolved by title in page0; follow one more hop
    q = """SELECT r.rd_from, src.title, tgt.page_id, tgt.is_redirect, r2.target
           FROM redirect0 r JOIN page0 src ON src.page_id = r.rd_from
           LEFT JOIN page0 tgt ON tgt.title = r.target
           LEFT JOIN redirect0 r2 ON r2.rd_from = tgt.page_id"""
    for frm, stitle, tid, tred, hop in db.execute(q).fetchall():
        if tid is None:
            F["redirect_unresolved_target"] += 1
            continue
        if tred:
            row = db.execute("SELECT page_id, is_redirect FROM page0 WHERE title = ?", (hop,)).fetchone() if hop else None
            if not row or row[1]:
                F["redirect_unresolved_target"] += 1
                continue
            F["redirect_double_hop_followed"] += 1
            tid = row[0]
        if tid not in keep:
            F["redirect_to_dropped_target"] += 1
            continue
        add(stitle, tid, 3)
    if buf:
        db.executemany("INSERT INTO alias_raw VALUES (?,?,?,?)", buf)
    print(f"redirect aliases done {time.time() - t0:.0f}s", file=sys.stderr)
    common_rows = [(w, r) for r, w in enumerate(common_list)]
    db.executescript("""
        CREATE TABLE alias(norm TEXT, orig TEXT, page_id INT, source INT);
        INSERT INTO alias SELECT norm, orig, page_id, min(source) FROM alias_raw GROUP BY norm, orig, page_id;
        DROP TABLE alias_raw;
        CREATE INDEX alias_norm ON alias(norm);
        CREATE TABLE common_word(word TEXT PRIMARY KEY, rank INT);
        DROP TABLE page0; DROP TABLE redirect0; DROP TABLE shortdesc; DROP TABLE disambig;
    """)
    db.executemany("INSERT OR IGNORE INTO common_word VALUES (?,?)", common_rows)
    C["alias_rows"] = db.execute("SELECT count(*) FROM alias").fetchone()[0]
    C["alias_rows_by_source"] = {s: n for s, n in db.execute("SELECT source, count(*) FROM alias GROUP BY source")}
    C["alias_distinct_surfaces"] = db.execute("SELECT count(DISTINCT norm) FROM alias").fetchone()[0]
    C["alias_ambiguous_surfaces"] = db.execute(
        "SELECT count(*) FROM (SELECT norm FROM alias GROUP BY norm HAVING count(DISTINCT page_id) > 1)").fetchone()[0]
    C["alias_max_tokens"] = db.execute(
        "SELECT max(length(norm) - length(replace(norm, ' ', '')) + 1) FROM alias").fetchone()[0]
    C["alias_surfaces_over_8_tokens"] = db.execute(
        "SELECT count(DISTINCT norm) FROM alias WHERE length(norm) - length(replace(norm, ' ', '')) + 1 > 8").fetchone()[0]
    C["common_words"] = len(common_rows)
    manifest["common_word_list"] = f"wordfreq top_n_list('en', {COMMON_N}), wordfreq {__import__('importlib.metadata').metadata.version('wordfreq')}"
    manifest["build_seconds"] = round(time.time() - t0)
    db.commit()
    db.execute("VACUUM")
    db.close()
    os.replace(tmp, out)
    add_disambig_links(out, duck, manifest)
    manifest["output"] = {"path": str(out).replace(str(Path.home()), "~"), "bytes": out.stat().st_size}
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
