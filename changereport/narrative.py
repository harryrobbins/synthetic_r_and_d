"""Layer 3: statement-level diff of the five AIF answers of one aligned project pair.

1. Each answer is split into sentences (numbered lines or prose).
2. Deterministic pre-filter: sentences identical after whitespace/quote normalisation are `unchanged`;
   sentences with exactly the same words in a different order or punctuation are `reworded`. Neither reaches the LLM.
3. The remaining sentences of all five answers go to the LLM in ONE call per project pair. It aligns them,
   labels each change and quotes the changed words verbatim.
4. Every quote is checked by string match against the source answer. A quote that fails is repaired to the
   closest cited sentence (if close enough) or the item is dropped; sentences the LLM left uncovered become
   rule-based items quoting the whole sentence. So every reported change carries text that exists in the claim.
"""
import json
import re
from collections import Counter
from difflib import SequenceMatcher

from figures import FIELD_LABEL, TEXT_FIELDS

LABELS = ["unchanged", "reworded", "strengthened", "weakened", "added", "removed", "contradicted"]
TAGS = ["new_fact", "eligibility_vocabulary", "uncertainty_reframed", "removed_commercial_or_routine",
        "boundary_tightened", "scope_broadened", "specificity_reduced", "routine_work",
        "contradiction_date", "contradiction_baseline", "contradiction_headcount", "contradiction_measurement",
        "contradiction_other"]
CATS = ["staffing_costs", "externally_provided_workers", "contracted_out_rd", "consumables", "software",
        "cloud_computing", "other_costs"]
PROMPT_VERSION = "v3"
CHUNK = 28  # max sentences (old + new) per LLM call

SYSTEM = """You compare two versions of one project description from a UK R&D tax relief claim: the ORIGINAL claim and an AMENDED claim filed later for the same company and period. A tax specialist will use your output to see exactly what the text now says differently.

You receive, for each of the five answers, only the sentences that are NOT identical between the versions: OLD sentences (O1, O2, ...) that do not appear unchanged in the amended text, and NEW sentences (N1, N2, ...) that do not appear unchanged in the original. Identical sentences have been removed.

Split the text into atomic factual statements, align OLD with NEW, and return one item per change. Every O and N id must be covered by at least one item. Group sentences only when they express the same statement.

Labels:
- reworded: same meaning, different words (style, order, synonyms). Use this generously when no fact, claim or scope changed.
- strengthened: the NEW statement claims more: more specific evidence, a stronger or broader technical claim, more certainty, more work, more people or time, or more R&D framing.
- weakened: the NEW statement claims less, is vaguer, or narrows the scope.
- added: a NEW statement with no counterpart in OLD (old ids empty).
- removed: an OLD statement with no counterpart in NEW (new ids empty).
- contradicted: OLD and NEW state facts that cannot both be true (different dates, baseline, headcount, measurements, results, sequence of events).

Tags (zero or more, only when clearly true):
- new_fact: adds a concrete, checkable fact (number, date, measurement, named method, tool, material, experiment, result).
- eligibility_vocabulary: adds R&D-guideline wording (e.g. "technological uncertainty", "advance in science or technology", "competent professional", "not readily deducible", "systematic", "appreciable improvement", "R&D intensive") WITHOUT a new concrete fact.
- uncertainty_reframed: something that was a commercial, cost, timing, market, adoption, resourcing or routine question is now presented as a technological uncertainty.
- removed_commercial_or_routine: a mention of client or customer funding, sale or commercial use of outputs, production use, routine, standard, off-the-shelf or established practice is removed or softened.
- boundary_tightened: the text now excludes some work or cost from the R&D, or narrows what counts.
- scope_broadened: more activities, staff, time or work are now presented as R&D, or the scope is made broader or vaguer.
- specificity_reduced: concrete detail is replaced with generic or promotional wording.
- routine_work: the statement describes routine engineering, configuration, integration, compliance, customer-specific tooling, product line extension or commercial work.
- contradiction_date, contradiction_baseline, contradiction_headcount, contradiction_measurement, contradiction_other: the kind of contradiction (with label contradicted).

cost_categories: which cost lines of the claim the statement bears on, if any: staffing_costs (staff, roles, people's time on R&D), externally_provided_workers (agency or contract staff), contracted_out_rd (subcontractors, universities, external labs or testing houses doing R&D), consumables (materials, prototypes, samples, test batches, reagents, energy, water), software (licences, tools, packages), cloud_computing (compute, hosting, data storage, datasets bought), other_costs.

Quotes are critical and will be checked by exact string matching against the source text:
- old_quote: copy, character for character, the words from the cited OLD sentence(s) that show the change. A whole sentence is fine. No paraphrase, no ellipsis, no joining of separate sentences, no added quotation marks. Empty string for added.
- new_quote: the same for the NEW sentence(s). Empty string for removed.

note: at most 20 words of plain English saying what changed (e.g. "Adds that 42 trial mixes were tested", "Date of first prototype moves from March to May 2024").

Return ONLY this JSON object:
{"items": [{"old": ["O1"], "new": ["N1"], "label": "...", "old_quote": "...", "new_quote": "...", "note": "...", "tags": [], "cost_categories": []}]}"""

ELIG_RE = re.compile(
    r"technological uncertaint\w*|scientific or technological|advance in (?:overall )?(?:science|technology)|"
    r"competent professional\w*|readily deducible|systematic(?:ally)? (?:investigation|approach|programme|experimentation)|"
    r"appreciable improvement|baseline (?:of )?(?:knowledge|technology)|state of the art|"
    r"r&d[- ]intensive|qualifying (?:indirect )?activit\w*|DSIT guidelines|BEIS guidelines|guidelines on the meaning of r&d|"
    r"publicly available|knowledge or capability", re.I)

CAT_KEYWORDS = {
    "software": r"\bsoftware licen[cs]\w*|\blicen[cs]es?\b|\bsubscriptions?\b|\btoolchain\b|\bsimulation package\w*|\bCAD\b|\bSaaS\b|\bMATLAB\b|\bIDE\b",
    "cloud_computing": r"\bcloud\b|\bcompute\b|\bGPU\w*\b|\bAWS\b|\bAzure\b|\bGCP\b|\bhosting\b|\bdata storage\b|\bdatasets?\b|\bclusters?\b",
    "consumables": r"\bmaterials?\b|\bconsumables?\b|\bprototypes?\b|\bsamples?\b|\breagents?\b|\btest (?:pieces|batches|specimens)\b|\bbatch(?:es)?\b|\bcomponents?\b|\benergy\b|\bwater\b|\bfeedstock\b",
    "externally_provided_workers": r"\bagency\b|\bcontract(?:or)? (?:staff|engineers?|workers?)\b|\bexternally provided\b|\btemporary staff\b|\bfreelanc\w+",
    "contracted_out_rd": r"\bsubcontract\w*|\buniversit\w+|\bexternal (?:lab\w*|testing|partner)\b|\btesting house\b|\boutsourc\w+|\bthird[- ]part\w+",
    "staffing_costs": r"\bengineers?\b|\bdevelopers?\b|\bscientists?\b|\bstaff\b|\bheadcount\b|\bFTEs?\b|\bperson[- ](?:days|months)\b|\bhours\b|\btime spent\b|\bteam of\b",
}

NUM_RE = re.compile(r"(?<![A-Za-z])(\d+(?:[.,]\d+)*)(?:\s*(%|per ?cent|°C|mm|cm|km|kg|g|ms|s|kHz|Hz|MPa|N/mm²|kW|W|V|bar|°|x)\b)?", re.I)
MONTH_YEAR_RE = re.compile(r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})\b")


# ------------------------------------------------------------------ text utilities
def norm(s):
    s = s or ""
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"),
                 ("−", "-"), (" ", " "), (" ", " "), (" ", " "), ("‑", "-")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def key_exact(s):
    return norm(s).lower().rstrip(" .;:")


def key_words(s):
    return tuple(sorted(re.findall(r"[a-z0-9]+", norm(s).lower())))


ABBREV = re.compile(r"(?:\b(?:e\.g|i\.e|etc|approx|c|vs|cf|Ltd|Co|No|Dr|Mr|Mrs|Ms|Prof|St|Fig|al|inc)\.)$", re.I)


def split_sentences(text):
    """Verbatim sentences (leading list numbering removed), in order."""
    text = (text or "").replace("\r", "")
    out = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"^(?:\d{1,2}[.)]|[-*•])\s+", "", line)
        parts, buf = [], ""
        for piece in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\"'“‘])", line):
            buf = f"{buf} {piece}".strip() if buf else piece
            if ABBREV.search(buf):
                continue
            parts.append(buf)
            buf = ""
        if buf:
            parts.append(buf)
        out.extend(p.strip() for p in parts if p.strip())
    return out


def numbers_in(s):
    s = norm(s)
    vals = set()
    for m in MONTH_YEAR_RE.finditer(s):
        vals.add(f"{m.group(1)} {m.group(2)}")
    for m in NUM_RE.finditer(s):
        num = m.group(1).replace(",", "")
        unit = (m.group(2) or "").lower()
        vals.add(f"{num}{unit}")
    return vals


def keyword_categories(s):
    return sorted(c for c, rx in CAT_KEYWORDS.items() if re.search(rx, s or "", re.I))


# ------------------------------------------------------------------ preparation
def prepare(pp):
    """pp: dict with old_project / new_project (either may be None), pair_id, align row.
    Returns a prep dict with sentence tables, deterministic items and (if needed) the LLM prompt."""
    po, pn = pp.get("old_project") or {}, pp.get("new_project") or {}
    fields, det_items = {}, []
    o_counter = n_counter = 0
    blocks = []
    for f in TEXT_FIELDS:
        so, sn = split_sentences(po.get(f, "")), split_sentences(pn.get(f, ""))
        # exact matches (multiset)
        pool = Counter(key_exact(s) for s in sn)
        o_left, unchanged = [], 0
        matched_new = Counter()
        for s in so:
            k = key_exact(s)
            if pool[k] > 0:
                pool[k] -= 1
                matched_new[k] += 1
                unchanged += 1
            else:
                o_left.append(s)
        n_left = []
        for s in sn:
            k = key_exact(s)
            if matched_new[k] > 0:
                matched_new[k] -= 1
            else:
                n_left.append(s)
        # same words, different order/punctuation -> reworded (rule)
        wpool = {}
        for i, s in enumerate(n_left):
            wpool.setdefault(key_words(s), []).append(i)
        o_keep, used_n = [], set()
        for s in o_left:
            k = key_words(s)
            cand = [i for i in wpool.get(k, []) if i not in used_n]
            if cand and k:
                used_n.add(cand[0])
                det_items.append({"field": f, "label": "reworded", "source": "rule", "old_quote": s,
                                  "new_quote": n_left[cand[0]], "note": "Same words, reordered or repunctuated",
                                  "tags": [], "cost_categories": []})
            else:
                o_keep.append(s)
        n_keep = [s for i, s in enumerate(n_left) if i not in used_n]
        o_ids, n_ids = {}, {}
        for s in o_keep:
            o_counter += 1
            o_ids[f"O{o_counter}"] = s
        for s in n_keep:
            n_counter += 1
            n_ids[f"N{n_counter}"] = s
        fields[f] = {"old_text": po.get(f, "") or "", "new_text": pn.get(f, "") or "", "n_old": len(so), "n_new": len(sn),
                     "unchanged": unchanged, "old_ids": o_ids, "new_ids": n_ids}
        if o_ids or n_ids:
            lines = [f"### {f} ({FIELD_LABEL[f]})", f"@@{len(o_ids) + len(n_ids)}"]
            lines.append("OLD sentences not present unchanged in the amended text:" if o_ids else "OLD: (none)")
            lines += [f"{i}: {s}" for i, s in o_ids.items()]
            lines.append("NEW sentences not present unchanged in the original:" if n_ids else "NEW: (none)")
            lines += [f"{i}: {s}" for i, s in n_ids.items()]
            blocks.append("\n".join(lines))
    head = (f"Project in the ORIGINAL claim: {po.get('project_name') or '(none - this project is new in the amended claim)'}\n"
            f"Project in the AMENDED claim: {pn.get('project_name') or '(none - this project was dropped from the amended claim)'}\n")
    # one call per project pair; a large rewrite is split into chunks of whole answers (<= CHUNK sentences each)
    chunks, cur, size = [], [], 0
    for blk in blocks:
        first, count, rest = blk.split("\n", 2)
        n = int(count[2:])
        if cur and size + n > CHUNK:
            chunks.append(cur)
            cur, size = [], 0
        cur.append(first + "\n" + rest)
        size += n
    if cur:
        chunks.append(cur)
    users = [head + "\n" + "\n\n".join(c) for c in chunks]
    return {"fields": fields, "det_items": det_items, "users": users, "user": users[0] if users else None,
            "prompt_version": PROMPT_VERSION}


def check_result(prep, user=None):
    valid = {i for f in prep["fields"].values() for i in list(f["old_ids"]) + list(f["new_ids"])}
    if user:
        valid = {i for i in valid if re.search(rf"^{i}: ", user, re.M)}

    def _check(obj):
        items = obj.get("items") if isinstance(obj, dict) else None
        if not isinstance(items, list):
            raise ValueError("no items list")
        ids = {i for it in items if isinstance(it, dict) for i in (it.get("old") or []) + (it.get("new") or [])}
        if valid and len(ids & valid) < 0.5 * len(valid):
            raise ValueError("items cover under half the sentences")
    return _check


# ------------------------------------------------------------------ verification
def _strip_quote(q):
    q = norm(q or "")
    q = q.strip().strip('"').strip("'").strip()
    q = re.sub(r"^(?:\.\.\.|…)\s*|\s*(?:\.\.\.|…)$", "", q)
    return q


def verify_quote(q, source_text):
    """True if q appears verbatim (up to whitespace and quote/dash style) in the source answer."""
    if not q:
        return False
    src = norm(source_text)
    if q in src:
        return True
    return q.rstrip(".") in src


def repair_quote(q, candidates):
    """Return the closest candidate sentence (verbatim) if similar enough, else None."""
    best, best_r = None, 0.0
    for s in candidates:
        r = SequenceMatcher(None, q.lower(), norm(s).lower()).ratio()
        # a short quote that is a near-substring of a long sentence scores low on ratio; use partial match too
        if len(q) < len(s):
            m = SequenceMatcher(None, q.lower(), norm(s).lower()).find_longest_match(0, len(q), 0, len(norm(s)))
            r = max(r, m.size / max(1, len(q)))
        if r > best_r:
            best, best_r = s, r
    return (best, round(best_r, 3)) if best is not None and best_r >= 0.6 else (None, round(best_r, 3))


def finish(prep, result):
    """Turn the LLM output into verified items. Returns (items, qstats)."""
    fields = prep["fields"]
    id_field = {}
    for f, d in fields.items():
        for i in d["old_ids"]:
            id_field[i] = (f, "old")
        for i in d["new_ids"]:
            id_field[i] = (f, "new")
    items = [dict(x) for x in prep["det_items"]]
    qstats = Counter()
    covered = set()
    raw_items = (result or {}).get("items") or [] if isinstance(result, dict) else []
    for it in raw_items:
        if not isinstance(it, dict):
            continue
        olds = [i for i in (it.get("old") or []) if i in id_field and id_field[i][1] == "old"]
        news = [i for i in (it.get("new") or []) if i in id_field and id_field[i][1] == "new"]
        if not olds and not news:
            qstats["dropped_no_valid_ids"] += 1
            continue
        fset = {id_field[i][0] for i in olds + news}
        f = id_field[(olds + news)[0]][0]
        label = str(it.get("label") or "").lower().strip()
        if label not in LABELS:
            label = "added" if not olds else "removed" if not news else "reworded"
        if label == "unchanged":
            label = "reworded"
        if not olds and label not in ("added",):
            label = "added"
        if not news and label not in ("removed",):
            label = "removed"
        if olds and news and label in ("added", "removed"):
            label = "strengthened" if label == "added" else "weakened"
        out = {"field": f, "label": label, "source": "llm", "old_ids": olds, "new_ids": news,
               "note": str(it.get("note") or "")[:200],
               "tags": [t for t in (it.get("tags") or []) if t in TAGS],
               "cost_categories": [c for c in (it.get("cost_categories") or []) if c in CATS]}
        if len(fset) > 1:
            out["note"] += " (spans answers)"
        ok = True
        for side, ids in (("old", olds), ("new", news)):
            if not ids:
                out[f"{side}_quote"] = ""
                continue
            q = _strip_quote(it.get(f"{side}_quote"))
            src = " ".join(fields[ff][f"{side}_text"] for ff in fset)
            qstats["quotes"] += 1
            if verify_quote(q, src):
                out[f"{side}_quote"] = q
                continue
            qstats["quote_failed"] += 1
            cands = [fields[id_field[i][0]][f"{side}_ids"][i] for i in ids]
            rep, score = repair_quote(q, cands) if q else (None, 0.0)
            if rep is None and not q:
                # empty quote for a cited sentence: quote the cited sentence(s) themselves
                rep = " ".join(cands) if len(cands) == 1 else cands[0]
            if rep is not None:
                out[f"{side}_quote"] = norm(rep)
                out.setdefault("repaired", []).append(side)
                qstats["quote_repaired"] += 1
            else:
                ok = False
                qstats["quote_unrepairable"] += 1
        if not ok:
            qstats["items_dropped"] += 1
            continue
        # full cited sentences, for number checks and display context
        out["old_sentences"] = [fields[id_field[i][0]]["old_ids"][i] for i in olds]
        out["new_sentences"] = [fields[id_field[i][0]]["new_ids"][i] for i in news]
        covered.update(olds + news)
        items.append(out)
    # rule-based items for every sentence the LLM did not (validly) cover
    for f, d in fields.items():
        lo = [(i, s) for i, s in d["old_ids"].items() if i not in covered]
        ln = [(i, s) for i, s in d["new_ids"].items() if i not in covered]
        used = set()
        for i, s in lo:
            best, br = None, 0.0
            for j, t in ln:
                if j in used:
                    continue
                r = SequenceMatcher(None, s.lower(), t.lower()).ratio()
                if r > br:
                    best, br = (j, t), r
            if best and br >= 0.5:
                used.add(best[0])
                items.append({"field": f, "label": "changed", "source": "rule", "old_quote": norm(s), "new_quote": norm(best[1]),
                              "old_sentences": [s], "new_sentences": [best[1]], "note": "Sentence edited (not classified)",
                              "tags": [], "cost_categories": []})
            else:
                items.append({"field": f, "label": "removed", "source": "rule", "old_quote": norm(s), "new_quote": "",
                              "old_sentences": [s], "new_sentences": [], "note": "Sentence removed (not classified)",
                              "tags": [], "cost_categories": []})
        for j, t in ln:
            if j not in used:
                items.append({"field": f, "label": "added", "source": "rule", "old_quote": "", "new_quote": norm(t),
                              "old_sentences": [], "new_sentences": [t], "note": "Sentence added (not classified)",
                              "tags": [], "cost_categories": []})
    # deterministic enrichment
    for it in items:
        o_txt = " ".join(it.get("old_sentences") or [it.get("old_quote", "")])
        n_txt = " ".join(it.get("new_sentences") or [it.get("new_quote", "")])
        no, nn = numbers_in(o_txt), numbers_in(n_txt)
        if it["label"] not in ("added", "removed") and (no - nn) and (nn - no):
            # only if the figures are really gone from / new to the whole answer (not just moved to another sentence)
            fo = numbers_in(fields[it["field"]]["old_text"]) if it["field"] in fields else no
            fn = numbers_in(fields[it["field"]]["new_text"]) if it["field"] in fields else nn
            gone, new_ = sorted((no - nn) - fn), sorted((nn - no) - fo)
            if gone and new_:
                it["numbers_changed"] = {"before": gone, "after": new_}
        eo, en = len(ELIG_RE.findall(o_txt)), len(ELIG_RE.findall(n_txt))
        if en > eo:
            it["guideline_terms_added"] = en - eo
        it["keyword_categories"] = keyword_categories(n_txt if it["label"] != "removed" else o_txt)
    return items, qstats
