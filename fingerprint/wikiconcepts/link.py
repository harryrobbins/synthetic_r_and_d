# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Phases 2-3 of the Wikipedia concept-linking prototype: find mentions, then disambiguate.

    uv run fingerprint/wikiconcepts/link.py [--aliases ~/data/wikipedia/20261101/aliases.sqlite]

Reads   data/aif_cohort/claims.jsonl (tool-visible export: project text and sector only; no ids, agents or
        `supersedes` reach the linker) and the long-form packs named by each record's `source_pack`
        (C01-C11 and the 60 L packs), plus the alias SQLite built by build_aliases.py.
Writes  concepts.jsonl            one line per AIF project (171 claims): mentions with candidates and the choice
        concepts_longform.jsonl   one line per long-form pack (71 packs), same format
        label_sample.csv          200 mentions for hand labelling (100 unambiguous, 100 ambiguous; label empty).
                                  Written only if absent: once labelling has started the file is frozen.
        cache/embeddings.sqlite   SHA-1(model + text) -> vector, plus API usage per batch (gitignored)

Mention finding (Phase 2). Instead of an Aho-Corasick automaton the text is cut into token n-grams (1-8 tokens,
never across punctuation that ends a phrase) and every distinct n-gram is looked up in the indexed alias table.
At each token position the longest n-gram with a surviving candidate wins and the scan resumes after it, so
matches never overlap. Candidate filters at match time:
  - case: the alias's original casing must be compatible with the text (the first letter is free; the title may
    not have an upper-case letter where the text has lower case, and an all-caps text token must match an all-caps
    alias token). This separates "SAP" from "sap" and "The Work" from "the work".
  - common words: a single-token surface (or its plural) in the wordfreq top-20k list is kept only when the text capitalises it
    mid-sentence (not sentence-initial, not in a title-case heading) and it is outside the top 5,000.
  - function words: a multi-token surface that starts or ends with a function word ("more than", "the
    literature") is dropped when its other tokens are all common words or numbers ("in situ" survives).
  - numbers: a surface starting or ending with a bare number is dropped unless it holds an acronym ("ISO 9001").
  - month and weekday abbreviations ("Jun", "Sep") are dropped.
  - codes: a surface glued to an identifier ("LDS-398") is dropped.
  - common phrases: a multi-token surface made only of common words is kept only if it matches an article
    title, not just a redirect ("real-time" -> Real time (media) is dropped; "machine learning" stays).
  - one capitalised word inside a longer capitalised name that Wikipedia does not know ("Project Stratus").
  - a slash-glued piece of a unit or ratio ("mm2" in "N/mm2").
  - candidates whose title qualifier names a non-concept type: journals, data pages, works, games, companies
    ("Datasheet (Warhammer 40,000)", "Acetic acid (data page)").
  - a mention whose single remaining candidate is reachable only by stripping a "(qualifier)" is dropped
    ("tooling" -> Tooling (bookbinding)).
  - person/work/place targets: candidates whose short description marks them as a person, a creative work, a
    sports club, a given name/surname or a populated place are dropped (see NONCONCEPT). Our companies, people
    and places are fictional, so these links are almost always spurious.
  - at most MAX_CANDS candidates per mention, the longest articles kept.

Disambiguation (Phase 3): the paragraph is embedded once and each candidate as "title: short description";
score = cosine + LAMBDA * ln(page_len) + BETA * primary, where primary means the surface (or its US spelling) is
the article's title or a redirect to it. The top candidate is kept if it beats the runner-up by MARGIN, else the
mention is unresolved. If no candidate is primary and the best cosine is below TAU, or a single candidate's cosine
is below TAU_SINGLE, the mention is "nil" (no candidate is meant). Then a corpus pass drops concepts linked in
claims of SECTOR_SPREAD or more sectors as generic vocabulary. Parameters were tuned on the 200-mention dev set
(eval_labels.py). run.py and eval_labels.py re-choose from the stored cosines without API calls. The optional LLM
step is not built.

Candidates come from titles, titles with a "(qualifier)" removed, redirects, US-spelling variants of the text, and
(source 4) the outgoing links of the surface's disambiguation page (build_aliases.py).
"""
import argparse
import csv
import hashlib
import json
import math
import os
import random
import re
import sqlite3
import sys
import unicodedata
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data" / "aif_cohort"
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]
MODEL = "openai/text-embedding-3-small"
MAX_N = 8
MAX_CANDS = 25
# Choice parameters, tuned on the 200-mention dev set (labels/; see eval_labels.py --grid). The grid is flat near
# the optimum (differences of 1-2 mentions), so these are the middle of the good region, not a sharp optimum.
LAMBDA = 0.01       # weight of ln(page_len), a crude popularity prior
MARGIN = 0.02       # top candidate must beat the runner-up by this much, else "unresolved"
BETA = 0.1          # bonus for a primary-topic candidate (exact title or redirect match)
TAU = 0.3           # no primary candidate and best cosine below TAU -> "nil" (none of the candidates is meant)
TAU_SINGLE = 0.12   # a single candidate whose cosine with the paragraph is below this -> "nil"
SECTOR_SPREAD = 5   # a concept linked in claims of this many sectors or more is generic vocabulary -> dropped
MAX_CHARS = 6000
TOKEN_BUDGET = 5_000_000  # stop before sending more than this (estimated) to the embeddings endpoint in one run
TOKEN = re.compile(r"\w+")
# function words: a multi-token surface may not start or end with one ("more than", "was to", "the literature")
STOP = frozenset("""a an the and or but nor if then than that this these those there here which who whom whose what
when where while why how of in on at to for from by with without within into onto over under about above below
between across through during before after since until up down out off as per via vs is are was were be been being
am has have had having do does did done can could may might must shall should will would not no yes all any each
every some such both either neither more most less least much many few very so too also only just our we us their
they them its it he she his her my your you one two three four five six seven eight nine ten first second third
new same other another""".split())
VERY_COMMON = 5000  # "the Company", "Phase", "Project": capitalised but not names
CALENDAR = frozenset("jan feb mar apr jun jul aug sep sept oct nov dec mon tue tues wed thu thur fri sat sun".split())
CODE_NEXT = re.compile(r"^[-_/]?[A-Za-z]*\d")
SEP_OK = re.compile(r"[ \t]{1,2}|[-‐‑'’./+]|[ \t]?[–&][ \t]?")
NONCONCEPT = re.compile(
    r"\((born|died|c\. |fl\. )|\b\d{3,4}\s?[–-]\s?\d{2,4}\)|"
    # people
    r"\b(footballer|cricketer|politician|actor|actress|singer|rapper|musician|songwriter|composer|"
    r"(American|British|English|Scottish|Welsh|Irish|Canadian|Australian|German|French|Indian) "
    r"(writer|author|businessman|businesswoman|journalist|engineer|scientist|athlete|artist)|"
    r"fictional character|character in|"
    # names
    r"given name|surname|family name|unisex name|masculine name|feminine name|"
    # creative works and media
    r"\d{4} (\w+ ){0,3}(film|song|single|album|novel|book|video game|play|musical|opera|EP)|"
    r"(studio|live|compilation|debut) album|song by|single by|album by|EP by|novel by|"
    r"(television|TV|web|anime|manga|comic|radio) (series|programme|program|show|sitcom|drama|film)|"
    r"(rock|pop|metal|punk|indie|jazz|folk|hip hop|boy|girl|music) (band|group|duo)|^band\b|band (from|formed)|"
    r"(American|British|English|Scottish|Welsh|Irish|Canadian|Australian|German|French|Swedish|Norwegian|Finnish|"
    r"Danish|Dutch|Japanese|Korean) (\w+ ){0,2}(band|duo|group|rapper|DJ)|(English|language) word|"
    r"musical (group|duo|trio|project)|record label|radio station|"
    r"magazine|newspaper|racehorse|"
    # places and clubs
    r"village|hamlet|civil parish|suburb of|municipality|commune in|county in|neighbo(u)?rhood|"
    r"census-designated|unincorporated community|(city|town) in|electoral ward|"
    r"football club|cricket club|rugby (union|league) (club|team)|postcode (area|district)|postal district|"
    r"(card|board|video|tabletop|role-playing) game)\b", re.I)
# a "(qualifier)" naming a type that is never a technical concept: journals, data pages, works, games, companies
TYPE_QUALIFIER = re.compile(
    r"\((\S+ ){0,3}(journal|magazine|newspaper|periodical|data page|book|novel|novella|poem|play|film|album|EP|"
    r"song|single|band|musician|rapper|card game|board game|video game|game|TV series|series|comics?|character|"
    r"Warhammer 40,000|company|brand|horse|ship|missile|missile family|opera|musical|software company)\)$", re.I)
# UK -> US spelling variants, looked up alongside the text's own spelling ("electrolyser" -> "electrolyzer")
VARIANTS = [("isations", "izations"), ("isation", "ization"), ("ising", "izing"), ("ised", "ized"), ("isers", "izers"),
            ("iser", "izer"), ("ises", "izes"), ("ise", "ize"), ("ysers", "yzers"), ("yser", "yzer"), ("ysing", "yzing"),
            ("ysed", "yzed"), ("yses", "yzes"), ("yse", "yze"), ("ours", "ors"), ("our", "or"), ("tres", "ters"),
            ("tre", "ter"), ("ogues", "ogs"), ("ogue", "og"), ("elling", "eling"), ("elled", "eled"), ("ellers", "elers"),
            ("eller", "eler")]


def us_variant(norm):
    out, changed = [], False
    for t in norm.split(" "):
        u = t
        if len(t) >= 5 and not t.isdigit():
            for a, b in VARIANTS:
                if t.endswith(a) and len(t) - len(a) >= 3:
                    u = t[:-len(a)] + b
                    break
            for a, b in (("aemo", "emo"), ("oestr", "estr"), ("aesth", "esth"), ("sulph", "sulf")):
                u = u.replace(a, b)
        changed |= u != t
        out.append(u)
    return " ".join(out) if changed else None


# ------------------------------------------------------------------ text loading
def load_records():
    return [json.loads(line) for line in (DATA / "claims.jsonl").open(encoding="utf-8")]


def documents(recs):
    """AIF documents (one per project, a paragraph per field) and pack documents (one per pack)."""
    aif, packs = [], []
    for r in recs:
        for pi, p in enumerate(r["projects"]):
            paras = [(f, norm_text(str(p.get(f) or ""))) for f in FIELDS]
            aif.append({"claim_id": r["claim_id"], "source": "aif", "project": pi, "paras": paras})
        sp = r.get("source_pack")
        if sp and (ROOT / sp).exists():
            text = norm_text((ROOT / sp).read_text(encoding="utf-8"))
            blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
            packs.append({"claim_id": r["claim_id"], "source": "pack", "project": None,
                          "paras": [("pack", b) for b in blocks]})
    return aif, packs


def norm_text(s):
    return unicodedata.normalize("NFKC", s)


# ------------------------------------------------------------------ tokenising and n-grams
def tokens_of(text):
    """[(start, end, token)] plus, for each gap, whether an n-gram may run across it."""
    toks = [(m.start(), m.end(), m.group()) for m in TOKEN.finditer(text)]
    joins = [bool(SEP_OK.fullmatch(text[toks[k][1]:toks[k + 1][0]])) for k in range(len(toks) - 1)]
    return toks, joins


def ngrams(toks, joins):
    for i in range(len(toks)):
        for n in range(1, MAX_N + 1):
            if i + n > len(toks) or (n > 1 and not joins[i + n - 2]):
                break
            yield i, n, " ".join(t[2].lower() for t in toks[i:i + n])


def sentence_initial(text, start):
    prev = text[:start].rstrip(" \t*_\"'“‘([")
    if not prev or prev[-1] in ".!?:\n|#>•;":
        return True
    return bool(re.search(r"(^|\n)\s*(\d+[.)]|[-*•])$", prev))


def titlecase_line(text, start):
    a = text.rfind("\n", 0, start) + 1
    b = text.find("\n", start)
    line = text[a:b if b >= 0 else len(text)]
    words = [w for w in re.findall(r"[A-Za-z]{4,}", line)]
    caps = sum(w[0].isupper() for w in words)
    return line.lstrip().startswith("#") or (len(words) >= 2 and caps / len(words) >= 0.6)


def case_ok(text_toks, orig_toks):
    if len(text_toks) != len(orig_toks):
        return True
    for k, (t, o) in enumerate(zip(text_toks, orig_toks)):
        if len(t) >= 2 and t.isupper() and not o.isupper():
            return False  # an acronym in the text must match an acronym
        if len(t) != len(o):
            continue
        for j, (a, b) in enumerate(zip(t, o)):
            if k == 0 and j == 0:
                continue
            if a != b and b.isupper() and a.islower():
                return False
    return True


# ------------------------------------------------------------------ alias lookups
class Lexicon:
    def __init__(self, path):
        self.db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        self.common = dict(self.db.execute("SELECT word, rank FROM common_word"))
        self.alias = {}
        self.art = {}

    def load(self, norms):
        todo = sorted(set(norms) - self.alias.keys())
        for i in range(0, len(todo), 900):
            chunk = todo[i:i + 900]
            for n in chunk:
                self.alias[n] = []
            q = f"SELECT norm, orig, page_id, source FROM alias WHERE norm IN ({','.join('?' * len(chunk))})"
            for norm, orig, pid, src in self.db.execute(q, chunk):
                self.alias[norm].append((orig, pid, src))
        for k in self.alias:
            self.alias[k].sort()
        ids = sorted({pid for n in todo for _, pid, _ in self.alias[n]} - self.art.keys())
        for i in range(0, len(ids), 900):
            chunk = ids[i:i + 900]
            q = f"SELECT page_id, title, short_desc, page_len FROM article WHERE page_id IN ({','.join('?' * len(chunk))})"
            for pid, title, sd, ln in self.db.execute(q, chunk):
                self.art[pid] = (title, sd if sd and sd.strip().lower() != "none" else None, ln)


def cand_text(art):
    title, sd, _ = art
    return f"{title}: {sd}" if sd else title


def scan(doc, lex, stats):
    """Longest-match-wins, non-overlapping mentions with filtered candidate lists."""
    out = []
    for k, (field, text) in enumerate(doc["paras"]):
        toks, joins = tokens_of(text)
        i = 0
        while i < len(toks):
            hit = None
            for n in range(min(MAX_N, len(toks) - i), 0, -1):
                if n > 1 and not all(joins[i:i + n - 1]):
                    continue
                norm = " ".join(t[2].lower() for t in toks[i:i + n])
                rows = list(lex.alias.get(norm) or [])
                var = us_variant(norm)
                vrows = [r for r in (lex.alias.get(var) or []) if r not in rows] if var else []
                if not rows and not vrows:
                    continue
                if vrows:
                    stats["variant_spelling_lookups_hit"] += 1
                    rows += vrows
                s, e = toks[i][0], toks[i + n - 1][1]
                text_toks = [t[2] for t in toks[i:i + n]]
                low = norm.split(" ")
                if CODE_NEXT.match(text[e:e + 4]) and (text[e:e + 1] in "-_/" or text_toks[-1].isupper()):
                    stats["drop_code_like"] += 1  # "LDS-398", "HPC-DR-01": an identifier, not a concept
                    continue
                if (s >= 2 and text[s - 1] == "/" and text[s - 2].isalnum()) or (
                        text[e:e + 1] == "/" and text[e + 1:e + 2].isalnum()):
                    stats["drop_slash_compound"] += 1  # a piece of a unit or ratio: "N/mm2", "kNm/deg"
                    continue
                if n == 1 and norm in CALENDAR:
                    stats["drop_calendar_abbreviation"] += 1
                    continue
                if n > 1 and (low[0] in STOP or low[-1] in STOP) and all(
                        t in STOP or t in lex.common or t.isdigit() for t in low):
                    stats["drop_function_word_edge"] += 1
                    continue
                if (low[0].isdigit() or low[-1].isdigit()) and not any(len(t) >= 2 and t.isupper() for t in text_toks):
                    stats["drop_number_edge"] += 1
                    continue
                base = norm if norm in lex.common else norm[:-1] if norm.endswith("s") and norm[:-1] in lex.common \
                    else norm[:-2] if norm.endswith("es") and norm[:-2] in lex.common else None
                if n == 1 and base:  # plurals of common words count as common ("thresholds")
                    proper = (lex.common[base] >= VERY_COMMON and text_toks[0][0].isupper()
                              and not sentence_initial(text, s) and not titlecase_line(text, s))
                    if not proper:
                        stats["drop_common_word"] += 1
                        continue
                if n == 1 and text_toks[0][:1].isupper() and text_toks[0][1:].islower() and \
                        not sentence_initial(text, s) and not titlecase_line(text, s) and (
                        (i > 0 and joins[i - 1] and toks[i - 1][2][:1].isupper() and not sentence_initial(text, toks[i - 1][0]))
                        or (i + 1 < len(toks) and joins[i] and toks[i + 1][2][:1].isupper())):
                    stats["drop_part_of_name"] += 1  # one word of a longer capitalised name: "Project Stratus"
                    continue
                okrows = [(pid, src) for orig, pid, src in rows if case_ok(text_toks, orig.split(" "))]
                if not okrows:
                    stats["drop_case"] += 1
                    continue
                if n > 1 and all(t in lex.common for t in low) and not any(src == 1 for _, src in okrows):
                    stats["drop_common_phrase_redirect_only"] += 1  # "real-time" -> Real time (media)
                    continue
                src_of = {}
                for pid, src in okrows:
                    src_of[pid] = min(src_of.get(pid, 9), src)
                ok = sorted(src_of)
                kept = [p for p in ok if not (lex.art[p][1] and NONCONCEPT.search(lex.art[p][1]))]
                stats["drop_nonconcept_candidates"] += len(ok) - len(kept)
                k2 = [p for p in kept if not TYPE_QUALIFIER.search(lex.art[p][0])]
                stats["drop_type_qualifier_candidates"] += len(kept) - len(k2)  # Datasheet (Warhammer 40,000)
                kept = k2
                if not kept:
                    stats["drop_nonconcept_mention"] += 1
                    continue
                if len(kept) == 1 and src_of[kept[0]] in (2, 4):
                    stats["drop_single_qualifier_only"] += 1  # "tooling" -> Tooling (bookbinding)
                    continue
                if len(kept) > MAX_CANDS:
                    stats["truncated_candidate_lists"] += 1
                    kept = sorted(kept, key=lambda p: (src_of[p] not in (1, 3), -lex.art[p][2], p))[:MAX_CANDS]
                hit = (n, {"field": field, "para": k, "span": [s, e], "surface": text[s:e], "cand_ids": kept,
                           "primary": [int(src_of[p] in (1, 3)) for p in kept]})
                break
            if hit:
                out.append(hit[1])
                i += hit[0]
            else:
                i += 1
    return out


# ------------------------------------------------------------------ embeddings (cached by SHA-1 of model + text)
def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$", line)
            if m and m.group(1) not in os.environ:
                os.environ[m.group(1)] = m.group(2).strip().strip('"').strip("'")


class EmbedCache:
    def __init__(self, path):
        path.parent.mkdir(exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.executescript("""CREATE TABLE IF NOT EXISTS vec(key TEXT PRIMARY KEY, v BLOB);
            CREATE TABLE IF NOT EXISTS usage(batch INTEGER PRIMARY KEY AUTOINCREMENT, n INT, tokens INT);""")
        self.api_calls = 0
        self.tokens_this_run = 0

    @staticmethod
    def key(t):
        return hashlib.sha1((MODEL + "\0" + t).encode()).hexdigest()

    def get(self, texts):
        texts = [t[:MAX_CHARS] for t in texts]
        have = {}
        uniq = sorted(set(texts))
        for i in range(0, len(uniq), 900):
            ks = [self.key(t) for t in uniq[i:i + 900]]
            for k, v in self.db.execute(f"SELECT key, v FROM vec WHERE key IN ({','.join('?' * len(ks))})", ks):
                have[k] = np.frombuffer(v, dtype=np.float32)
        todo = [t for t in uniq if self.key(t) not in have]
        if todo:
            est = sum(len(t) for t in todo) / 4
            print(f"embedding {len(todo)} new texts, ~{est:,.0f} tokens (estimate)", file=sys.stderr)
            if est > TOKEN_BUDGET:
                sys.exit(f"refusing: ~{est:,.0f} tokens exceeds the {TOKEN_BUDGET:,} budget")
            load_env()
            base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
            for i in range(0, len(todo), 256):
                batch = todo[i:i + 256]
                req = urllib.request.Request(base + "/v1/embeddings", data=json.dumps(
                    {"model": MODEL, "input": batch}).encode(), headers={
                    "Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"],
                    "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=300) as r:
                    resp = json.load(r)
                self.api_calls += 1
                data = sorted(resp["data"], key=lambda d: d["index"])
                tok = (resp.get("usage") or {}).get("prompt_tokens") or 0
                self.tokens_this_run += tok
                self.db.executemany("INSERT OR REPLACE INTO vec VALUES (?,?)", [
                    (self.key(t), np.asarray(d["embedding"], dtype=np.float32).tobytes()) for t, d in zip(batch, data)])
                self.db.execute("INSERT INTO usage(n, tokens) VALUES (?,?)", (len(batch), tok))
                self.db.commit()
                for t, d in zip(batch, data):
                    have[self.key(t)] = np.asarray(d["embedding"], dtype=np.float32)
        return np.stack([have[self.key(t)] for t in texts])

    def usage(self):
        return self.db.execute("SELECT count(*), coalesce(sum(n),0), coalesce(sum(tokens),0) FROM usage").fetchone()


# ------------------------------------------------------------------ choice (shared with run.py)
def choose(cands, lam=LAMBDA, margin=MARGIN, beta=BETA, tau=TAU, tau1=TAU_SINGLE):
    """cands: [[page_id, title, page_len, cos, primary]]; primary = 1 if the surface (or its US spelling) is the
    article's own title or a redirect to it. score = cos + lam * ln(page_len) + beta * primary.
    Returns (page_id or None, score, how) with how in unambiguous / embedding / unresolved / nil."""
    if len(cands) == 1:
        if cands[0][3] is not None and cands[0][3] < tau1:
            return None, cands[0][3], "nil"
        return cands[0][0], 1.0, "unambiguous"
    sc = sorted(((c[3] + lam * math.log(max(c[2], 1)) + beta * c[4], c[0], c[3]) for c in cands),
                key=lambda x: (-x[0], x[1]))
    if not any(c[4] for c in cands) and sc[0][2] < tau:
        return None, round(sc[0][0], 6), "nil"
    if sc[0][0] - sc[1][0] >= margin:
        return sc[0][1], round(sc[0][0], 6), "embedding"
    return None, round(sc[0][0], 6), "unresolved"


def context_of(paras, k):
    """The paragraph, widened with its neighbours when it is short (pack headings, one-line bullets)."""
    text = paras[k][1]
    if len(text) < 300:
        lo, hi = max(0, k - 1), min(len(paras), k + 2)
        text = "\n\n".join(p[1] for p in paras[lo:hi])
    return text


def link(docs, lex, cache, stats):
    found = [scan(d, lex, stats) for d in docs]
    texts = []
    for d, ms in zip(docs, found):
        for m in ms:  # every mention: single candidates are checked against TAU_SINGLE
            texts.append(context_of(d["paras"], m["para"]))
            texts.extend(cand_text(lex.art[p]) for p in m["cand_ids"])
    vecs = cache.get(texts) if texts else None
    vi = 0
    out = []
    for d, ms in zip(docs, found):
        recs = []
        for m in ms:
            ids = m["cand_ids"]
            ctx = vecs[vi]
            cv = vecs[vi + 1:vi + 1 + len(ids)]
            vi += 1 + len(ids)
            cos = cv @ ctx / (np.linalg.norm(cv, axis=1) * np.linalg.norm(ctx))
            cands = [[p, lex.art[p][0], lex.art[p][2], round(float(c), 6), pr]
                     for p, c, pr in zip(ids, cos, m["primary"])]
            pid, score, how = choose(cands)
            recs.append({"field": m["field"], "para": m["para"], "span": m["span"], "surface": m["surface"],
                         "page_id": pid, "title": lex.art[pid][0] if pid else None, "score": score, "how": how,
                         "cands": cands})
        out.append({"claim_id": d["claim_id"], "source": d["source"], "project": d["project"], "mentions": recs})
    return out


def mark_generic(outs, sector, stats):
    """Corpus-level generality: a concept linked in claims of SECTOR_SPREAD or more different sectors is everyday
    vocabulary of R&D writing ("bespoke", "workflow", "calibration"), not a technical concept of the claim.
    Its mentions become how = "generic" (page_id kept in `generic`, not used for the fingerprint)."""
    spread = defaultdict(set)
    for o in outs:
        for m in o["mentions"]:
            if m["page_id"] is not None:
                spread[m["page_id"]].add(sector[o["claim_id"]])
    gen = {p for p, s in spread.items() if len(s) >= SECTOR_SPREAD}
    for o in outs:
        for m in o["mentions"]:
            if m["page_id"] in gen:
                stats["generic_mentions"] += 1
                m["generic"] = m["page_id"]
                m["page_id"], m["title"], m["how"] = None, None, "generic"
    stats["generic_concepts"] = len(gen)


# ------------------------------------------------------------------ label sample
def label_sample(out, docs, recs, lex, path, seed=20261130, exclude_surfaces=frozenset()):
    sector = {r["claim_id"]: r.get("sector") or "(cohort 1)" for r in recs}
    core = [(o, d) for o, d in zip(out, docs) if re.fullmatch(r"[CN]\d+", o["claim_id"])]
    pools = {"unambiguous": defaultdict(list), "ambiguous": defaultdict(list)}
    for o, d in core:
        for m in o["mentions"]:
            kind = "unambiguous" if m["how"] == "unambiguous" else "ambiguous" if m["how"] == "embedding" else None
            if kind and m["surface"].lower() not in exclude_surfaces:
                pools[kind][sector[o["claim_id"]]].append((o, d, m))
    rng = random.Random(seed)
    rows = []
    for kind, by in pools.items():
        secs = sorted(by)
        for s in secs:
            rng.shuffle(by[s])
        picked, r = [], 0
        while len(picked) < 100 and any(by[s] for s in secs):
            s = secs[r % len(secs)]
            if by[s]:
                picked.append(by[s].pop())
            r += 1
        for o, d, m in picked:
            text = d["paras"][m["para"]][1]
            s, e = m["span"]
            snip = (text[max(0, s - 140):s] + "[[" + text[s:e] + "]]" + text[e:e + 140]).replace("\n", " ")
            art = lex.art[m["page_id"]]
            ranked = sorted(m["cands"], key=lambda c: -(c[3] or 0) - LAMBDA * math.log(max(c[2], 1)) - BETA * c[4])
            ru = next((c for c in ranked if c[0] != m["page_id"]), None)
            rows.append({"sample": kind, "claim_id": o["claim_id"], "sector": sector[o["claim_id"]],
                         "field": m["field"], "surface": m["surface"], "context": snip,
                         "chosen_page_id": m["page_id"], "chosen_title": art[0], "chosen_short_desc": art[1] or "",
                         "runner_up_title": ru[1] if ru else "",
                         "runner_up_short_desc": (lex.art[ru[0]][1] or "") if ru else "",
                         "n_candidates": len(m["cands"]), "score": m["score"], "label": ""})
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def write_jsonl(path, out):
    with open(path, "w", encoding="utf-8") as fh:
        for o in out:
            fh.write(json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aliases", default=str(Path.home() / "data/wikipedia/20261101/aliases.sqlite"))
    ap.add_argument("--draw-sample-2", action="store_true",
                    help="write label_sample_2.csv (fresh 200, surfaces of the first sample excluded) if absent")
    args = ap.parse_args()
    recs = load_records()
    aif, packs = documents(recs)
    lex = Lexicon(Path(args.aliases).expanduser())
    norms = set()
    for d in aif + packs:
        for _, text in d["paras"]:
            norms.update(n for _, _, n in ngrams(*tokens_of(text)))
    norms |= {v for v in map(us_variant, sorted(norms)) if v}
    lex.load(norms)
    print(f"{len(norms):,} distinct n-grams looked up, {sum(1 for v in lex.alias.values() if v):,} hit the alias table",
          file=sys.stderr)
    cache = EmbedCache(HERE / "cache" / "embeddings.sqlite")
    stats = {"aif": Counter(), "pack": Counter()}
    out_aif = link(aif, lex, cache, stats["aif"])
    out_pack = link(packs, lex, cache, stats["pack"])
    sector = {r["claim_id"]: r.get("sector") or "(cohort 1)" for r in recs}
    mark_generic(out_aif + out_pack, sector, stats["aif"])
    write_jsonl(HERE / "concepts.jsonl", out_aif)
    write_jsonl(HERE / "concepts_longform.jsonl", out_pack)
    # label_sample.csv is frozen once written (it is being hand-labelled); never overwrite it
    n = 0 if (HERE / "label_sample.csv").exists() else label_sample(out_aif, aif, recs, lex, HERE / "label_sample.csv")
    p2 = HERE / "label_sample_2.csv"
    if args.draw_sample_2 and not p2.exists():
        first = {r["surface"].lower() for r in csv.DictReader((HERE / "label_sample.csv").open(encoding="utf-8"))}
        n += label_sample(out_aif, aif, recs, lex, p2, seed=20261201, exclude_surfaces=frozenset(first))
    batches, texts, tokens = cache.usage()
    summary = {"api_calls_this_run": cache.api_calls, "tokens_this_run": cache.tokens_this_run,
               "cache_batches_total": batches, "cache_texts_embedded_total": texts, "cache_tokens_total": tokens,
               "filter_stats": {k: dict(sorted(v.items())) for k, v in stats.items()}, "label_rows": n}
    # small, deterministic summary for results.md (no per-run counters)
    (HERE / "cache" / "link_stats.json").write_text(json.dumps(
        {"filter_stats": summary["filter_stats"], "cache_tokens_total": tokens, "cache_texts_embedded_total": texts},
        indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
