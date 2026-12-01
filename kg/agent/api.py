"""HTTP routes for the caseworker agent, mounted by kg/serve.py.

GET  /api/agent/config?claim=C09   models on offer, whether the agent is available, suggested questions
POST /api/agent                    {question, claim, model, history, cites} -> text/event-stream of JSON events:
                                   progress, thinking, tool, tool_done, chart, answer, error
"""
from __future__ import annotations

import json
import threading

from . import loop
from .tools import Tools

TOOLS = None
_LOCK = threading.Lock()


def init(store, root):
    global TOOLS
    TOOLS = Tools(store, root)


def suggestions(claim):
    if not claim:
        return ["Which returns have the most high-severity findings, and what do they have in common?",
                "Which agents' returns share the most text with other companies' returns?",
                "Show me a chart of relief claimed by scheme."]
    t = TOOLS.table.get(claim, {})
    out = ["What should I look at first on this return, and what should I ask for?",
           "How does this return compare to the company's previous years' returns?" if t.get("cohort") == "large"
           else "How does this return compare to the company's other returns and versions?",
           "How does this claim compare to other similar submissions?",
           "Show me some graphs comparing this submission to submissions for related technologies."]
    if t.get("sic") or claim in TOOLS.claims_j:
        out.append("Does the R&D relate to the company's trade?")
    return out


def config(handler, query, body):
    from serve import send_json
    claim = query.get("claim")
    models = loop.available_models()
    return send_json(handler, {"available": bool(models) and TOOLS is not None, "models": models,
                               "default": loop.DEFAULT if any(m["key"] == loop.DEFAULT for m in models) else (models[0]["key"] if models else None),
                               "suggestions": suggestions(claim) if TOOLS else [],
                               "limits": {"tool_calls": loop.MAX_TOOL_CALLS, "cost_usd": loop.MAX_COST}})


def agent(handler, query, body):
    req = json.loads(body or b"{}")
    handler.send_response(200)
    handler.send_header("Content-Type", "text/event-stream")
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("X-Accel-Buffering", "no")
    handler.end_headers()

    def emit(ev):
        try:
            handler.wfile.write(b"data: " + json.dumps(ev, default=str, ensure_ascii=False).encode() + b"\n\n")
            handler.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            raise SystemExit  # the page went away: stop working for it

    q = (req.get("question") or "").strip()
    if not q:
        emit({"type": "error", "message": "Ask a question."})
        return
    if not loop.available_models():
        emit({"type": "error", "message": "The assistant is not set up on this server (no AGENT_LITELLM_KEY)."})
        return
    model = req.get("model") or loop.DEFAULT
    if model not in {m["key"] for m in loop.available_models()}:
        model = loop.DEFAULT
    try:
        loop.run(TOOLS, q, req.get("claim"), model, req.get("history") or [], req.get("cites") or {}, emit)
    except SystemExit:
        return
    except Exception as e:  # noqa: BLE001
        try:
            emit({"type": "error", "message": f"{e.__class__.__name__}: {str(e)[:400]}"})
        except SystemExit:
            return


ROUTES = {("GET", "/api/agent/config"): config, ("POST", "/api/agent"): agent}
