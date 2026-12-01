"""Layer 2: structural project alignment (token cosine similarity; no LLM).

Each project is a bag of content words from its name and five text answers. Projects are matched greedily,
best pair first. Unmatched projects are added or dropped, unless they resemble a matched project strongly
enough to be a split (one old -> two new) or a merge (two old -> one new).
"""
import math
import re
from collections import Counter

from figures import TEXT_FIELDS

STOP = set("""a an the and or of to in on for with by from at as is are was were be been being this that these those it its
we our us they their them which who whom whose what when where how whether not no nor but if than then so such can could
would should may might will shall do does did done has have had having into onto over under about across after before
during within without between through per also more most less least very any all each every some other another same new
there here out up down only both either neither one two three first second third using use used project programme
company team work period""".split())
MATCH_MIN = 0.20
SPLIT_MIN = 0.45


def toks(text):
    return [w for w in re.findall(r"[a-z][a-z0-9\-]+", (text or "").lower()) if w not in STOP and len(w) > 2]


def bag(p):
    words = toks(p.get("project_name", "")) * 3
    for f in TEXT_FIELDS:
        words += toks(p.get(f, ""))
    return Counter(words)


def cosine(a, b, idf):
    dot = sum(a[w] * b[w] * idf.get(w, 1.0) ** 2 for w in a if w in b)
    na = math.sqrt(sum((v * idf.get(w, 1.0)) ** 2 for w, v in a.items()))
    nb = math.sqrt(sum((v * idf.get(w, 1.0)) ** 2 for w, v in b.items()))
    return dot / (na * nb) if na and nb else 0.0


def norm_name(s):
    return " ".join(toks(s))


def spend_of(r, i):
    ps = r.get("project_spend") or []
    if isinstance(ps, list) and len(ps) == len(r.get("projects") or []) and i < len(ps):
        return ps[i]
    return None


def align(old, new):
    po, pn = old.get("projects") or [], new.get("projects") or []
    bo, bn = [bag(p) for p in po], [bag(p) for p in pn]
    docs = bo + bn
    df = Counter(w for d in docs for w in d)
    n = len(docs)
    idf = {w: math.log((n + 1) / (c + 0.5)) + 1 for w, c in df.items()}
    sim = [[cosine(a, b, idf) for b in bn] for a in bo]
    cands = sorted(((sim[i][j], i, j) for i in range(len(po)) for j in range(len(pn))), reverse=True)
    used_o, used_n, pairs = set(), set(), []
    for s, i, j in cands:
        if s < MATCH_MIN:
            break
        if i in used_o or j in used_n:
            continue
        used_o.add(i)
        used_n.add(j)
        pairs.append((i, j, s))
    rows = []
    for i, j, s in sorted(pairs, key=lambda t: t[1]):
        renamed = norm_name(po[i].get("project_name", "")) != norm_name(pn[j].get("project_name", ""))
        rows.append({"status": "renamed" if renamed else "kept", "old_index": i, "new_index": j,
                     "old_name": po[i].get("project_name", ""), "new_name": pn[j].get("project_name", ""),
                     "similarity": round(s, 3), "spend_before": spend_of(old, i), "spend_after": spend_of(new, j)})
    match_new = {i: j for i, j, _ in pairs}
    match_old = {j: i for i, j, _ in pairs}
    for j in range(len(pn)):
        if j in used_n:
            continue
        best_i = max(range(len(po)), key=lambda i: sim[i][j]) if po else None
        row = {"status": "added", "old_index": None, "new_index": j, "old_name": "", "new_name": pn[j].get("project_name", ""),
               "similarity": round(sim[best_i][j], 3) if best_i is not None else 0.0,
               "spend_before": None, "spend_after": spend_of(new, j)}
        if best_i is not None and sim[best_i][j] >= SPLIT_MIN and best_i in match_new:
            row["status"] = "split"
            row["split_from"] = po[best_i].get("project_name", "")
            row["old_index_related"] = best_i
        rows.append(row)
    for i in range(len(po)):
        if i in used_o:
            continue
        best_j = max(range(len(pn)), key=lambda j: sim[i][j]) if pn else None
        row = {"status": "dropped", "old_index": i, "new_index": None, "old_name": po[i].get("project_name", ""), "new_name": "",
               "similarity": round(sim[i][best_j], 3) if best_j is not None else 0.0,
               "spend_before": spend_of(old, i), "spend_after": None}
        if best_j is not None and sim[i][best_j] >= SPLIT_MIN and best_j in match_old:
            row["status"] = "merged"
            row["merged_into"] = pn[best_j].get("project_name", "")
            row["new_index_related"] = best_j
        rows.append(row)
    order = {"kept": 0, "renamed": 0, "split": 1, "added": 1, "merged": 2, "dropped": 2}
    rows.sort(key=lambda r: (order[r["status"]], r["new_index"] if r["new_index"] is not None else 99,
                             r["old_index"] if r["old_index"] is not None else 99))
    return rows
