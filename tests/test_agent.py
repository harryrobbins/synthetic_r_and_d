"""Light end-to-end tests for the caseworker agent (kg/agent), with the scripted model: no API calls.

    uv run --with pytest --with pyoxigraph --with jsonschema --with markupsafe --with markdown pytest -q tests/test_agent.py
"""
import json
import re
import sys
import threading
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

import pyoxigraph as ox
import pytest

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "kg/out/store"
SITE = ROOT / "caseworker/site"
sys.path.insert(0, str(ROOT / "kg"))


@pytest.fixture(scope="module")
def tools():
    if not STORE.exists():
        pytest.skip("graph not built")
    from agent.tools import Tools
    return Tools(ox.Store.read_only(str(STORE)))


def ctx():
    from agent.loop import Ctx
    return Ctx({})


def test_citations_point_at_real_pages_and_anchors(tools):
    """Every citation a tool hands out opens a page that exists, at an anchor that exists on it."""
    if not (SITE / "index.html").exists():
        pytest.skip("site not exported")
    c = ctx()
    for claim in ("C09", "N067", "KES-2020"):
        tools.case_overview(c, claim)
        tools.findings(c, claim)
        tools.company_history(c, claim)
        tools.similar_returns(c, claim)
    pages = {}
    for cid, item in c.cites.items.items():
        href = item["href"]
        if href.startswith("http"):
            continue
        path, _, anchor = href.partition("#")
        f = SITE / path.lstrip("/")
        if path.startswith("/explorer/"):
            assert (SITE / "explorer/index.html").exists()
            continue
        assert f.exists(), href
        if anchor and not anchor.startswith("q="):
            html = pages.setdefault(f, f.read_text())
            assert f'id="{anchor}"' in html, href


def test_company_text_is_marked_untrusted(tools):
    out = json.dumps(tools.findings(ctx(), "N067"))
    assert '"untrusted_text"' in out


def test_sparql_tool_is_read_only(tools):
    with pytest.raises(ValueError):
        tools.sparql(ctx(), "INSERT DATA { <urn:a> <urn:b> <urn:c> }", "try to write")
    r = tools.sparql(ctx(), "SELECT ?cid WHERE { ?c rdt:claimId ?cid } LIMIT 3", "ids")
    assert len(r["rows"]) == 3


def test_charts_bind_tool_data_only(tools):
    from agent import charts
    c = ctx()
    h = tools.company_history(c, "KES-2020")
    ds = c.data.items[h["returns_dataset"]]
    spec = {"mark": {"type": "bar", "color": "red"}, "data": {"values": [{"return": "FAKE", "qualifying_expenditure": 1}]},
            "encoding": {"x": {"field": "return", "type": "nominal"}, "y": {"field": "qualifying_expenditure", "type": "quantitative"},
                         "color": {"field": "is_this_return", "type": "nominal", "scale": {"range": ["pink", "lime"]}}}}
    out = charts.build(ds, spec, "QE by year")
    assert out["data"]["values"] == ds["rows"] and "FAKE" not in json.dumps(out)
    assert "red" not in json.dumps(out["mark"]) and out["encoding"]["color"]["scale"]["range"] == [charts.PEER, charts.INK]
    with pytest.raises(ValueError):
        charts.build(ds, {"mark": "bar", "encoding": {"x": {"field": "not_a_column", "type": "nominal"}}}, "bad")


def test_answer_checks_catch_unsupported_figures():
    from agent.loop import check_answer
    known = {188900000.0, 0.366, 6.0}
    r = check_answer("Qualifying expenditure was £188,900,000 [c1]. The top ten projects were 36.6% of it [c1]. "
                     "It also claimed £5,000,000 for robots [c9].", known, {"c1": {}})
    assert r["unknown_citations"] == ["c9"]
    assert r["unmatched_figures"] == ["£5,000,000"]


def test_agent_streams_a_cited_answer_with_a_chart(monkeypatch):
    if not (SITE / "index.html").exists() or not STORE.exists():
        pytest.skip("site or graph not built")
    monkeypatch.setenv("AGENT_STUB", "1")
    import serve
    serve.load_api()
    if ("POST", "/api/agent") not in serve.API:
        pytest.skip("agent module did not load")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(serve.Handler, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        cfg = json.load(urllib.request.urlopen(base + "/api/agent/config?claim=C09"))
        assert cfg["available"] and any(m["key"] == "stub" for m in cfg["models"])
        req = urllib.request.Request(base + "/api/agent", data=json.dumps({"question": "How does this compare to other years?",
                                     "claim": "C09", "model": "stub"}).encode(), headers={"Content-Type": "application/json"})
        events = [json.loads(line[6:]) for line in urllib.request.urlopen(req, timeout=120).read().decode().split("\n\n") if line.startswith("data: ")]
    finally:
        srv.shutdown()
    kinds = [e["type"] for e in events]
    assert "tool" in kinds and "chart" in kinds and kinds[-1] == "answer", kinds
    ans = events[-1]
    assert re.search(r"\[c\d+\]", ans["text"]) and ans["citations"]
    assert not ans["checks"]["unknown_citations"] and not ans["checks"]["unmatched_figures"]
    chart = next(e for e in events if e["type"] == "chart")
    assert chart["spec"]["data"]["values"] == chart["dataset"]["rows"]
