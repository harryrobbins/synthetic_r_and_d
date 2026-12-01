"""The worklist's search index and the vectors behind "like this" search, written by export.py.

    site/data/search_index.json    one record per return: every facet value, names, findings with their anchors,
                                   concept ids, "like this" neighbours, starter views (schema in
                                   docs/plans/worklist-search-and-filters.md)
    site/data/search_text.json     the returns' project text (AIF fields), loaded on the first word search
    site/data/search_vectors.bin   float16 project and claim embeddings (text-embedding-3-small, first 512 dims,
    site/data/search_vectors.json  renormalised) for /api/embed_search; read from kg/cache/embeddings.sqlite, which
                                   build.py fills, so the export makes no API call

Every value comes from the graph (SPARQL) or the concept explorer's data. No ground truth is read.
"""
import hashlib
import json
import re
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ID = "https://rdtax.example/id/"
MODEL = "openai/text-embedding-3-small"   # as build.py's Embedder; same cache, same key
DIM = 512                                   # text-embedding-3 vectors keep their meaning when truncated
LINK_RULES = ("R01", "R03", "R04", "R05", "R06", "R07")   # the worklist's "Linked" returns
FIT_LABELS = {"good": "Good (registered code in the top 10)", "typical": "Typical", "loose": "Loose", "poor": "Poor (bottom tenth)"}
SIZE_LABELS = {"micro": "Micro", "small": "Small", "medium": "Medium", "large": "Large"}
VERSION_LABELS = {"original": "Original return (no other version)", "amended": "Replaced by a later version",
                  "amendment": "Amendment (replaces an earlier return)", "amendment-up": "Amendment that raises qualifying expenditure"}
STARTER_VIEWS = [
    {"id": "validity", "name": "Validity first",
     "description": "Wrong scheme, ERIS without a loss, or a missing or late claim notification (R23 to R25). If confirmed, nothing is payable.",
     "query": "rule=R23,R24,R25&sort=score"},
    {"id": "double", "name": "Possible double counting",
     "description": "The same R&D, staff or costs claimed twice, by this company or a connected one.",
     "query": "ch=DoubleCounting&sort=score&group=group"},
    {"id": "poor-fit", "name": "Large claims with a poor fit to the registered activity",
     "description": "Qualifying expenditure of £1 million or more where the work fits the company's SIC code loosely or poorly.",
     "query": "qe_min=1000000&fit=loose,poor&sort=qe"},
    {"id": "amend-up", "name": "Amended claims that raise costs",
     "description": "Amendments that increase qualifying expenditure over the return they replace.",
     "query": "ver=amendment-up&sort=score"},
    {"id": "agent-text", "name": "Agent portfolios with templated text",
     "description": "Returns sharing passages with another client of the same agent (R37), grouped by agent.",
     "query": "rule=R37&group=agent&sort=score"},
]


def year(d):
    return int(str(d)[:4]) if d else None


def build(kg, wl, cases, cv, rule_titles, challenges, schemes, field_labels):
    """wl: the worklist rows (export.py); cases: cid -> {projects, findings, value_in_question, intensity, has_pack}."""
    cids = [r["cid"] for r in wl]
    sel = kg.select

    co = {r["cid"]: r for r in sel("""SELECT ?cid ?size ?sector ?sic ?sicTitle ?section ?division ?rank WHERE {
        ?c a rdt:RDClaim ; rdt:claimId ?cid ; rdt:claimant ?co .
        OPTIONAL { ?co rdt:sizeBand ?size } OPTIONAL { ?co rdt:sector ?sector } OPTIONAL { ?co rdt:sicCode ?sic }
        OPTIONAL { ?co rdt:registeredActivity ?a . ?a rdfs:label ?sicTitle ; rdt:sicSection ?section ; rdt:sicDivision ?division }
        OPTIONAL { ?c rdt:hasIndustryFit/rdt:registeredCodeRank ?rank } }""")}
    sup = {r["a"]: (r["b"], r["d"]) for r in sel("""SELECT ?a ?b ?d WHERE { ?x rdt:claimId ?a ; rdt:supersedes/rdt:claimId ?b .
        OPTIONAL { ?x rdt:qeChangePct ?d } }""")}
    amended_by = defaultdict(list)
    for a, (b, _) in sup.items():
        amended_by[b].append(a)
    links = defaultdict(set)
    for r in sel(f"""SELECT DISTINCT ?a ?b WHERE {{ ?f rdt:aboutClaim/rdt:claimId ?a ; rdt:relatedClaim/rdt:claimId ?b ; rdt:rule/rdt:ruleId ?rid .
            FILTER(?rid IN ({", ".join(f'"{x}"' for x in LINK_RULES)})) }}"""):
        links[r["a"]].add(r["b"])
    rules_of = defaultdict(set)
    for r in sel("SELECT DISTINCT ?cid ?rid WHERE { ?f rdt:aboutClaim/rdt:claimId ?cid ; rdt:rule/rdt:ruleId ?rid }"):
        rules_of[r["cid"]].add(r["rid"])
    stated = {r["cid"]: r["i"] for r in sel("SELECT ?cid ?i WHERE { ?c rdt:claimId ?cid ; rdt:rdIntensity ?i }")}
    concepts_of = defaultdict(set)
    for r in sel("""SELECT DISTINCT ?cid ?pid WHERE { ?c rdt:claimId ?cid ; rdt:hasProject/rdt:hasStatement/rdt:mentions ?k .
            ?k rdt:wikipediaPageId ?pid }"""):
        concepts_of[r["cid"]].add(str(r["pid"]))
    used = set().union(*concepts_of.values()) if concepts_of else set()
    rule_meta = {r["rid"]: {"title": r["t"], "challenge": r["ch"], "severity": r["sev"]} for r in sel(
        """SELECT ?rid ?t ?ch ?sev WHERE { ?r a rdt:RiskRule ; rdt:ruleId ?rid ; rdfs:label ?t ; rdt:severity ?sev ; rdt:addresses ?c .
           BIND(STRAFTER(STR(?c), "#") AS ?ch) } ORDER BY ?rid""")}

    # concept titles and areas, for the ones the returns use; word senses from the disambiguation study
    areas = [a["name"] for a in cv.areas] if cv.ok else []
    concepts = {}
    if cv.ok:
        ci = cv.ci
        for row in cv.nodes:
            pid = str(row[ci["id"]])
            if pid in used:
                concepts[pid] = [row[ci["title"]], row[ci["area"]]]
    for r in sel("""SELECT ?pid ?t WHERE { ?k a rdt:Concept ; rdt:wikipediaPageId ?pid ; rdfs:label ?t }"""):
        if str(r["pid"]) in used and str(r["pid"]) not in concepts:
            concepts[str(r["pid"])] = [r["t"], -1]
    senses = {}
    if cv.ok:
        for w in cv.dis["words"]:
            pids = [str(cv.nodes[x["node"]][cv.ci["id"]]) for x in w["senses"]]
            pids = [p for p in pids if p in concepts]
            if len(pids) > 1:
                senses[w["w"]] = pids

    # linked groups: connected returns (R01, R03-R07), so the list can show "Holt group: C08, C09, C10"
    parent = {c: c for c in cids}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, bs in links.items():
        for b in bs:
            if a in parent and b in parent:
                parent[find(a)] = find(b)
    comp = defaultdict(list)
    for c in cids:
        comp[find(c)].append(c)
    company = {r["cid"]: r["company"] for r in wl}
    groups, group_of = {}, {}
    for members in sorted((sorted(m) for m in comp.values() if len(m) > 1), key=lambda m: m[0]):
        firsts = Counter(company[m].split()[0] for m in members)
        word, n = firsts.most_common(1)[0]
        label = f"{word} group" if n > 1 else f"Linked returns around {company[members[0]]}"
        if any(g["label"] == label for g in groups.values()):
            label += f" ({members[0]} and others)"
        gid = f"G{len(groups) + 1}"
        groups[gid] = {"label": label, "members": members}
        for m in members:
            group_of[m] = gid

    rank_pct = cv.rank_pct if cv.ok else {}

    def band(rank):
        if rank is None:
            return None
        return ("good" if rank <= 10 else "typical" if rank <= rank_pct.get("50", 40)
                else "loose" if rank < rank_pct.get("90", 200) else "poor")

    out = []
    for r in wl:
        cid = r["cid"]
        k = cases[cid]
        c = co.get(cid, {})
        mix = (cv.sec.get(cid, {}).get("mix") if cv.ok else None) or []
        claim = cv.claims.get(cid, {}) if cv.ok else {}
        trade = ((claim.get("fit") or {}).get("trade") or {}).get("quote")
        sevs = [rule_meta[x]["severity"] for x in rules_of[cid] if x in rule_meta]
        a = sup.get(cid)
        version = (["amendment"] + (["amendment-up"] if (a[1] or 0) > 0 else []) if a else []) + (["amended"] if amended_by.get(cid) else [])
        version = version or ["original"]
        out.append({
            "cid": cid, "company": r["company"], "agent": r.get("agent"),
            "start": r["start"], "end": r["end"], "fy": year(r["end"]),
            "scheme": r["scheme"], "cohort": "large" if r["cohort"] == "large" else "sme", "size": c.get("size"),
            "sector": c.get("sector"), "sic": c.get("sic"), "sic_title": c.get("sicTitle"),
            "sic_section": c.get("section"), "sic_division": c.get("division"),
            "fit": band(c.get("rank")), "fit_rank": c.get("rank"),
            "qe": r["qe"], "benefit": r.get("benefit"), "value_in_question": k["value_in_question"],
            "eris_intensity": stated.get(cid),
            "score": r["score"], "high": r["high"], "medium": r["medium"], "note": r["note"],
            "max_severity": max(sevs) if sevs else 0,
            "challenges": r["challenge_list"], "rules": sorted(rules_of[cid]), "reasons": [x[0] for x in r["reasons"]],
            "version": version, "amends": a[0] if a else None, "qe_change": a[1] if a else None,
            "amended_by": sorted(amended_by.get(cid, [])),
            "linked": sorted(links[cid]), "group": group_of.get(cid), "pack": k["has_pack"],
            "areas": [round(float(x), 3) for x in mix[:len(areas)]] if mix else [],
            "concepts": sorted(concepts_of[cid], key=int),
            "projects": [{"index": p["index"], "name": p["name"], "code": p.get("code"), "spend": p.get("spend"),
                          "fields": {f: t for f, t in p["fields"].items() if t}} for p in k["projects"]],
            "findings": k["findings"],
            "trade": trade,
            "like": [{"cid": s["c"], "text": s["sem"], "concepts": s["con"], "shared": [str(cv.nodes[u][cv.ci["id"]]) for u in s["shared"][:6]]}
                     for s in claim.get("similar", []) if s["c"] != cid],
        })
    for x in out:   # shared concepts named in "like" must be in the concept table
        for s in x["like"]:
            s["shared"] = [p for p in s["shared"] if p in concepts]
    return {
        "schema": "rdcase-search-index/1",
        "built": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "n": len(out),
        "labels": {"challenges": challenges, "schemes": schemes, "severity": {"0": "None", "1": "Note", "2": "Medium", "3": "High"},
                   "fit": FIT_LABELS, "size": SIZE_LABELS, "version": VERSION_LABELS, "areas": areas, "fields": field_labels,
                   "cohort": {"sme": "SME returns (AIF cohorts)", "large": "Large companies (10 years)"}},
        "fit_bands": {"good_max": 10, "typical_max": rank_pct.get("50", 40), "loose_below": rank_pct.get("90", 200)},
        "link_rules": list(LINK_RULES),
        "rules": rule_meta,
        "concepts": concepts,
        "senses": senses,
        "groups": groups,
        "starter_views": STARTER_VIEWS,
        "returns": out,
    }


def write_vectors(kg, site_data):
    """Project vectors (mean of the field vectors) and claim vectors (mean of its projects), float16, 512 dims."""
    db = sqlite3.connect(ROOT / "kg" / "cache" / "embeddings.sqlite")
    rows = kg.select("""SELECT ?cid ?i ?name ?text WHERE { ?c rdt:claimId ?cid ; rdt:hasProject ?p . ?p rdt:projectIndex ?i ;
        rdfs:label ?name ; rdt:hasStatement ?s . ?s rdt:text ?text } ORDER BY ?cid ?i""")
    key = lambda t: hashlib.sha1((MODEL + "\n" + t).encode()).hexdigest()  # noqa: E731
    keys = sorted({key(r["text"].strip()) for r in rows})
    have = {}
    for i in range(0, len(keys), 500):
        chunk = keys[i:i + 500]
        for k, v in db.execute(f"SELECT k, v FROM e WHERE k IN ({','.join('?' * len(chunk))})", chunk):
            have[k] = np.frombuffer(v, dtype=np.float32)
    per = defaultdict(list)
    names = {}
    for r in rows:
        v = have.get(key(r["text"].strip()))
        names[(r["cid"], r["i"])] = r["name"]
        if v is not None:
            per[(r["cid"], r["i"])].append(v / np.linalg.norm(v))
    pkeys = sorted(per, key=lambda k: (k[0], k[1]))
    if not pkeys:
        return {"projects": 0}

    def cut(v):
        v = v[:DIM]
        return v / (np.linalg.norm(v) or 1)
    P = np.stack([cut(np.mean(per[k], 0)) for k in pkeys])
    claims = sorted({k[0] for k in pkeys})
    C = np.stack([cut(P[[j for j, k in enumerate(pkeys) if k[0] == c]].mean(0)) for c in claims])
    (site_data / "search_vectors.bin").write_bytes(np.vstack([P, C]).astype("<f2").tobytes())
    (site_data / "search_vectors.json").write_text(json.dumps({
        "model": MODEL, "dim": DIM, "dtype": "float16-le", "note": "rows: projects then claims; unit vectors",
        "projects": [[c, i, names[(c, i)]] for c, i in pkeys], "claims": claims}))
    return {"projects": len(pkeys), "claims": len(claims), "texts": len(keys), "found": len(have)}


def write(site, index):
    """Two files: the index (facets, findings, names: small, loaded with the page) and the returns' project text
    (most of the bytes: loaded when someone first searches for words). Each also as a script, for a site opened
    from disk (file://), where fetch() is refused."""
    text = {"schema": "rdcase-search-text/1", "fields": index["labels"]["fields"], "returns": {}}
    light = dict(index, returns=[])
    for r in index["returns"]:
        text["returns"][r["cid"]] = [{"index": p["index"], "fields": p["fields"]} for p in r["projects"]]
        light["returns"].append(dict(r, projects=[{k: v for k, v in p.items() if k != "fields"} for p in r["projects"]]))
    light["text_file"] = "search_text.json"
    for name, obj, var in (("search_index", light, "SEARCH_INDEX"), ("search_text", text, "SEARCH_TEXT")):
        s = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
        (site / "data" / f"{name}.json").write_text(s)
        (site / "data" / f"{name}.js").write_text(f"window.{var} = " + s.replace("</", "<\\/") + ";\n")


def findings_for_index(findings):
    """One entry per rule and message, with the anchor the case page gives that rule's finding."""
    seen, out = set(), []
    for x in findings:
        k = (x["rid"], x["msg"])
        if k in seen:
            continue
        seen.add(k)
        out.append({"rule": x["rid"], "severity": x["sev"], "message": re.sub(r"\s+", " ", x["msg"]).strip(),
                    "anchor": f"f-{x['rid']}-{(x.get('usecases') or 'Q1').split()[0]}"})
    return out
