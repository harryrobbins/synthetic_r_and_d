"""Minimal LiteLLM-proxy client with an on-disk cache keyed by prompt hash.

Reads LITELLM_PROXY_API_KEY / LITELLM_PROXY_API_BASE (and optionally CHANGEREPORT_MODEL or AIF_MODEL)
from the environment or the repo's .env. The key is never logged or written anywhere: cache files hold
only the model name, the prompts, the response text and the token usage.
"""
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = HERE / "cache"
_lock = threading.Lock()
STATS = {"calls": 0, "cache_hits": 0, "prompt_tokens": 0, "completion_tokens": 0, "failures": 0, "seconds": 0.0}


def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def model_name():
    load_env()
    m = os.environ.get("CHANGEREPORT_MODEL") or os.environ.get("AIF_MODEL") or "fast"
    if m.startswith("litellm_proxy/"):
        m = m[len("litellm_proxy/"):]
    if m == "expensive":
        raise SystemExit("refusing to use the 'expensive' alias")
    return m


def available():
    load_env()
    return bool(os.environ.get("LITELLM_PROXY_API_KEY") and os.environ.get("LITELLM_PROXY_API_BASE"))


def _post(payload, timeout=400):
    base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
    req = urllib.request.Request(
        base + "/v1/chat/completions", data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"],
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def parse_json(text):
    text = (text or "").strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, flags=re.S)
        if not m:
            raise
        return json.loads(m.group(0))


def prompt_key(model, system, user):
    return hashlib.sha256((model + "\x00" + system + "\x00" + user).encode()).hexdigest()[:20]


def cached(system, user):
    """Return the cached result for this prompt, or None (no network)."""
    model = model_name()
    p = CACHE / f"{prompt_key(model, system, user)}.json"
    if p.exists():
        return json.loads(p.read_text())["result"]
    return None


def call_json(system, user, check=None, meta=None, attempts=3, max_tokens=16000, offline=False):
    """Call the model, parse a JSON object, cache it. `check(obj)` may raise ValueError to force a retry."""
    load_env()
    model = model_name()
    CACHE.mkdir(parents=True, exist_ok=True)
    key = prompt_key(model, system, user)
    path = CACHE / f"{key}.json"
    if path.exists():
        with _lock:
            STATS["cache_hits"] += 1
        return json.loads(path.read_text())["result"]
    if offline:
        return None
    payload = {"model": model, "temperature": 0, "max_tokens": max_tokens,
               "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    err = None
    for attempt in range(1, attempts + 1):
        t0 = time.time()
        if attempt > 1:
            # a failed first attempt is usually reasoning running out of room: retry with low effort and more room
            payload = dict(payload, reasoning_effort="low", max_tokens=max(max_tokens, 24000))
        try:
            resp = _post(payload)
            usage = resp.get("usage") or {}
            with _lock:
                STATS["calls"] += 1
                STATS["prompt_tokens"] += usage.get("prompt_tokens") or 0
                STATS["completion_tokens"] += usage.get("completion_tokens") or 0
                STATS["seconds"] += time.time() - t0
            content = resp["choices"][0]["message"].get("content") or ""
            obj = parse_json(content)
            if check:
                check(obj)
            path.write_text(json.dumps({
                "key": key, "model": resp.get("model", model), "created": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "seconds": round(time.time() - t0, 1), "attempt": attempt, "meta": meta,
                "params": {k: v for k, v in payload.items() if k != "messages"},
                "system": system, "user": user, "usage": usage, "raw_content": content, "result": obj,
            }, indent=1, ensure_ascii=False))
            return obj
        except (urllib.error.URLError, json.JSONDecodeError, KeyError, ValueError, TimeoutError, OSError) as e:
            err = e
            with _lock:
                STATS["failures"] += 1
            time.sleep(3 * attempt)
    raise RuntimeError(f"LLM call failed after {attempts} attempts: {type(err).__name__}: {str(err)[:200]}")


def cache_usage():
    """Totals over every cached response (the true cost of the current outputs)."""
    n = pt = ct = 0
    secs = 0.0
    for p in CACHE.glob("*.json"):
        d = json.loads(p.read_text())
        u = d.get("usage") or {}
        n += 1
        pt += u.get("prompt_tokens") or 0
        ct += u.get("completion_tokens") or 0
        secs += d.get("seconds") or 0
    return {"responses": n, "prompt_tokens": pt, "completion_tokens": ct, "seconds": round(secs, 1)}
