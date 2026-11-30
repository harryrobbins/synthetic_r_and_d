"""Shared helpers for the AIF cohort: paths, the LLM client and JSON parsing.

The LLM is reached through the self-hosted LiteLLM proxy (OpenAI-compatible HTTP),
configured from the repo's .env:

    LITELLM_PROXY_API_KEY=sk-...
    LITELLM_PROXY_API_BASE=https://<your-litellm-proxy>
    AIF_MODEL=deepseek/deepseek-v4-flash   # optional; bare proxy model name

Every response is cached under data/aif_cohort/raw/, keyed by a stable id, so a rerun
never pays twice for the same call. Delete a cache file to regenerate that item.
Stdlib only.
"""
import hashlib
import json
import os
import pathlib
from pathlib import Path
import re
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "aif_cohort"
RAW = OUT / "raw"

TEXT_COLUMNS = [
    "project_name",
    "field_science_technology",
    "knowledge_at_start",
    "advance_sought",
    "uncertainties",
    "work_to_overcome_uncertainties",
]

COST_COLUMNS = [
    "staffing_costs",
    "externally_provided_workers",
    "contracted_out_rd",
    "consumables",
    "software",
    "cloud_computing",
    "other_costs",
]

# meta-commentary only; technical uses of words like "synthetic" (synthetic data/route) or "inflation" are fine
BANNED = re.compile(
    r"\b(fictional|fictitious|hackathon|synthetic test data|overclaim\w*|red flag\w*|"
    r"questionable|aggressive (claim|adviser|agent)\w*|not eligible for|ineligible for relief|as an ai)\b",
    re.I,
)


def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def default_model():
    load_env()
    return os.environ.get("AIF_MODEL", "deepseek/deepseek-v4-flash")


def _post(payload, timeout=300):
    load_env()
    base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
    req = urllib.request.Request(
        base + "/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"],
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def parse_json(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, flags=re.S)
        if not m:
            raise
        return json.loads(m.group(0))


def llm_json(cache_id, system, user, model=None, max_tokens=16000, attempts=4, check=None, meta=None, raw_dir=None):
    """Call the model, parse a JSON object and cache it. `check(obj)` may raise to force a retry.

    The cache file is the provenance record: it stores the full request (model, parameters,
    system and user prompts), the raw response text, usage, timestamps and any `meta`
    (e.g. the spec claim id and prompt template name)."""
    model = model or default_model()
    raw = Path(raw_dir) if raw_dir else RAW
    raw.mkdir(parents=True, exist_ok=True)
    path = raw / f"{cache_id}.json"
    payload = {"model": model,
               "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
               "max_tokens": max_tokens}
    prompt_hash = hashlib.sha256((model + system + user).encode()).hexdigest()[:16]
    if path.exists():
        cached = json.loads(path.read_text())
        if cached.get("prompt_hash") == prompt_hash:
            if "request" not in cached:  # backfill provenance for early cache files
                cached["request"] = payload
                cached["meta"] = meta
                path.write_text(json.dumps(cached, indent=1, ensure_ascii=False))
            return cached["result"]
    err = None
    for attempt in range(1, attempts + 1):
        try:
            t0 = time.time()
            resp = _post(payload)
            content = resp["choices"][0]["message"].get("content") or ""
            obj = parse_json(content)
            if check:
                check(obj)
            path.write_text(json.dumps({
                "cache_id": cache_id, "model": resp.get("model", model), "prompt_hash": prompt_hash,
                "created": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "seconds": round(time.time() - t0, 1),
                "attempt": attempt, "meta": meta, "request": payload,
                "response_id": resp.get("id"), "system_fingerprint": resp.get("system_fingerprint"),
                "usage": resp.get("usage"), "raw_content": content, "result": obj,
            }, indent=1, ensure_ascii=False))
            return obj
        except (urllib.error.URLError, json.JSONDecodeError, KeyError, ValueError, TimeoutError) as e:
            err = e
            time.sleep(2 * attempt)
    raise RuntimeError(f"{cache_id}: failed after {attempts} attempts: {err}")


def check_projects(n_expected):
    """Validator for a generated claim: a list of n projects with all text fields, no meta language."""
    def _check(obj):
        projects = obj.get("projects")
        if not isinstance(projects, list) or len(projects) != n_expected:
            raise ValueError(f"expected {n_expected} projects, got {len(projects) if isinstance(projects, list) else projects!r}")
        for p in projects:
            missing = [c for c in TEXT_COLUMNS if not str(p.get(c, "")).strip()]
            if missing:
                raise ValueError(f"missing fields {missing}")
            for c in TEXT_COLUMNS:
                if BANNED.search(str(p[c])):
                    raise ValueError(f"banned language in {c}: {BANNED.search(str(p[c])).group(0)}")
    return _check


def words(s):
    return len(re.findall(r"\w+", s or ""))
