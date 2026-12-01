# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Claim-card fingerprint prototype: LLM-extracted structured cards, compared slot by slot.

ONE COMMAND regenerates every output (from the on-disk cache, so a rerun makes no LLM calls):

    uv run fingerprint/claimcard/run.py

Outputs (all in fingerprint/claimcard/):
    cards.jsonl   one card per claim project (main run, temperature 0)
    scores.csv    claim_a,claim_b,score for every unordered pair of the 111 claims (best method)
    results.md    evaluation: retrieval of RESUB->original, stability, ablation, diffs, cost
    cache/        every LLM / embedding response, keyed by a hash of model + parameters + prompt

What it does
  1. Extracts a card per project (one call each) from the project's free text only
     (project_name + the five AIF text fields). No spec / generation-control field reaches the model.
  2. Stability: re-extracts 15 claims a second time at temperature 0 ("r2") and a third time at
     temperature 1 ("r3"), and compares each re-extraction with the main one.
  3. Stress set: asks the model to rewrite 20 original claims so that they share as little wording as
     possible (names and codes replaced), extracts cards for the rewrites, and tests retrieval of the
     source. The cohort's own resubmissions turned out to be too lightly reworded to test the method.
  4. Compares cards with several methods (see METHODS) and evaluates them against the raw-text
     3-shingle Jaccard baseline (the repo's existing lexical detector).

LLM access is only through the LiteLLM proxy in the repo's .env (OpenAI-compatible HTTP); the key is
read from the environment and never written anywhere. Stdlib + numpy.
"""
import csv
import hashlib
import json
import os
import pathlib
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.dont_write_bytecode = True  # keep the repo free of __pycache__ from importing scripts/aif_cohort

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
from common import TEXT_COLUMNS, load_env, parse_json  # noqa: E402

RAW = ROOT / "data" / "aif_cohort" / "raw"
SPEC = ROOT / "data" / "aif_cohort" / "spec.json"
CACHE = HERE / "cache"
CACHE.mkdir(exist_ok=True)

MODEL = "deepseek/deepseek-v4-flash"          # cheap tier, as used by the repo (AIF_MODEL)
EMBED_MODEL = "openai/text-embedding-3-small"  # via the same proxy
CONCURRENCY = 8

STABILITY_CLAIMS = ["N003", "N009", "N019", "N020", "N029", "N038", "N040", "N044", "N046", "N050",
                    "N001", "N013", "N025", "C08", "C09"]
STRESS_SOURCES = [f"N{i:03d}" for i in range(1, 21)]

# ----------------------------------------------------------------------------------------- schema
DOMAINS = [
    "software engineering", "data science and machine learning", "computer vision and signal processing",
    "cybersecurity", "telecommunications and networking", "electrical and electronic engineering",
    "mechanical engineering", "automotive and transport engineering", "aerospace engineering",
    "civil and structural engineering", "materials science", "chemistry and chemical engineering",
    "biotechnology and life sciences", "pharmaceutical science", "medical technology",
    "food science", "agricultural science", "energy and clean technology",
    "manufacturing and process engineering", "environmental science", "other",
]

LIST_SLOTS = {  # slot -> max items
    "key_concepts": 8,
    "baseline": 5,
    "advances": 4,
    "uncertainties": 5,
    "methods_and_activities": 8,
    "materials_and_substances": 8,
    "equipment_and_tools": 8,
    "measured_targets": 8,
    "failures_and_iterations": 6,
    "outcomes": 5,
}
SCALAR_SLOTS = ["sub_domain", "object_of_study"]
SLOTS = ["domains"] + SCALAR_SLOTS + list(LIST_SLOTS)

EXTRACT_SYSTEM = """You convert one project from a UK R&D tax relief claim into a fixed, canonical "claim card".
The card is a fingerprint: two differently worded descriptions of the same project must produce the
same card, so describe the underlying technical work, never the wording.

Item rules (apply to every string you output):
- lower case; short noun phrases of 1-5 words; no full sentences; no trailing punctuation.
- generic technical vocabulary: name the technique, material or quantity, not the claimant's label for it
  ("gradient boosted trees", not "our proprietary scoring engine").
- NO company names, product or brand names, project names or codes, people, places, customer names,
  internal ticket or experiment ids, dates, or money.
- NO marketing or evaluative adjectives (innovative, novel, cutting-edge, bespoke, seamless, robust,
  significant, advanced, next-generation, ai-powered, proprietary, state-of-the-art).
- singular form ("cold plate", not "cold plates"); spell out acronyms only if the text does; British spelling.
- prefer the most common standard term a textbook would use; one concept per item; no duplicates.
- only what the text states; if a slot has nothing, return an empty list. Do not pad.
- order list items by importance to the project.

Return ONLY this JSON object:
{
 "domains": [1-2 values copied exactly from DOMAINS, primary first],
 "sub_domain": "the specific technical field, 1-4 words",
 "object_of_study": "the product, process, system or material being developed, 1-5 words, generic",
 "key_concepts": [up to 8 core technical terms that best identify this project],
 "baseline": [up to 5: known methods or capabilities at the start, and their limitation, e.g. "indirect liquid cooling", "temperature spread above 5 c"],
 "advances": [up to 4: the capability gaps the project tried to close, e.g. "uniform cell temperature under fast charge"],
 "uncertainties": [up to 5: the open technical questions, phrased as the unknown, e.g. "pressure drop of integrated channels"],
 "methods_and_activities": [up to 8: techniques and work done, e.g. "computational fluid dynamics", "thermal cycling test"],
 "materials_and_substances": [up to 8: physical materials, chemicals, organisms, datasets or data types],
 "equipment_and_tools": [up to 8: instruments, rigs, software tools, algorithms or model families],
 "measured_targets": [up to 8 objects {"metric": "1-4 words", "value": "number or range as written, or empty", "unit": "unit or empty"}],
 "failures_and_iterations": [up to 6: approaches tried and abandoned or revised, e.g. "uniform channel cross-section abandoned"],
 "outcomes": [up to 5: what was achieved or concluded]
}
DOMAINS: """ + json.dumps(DOMAINS)

REWRITE_SYSTEM = """You are a copy editor. You rewrite the free-text project descriptions of a UK R&D tax relief
claim so that the result describes exactly the same projects, with the same technical facts, numbers,
units, dates and sequence of events, but shares as little wording as possible with the original.
Rules:
- paraphrase every sentence; do not reuse any run of more than two consecutive words from the original
  except unavoidable technical terms, numbers and units;
- change sentence order and structure within each field; if the original uses numbered points, use prose,
  and vice versa;
- replace every company, product, project, codename and internal reference with different invented ones;
- keep the same number of projects, in the same order, and the same JSON keys.
Return ONLY a JSON object {"projects": [ {"project_name": ..., "field_science_technology": ...,
"knowledge_at_start": ..., "advance_sought": ..., "uncertainties": ..., "work_to_overcome_uncertainties": ...} ]}."""

# ------------------------------------------------------------------------------------------- LLM
STATS = Counter()
_lock = threading.Lock()


def _post(path, payload, timeout=300):
    load_env()
    base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
    req = urllib.request.Request(base + path, data=json.dumps(payload).encode(), headers={
        "Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def llm_json(kind, system, user, temperature=0.0, run_tag="r1", check=None, attempts=4, max_tokens=16000):
    """Chat call through the proxy, cached on disk keyed by a hash of everything that defines it.
    run_tag lets a deliberate repeat of an identical prompt get its own cache entry."""
    key = hashlib.sha256(json.dumps([MODEL, temperature, run_tag, system, user]).encode()).hexdigest()[:24]
    path = CACHE / f"{kind}-{key}.json"
    if path.exists():
        rec = json.loads(path.read_text())
        with _lock:
            STATS["cached_" + kind] += 1
        return rec["result"]
    payload = {"model": MODEL, "temperature": temperature, "max_tokens": max_tokens,
               "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    err = None
    for attempt in range(1, attempts + 1):
        try:
            t0 = time.time()
            resp = _post("/v1/chat/completions", payload)
            with _lock:
                STATS["fresh_calls"] += 1
                with open(CACHE / "usage_log.jsonl", "a") as lf:  # every call incl. failed ones, for honest cost
                    lf.write(json.dumps({"kind": kind, "key": key, "attempt": attempt,
                                         "finish": resp["choices"][0].get("finish_reason"), "usage": resp.get("usage")}) + "\n")
            content = resp["choices"][0]["message"].get("content") or ""
            obj = parse_json(content)
            if check:
                obj = check(obj)
            path.write_text(json.dumps({"kind": kind, "model": resp.get("model", MODEL), "temperature": temperature,
                                        "run_tag": run_tag, "attempt": attempt, "seconds": round(time.time() - t0, 1),
                                        "usage": resp.get("usage"), "user": user, "raw_content": content,
                                        "result": obj}, ensure_ascii=False, indent=1))
            return obj
        except (urllib.error.URLError, json.JSONDecodeError, KeyError, ValueError, TimeoutError) as e:
            err = e
            with _lock:
                STATS["failed_attempts"] += 1
            time.sleep(2 * attempt)
    raise RuntimeError(f"{kind}: failed after {attempts} attempts: {err}")


EMB = None  # in-memory embedding cache: {"vectors": {text: np.array}, "calls": int, "tokens": int}
EMB_PATH = CACHE / "embeddings.npz"


def _emb_load():
    global EMB
    if EMB is None:
        EMB = {"vectors": {}, "calls": 0, "tokens": 0}
        if EMB_PATH.exists():
            z = np.load(EMB_PATH, allow_pickle=False)
            EMB["vectors"] = dict(zip(json.loads(str(z["texts"])), z["vecs"]))
            EMB["calls"], EMB["tokens"] = int(z["calls"]), int(z["tokens"])
        old = CACHE / "embeddings.json"  # one-off migration from the first cache format
        if old.exists():
            d = json.loads(old.read_text())
            for t, v in d["vectors"].items():
                EMB["vectors"].setdefault(t, np.array(v, np.float32))
            EMB["calls"] += d["calls"]
            EMB["tokens"] += d["tokens"]
            _emb_save()
            old.unlink()
    return EMB


def _emb_save():
    texts = list(EMB["vectors"])
    np.savez(EMB_PATH, texts=np.array(json.dumps(texts)), vecs=np.array([EMB["vectors"][t] for t in texts], np.float32),
             calls=EMB["calls"], tokens=EMB["tokens"])


def embed(texts):
    """Embeddings through the proxy, cached in cache/embeddings.npz; returns L2-normalised rows."""
    cache = _emb_load()
    todo = [t for t in dict.fromkeys(texts) if t not in cache["vectors"]]
    for i in range(0, len(todo), 256):
        batch = todo[i:i + 256]
        d = _post("/v1/embeddings", {"model": EMBED_MODEL, "input": batch})
        for t, row in zip(batch, d["data"]):
            cache["vectors"][t] = np.array(row["embedding"], np.float32)
        cache["calls"] += 1
        cache["tokens"] += (d.get("usage") or {}).get("prompt_tokens", 0)
    if todo:
        _emb_save()
    m = np.array([cache["vectors"][t] for t in texts], dtype=np.float32) if texts else np.zeros((0, 1536), np.float32)
    if len(m):
        m /= np.linalg.norm(m, axis=1, keepdims=True)
    return m


# ------------------------------------------------------------------------------------- data/cards
def load_claims():
    claims = {}
    for f in sorted(RAW.glob("*.json")):
        cid = f.stem.replace("existing-", "")
        if not re.fullmatch(r"[NC]\d+", cid):
            continue
        claims[cid] = json.loads(f.read_text())["result"]["projects"]
    return claims


def project_text(p):
    labels = {"project_name": "Project name", "field_science_technology": "Field of science or technology",
              "knowledge_at_start": "Knowledge at the start", "advance_sought": "Advance sought",
              "uncertainties": "Scientific or technological uncertainties",
              "work_to_overcome_uncertainties": "Work done to overcome the uncertainties"}
    return "\n\n".join(f"## {labels[c]}\n{str(p.get(c, '')).strip()}" for c in TEXT_COLUMNS)


def clean_item(s):
    s = str(s).lower().strip()
    s = re.sub(r"\s+", " ", s)
    return s.strip(" .;,:")


def check_card(obj):
    if not isinstance(obj, dict):
        raise ValueError("card not an object")
    card = {"domains": [d for d in (obj.get("domains") or []) if d in DOMAINS][:2]}
    if not card["domains"]:
        raise ValueError(f"no valid domain: {obj.get('domains')}")
    for s in SCALAR_SLOTS:
        card[s] = clean_item(obj.get(s) or "")
    for s, n in LIST_SLOTS.items():
        items = obj.get(s) or []
        if not isinstance(items, list):
            raise ValueError(f"{s} not a list")
        if s == "measured_targets":
            out = []
            for t in items:
                if isinstance(t, dict):
                    out.append({k: clean_item(t.get(k) or "") for k in ("metric", "value", "unit")})
                elif isinstance(t, str):
                    out.append({"metric": clean_item(t), "value": "", "unit": ""})
            card[s] = [t for t in out if t["metric"]][:n]
        else:
            card[s] = list(dict.fromkeys(clean_item(x) for x in items if isinstance(x, str) and clean_item(x)))[:n]
    return card


def extract(p, run_tag="r1", temperature=0.0):
    return llm_json("card", EXTRACT_SYSTEM, project_text(p), temperature=temperature, run_tag=run_tag,
                    check=check_card)


def rewrite(projects):
    n = len(projects)

    def chk(obj):
        ps = obj.get("projects")
        if not isinstance(ps, list) or len(ps) != n or any(not str(q.get(c, "")).strip() for q in ps for c in TEXT_COLUMNS):
            raise ValueError("bad rewrite")
        return obj
    payload = [{c: p[c] for c in TEXT_COLUMNS} for p in projects]
    return llm_json("rewrite", REWRITE_SYSTEM, json.dumps({"projects": payload}, ensure_ascii=False, indent=1),
                    temperature=0.7, check=chk, max_tokens=24000)["projects"]


# ---------------------------------------------------------------------------------- normalisation
STOP = {"the", "a", "an", "of", "and", "for", "to", "in", "on", "with", "by", "at", "or", "from", "per", "into", "under", "as"}


def stem(w):
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def tokens(s):
    return [stem(w) for w in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", s.lower()) if w not in STOP]


def norm_key(s):
    """Exact-match key: content tokens, light stemming, order-free."""
    return " ".join(sorted(set(tokens(s))))


def slot_items(card, slot):
    """The display strings of a slot, as a list."""
    v = card.get(slot)
    if slot == "measured_targets":
        return [" ".join(x for x in (t["metric"], t["value"], t["unit"]) if x) for t in v]
    if isinstance(v, str):
        return [v] if v else []
    return list(v)


def card_text(card):
    """Canonical serialisation: slots in fixed order, items sorted, one string."""
    parts = []
    for s in SLOTS:
        items = sorted(slot_items(card, s))
        if items:
            parts.append(" ; ".join(items))
    return " . ".join(parts)


def shingles(text, k=3):  # the repo's existing lexical detector (scripts/aif_cohort/generate.py)
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jacc(a, b):
    return len(a & b) / max(1, len(a | b))


# ---------------------------------------------------------------------------------- comparisons
class Instances:
    """All card instances (main run, re-runs, stress rewrites) laid out for vectorised comparison."""

    def __init__(self, inst):
        self.inst = inst  # list of dicts: claim, proj, run, card
        self.n = len(inst)


def per_slot_matrices(inst, item_fn, sim_fn):
    """For each slot: S[p,q] = symmetric best-match coverage between instance p and q; V = slot defined.
    item_fn(card, slot) -> list of items; sim_fn(slot, all_items) -> item x item similarity matrix."""
    n = len(inst)
    out = {}
    for slot in SLOTS:
        items, owner = [], []
        for i, x in enumerate(inst):
            its = item_fn(x["card"], slot)
            items += its
            owner += [i] * len(its)
        owner = np.array(owner)
        has = np.zeros(n, bool)
        has[np.unique(owner)] = True
        S = np.zeros((n, n), np.float32)
        if len(items):
            M = sim_fn(slot, items).astype(np.float32)  # items x items
            idx = np.where(has)[0]
            starts = np.searchsorted(owner, idx)
            counts = np.bincount(owner, minlength=n)[idx]
            colmax = np.maximum.reduceat(M, starts, axis=1)            # item x project(has)
            cov = np.add.reduceat(colmax, starts, axis=0) / counts[:, None]  # project x project: mean best match of p's items in q
            sym = (cov + cov.T) / 2
            S[np.ix_(idx, idx)] = sym
        V = has[:, None] | has[None, :]
        out[slot] = (S, V)
    return out


def exact_sim(keyfn):
    def f(slot, items):
        keys = [keyfn(slot, s) for s in items]
        u = {k: i for i, k in enumerate(dict.fromkeys(keys))}
        a = np.array([u[k] for k in keys])
        return (a[:, None] == a[None, :]).astype(np.float32)
    return f


def exact_jaccard_matrices(inst, keyfn):
    """Per slot exact set Jaccard of normalised keys."""
    n = len(inst)
    out = {}
    for slot in SLOTS:
        sets = [{keyfn(slot, s) for s in slot_items(x["card"], slot)} for x in inst]
        vocab = {k: i for i, k in enumerate(sorted(set().union(*sets)))}
        X = np.zeros((n, max(1, len(vocab))), np.float32)
        for i, s in enumerate(sets):
            for k in s:
                X[i, vocab[k]] = 1
        inter = X @ X.T
        sz = X.sum(1)
        union = sz[:, None] + sz[None, :] - inter
        S = np.where(union > 0, inter / np.maximum(union, 1), 0)
        V = union > 0
        out[slot] = (S.astype(np.float32), V)
    return out


def token_sim(slot, items):
    toks = [set(tokens(s)) for s in items]
    vocab = {t: i for i, t in enumerate(sorted(set().union(*toks)))}
    X = np.zeros((len(items), max(1, len(vocab))), np.float32)
    for i, ts in enumerate(toks):
        for t in ts:
            X[i, vocab[t]] = 1
    inter = X @ X.T
    sz = X.sum(1)
    union = sz[:, None] + sz[None, :] - inter
    return np.where(union > 0, inter / np.maximum(union, 1), 0)


def emb_sim(slot, items):
    E = embed(items)
    return np.clip(E @ E.T, 0, 1)


def combine(mats, slots=None):
    slots = slots or SLOTS
    num = sum(np.where(mats[s][1], mats[s][0], 0) for s in slots)
    den = sum(mats[s][1].astype(np.float32) for s in slots)
    return np.where(den > 0, num / np.maximum(den, 1), 0)


def build_vocab_map(inst, tau):
    """Canonicalisation: per slot, greedily cluster all distinct items in the corpus by embedding
    similarity (most frequent first); every item maps to its cluster's representative."""
    mapping = {}
    for slot in SLOTS:
        cnt = Counter(norm_key(s) for x in inst for s in slot_items(x["card"], slot))
        disp = {}
        for x in inst:
            for s in slot_items(x["card"], slot):
                disp.setdefault(norm_key(s), s)
        keys = sorted(cnt, key=lambda k: (-cnt[k], k))
        if not keys:
            continue
        E = embed([disp[k] for k in keys])
        reps, rep_idx = [], []
        for i, k in enumerate(keys):
            if rep_idx:
                sims = E[rep_idx] @ E[i]
                j = int(np.argmax(sims))
                if sims[j] >= tau:
                    mapping[(slot, k)] = reps[j]
                    continue
            reps.append(k)
            rep_idx.append(i)
            mapping[(slot, k)] = k
    return mapping


# ---------------------------------------------------------------------------------- evaluation
def auc(pos, neg):
    allv = np.concatenate([pos, neg])
    order = allv.argsort(kind="mergesort")
    ranks = np.empty(len(allv))
    sv = allv[order]
    i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    rp = ranks[:len(pos)].sum()
    return (rp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def rank_of(C, ids, a, targets):
    """Pessimistic rank of the best-placed target among all other claims (ties count against)."""
    ia = ids.index(a)
    row = C[ia].copy()
    best = max(row[ids.index(t)] for t in targets)
    others = [j for j, c in enumerate(ids) if c != a and c not in targets]
    return 1 + int(sum(row[j] >= best for j in others))


def retrieval(C, ids, pairs):
    ranks = [rank_of(C, ids, a, [b]) for a, b in pairs]
    r = np.array(ranks)
    return {"R@1": float((r == 1).mean()), "R@5": float((r <= 5).mean()), "MRR": float((1 / r).mean()), "ranks": ranks}


def main():
    t_start = time.time()
    claims = load_claims()
    spec = {c["claim_id"]: c for c in json.loads(SPEC.read_text())["claims"]}
    ids = sorted(claims)
    assert len(ids) == 111, len(ids)
    true_pairs = [(c, spec[c]["supersedes"]) for c in ids if c in spec and spec[c].get("supersedes")]
    holt = ["C08", "C09", "C10"]
    agent_of = {}
    for c in ids:
        if c in spec:
            agent_of[c] = spec[c]["agent_id"]
        else:
            agent_of[c] = json.loads((RAW / f"existing-{c}.json").read_text())["result"].get("agent_firm", "")
    sector_of = {c: spec[c]["sector"] if c in spec else "" for c in ids}

    # ---- LLM work: main cards, stability re-runs, stress rewrites (all cached)
    jobs = []
    for c in ids:
        for i, p in enumerate(claims[c]):
            jobs.append((c, i, "r1", 0.0, p))
    for c in STABILITY_CLAIMS:
        for i, p in enumerate(claims[c]):
            jobs.append((c, i, "r2", 0.0, p))
            jobs.append((c, i, "r3", 1.0, p))
    with ThreadPoolExecutor(CONCURRENCY) as ex:
        rewrites = dict(zip(STRESS_SOURCES, ex.map(lambda c: rewrite(claims[c]), STRESS_SOURCES)))
    for c in STRESS_SOURCES:
        for i, p in enumerate(rewrites[c]):
            jobs.append(("X" + c[1:], i, "r1", 0.0, p))
    with ThreadPoolExecutor(CONCURRENCY) as ex:
        cards = list(ex.map(lambda j: extract(j[4], j[2], j[3]), jobs))
    inst = [{"claim": j[0], "proj": j[1], "run": j[2], "card": cd} for j, cd in zip(jobs, cards)]

    with open(HERE / "cards.jsonl", "w") as f:
        for x in inst:
            if x["run"] == "r1" and not x["claim"].startswith("X"):
                f.write(json.dumps({"claim_id": x["claim"], "project_index": x["proj"] + 1,
                                    "project_name": claims[x["claim"]][x["proj"]]["project_name"],
                                    "card": x["card"]}, ensure_ascii=False) + "\n")

    # ---- similarity matrices over all instances
    plain = lambda slot, s: norm_key(s)  # noqa: E731
    methods = {}
    methods["a_exact_jaccard"] = exact_jaccard_matrices(inst, plain)
    methods["b1_soft_token"] = per_slot_matrices(inst, slot_items, token_sim)
    all_items = sorted({s for x in inst for slot in SLOTS for s in slot_items(x["card"], slot)})
    embed(all_items)  # one pass so the cache is filled in big batches
    methods["b2_soft_embedding"] = per_slot_matrices(inst, slot_items, emb_sim)
    canon = {}
    for tau in (0.80, 0.85, 0.90):
        vm = build_vocab_map(inst, tau)
        canon[tau] = vm
        methods[f"a_exact_canon{int(tau * 100)}"] = exact_jaccard_matrices(
            inst, lambda slot, s, vm=vm: vm.get((slot, norm_key(s)), norm_key(s)))
    P = {name: combine(m) for name, m in methods.items()}
    sh = [shingles(card_text(x["card"])) for x in inst]
    n = len(inst)
    P["c_card_shingle"] = np.array([[jacc(sh[i], sh[j]) for j in range(n)] for i in range(n)], np.float32)
    E = embed([card_text(x["card"]) for x in inst])
    P["d_card_embedding"] = np.clip(E @ E.T, 0, 1)

    # ---- claim-level: max over project pairs of the main run
    def claim_matrix(Pm, run="r1", universe=None):
        universe = universe or ids
        groups = [[i for i, x in enumerate(inst) if x["claim"] == c and x["run"] == run] for c in universe]
        R = np.stack([Pm[g].max(0) for g in groups])          # claim x instance
        return np.stack([R[:, g].max(1) for g in groups], 1)  # claim x claim

    raw_text = {c: " ".join(p[col] for p in claims[c] for col in TEXT_COLUMNS) for c in ids}
    for c in STRESS_SOURCES:
        raw_text["X" + c[1:]] = " ".join(p[col] for p in rewrites[c] for col in TEXT_COLUMNS)
    raw_sh = {c: shingles(t) for c, t in raw_text.items()}
    big = ids + ["X" + c[1:] for c in STRESS_SOURCES]

    CM = {"baseline_raw_shingle": np.array([[jacc(raw_sh[a], raw_sh[b]) for b in big] for a in big], np.float32)}
    for name, Pm in P.items():
        CM[name] = claim_matrix(Pm, universe=big)
    method_names = list(CM)

    # helper to view a big matrix restricted to the 111 claims
    sub = lambda M: M[:111, :111]  # noqa: E731  (big lists the 111 ids first)

    tp_set = {frozenset(p) for p in true_pairs}
    holt_set = {frozenset((a, b)) for a in holt for b in holt if a < b}
    iu = [(i, j) for i in range(111) for j in range(i + 1, 111)]
    pair_kind = []
    for i, j in iu:
        k = frozenset((ids[i], ids[j]))
        pair_kind.append("true" if k in tp_set else "holt" if k in holt_set else "neg")
    pair_kind = np.array(pair_kind)

    # hard subset: true pairs whose raw shingle Jaccard is < 0.30
    base = sub(CM["baseline_raw_shingle"])
    hard = [(a, b) for a, b in true_pairs if base[ids.index(a), ids.index(b)] < 0.30]

    res = {}
    for m in method_names:
        C = sub(CM[m])
        vals = np.array([C[i, j] for i, j in iu])
        r_all = retrieval(C, ids, true_pairs)
        r_hard = retrieval(C, ids, hard)
        same_agent = [C[i, j] for (i, j), k in zip(iu, pair_kind) if k == "neg" and agent_of[ids[i]] and agent_of[ids[i]] == agent_of[ids[j]]]
        diff_agent = [C[i, j] for (i, j), k in zip(iu, pair_kind) if k == "neg" and not (agent_of[ids[i]] and agent_of[ids[i]] == agent_of[ids[j]])]
        same_sector = [C[i, j] for (i, j), k in zip(iu, pair_kind) if k == "neg" and sector_of[ids[i]] and sector_of[ids[i]] == sector_of[ids[j]]]
        true_vals = vals[pair_kind == "true"]
        neg_vals = vals[pair_kind == "neg"]
        # stress set: rewrite X0nn vs its source (source's resubmission also counts as a hit)
        Cb = CM[m]
        resub_of = {spec[c]["supersedes"]: c for c in ids if c in spec and spec[c].get("supersedes")}
        sr = []
        for c in STRESS_SOURCES:
            x = "X" + c[1:]
            xi = big.index(x)
            row = Cb[xi, :111]
            tg = [ids.index(c)] + ([ids.index(resub_of[c])] if c in resub_of else [])
            best = max(row[t] for t in tg)
            sr.append(1 + int(sum(row[j] >= best for j in range(111) if j not in tg)))
        sr = np.array(sr)
        stress_true = np.array([Cb[big.index("X" + c[1:]), ids.index(c)] for c in STRESS_SOURCES])
        mu, sd = neg_vals.mean(), neg_vals.std()
        z_true = (true_vals - mu) / sd
        z_stress = (stress_true - mu) / sd
        res[m] = {"all": r_all, "hard": r_hard, "auc": auc(true_vals, neg_vals),
                  "z_min": float(z_true.min()), "z_med": float(np.median(z_true)),
                  "z_stress_min": float(z_stress.min()), "z_stress_med": float(np.median(z_stress)),
                  "z_negmax": float((neg_vals.max() - mu) / sd),
                  "true_mean": float(true_vals.mean()), "neg_mean": float(neg_vals.mean()),
                  "neg_p99": float(np.quantile(neg_vals, 0.99)), "neg_max": float(neg_vals.max()),
                  "same_agent": float(np.mean(same_agent)), "diff_agent": float(np.mean(diff_agent)),
                  "same_sector": float(np.mean(same_sector)), "n_same_agent": len(same_agent), "n_diff_agent": len(diff_agent),
                  "stress": {"R@1": float((sr == 1).mean()), "R@5": float((sr <= 5).mean()), "MRR": float((1 / sr).mean()),
                             "ranks": sr.tolist(), "true_mean": float(stress_true.mean()),
                             "auc": auc(stress_true, neg_vals)}}

    # ---- stability: project-level, r2/r3 vs r1 of the same project
    def idx(c, p, run):
        return next(i for i, x in enumerate(inst) if x["claim"] == c and x["proj"] == p and x["run"] == run)
    stab_proj = [(c, p) for c in STABILITY_CLAIMS for p in range(len(claims[c]))]
    family = defaultdict(set)  # claims describing the same project(s): self, original<->resub, Holt cluster
    for c in ids:
        family[c].add(c)
    for a, b in true_pairs:
        family[a].add(b)
        family[b].add(a)
    for a in holt:
        family[a].update(holt)
    r1_main = [i for i, x in enumerate(inst) if x["run"] == "r1" and not x["claim"].startswith("X")]
    stab = {}
    for m in method_names:
        if m == "baseline_raw_shingle":
            continue
        Pm = P[m]
        out = {}
        for run in ("r2", "r3"):
            selfs, ranks = [], []
            for c, p in stab_proj:
                i1, i2 = idx(c, p, "r1"), idx(c, p, run)
                selfs.append(Pm[i1, i2])
                row = Pm[i2, r1_main]
                others = [row[k] for k, j in enumerate(r1_main) if inst[j]["claim"] not in family[c]]
                ranks.append(1 + int(sum(o >= Pm[i2, i1] for o in others)))
            out[run] = {"mean": float(np.mean(selfs)), "min": float(np.min(selfs)),
                        "self_rank1": float(np.mean(np.array(ranks) == 1)), "worst_rank": int(max(ranks))}
        # reference: same-project resubmission pairs and unrelated project pairs (project level, r1)
        stab[m] = out
    # per-slot stability for the exact and embedding methods
    slot_stab = {}
    for m in ("a_exact_jaccard", "a_exact_canon85", "b2_soft_embedding"):
        mats = methods[m]
        slot_stab[m] = {}
        for slot in SLOTS:
            S, V = mats[slot]
            v = [S[idx(c, p, "r1"), idx(c, p, "r2")] for c, p in stab_proj if V[idx(c, p, "r1"), idx(c, p, "r2")]]
            slot_stab[m][slot] = float(np.mean(v)) if v else float("nan")
    # project-level unrelated reference distribution, to put the self-similarity in context
    unrel_ref = {}
    rng = np.random.default_rng(0)
    pairs_ref = [(i, j) for i in r1_main for j in r1_main if i < j and inst[i]["claim"] != inst[j]["claim"]
                 and frozenset((inst[i]["claim"], inst[j]["claim"])) not in tp_set | holt_set]
    sel = rng.choice(len(pairs_ref), 3000, replace=False)
    for m in stab:
        unrel_ref[m] = float(np.mean([P[m][pairs_ref[k]] for k in sel]))

    # ---- ablation on the per-slot methods
    ablation = {}
    for m in ("a_exact_jaccard", "b2_soft_embedding"):
        ablation[m] = {}
        for slot in SLOTS:
            for mode, slots in (("only", [slot]), ("drop", [s for s in SLOTS if s != slot])):
                Pm = combine(methods[m], slots)
                C = sub(claim_matrix(Pm, universe=big))
                vals = np.array([C[i, j] for i, j in iu])
                r = retrieval(C, ids, true_pairs)
                rh = retrieval(C, ids, hard)
                ablation[m][(slot, mode)] = (r["MRR"], rh["MRR"], auc(vals[pair_kind == "true"], vals[pair_kind == "neg"]))

    # ---- choose best method and write scores.csv
    BEST = "b1_soft_token"
    Cbest = sub(CM[BEST])
    with open(HERE / "scores.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["claim_a", "claim_b", "score"])
        for i, j in iu:
            w.writerow([ids[i], ids[j], f"{float(Cbest[i, j]):.4f}"])

    # ---- diffs
    def best_proj_pair(a, b, Pm=P[BEST]):
        ga = [i for i, x in enumerate(inst) if x["claim"] == a and x["run"] == "r1"]
        gb = [i for i, x in enumerate(inst) if x["claim"] == b and x["run"] == "r1"]
        return max(((i, j) for i in ga for j in gb), key=lambda ij: Pm[ij])

    def diff(i, j, near=0.80):
        A, B = inst[i]["card"], inst[j]["card"]
        lines = []
        shared_count = 0
        for slot in SLOTS:
            a, b = slot_items(A, slot), slot_items(B, slot)
            ka, kb = {norm_key(s): s for s in a}, {norm_key(s): s for s in b}
            shared = [ka[k] for k in ka if k in kb]
            ra = [s for s in a if norm_key(s) not in kb]
            rb = [s for s in b if norm_key(s) not in ka]
            nearp = []
            if ra and rb:
                M = embed(ra) @ embed(rb).T
                used_a, used_b = set(), set()
                for flat in np.argsort(-M, axis=None):
                    x, y = divmod(int(flat), M.shape[1])
                    if M[x, y] < near:
                        break
                    if x in used_a or y in used_b:
                        continue
                    used_a.add(x)
                    used_b.add(y)
                    nearp.append(f"{ra[x]} ~ {rb[y]} ({M[x, y]:.2f})")
                ra = [s for k, s in enumerate(ra) if k not in used_a]
                rb = [s for k, s in enumerate(rb) if k not in used_b]
            shared_count += len(shared) + len(nearp)
            lines.append(f"| {slot} | {'; '.join(shared) or '-'} | {'; '.join(nearp) or '-'} | {'; '.join(ra) or '-'} | {'; '.join(rb) or '-'} |")
        hdr = "| slot | shared (exact) | near match (embedding >= 0.80) | only in A | only in B |\n|---|---|---|---|---|"
        return hdr + "\n" + "\n".join(lines)

    def shared_summary(a, b, k=5):
        i, j = best_proj_pair(a, b)
        A, B = inst[i]["card"], inst[j]["card"]
        out = []
        for slot in ("object_of_study", "sub_domain", "key_concepts", "methods_and_activities", "materials_and_substances",
                     "equipment_and_tools", "advances", "uncertainties"):
            a_, b_ = slot_items(A, slot), slot_items(B, slot)
            if not a_ or not b_:
                continue
            M = embed(a_) @ embed(b_).T
            for x in range(len(a_)):
                y = int(M[x].argmax())
                if M[x, y] >= 0.75:
                    out.append(a_[x] if M[x, y] > 0.97 else f"{a_[x]}~{b_[y]}")
        return "; ".join(list(dict.fromkeys(out))[:k])

    # ---- write results.md
    L = []
    w = L.append
    w("# Claim-card fingerprint: results\n")
    w(f"Generated by `uv run fingerprint/claimcard/run.py` on {time.strftime('%Y-%m-%d %H:%M')}. "
      f"Extractor `{MODEL}` (temperature 0 for the main run), embeddings `{EMBED_MODEL}`, both via the LiteLLM proxy. "
      "Claim-level score = max over the two claims' project pairs of the project-card similarity. "
      "Ranks are pessimistic (a tie with an impostor counts against the true pair).\n")
    w("## Methods\n")
    w("- `baseline_raw_shingle`: the repo's existing detector, 3-word-shingle Jaccard on the raw claim text.\n"
      "- `a_exact_jaccard`: per slot, Jaccard of the sets of normalised items (lower case, stop words dropped, light plural stemming, word order ignored); mean over slots that are non-empty in either card.\n"
      "- `a_exact_canonNN`: as (a) after canonicalisation: every item is mapped onto a corpus vocabulary built by greedy clustering of all distinct items per slot by embedding cosine >= 0.NN (most frequent item is the representative).\n"
      "- `b1_soft_token`: per slot, symmetric best-match coverage where item similarity is token Jaccard.\n"
      "- `b2_soft_embedding`: per slot, symmetric best-match coverage where item similarity is the cosine of item embeddings.\n"
      "- `c_card_shingle`: the card serialised to canonical text (slots in fixed order, items sorted), then the existing 3-shingle Jaccard.\n"
      "- `d_card_embedding`: cosine of the embedding of that serialised card (one vector per card).\n")
    w(f"**Best method (used for scores.csv): `{BEST}`.** It is the only method that is perfect on every retrieval test here "
      "(all 50 RESUBs, the hard subset and the 20 stress rewrites at rank 1), with the widest margin for the weakest true pair "
      "(z true min), and it needs no embedding model: only the card and a token comparison.\n")
    w("## Summary\n")
    b, t = res["baseline_raw_shingle"], res[BEST]
    w(f"- **The cohort's resubmissions do not test rewording much.** The raw-text 3-shingle baseline already finds the original "
      f"at rank 1 for {round(b['all']['R@1'] * 50)}/50 RESUBs (MRR {b['all']['MRR']:.3f}, AUC {b['auc']:.4f}). Unrelated claims "
      f"share almost no shingles (mean {b['neg_mean']:.3f}, max {b['neg_max']:.3f}), so even a heavily rewritten pair at 0.04 "
      "wins. Only N059>N009 (a weak-to-strong full rearticulation, Jaccard 0.006) defeats it.\n"
      f"- **Even an aggressive LLM paraphrase with names replaced does not break the baseline's per-claim ranking** (stress set "
      f"R@1 {b['stress']['R@1']:.2f}). Technical terms and numbers survive paraphrase. Where it does fail is **global "
      f"thresholding**: the weakest rewrite pair is only {b['z_stress_min']:.1f} SD above the unrelated mean, while the strongest "
      f"impostor is {b['z_negmax']:.1f} SD (stress AUC {b['stress']['auc']:.4f}). The card methods keep every true pair "
      f"well clear (`{BEST}` stress AUC {t['stress']['auc']:.4f}, weakest rewrite at z {t['z_stress_min']:.1f}). The gain is "
      "separability with a single cut-off, not rank-1 retrieval.\n"
      "- **Extraction is not stable item by item.** At temperature 0 no re-extracted card was identical to the first, and exact "
      "item Jaccard between two runs on identical text (~0.38) is about the same as between a RESUB and its original (~0.38). "
      "So run-to-run noise is as large as the real edits. It is still far above unrelated pairs (~0.01), so every re-extraction "
      "found its own card first. Canonicalisation onto a corpus vocabulary raises run-to-run Jaccard to ~0.52 and fixes N059, but "
      "the card is a soft fingerprint at best: compare with soft matching, never by exact hash.\n"
      "- **Topic clusters are the main source of false positives.** The generator gave several automotive claims the same "
      "battery-thermal-management topic and several construction claims modular low-carbon frames. These unrelated pairs are "
      "the top-scoring negatives for every card method, because a card abstracts away the wording and keeps the topic. "
      "Specific items (numbers, materials, failures) are what separate same-project from same-topic.\n")

    w("## 1. Retrieval of the original for each of the 50 RESUB claims\n")
    w("Each RESUB ranks the other 110 claims. AUC: the 50 true pairs vs all 6,052 other pairs (the 3 Holt pairs excluded from both). "
      f"`hard` = the {len(hard)} true pairs whose raw shingle Jaccard is below 0.30 ({', '.join(a + '>' + b for a, b in hard)}).\n")
    w("Because almost everything saturates, the `z` columns measure the margin on a common scale: a pair's score in standard "
      "deviations above the mean of the 6,052 unrelated pairs (z true min = the weakest true pair; z unrelated max = the strongest impostor).\n")
    w("| method | R@1 | R@5 | MRR | ROC-AUC | hard R@1 | hard MRR | mean true | mean unrelated | unrelated p99 | unrelated max | z true min | z true median | z unrelated max |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m in method_names:
        r = res[m]
        w(f"| {m} | {r['all']['R@1']:.2f} | {r['all']['R@5']:.2f} | {r['all']['MRR']:.3f} | {r['auc']:.4f} | {r['hard']['R@1']:.2f} | "
          f"{r['hard']['MRR']:.3f} | {r['true_mean']:.3f} | {r['neg_mean']:.3f} | {r['neg_p99']:.3f} | {r['neg_max']:.3f} | "
          f"{r['z_min']:.1f} | {r['z_med']:.1f} | {r['z_negmax']:.1f} |")
    w("")
    w("Ranks of the original for the hard pairs, per method:\n")
    w("| pair | baseline Jaccard | " + " | ".join(method_names) + " |")
    w("|---|---|" + "---|" * len(method_names))
    for k, (a, b) in enumerate(hard):
        w(f"| {a}>{b} | {base[ids.index(a), ids.index(b)]:.3f} | " + " | ".join(str(res[m]['hard']['ranks'][k]) for m in method_names) + " |")
    w("")

    w("## 2. Stress test: aggressive LLM rewrites\n")
    w("The cohort's resubmissions mostly keep company/product names and much wording, so the baseline is near-perfect on them. "
      f"To test the actual goal, the model rewrote {len(STRESS_SOURCES)} originals ({STRESS_SOURCES[0]}..{STRESS_SOURCES[-1]}) to share as little wording as possible, "
      "with every name and code replaced (prompt in schema.md). Each rewrite ranks the 111 claims; a hit is its source or the source's own RESUB. "
      "AUC: rewrite-vs-source scores vs the 6,052 unrelated pairs.\n")
    w("| method | R@1 | R@5 | MRR | AUC | mean rewrite-source score | z min | z median | ranks |")
    w("|---|---|---|---|---|---|---|---|---|")
    for m in method_names:
        s = res[m]["stress"]
        w(f"| {m} | {s['R@1']:.2f} | {s['R@5']:.2f} | {s['MRR']:.3f} | {s['auc']:.4f} | {s['true_mean']:.3f} | {res[m]['z_stress_min']:.1f} | {res[m]['z_stress_med']:.1f} | {' '.join(map(str, s['ranks']))} |")
    w("")

    w("## 3. Extraction stability\n")
    w(f"{len(STABILITY_CLAIMS)} claims ({len(stab_proj)} projects: {', '.join(STABILITY_CLAIMS)}) re-extracted from identical text: "
      "`r2` = second run at temperature 0, `r3` = third run at temperature 1. Self-similarity is the project-level score between the re-extracted card "
      "and the main-run card of the same project (1.0 = identical). `self rank 1` = share of re-extracted cards whose nearest main-run card "
      "(among all main-run projects of claims outside its own family, i.e. excluding its resubmission/original and Holt siblings) is their own. For context, `unrelated` is the mean project-level score of 3,000 random unrelated project pairs.\n")
    w("| method | r2 mean | r2 min | r2 self rank 1 | r3 mean | r3 min | r3 self rank 1 | unrelated |")
    w("|---|---|---|---|---|---|---|---|")
    for m in stab:
        s = stab[m]
        w(f"| {m} | {s['r2']['mean']:.3f} | {s['r2']['min']:.3f} | {s['r2']['self_rank1']:.2f} | {s['r3']['mean']:.3f} | {s['r3']['min']:.3f} | "
          f"{s['r3']['self_rank1']:.2f} | {unrel_ref[m]:.3f} |")
    w("\nPer-slot r1 vs r2 (temperature 0) self-similarity:\n")
    w("| slot | " + " | ".join(slot_stab) + " |")
    w("|---|" + "---|" * len(slot_stab))
    for slot in SLOTS:
        w(f"| {slot} | " + " | ".join(f"{slot_stab[m][slot]:.2f}" for m in slot_stab) + " |")
    n_identical = sum(inst[idx(c, p, 'r1')]['card'] == inst[idx(c, p, 'r2')]['card'] for c, p in stab_proj)
    w(f"\nByte-identical cards r1 vs r2: {n_identical} of {len(stab_proj)}.\n")
    vsz = {t: len(set(v for (s, k), v in canon[t].items())) for t in canon}
    nkeys = len(canon[0.85])
    w(f"Canonicalisation vocabulary: {nkeys} distinct normalised items across all slots map to "
      + ", ".join(f"{vsz[t]} at tau={t}" for t in canon) + ".\n")

    w("## 4. Per-slot ablation\n")
    w("MRR over the 50 true pairs / MRR over the hard pairs / AUC, using one slot only or dropping one slot.\n")
    for m in ablation:
        w(f"**{m}**\n")
        w("| slot | only: MRR | only: hard MRR | only: AUC | drop: MRR | drop: hard MRR | drop: AUC |")
        w("|---|---|---|---|---|---|---|")
        for slot in SLOTS:
            o, d = ablation[m][(slot, "only")], ablation[m][(slot, "drop")]
            w(f"| {slot} | {o[0]:.3f} | {o[1]:.3f} | {o[2]:.3f} | {d[0]:.3f} | {d[1]:.3f} | {d[2]:.3f} |")
        w("")

    w("## 5. Holt cluster (C08 / C09 / C10: one project claimed by three connected companies)\n")
    w("Rank of each other Holt claim among the 110 candidates, and score.\n")
    w("| method | " + " | ".join(f"{a}->{b}" for a in holt for b in holt if a != b) + " |")
    w("|---|" + "---|" * 6)
    for m in method_names:
        C = sub(CM[m])
        cells = []
        for a in holt:
            for b in holt:
                if a != b:
                    cells.append(f"{rank_of(C, ids, a, [b])} ({C[ids.index(a), ids.index(b)]:.3f})")
        w(f"| {m} | " + " | ".join(cells) + " |")
    w("")

    w("## 6. Same-agent vs different-agent unrelated pairs\n")
    w("| method | same agent, unrelated (n) | different agent, unrelated (n) | same sector, unrelated |")
    w("|---|---|---|---|")
    for m in method_names:
        r = res[m]
        w(f"| {m} | {r['same_agent']:.4f} ({r['n_same_agent']}) | {r['diff_agent']:.4f} ({r['n_diff_agent']}) | {r['same_sector']:.4f} |")
    w("")

    w(f"## 7. Ten highest-scoring unrelated pairs ({BEST})\n")
    negs = sorted(((Cbest[i, j], ids[i], ids[j]) for (i, j), k in zip(iu, pair_kind) if k == "neg"), reverse=True)[:10]
    w("| a | b | score | sector a / b | same agent | shared or near items (best project pair) |")
    w("|---|---|---|---|---|---|")
    for s, a, b in negs:
        w(f"| {a} | {b} | {s:.3f} | {sector_of[a] or '-'} / {sector_of[b] or '-'} | {'yes' if agent_of[a] == agent_of[b] else 'no'} | {shared_summary(a, b)} |")
    w("")

    w(f"## 8. Worst-ranked true pairs ({BEST})\n")
    def margin(a, b):
        row = Cbest[ids.index(a)].copy()
        row[ids.index(a)] = -1
        t = row[ids.index(b)]
        row[ids.index(b)] = -1
        return t - row.max()
    worst = sorted(zip(res[BEST]["all"]["ranks"], true_pairs), key=lambda rp: (-rp[0], margin(*rp[1])))[:6]
    w("Sorted by rank, then by margin over the best impostor (smallest first).\n")
    w("| resub > original | rank | score | best impostor (score) | revision type | baseline Jaccard | shared or near items |")
    w("|---|---|---|---|---|---|---|")
    for rk, (a, b) in worst:
        ia = ids.index(a)
        row = Cbest[ia].copy()
        row[ia] = -1
        row[ids.index(b)] = -1
        imp = ids[int(row.argmax())]
        w(f"| {a}>{b} | {rk} | {Cbest[ia, ids.index(b)]:.3f} | {imp} ({row.max():.3f}) | {spec[a]['revision']['type']} | "
          f"{base[ia, ids.index(b)]:.3f} | {shared_summary(a, b)} |")
    w("")

    w("## 9. Example diffs\n")
    a, b = "N059", "N009"
    i, j = best_proj_pair(a, b)
    w(f"### True pair {a} (RESUB, rearticulation) vs {b} (original): score {Cbest[ids.index(a), ids.index(b)]:.3f}, "
      f"baseline {base[ids.index(a), ids.index(b)]:.3f}\n")
    w(diff(i, j) + "\n")
    # same-sector unrelated: highest-scoring same-sector negative pair
    ss = sorted(((Cbest[i_, j_], ids[i_], ids[j_]) for (i_, j_), k in zip(iu, pair_kind)
                 if k == "neg" and sector_of[ids[i_]] and sector_of[ids[i_]] == sector_of[ids[j_]]), reverse=True)
    s, a, b = ss[len(ss) // 2]
    i, j = best_proj_pair(a, b)
    w(f"### Unrelated same-sector pair {a} vs {b} ({sector_of[a]}; the median same-sector unrelated pair): score {s:.3f}, "
      f"baseline {base[ids.index(a), ids.index(b)]:.3f}\n")
    w(diff(i, j) + "\n")

    # ---- cost
    chat = defaultdict(lambda: Counter())
    for f in CACHE.glob("*.json"):
        rec = json.loads(f.read_text())
        u = rec.get("usage") or {}
        c = chat[rec["kind"]]
        c["calls"] += 1
        c["prompt"] += u.get("prompt_tokens", 0)
        c["completion"] += u.get("completion_tokens", 0)
        c["reasoning"] += (u.get("completion_tokens_details") or {}).get("reasoning_tokens", 0) or 0
        c["retries"] += rec.get("attempt", 1) - 1
    ec = _emb_load()
    w("## 10. Cost\n")
    w("Successful chat calls stored in the cache (a retry after an unparseable or invalid reply is one more call):\n")
    w("| kind | calls | extra attempts | prompt tokens | completion tokens (of which reasoning) |")
    w("|---|---|---|---|---|")
    tot = Counter()
    for k, c in sorted(chat.items()):
        w(f"| {k} | {c['calls']} | {c['retries']} | {c['prompt']:,} | {c['completion']:,} ({c['reasoning']:,}) |")
        tot.update(c)
    w(f"| **total** | {tot['calls']} | {tot['retries']} | {tot['prompt']:,} | {tot['completion']:,} ({tot['reasoning']:,}) |")
    ulog = CACHE / "usage_log.jsonl"
    if ulog.exists():
        recs = [json.loads(x) for x in ulog.read_text().splitlines() if x.strip()]
        lt = Counter()
        for r_ in recs:
            u = r_.get("usage") or {}
            lt["calls"] += 1
            lt["prompt"] += u.get("prompt_tokens", 0)
            lt["completion"] += u.get("completion_tokens", 0)
        fails = [r_ for r_ in recs if r_.get("finish") != "stop"]
        fc = sum((r_.get("usage") or {}).get("completion_tokens", 0) for r_ in fails)
        fp = sum((r_.get("usage") or {}).get("prompt_tokens", 0) for r_ in fails)
        w(f"\nFailed calls (reply truncated at max_tokens by the model's hidden reasoning, so unparseable) are not in the cache. "
          f"The usage log (added after the first run) records {len(fails)} of them: {fp:,} prompt + {fc:,} completion tokens. "
          "Before the log existed, a first run with max_tokens=8000 also lost between 8 and 29 calls (1 in a smoke test, and 7 to 28 "
          "on long rewrites), at most 8,000 completion tokens each. "
          f"**Total: about {tot['calls'] + len(fails) + 20} chat calls (range {tot['calls'] + len(fails) + 8}-{tot['calls'] + len(fails) + 29}), "
          f"about {(tot['prompt'] + fp) / 1e6:.2f}M prompt + {(tot['completion'] + fc) / 1e6:.2f}M (+ at most 0.23M unlogged) completion tokens.**")
    w(f"\nEmbedding requests: {ec['calls']} batched calls, {ec['tokens']:,} tokens, {len(ec['vectors']):,} distinct strings.\n")
    w(f"This run: {STATS['fresh_calls']} fresh chat calls, {STATS['failed_attempts']} failed attempts, "
      f"{sum(v for k, v in STATS.items() if k.startswith('cached_'))} served from cache; {time.time() - t_start:.0f}s.\n")
    (HERE / "results.md").write_text("\n".join(L))
    print("\n".join(L[:40]))
    print("stats", dict(STATS))


if __name__ == "__main__":
    main()
