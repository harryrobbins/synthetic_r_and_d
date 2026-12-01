"""The caseworker agent's loop: plan, call read-only tools, draw charts, answer with citations.

    events = run(question, claim, model, history, cites, emit)   # emit(dict) streams to the page

Models are called through the LiteLLM proxy with the agent's own key (AGENT_LITELLM_KEY in .env, budget $10).
"stub" is a scripted model for tests: it makes real tool calls in a fixed order and writes a cited answer, so the
loop, tools, charts and citations are exercised without API spend.

Every answer is checked before it is shown: citation ids must exist; sentences with figures should carry one;
figures in the text are compared with the numbers the tools returned, and any that match nothing are reported.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

from . import charts
from .tools import SCHEMAS, Citations, Datasets, Tools

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOG = ROOT / "kg" / "out" / "agent"
MODELS = {
    "haiku": {"id": "anthropic/claude-haiku-5-5", "label": "Claude Haiku 5.5 (default, fastest)"},
    "deepseek": {"id": "deepseek/deepseek-v4-flash", "label": "DeepSeek V4 Flash"},
    "sonnet": {"id": "anthropic/claude-sonnet-5-5", "label": "Claude Sonnet 5.5 (most capable, slower, dearer)"},
}
DEFAULT = "haiku"
MAX_ROUNDS = 10            # model turns that call tools
MAX_TOOL_CALLS = 18
MAX_COST = 0.50            # US$ per question, from the proxy's reported cost
TOOL_RESULT_CHARS = 14000


def env():
    out = dict(os.environ)
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$", line)
            if m and m.group(1) not in out:
                out[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return out


def available_models():
    e = env()
    out = []
    if e.get("AGENT_LITELLM_KEY"):
        out += [{"key": k, "label": v["label"]} for k, v in MODELS.items()]
    if e.get("AGENT_STUB") == "1":
        out.append({"key": "stub", "label": "Scripted test model (no API calls)"})
    return out


class Ctx:
    def __init__(self, cites):
        self.cites = Citations(cites)
        self.data = Datasets()


def system_prompt(tools, claim):
    skills = "\n".join(f"- {name}: {text.splitlines()[0].lstrip('# ').strip()}" for name, text in tools.skills.items())
    return (HERE / "prompt.md").read_text().format(claim=claim or "(none: the worklist)", today=date.today().isoformat(),
                                                    skills=skills, n_returns=len(tools.table))


# ------------------------------------------------------------------ model calls
def call_model(model_key, messages, tools_schema, tool_choice="auto"):
    if model_key == "stub":
        return stub_step(messages), 0.0
    e = env()
    body = {"model": MODELS[model_key]["id"], "messages": messages, "tools": tools_schema, "tool_choice": tool_choice,
            "max_tokens": 2500, "temperature": 0.2}
    req = urllib.request.Request(e["LITELLM_PROXY_API_BASE"].rstrip("/") + "/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + e["AGENT_LITELLM_KEY"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            cost = float(r.headers.get("x-litellm-response-cost") or 0)
            resp = json.load(r)
    except urllib.error.HTTPError as err:
        detail = err.read()[:400].decode(errors="replace")
        raise RuntimeError(f"model call failed ({err.code}): {detail}") from None
    return resp["choices"][0]["message"], cost


def stub_step(messages):
    """A scripted model: overview, history, a chart, then an answer citing what came back."""
    claim = re.search(r"Current return: (\S+)", messages[0]["content"])
    claim = claim.group(1) if claim else "C09"
    done = [m for m in messages if m["role"] == "tool"]
    calls = [("case_overview", {"claim": claim}), ("company_history", {"claim": claim})]
    if len(done) < len(calls):
        name, args = calls[len(done)]
        return {"role": "assistant", "content": None, "tool_calls": [{"id": f"call_{len(done)}", "type": "function",
                "function": {"name": name, "arguments": json.dumps(args)}}]}
    hist = json.loads(done[1]["content"])
    if len(done) == 2:
        spec = {"mark": "bar", "encoding": {"x": {"field": "return", "type": "nominal", "sort": None},
                                            "y": {"field": "qualifying_expenditure", "type": "quantitative", "title": "Qualifying expenditure (£)"},
                                            "color": {"field": "is_this_return", "type": "nominal"}}}
        return {"role": "assistant", "content": None, "tool_calls": [{"id": "call_2", "type": "function", "function": {
            "name": "make_chart", "arguments": json.dumps({"dataset_id": hist["returns_dataset"], "spec": spec,
                                                           "title": f"Qualifying expenditure of each return by {hist['company']}",
                                                           "caption": "Source: the knowledge graph"})}}]}
    ov = json.loads(done[0]["content"])
    rows = hist["returns"]
    lines = [f"**{ov['company']}** has {len(rows)} return{'s' if len(rows) != 1 else ''} in the graph [{ov['cite']}]."]
    for r in rows:
        lines.append(f"- {r['return']}: qualifying expenditure £{r['qualifying_expenditure']:,.0f}, triage score {r['triage_score']} [{r['cite']}]")
    if ov["findings"]:
        f = ov["findings"][0]
        lines.append(f"\nThe most serious finding on {claim} is {f['rule']}, {f['title'].lower()} [{f['cite']}].")
    return {"role": "assistant", "content": "\n".join(lines)}


# ------------------------------------------------------------------ answer checks
NUM = re.compile(r"(£)?\s?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?(%|percent|m\b|million|bn|billion|k\b)?", re.I)


def numbers_in(obj, out):
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        out.add(float(obj))
    elif isinstance(obj, str):
        for m in re.finditer(r"-?\d[\d,]*\.?\d*", obj):
            try:
                out.add(float(m.group().replace(",", "")))
            except ValueError:
                pass
    elif isinstance(obj, dict):
        for v in obj.values():
            numbers_in(v, out)
    elif isinstance(obj, list):
        for v in obj:
            numbers_in(v, out)


def derived_pct(v, known):
    """True if v% is a change, share or ratio between two figures the tools returned (a calculation, not a new fact)."""
    big = sorted({k for k in known if abs(k) >= 1}, key=abs)[-400:]
    for a in big:
        for b in big:
            if a == b or b == 0:
                continue
            for x in (100 * (a - b) / abs(b), 100 * a / b):
                if abs(abs(x) - v) <= max(0.6, 0.02 * v):
                    return True
    return False


def check_answer(text, known, cites):
    used = re.findall(r"\[(c\d+(?:\s*,\s*c\d+)*)\]", text)
    ids = [i.strip() for g in used for i in g.split(",")]
    unknown = sorted({i for i in ids if i not in cites})
    unmatched = []
    plain = re.sub(r"\[c\d+(?:\s*,\s*c\d+)*\]", "", text)
    plain = re.sub(r"\b[A-Z]{1,4}-?\d{2,4}[a-z0-9]*\b|\b(?:19|20)\d{2}-\d{2}-\d{2}\b|\bQ\d{1,2}b?\b|\bR\d{2}\b|\bs\.?\s?\d{3,4}[A-Z]*\b", " ", plain)
    for m in NUM.finditer(plain):
        raw, unit = m.group(2), (m.group(3) or "").lower()
        v = float(raw.replace(",", ""))
        if not m.group(1) and not unit and (v <= 10 or (1990 <= v <= 2040 and "," not in raw)):
            continue
        cands = [v]
        if unit in ("%", "percent"):
            cands.append(v / 100)
        if unit in ("m", "million"):
            cands = [v * 1e6]
        if unit in ("bn", "billion"):
            cands = [v * 1e9]
        if unit == "k":
            cands = [v * 1e3]
        if not any(abs(c - k) <= max(0.012 * abs(k), 0.51 if c >= 1 else 0.0051) for c in cands for k in known):
            if unit in ("%", "percent") and derived_pct(v, known):
                continue
            unmatched.append(m.group(0).strip())
    lines = [ln.strip() for ln in text.splitlines()]
    lines = [ln for ln in lines if re.search(r"\d", ln) and len(ln) > 25 and not ln.rstrip("*").endswith(":")
             and not re.match(r"^[-*•]?\s*\**(ask|check|request|consider)\b", ln, re.I)]
    uncited = [ln[:120] for ln in lines if not re.search(r"\[c\d+", ln)]
    return {"unknown_citations": unknown, "unmatched_figures": unmatched[:12], "uncited_sentences_with_figures": uncited[:8]}


# ------------------------------------------------------------------ the loop
def run(tools: Tools, question, claim, model_key, history, cites, emit):
    t0 = time.time()
    if model_key not in MODELS and model_key != "stub":
        model_key = DEFAULT
    ctx = Ctx(cites)
    claim = claim if claim in tools.table else None
    messages = [{"role": "system", "content": system_prompt(tools, claim) + (f"\n\nCurrent return: {claim}" if claim else "")}]
    for h in (history or [])[-12:]:
        if h.get("role") in ("user", "assistant") and isinstance(h.get("content"), str):
            messages.append({"role": h["role"], "content": h["content"][:6000]})
    messages.append({"role": "user", "content": question[:4000]})
    cost, n_calls, trail, known = 0.0, 0, [], set()
    text = None
    for rnd in range(MAX_ROUNDS + 1):
        final = rnd == MAX_ROUNDS or n_calls >= MAX_TOOL_CALLS or cost >= MAX_COST
        if final:
            messages.append({"role": "user", "content": "Stop using tools now and answer with what you have, citing it."})
        msg, c = call_model(model_key, messages, SCHEMAS, "none" if final else "auto")
        cost += c
        emit({"type": "progress", "round": rnd + 1, "cost": round(cost, 4)})
        calls = msg.get("tool_calls") or []
        if not calls or final:
            text = msg.get("content") or ""
            break
        messages.append({"role": "assistant", "content": msg.get("content"), "tool_calls": calls})
        if msg.get("content"):
            emit({"type": "thinking", "text": msg["content"][:600]})
        for tc in calls:
            n_calls += 1
            name = tc["function"]["name"]
            try:
                args = json.loads(tc["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            emit({"type": "tool", "name": name, "args": {k: v for k, v in args.items() if k != "spec"}})
            t1 = time.time()
            try:
                if name == "make_chart":
                    ds = ctx.data.items.get(args.get("dataset_id"))
                    if not ds:
                        raise ValueError(f"unknown dataset {args.get('dataset_id')!r}; use an id a tool returned this turn: {', '.join(ctx.data.items) or 'none yet'}")
                    spec = charts.build(ds, args.get("spec"), args.get("title") or ds["name"], args.get("caption", ""))
                    replaces = args.get("replace_chart")
                    chart_id = replaces or f"chart{len([t for t in trail if t['name'] == 'make_chart' and t.get('ok') and not t['args'].get('replace_chart')]) + 1}"
                    emit({"type": "chart", "id": chart_id, "replaces": replaces, "spec": spec, "title": args.get("title"), "caption": args.get("caption", ""),
                          "dataset": {"name": ds["name"], "columns": ds["columns"], "rows": ds["rows"][:500], "source": ds["source"]}})
                    result = {"chart": chart_id, "shown": True, "note": "The chart is shown to the caseworker above your answer; refer to it, do not repeat its data. If its title or design is wrong, call make_chart again with replace_chart set to this id: do not apologise for it in the answer."}
                elif hasattr(tools, name) and name in {s["function"]["name"] for s in SCHEMAS}:
                    result = getattr(tools, name)(ctx, **args)
                else:
                    raise ValueError(f"unknown tool {name}")
                ok = True
            except TypeError as e:
                result, ok = {"error": f"bad arguments: {e}"}, False
            except Exception as e:  # noqa: BLE001
                result, ok = {"error": str(e)[:600]}, False
            if ok and name != "make_chart":
                numbers_in(result, known)
            info = {"name": name, "args": {k: v for k, v in args.items() if k != "spec"}, "ok": ok, "ms": int((time.time() - t1) * 1000)}
            if name == "sparql":
                info["sparql"] = args.get("query")
            if name == "use_case" and ok:
                info["query_file"] = result.get("query")
            if ok and isinstance(result, dict):
                lst = next((result[k] for k in ("rows", "findings", "returns", "similar", "related", "hits", "requests")
                            if isinstance(result.get(k), list)), None)
                info["rows"] = result.get("n", len(lst) if lst is not None else None)
            else:
                info["error"] = result.get("error")
            trail.append(info)
            emit({"type": "tool_done", **info})
            content = json.dumps(result, default=str, ensure_ascii=False)
            if len(content) > TOOL_RESULT_CHARS:
                content = content[:TOOL_RESULT_CHARS] + '..." [truncated: ask for less, e.g. one rule or fewer rows]'
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": content})
    checks = check_answer(text or "", known, ctx.cites.items)
    used = sorted({i.strip() for g in re.findall(r"\[(c\d+(?:\s*,\s*c\d+)*)\]", text or "") for i in g.split(",")}, key=lambda x: int(x[1:]))
    out = {"type": "answer", "text": text or "(no answer)", "citations": {k: ctx.cites.items[k] for k in used if k in ctx.cites.items},
           "all_citations": ctx.cites.items, "checks": checks, "cost": round(cost, 4), "seconds": round(time.time() - t0, 1),
           "model": model_key, "tool_calls": n_calls}
    emit(out)
    log({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "claim": claim, "model": model_key, "question": question, "answer": text,
         "trail": trail, "checks": checks, "cost": cost, "seconds": out["seconds"]})
    return out


def log(rec):
    LOG.mkdir(parents=True, exist_ok=True)
    with open(LOG / f"{date.today().isoformat()}.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
