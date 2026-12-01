"""Light end-to-end tests for the R&D tax knowledge graph and the caseworker site.

    uv run kg/build.py && uv run kg/export.py          # build the graph and the site first
    uv run --with pytest --with playwright --with pyoxigraph --with numpy --with jinja2 --with markdown pytest -q tests/

They check the pipeline end to end on the real data: ontology and rules parse, known cases are found (and a clean
one is not), no ground truth leaks into the graph, every return has a page, and the pages work in a browser.
"""
import json
import re
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pyoxigraph as ox
import pytest

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "kg/out/store"
SITE = ROOT / "caseworker/site"
P = "PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n"


def expected_returns():
    """Returns the inputs hold: every AIF-cohort claim plus every large-company year with an aif.json."""
    n = sum(1 for _ in open(ROOT / "data/aif_cohort/claims.jsonl"))
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    n += sum(1 for c in spec["companies"] for y in c["years"]
             if (ROOT / "data/large_cohort/companies" / c["slug"] / str(y["fy"]) / "aif.json").exists())
    return n


N_RETURNS = expected_returns()


@pytest.fixture(scope="session")
def store():
    if not STORE.exists():
        pytest.skip("graph not built: run `uv run kg/build.py`")
    return ox.Store.read_only(str(STORE))


def rules_on(store, cid):
    q = P + f'SELECT DISTINCT ?rid WHERE {{ ?f rdt:aboutClaim/rdt:claimId "{cid}" ; rdt:rule/rdt:ruleId ?rid }}'
    return {r["rid"].value for r in store.query(q)}


# ---------------------------------------------------------------------------------------------- ontology and rules
def test_ontology_parses_and_cites_law():
    s = ox.Store()
    for ttl in (ROOT / "kg/ontology").glob("*.ttl"):
        s.load(path=str(ttl), format=ox.RdfFormat.TURTLE)
    n_classes = len(list(s.query(P + "SELECT ?c WHERE { ?c a <http://www.w3.org/2002/07/owl#Class> }")))
    n_cited = len(list(s.query(P + "SELECT DISTINCT ?c WHERE { ?c a <http://www.w3.org/2002/07/owl#Class> ; rdt:legalBasis ?l }")))
    assert n_classes >= 40 and n_cited >= 15
    fords = list(s.query(P + "SELECT ?f WHERE { ?f a rdt:FieldOfRD ; rdt:outsideTaxScience true }"))
    assert len(fords) >= 10  # FORD 5.x social sciences and 6.x humanities are outside science for UK tax


def test_every_rule_has_metadata_and_parses():
    s = ox.Store()
    for p in sorted((ROOT / "kg/rules").glob("R*.rq")):
        text = p.read_text()
        meta = dict(re.findall(r"#\s*@(\w+)\s+(.*)", text))
        assert {"id", "title", "challenge", "severity", "usecase", "legal", "explain"} <= set(meta), p.name
        assert meta["id"] == p.stem
        s.update(text)  # parses and runs on an empty store


def test_queries_parse(store):
    for p in sorted((ROOT / "kg/queries").glob("Q*.rq")):
        list(store.query(p.read_text().replace("$claim", "<https://rdtax.example/id/claim/C09>")))


# ---------------------------------------------------------------------------------------------- the graph's findings
def test_graph_size(store):
    meta = json.loads((ROOT / "kg/out/build_meta.json").read_text())
    assert meta["stats"]["claims"] == N_RETURNS
    n = next(iter(store.query(P + "SELECT (COUNT(?c) AS ?n) WHERE { ?c a rdt:RDClaim }")))["n"].value
    assert int(n) == N_RETURNS


def test_holt_cluster_found(store):
    """C08-C10: one project claimed three times through connected companies."""
    for cid in ("C08", "C09", "C10"):
        assert {"R01", "R32"} <= rules_on(store, cid), cid
    assert {"R04", "R05", "R06"} <= rules_on(store, "C09")


def test_invalid_notifications_found(store):
    assert "R25" in rules_on(store, "C05")  # filed after the six-month deadline
    assert "R25" in rules_on(store, "C06")  # first claim, no notification


def test_large_company_patterns_found(store):
    assert "R33" in rules_on(store, "KES-2020")  # evergreen project
    assert "R07" in rules_on(store, "OST-2022")  # acquired division's project claimed by both
    assert "R36" in rules_on(store, "OST-2025")  # work at an overseas centre after April 2024


def test_amendment_uplifts_found(store):
    assert rules_on(store, "N067") & {"R26", "R29"}


def test_clean_claim_stays_quiet(store):
    q = P + 'SELECT ?rid WHERE { ?f rdt:aboutClaim/rdt:claimId "C01" ; rdt:rule ?r . ?r rdt:ruleId ?rid ; rdt:severity 3 }'
    assert not list(store.query(q)), "C01 (exemplary claim) should have no high-severity findings"


def test_name_only_matches_do_not_link_companies(store):
    """Writers reused invented names across unrelated packs; a name alone must not create a person finding."""
    q = P + '''SELECT ?m WHERE { ?f rdt:rule <https://rdtax.example/id/rule/R06> ; rdt:message ?m . FILTER(CONTAINS(?m, "Venkataraman")) }'''
    assert not list(store.query(q))


def test_no_ground_truth_in_graph(store):
    for word in ("overclaimed", "underclaimed", "engineered_issues", "apportionment_uplift", "eris_gaming", "qualifying_cost_omitted"):
        q = P + f'ASK {{ ?s ?p ?o . FILTER(isLiteral(?o) && CONTAINS(LCASE(STR(?o)), "{word}")) }}'
        assert not store.query(q), word
    assert not store.query(P + "ASK { ?s ?p ?o . FILTER(CONTAINS(STR(?p), 'truth') || CONTAINS(STR(?p), 'plant')) }")


def test_every_finding_cites_law(store):
    q = P + "ASK { ?f a rdt:Finding ; rdt:rule ?r . FILTER NOT EXISTS { ?r rdt:legalBasis ?l } }"
    assert not store.query(q)


# ---------------------------------------------------------------------------------------------- the site
@pytest.fixture(scope="session")
def site_url():
    if not (SITE / "index.html").exists():
        pytest.skip("site not exported: run `uv run kg/export.py`")
    import sys
    sys.path.insert(0, str(ROOT / "kg"))
    import serve  # noqa: E402  (the real server, with the read-only /sparql endpoint)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(serve.Handler, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}/"
    srv.shutdown()


def test_site_has_every_case():
    if not (SITE / "index.html").exists():
        pytest.skip("site not exported")
    html = (SITE / "index.html").read_text()
    ids = sorted(set(re.findall(r'href="case/([^"]+)\.html"', html)))
    assert len(ids) == N_RETURNS and all((SITE / "case" / f"{i}.html").exists() for i in ids)
    c09 = (SITE / "case/C09.html").read_text()
    for section in ("summary", "connections", "same-work", "is-it-rd", "originality", "costs", "benchmarks", "scheme",
                    "history", "agent"):
        assert f'id="{section}"' in c09
    assert "Holt Engineering Services" in c09 and "CTA 2010 s.1122" in c09


def test_browser_smoke(site_url):
    pw = pytest.importorskip("playwright.sync_api")
    with pw.sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(site_url + "index.html")
        pg.wait_for_function("window.Worklist && Worklist.ready()")
        total = int(pg.text_content("#f-count"))
        pg.check("#fc-ch input[value=DoubleCounting]")   # the Challenge facet (a select before the filter panel)
        assert 0 < int(pg.text_content("#f-count")) < total
        pg.fill("#f-text", "c09")
        pg.wait_for_function("Worklist.results().length === 1")
        assert pg.locator("#worklist tbody tr.app-row:visible").count() == 1
        pg.click("#worklist a[href='case/C09.html']")
        pg.wait_for_selector("#network circle")
        assert pg.locator("#network circle").count() >= 5
        pg.goto(site_url + "query.html")
        pg.select_option("#q-example", "ex3")
        pg.click("#q-run")
        pg.wait_for_selector("#q-result table")
        assert pg.locator("#q-result tbody tr").count() >= 30
        b.close()
    assert not errors, errors


def test_every_finding_links_to_evidence():
    """Each finding on a case page lists its evidence, and every quote link finds its passage on the target page."""
    if not (SITE / "index.html").exists():
        pytest.skip("site not exported")
    import html as H
    from urllib.parse import unquote

    def flat(t):
        t = re.sub(r"<script.*?</script>|<[^>]+>", " ", t, flags=re.S)
        t = H.unescape(t).translate(str.maketrans("‘’“”–—", "''\"\"--"))
        return re.sub(r"\s+", " ", t).lower()
    pages, n_find, n_quotes = {}, 0, 0
    for p in sorted((SITE / "case").glob("*.html")):
        if p.stem.endswith("-pack"):
            continue
        s = p.read_text()
        for li in re.findall(r'<li class="app-finding app-finding--\d"[^>]*>(.*?)(?=<li class="app-finding|</ul>\s*(?:{%|<details|<p|</section))', s, flags=re.S):
            n_find += 1
            assert "app-evidence" in li, (p.name, li[:120])
        for h in set(re.findall(r'app-evidence__src">.*?href="([^"]*#q=[^"]+)"', s)):
            page, q = H.unescape(h).split("#q=", 1)
            target = SITE / "case" / (page or p.name)
            pages.setdefault(target, flat(target.read_text()))
            q = re.sub(r"\s+", " ", unquote(q)).lower().translate(str.maketrans("‘’“”–—", "''\"\"--"))
            assert q[:40] in pages[target], (p.name, h[:80])
            n_quotes += 1
    assert n_find > 500 and n_quotes > 200


def test_legal_citations_link_to_sources():
    rules = (SITE / "rules.html").read_text() if (SITE / "rules.html").exists() else pytest.skip("site not exported")
    assert "https://www.legislation.gov.uk/ukpga/2009/4/section/1042" in rules
    assert "corporate-intangibles-research-and-development-manual/cird" in rules


def test_group_concat_is_distinct():
    """A GROUP_CONCAT over a join repeats each value once per joined row (it once listed '1.2 Computer and
    information sciences' hundreds of times on the ontology page). Every one must be DISTINCT."""
    for p in [ROOT / "kg/export.py", *sorted((ROOT / "kg/queries").glob("*.rq")), *sorted((ROOT / "kg/rules").glob("*.rq"))]:
        for m in re.finditer(r"GROUP_CONCAT\s*\(\s*(\w*)", p.read_text(), re.I):
            assert m.group(1).upper() == "DISTINCT", f"{p.name}: GROUP_CONCAT without DISTINCT"


def test_ontology_page_lists_have_no_repeats():
    if not (SITE / "ontology.html").exists():
        pytest.skip("site not exported")
    import html as H
    page = H.unescape((SITE / "ontology.html").read_text())
    cells = re.findall(r'<td class="govuk-table__cell[^"]*">(.*?)</td>', page, flags=re.S)
    lists = [re.sub(r"<[^>]+>", "", c).split("; ") for c in cells if "; " in c]
    assert lists, "expected the technology-area table with its Frascati fields"
    for items in lists:
        items = [i.strip() for i in items if i.strip()]
        assert len(items) == len(set(items)), f"repeated entries: {items[:4]}"
    # each technology area maps to a handful of FORD fields, not hundreds
    assert max(len(i) for i in lists) <= 12


def test_findings_carry_reference_source_and_trace():
    """Every finding shows a reference, its rule and a trace into the graph; every quote names the document and
    place it comes from; every 'evidence' link in a case summary lands on a finding on the same page."""
    if not (SITE / "index.html").exists():
        pytest.skip("site not exported")
    for p in sorted((SITE / "case").glob("*.html")):
        if p.stem.endswith("-pack"):
            continue
        s = p.read_text()
        n = s.count('class="app-finding app-finding--')
        assert s.count('class="app-finding__ref">Ref F-R') == n, p.name
        assert s.count("trace in the graph") == n, p.name
        ids = set(re.findall(r'id="(f-R\d+-[A-Za-z0-9]+)"', s))
        for a in re.findall(r'href="#(f-R\d+-[A-Za-z0-9]+)"', s):
            assert a in ids, (p.name, a)
        for li in re.findall(r"<q>.*?</li>", s, flags=re.S):
            src = re.search(r"<strong>Source:</strong>\s*([^<·]+)", li)
            assert src and (src.group(1).strip().startswith(("AIF, project", "Claim pack")) or "#q=" not in li), (p.name, li[:160])


# ---------------------------------------------------------------------------------------------- worklist search and filters
INDEX = SITE / "data/search_index.json"
CHECK_VIEWS = [   # the starter views, plus mixes of facets and operators, each checked against its SPARQL
    "rule=R23,R24,R25", "ch=DoubleCounting", "qe_min=1000000&fit=loose,poor", "ver=amendment-up", "rule=R37&group=agent",
    "ch=NotRD,Unoriginal&chm=all&scheme=rdec,merged-profit", "q=rule:R14 fy:2024..2025", "sev=3&pack=yes&conn=no",
    "vq_min=100k&size=large,none", "q=score:>=10 is:amendment -agent:kingsmere", "sec=Manufacturing&sic=26511&fit=good",
    "q=concept:leakage sic:6*", "pe_from=2023-01-01&pe_to=2024-12-31&eris_min=20&ben_max=200k", "ver=original,amended&sev=0",
]


@pytest.fixture(scope="session")
def index():
    if not INDEX.exists():
        pytest.skip("site not exported")
    return json.loads(INDEX.read_text())


@pytest.fixture(scope="session")
def browser():
    pw = pytest.importorskip("playwright.sync_api")
    with pw.sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


def open_list(browser, site_url, qs="", width=1400):
    pg = browser.new_page(viewport={"width": width, "height": 900})
    pg.errors = []
    pg.on("pageerror", lambda e: pg.errors.append(str(e)))
    pg.goto(site_url + "index.html" + (("?" + qs) if qs else ""))
    pg.wait_for_function("window.Worklist && Worklist.ready()")
    return pg


def test_search_index_matches_graph(store, index):
    """Facet values in the browser's index agree with the graph, for a sample of returns."""
    recs = {r["cid"]: r for r in index["returns"]}
    assert len(recs) == N_RETURNS and index["schema"] == "rdcase-search-index/1"
    sample = sorted(recs)[::9]
    for cid in sample:
        r = recs[cid]
        row = next(iter(store.query(P + f'''SELECT ?scheme ?cohort ?qe ?agent ?size ?sic ?rank WHERE {{ ?c rdt:claimId "{cid}" ; rdt:schemeCode ?scheme ;
            rdt:cohort ?cohort ; rdt:totalQualifyingExpenditure ?qe ; rdt:claimant ?co . OPTIONAL {{ ?c rdt:preparedBy/rdfs:label ?agent }}
            OPTIONAL {{ ?co rdt:sizeBand ?size }} OPTIONAL {{ ?co rdt:sicCode ?sic }} OPTIONAL {{ ?c rdt:hasIndustryFit/rdt:registeredCodeRank ?rank }} }}''')))
        g = {k: (row[k].value if row[k] is not None else None) for k in ("scheme", "cohort", "qe", "agent", "size", "sic", "rank")}
        assert r["scheme"] == g["scheme"] and r["cohort"] == ("large" if g["cohort"] == "large" else "sme"), cid
        assert abs(r["qe"] - float(g["qe"])) < 1 and r["agent"] == g["agent"] and r["size"] == g["size"] and r["sic"] == g["sic"], cid
        assert r["fit_rank"] == (int(g["rank"]) if g["rank"] else None), cid
        assert set(r["rules"]) == rules_on(store, cid), cid
        pids = {x["p"].value for x in store.query(P + f'''SELECT DISTINCT ?p WHERE {{ ?c rdt:claimId "{cid}" ;
            rdt:hasProject/rdt:hasStatement/rdt:mentions/rdt:wikipediaPageId ?p }}''')}
        assert set(r["concepts"]) == pids, cid
        assert r["pack"] == bool(store.query(P + f'ASK {{ ?c rdt:claimId "{cid}" ; rdt:hasStaffAllocation/rdt:listedIn "pack" }}')), cid
        for f in r["findings"]:   # each finding's anchor exists on the case page
            assert f'id="{f["anchor"]}"' in (SITE / "case" / f"{cid}.html").read_text(), (cid, f["anchor"])
    text = json.loads((SITE / "data/search_text.json").read_text())
    assert set(text["returns"]) == set(recs)
    for bad in ("ground_truth", "planted_issue", "engineered_issues", "overclaimed", "answer_key"):   # no answer key in what the browser loads
        assert bad not in INDEX.read_text() and bad not in (SITE / "data/search_text.json").read_text()


def test_list_sparql_agrees_with_browser_filter(store, site_url, browser):
    """'How this list was made': the SPARQL generated from the filters returns the same returns as the browser."""
    for qs in CHECK_VIEWS:
        pg = open_list(browser, site_url, qs.replace(" ", "+"))
        got = set(pg.evaluate("Worklist.results()"))
        sparql = pg.evaluate("Worklist.sparql()")
        assert "applied in the browser only" not in sparql, (qs, sparql)
        want = {r["cid"].value for r in store.query(sparql)}
        assert got == want, (qs, sorted(got ^ want)[:10])
        assert not pg.errors, pg.errors
        pg.close()
    assert len(CHECK_VIEWS) >= 5


def test_concept_sense_picker(site_url, browser, index):
    """concept: with a chosen sense never returns a return that only uses the word in another sense."""
    recs = index["returns"]
    for word in ("pruning", "leakage"):
        senses = index["senses"][word]
        assert len(senses) >= 2
        pg = open_list(browser, site_url, "q=concept:" + word)
        assert pg.locator(".app-sense").count() == len(senses)   # the picker offers each meaning
        for pid in senses:
            title = index["concepts"][pid][0]
            pg.goto(site_url + "index.html?q=concept:" + word)
            pg.wait_for_function("window.Worklist && Worklist.ready()")
            pg.click(f'.app-sense[data-pid="{pid}"]')   # choose this meaning
            assert pg.evaluate("Worklist.state().q") == f'concept:"{title}"'
            got = set(pg.evaluate("Worklist.results()"))
            want = {r["cid"] for r in recs if pid in r["concepts"]}
            assert got == want and got, (word, title)
            others = {r["cid"] for r in recs if pid not in r["concepts"] and set(r["concepts"]) & (set(senses) - {pid})}
            assert not got & others
        pg.close()


def test_saved_view_round_trips(site_url, browser):
    qs = "ch=DoubleCounting&sev=3&group=agent&cols=company,score,agent"
    pg = open_list(browser, site_url, qs)
    rows = pg.evaluate("Worklist.results()")
    url = pg.url
    pg.click("#save-view")
    pg.fill("#save-name", "Double counting, high")
    pg.click("#save-ok")
    pg.goto(site_url + "index.html")
    pg.wait_for_function("window.Worklist && Worklist.ready()")
    assert len(pg.evaluate("Worklist.results()")) == N_RETURNS
    if not pg.locator("#views-box[open]").count():
        pg.click("#views-box summary")
    pg.click("text=Double counting, high")
    assert pg.evaluate("Worklist.results()") == rows
    assert pg.locator("#worklist thead th[data-col=agent]").count() == 1
    pg2 = open_list(browser, site_url, url.split("?", 1)[1])   # the URL alone gives the same list
    assert pg2.evaluate("Worklist.results()") == rows
    assert pg.locator(".app-group-row").count() >= 2
    assert not pg.errors + pg2.errors
    pg.close()
    pg2.close()


def test_search_snippet_links_to_passage(site_url, browser):
    pg = open_list(browser, site_url, "q=pruning+gpu")
    pg.wait_for_function("Worklist.textReady()")
    pg.wait_for_selector(".app-why a")
    assert 0 < len(pg.evaluate("Worklist.results()")) < 30
    href = pg.get_attribute(".app-why a[href*='#q=']", "href")
    pg.click(".app-why a[href*='#q=']")
    pg.wait_for_selector("mark.app-ev")
    assert pg.locator("mark.app-ev").first.is_visible(), href
    pg.close()


def test_like_this_from_case_page(site_url, browser):
    pg = browser.new_page(viewport={"width": 1400, "height": 900})
    pg.goto(site_url + "case/C09.html")
    pg.click("text=Find returns like this one")
    pg.wait_for_function("window.Worklist && Worklist.ready()")
    got = pg.evaluate("Worklist.results()")
    assert "C09" not in got and {"C08", "C10"} <= set(got[:4]), got
    assert "most like" in pg.text_content("#mode-banner")
    pg.close()


def test_phone_layout(site_url, browser):
    """At 390 px: no sideways scroll, cards instead of a table, and the filter drawer opens and applies."""
    pg = open_list(browser, site_url, "", width=390)
    assert pg.evaluate("document.documentElement.scrollWidth") <= 390
    assert pg.evaluate("getComputedStyle(document.querySelector('#worklist thead')).display") == "none"
    assert not pg.locator("#filters").is_visible()
    pg.click("#filters-open")
    assert pg.locator("#filters").is_visible()
    pg.check("#fc-scheme input[value=eris]", force=True)
    n = int(pg.text_content("#filters-done .js-count"))
    pg.click("#filters-done")
    assert not pg.locator("#filters").is_visible()
    assert 0 < n < N_RETURNS and int(pg.text_content("#f-count")) == n
    pg.fill("#f-text", "concept:pruning qe:>1m")
    pg.wait_for_timeout(600)
    assert pg.evaluate("document.documentElement.scrollWidth") <= 390
    pg.close()


def test_case_status_filter(site_url, browser):
    pg = browser.new_page(viewport={"width": 1400, "height": 900})
    pg.goto(site_url + "case/C05.html")
    pg.check("#status-progress")
    pg.goto(site_url + "index.html?status=progress")
    pg.wait_for_function("window.Worklist && Worklist.ready()")
    assert pg.evaluate("Worklist.results()") == ["C05"]
    pg.close()


def test_embed_search_ranks_projects():
    """The server's semantic search (only with a cached query: the test makes no API call)."""
    import hashlib
    import sqlite3
    import sys
    if not (SITE / "data/search_vectors.bin").exists():
        pytest.skip("site not exported")
    q = "cloud-based site diary for groundworks"
    k = hashlib.sha1(("openai/text-embedding-3-small\n" + q).encode()).hexdigest()
    db = ROOT / "kg/cache/embeddings.sqlite"
    if not db.exists() or not sqlite3.connect(db).execute("SELECT 1 FROM e WHERE k = ?", (k,)).fetchone():
        pytest.skip("query not in the embedding cache")
    sys.path.insert(0, str(ROOT / "kg"))
    import search_api
    out = search_api.search(q, 5)
    assert out["cached"] and len(out["results"]) == 5
    assert out["results"][0]["score"] >= out["results"][-1]["score"]
    assert ("POST", "/api/embed_search") not in search_api.ROUTES and ("GET", "/api/embed_search") in search_api.ROUTES
