"""Light end-to-end tests for the R&D tax knowledge graph and the caseworker site.

    uv run kg/build.py && uv run kg/export.py          # build the graph and the site first
    uv run --with pytest --with playwright --with pyoxigraph pytest -q tests/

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
    assert meta["stats"]["claims"] == 259
    n = next(iter(store.query(P + "SELECT (COUNT(?c) AS ?n) WHERE { ?c a rdt:RDClaim }")))["n"].value
    assert int(n) == 259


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
    assert len(ids) == 259 and all((SITE / "case" / f"{i}.html").exists() for i in ids)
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
        total = int(pg.text_content("#f-count"))
        pg.select_option("#f-challenge", "DoubleCounting")
        assert 0 < int(pg.text_content("#f-count")) < total
        pg.fill("#f-text", "c09")
        assert pg.locator("#worklist tbody tr:visible").count() == 1
        pg.click("text=C09")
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
