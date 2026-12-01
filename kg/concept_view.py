"""Concept and industry views for the caseworker site, from the concept explorer's data.

Used by export.py. Reads fingerprint/wikiconcepts/explorer/data/{graph,claims,sic,disambig}.json (written by
explore.py build) and the linker output (concepts*.jsonl) for the candidates behind each link. Nothing here edits a
company's text: every link is stored beside it as a span (stand-off annotation) and rendered over it.
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
WC = ROOT / "fingerprint" / "wikiconcepts"
EX = WC / "explorer" / "data"
FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
          "work_to_overcome_uncertainties"]
FIELD_LABELS = ["Field of science or technology", "Knowledge at the start (baseline)", "Advance sought",
                "Scientific or technological uncertainties", "Work done to overcome the uncertainties"]
# the explorer's light-theme area palette (validated with the dataviz skill), grey for outside science
AREA_COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
OUTSIDE_COLOUR = "#8d919b"
SIC_COLOUR, SIC_BEST_COLOUR = "#00707a", "#5fb3ba"


class ConceptData:
    def __init__(self):
        self.ok = (EX / "sic.json").exists() and (EX / "claims.json").exists()
        if not self.ok:
            return
        g = json.loads((EX / "graph.json").read_text())
        cols = g["cols"]
        self.nodes = g["nodes"]
        self.ci = {c: i for i, c in enumerate(cols)}
        self.areas = g["areas"]
        self.outside = next((k for k, a in enumerate(self.areas) if a.get("outside")), -1)
        self.M = np.array([[r[self.ci["mx"]], r[self.ci["my"]], r[self.ci["mz"]]] for r in self.nodes], float)
        self.row_of_pid = {r[self.ci["id"]]: i for i, r in enumerate(self.nodes)}
        k = json.loads((EX / "claims.json").read_text())
        self.claims = {c["id"]: c for c in k["claims"]}
        self.sec = k["sections"]
        self.n_sic = k.get("n_sic", 731)
        self.rank_pct = k.get("sic_rank_pct", {})
        self.sic = {x["code"]: x for x in json.loads((EX / "sic.json").read_text())["codes"]}
        self.dis = json.loads((EX / "disambig.json").read_text()) if (EX / "disambig.json").exists() else {"words": [], "concepts": []}
        self.dis_by_word = {w["w"]: w for w in self.dis["words"]}
        self.ment = defaultdict(list)    # (claim, project) -> mentions with candidates
        for f in ("concepts.jsonl", "concepts_large.jsonl"):
            if (WC / f).exists():
                for line in open(WC / f, encoding="utf-8"):
                    o = json.loads(line)
                    self.ment[(o["claim_id"], o["project"])] = o["mentions"]

    # ------------------------------------------------------------------ helpers
    def title(self, u):
        return self.nodes[u][self.ci["title"]]

    def desc(self, u):
        return self.nodes[u][self.ci["desc"]] or ""

    def colour(self, u):
        a = self.nodes[u][self.ci["area"]]
        return OUTSIDE_COLOUR if a < 0 or a == self.outside else AREA_COLOURS[a % len(AREA_COLOURS)]

    def area_name(self, u):
        a = self.nodes[u][self.ci["area"]]
        return self.areas[a]["name"] if 0 <= a < len(self.areas) else ""

    def concept(self, u):
        u = int(u)
        return {"u": u, "title": self.title(u), "desc": self.desc(u), "colour": self.colour(u), "area": self.area_name(u),
                "wiki": "https://en.wikipedia.org/wiki/" + self.title(u).replace(" ", "_")}

    def sic_info(self, code):
        s = self.sic.get(code)
        if not s:
            return {"code": code, "title": "(not a UK SIC 2007 code)"}
        return {"code": code, "title": s["title"], "section": s.get("section"), "division": s.get("division"),
                "includes": s.get("includes", ""), "index": s.get("index", [])[:12], "n_reg": s.get("n_reg", 0)}

    # ------------------------------------------------------------------ one case
    def case(self, cid):
        if not self.ok or cid not in self.claims:
            return None
        c = self.claims[cid]
        sec = self.sec.get(cid, {})
        fit = c.get("fit") or {}
        w = sorted(((int(u), x) for u, x in sec.get("w", {}).items()), key=lambda t: -t[1])
        top = [u for u, _ in w[:28]]
        out = {"cid": cid, "n_concepts": len(w), "mix": self.mix(sec.get("mix")),
               "about": [self.concept(u) for u in sec.get("about", [])[:8]],
               "named": [dict(self.concept(u), w=round(x, 1)) for u, x in w[:20]],
               "fit": self.fit(fit), "map": self.minimap(cid, top, fit),
               "projects": self.annotated(cid, c), "n_sic": self.n_sic}
        out["ambiguous"] = self.ambiguous_here(out["projects"])
        return out

    def mix(self, mix):
        if not mix:
            return []
        rows = [(self.areas[a]["name"] if a < len(self.areas) else "No area",
                 OUTSIDE_COLOUR if a == self.outside or a >= len(self.areas) else AREA_COLOURS[a % len(AREA_COLOURS)], x)
                for a, x in enumerate(mix) if x >= 0.01]
        return sorted(rows, key=lambda r: -r[2])

    def fit(self, f):
        if not f:
            return None

        def row(b):
            return dict(self.sic_info(b["code"]), text=b.get("text"), shared=[self.concept(u) for u in b.get("shared", [])[:6]],
                        clash=[{"word": wd, "here": self.concept(a), "there": self.concept(b_)} for wd, a, b_ in b.get("clash", [])[:5]],
                        hidden=[{"c": self.concept(u), "here": a, "there": b_} for u, a, b_ in b.get("hidden", [])[:5]])
        out = {"best": [row(b) for b in f.get("best", [])[:5]],
               "words": [dict(self.sic_info(x["code"]), drivers=x["drivers"][:5]) for x in f.get("words", [])[:3]]}
        if f.get("reg"):
            r = f["reg"]
            out["reg"] = dict(row(r), rank=r["rank"], word_rank=r.get("word_rank"))
            q = self.rank_pct
            out["reg"]["band"] = ("good" if r["rank"] <= 10 else "typical" if r["rank"] <= q.get("50", 40)
                                  else "loose" if r["rank"] < q.get("90", 200) else "poor")
        if f.get("trade"):
            t = f["trade"]
            out["trade"] = {"quote": t["quote"], "sic_stated": t.get("sic_stated"), "pct": t.get("claim_fit_pct"),
                            "best": [row(b) for b in t.get("best", [])[:3]],
                            "clash": [{"word": wd, "here": self.concept(a), "there": self.concept(b_)} for wd, a, b_ in t.get("clash", [])[:5]]}
        out["word_disagrees"] = bool(out["words"] and out["best"] and out["words"][0]["code"] != out["best"][0]["code"])
        return out

    def minimap(self, cid, top, fit):
        """A 2-D view of the claim's neighbourhood in the explorer's meaning layout: its strongest concepts, the
        articles nearest them (faint), the claim itself and the industry codes. Projected with PCA of these points,
        so it is the same space the full map opens on, flattened."""
        pos = lambda key: self.sec.get(key, {}).get("m")  # noqa: E731
        cp = pos(cid)
        if cp is None or not top:
            return None
        cp = np.array(cp, float)
        marks = [("claim", cid, cp)]
        reg = (fit.get("reg") or {}).get("code")
        best = [b["code"] for b in fit.get("best", [])[:2]]
        for code, kind in [(reg, "reg")] + [(b, "best") for b in best if b != reg]:
            p = pos("SIC:" + code) if code else None
            if p is not None:
                marks.append((kind, code, np.array(p, float)))
        d = np.linalg.norm(self.M - cp, axis=1)
        near = [int(u) for u in np.argsort(d)[:260] if int(u) not in set(top)]
        pts = np.vstack([self.M[top], np.array([m[2] for m in marks])])
        mu = cp
        _, _, vt = np.linalg.svd(pts - pts.mean(0), full_matrices=False)
        P2 = lambda X: (np.atleast_2d(X) - mu) @ vt[:2].T  # noqa: E731
        # centred on the claim. Distances are shown by rank: a concept's distance from the claim maps to its place in
        # the order of the claim's concepts' distances, so a few far-off concepts do not squash the rest into a dot.
        # Direction is kept; anything further than the furthest named concept sits on the edge.
        W_, H_, pad = 520, 360, 30
        rad = np.sort(np.linalg.norm(P2(self.M[top]), axis=1))
        knots_r = np.concatenate([[0.0], rad])
        knots_f = np.concatenate([[0.0], np.sqrt(np.linspace(0.08, 1.0, len(rad)))])

        def xy(p):
            r = float(np.hypot(p[0], p[1]))
            f = float(np.interp(r, knots_r, knots_f)) if r <= rad[-1] else 1.0
            ux, uy = (p[0] / r, p[1] / r) if r > 1e-12 else (0.0, 0.0)
            x = W_ / 2 + ux * f * (W_ / 2 - pad)
            y = H_ / 2 + uy * f * (H_ / 2 - pad)
            return round(x, 1), round(y, 1), r > rad[-1]
        concepts = []
        for j, u in enumerate(top):
            x, y, edge = xy(P2(self.M[u])[0])
            concepts.append(dict(self.concept(u), x=x, y=y, r=round(3 + 5 * (1 - j / len(top)), 1), edge=edge, label=False))
        faint = []
        for u, p in zip(near, P2(self.M[near])):
            x, y, edge = xy(p)
            if not edge:
                faint.append({"x": x, "y": y, "c": self.colour(u)})
        markers = []
        for j, (kind, ref, p) in enumerate(marks):
            x, y, edge = xy(P2(p)[0])
            if kind == "best" and j > 1 and any(m["kind"] == "best" for m in markers):
                kind = "next"
            label = ref if kind == "claim" else f"SIC {ref}"
            sub = {"claim": "this claim", "reg": "registered", "best": "best fit", "next": "next best fit"}[kind]
            markers.append({"kind": "best" if kind == "next" else kind, "x": x, "y": y, "label": label, "sub": sub, "edge": edge,
                            "title": self.sic.get(ref, {}).get("title", "") if kind != "claim" else ""})
        # labels: markers first, then the strongest concepts, skipping any that would overlap or leave the frame
        boxes = []

        def place(x, y, text, size):
            w, h = len(text) * size * 0.56, size + 3
            anchor = "start"
            x0 = x + 11
            if x0 + w > W_ - 4:
                anchor, x0 = "end", x - 11 - w
            y0 = y - h / 2
            if x0 < 4 or y0 < 2 or y0 + h > H_ - 2:
                return None
            if any(x0 < bx + bw and x0 + w > bx and y0 < by + bh and y0 + h > by for bx, by, bw, bh in boxes):
                return None
            boxes.append((x0, y0, w, h))
            return {"lx": round(x + 11 if anchor == "start" else x - 11, 1), "ly": round(y + size * 0.35, 1), "anchor": anchor}
        for m in markers:
            m.update(place(m["x"], m["y"], f'{m["label"]} · {m["sub"]}', 12) or {"lx": None})
        for n in concepts[:16]:
            spot = place(n["x"], n["y"], n["title"][:28], 11)
            if spot:
                n.update(spot, label=True)
        return {"w": W_, "h": H_, "concepts": concepts, "faint": faint, "markers": markers}

    def annotated(self, cid, c):
        """Each project's text with its linked terms marked: the company's words are shown unchanged, with the
        concept beside each one."""
        out = []
        for p, pr in enumerate(c["projects"]):
            ms = self.ment.get((cid, p), [])
            fields = []
            for k, text in enumerate(pr["fields"]):
                if not text:
                    continue
                spans = sorted((m for m in ms if m["para"] == k and m["how"] in ("unambiguous", "embedding", "unresolved", "generic")),
                               key=lambda m: m["span"][0])
                segs, at = [], 0
                for m in spans:
                    a, b = m["span"]
                    if a < at:
                        continue
                    segs.append({"t": text[at:a]})
                    segs.append(self.mark(m, text[a:b]))
                    at = b
                segs.append({"t": text[at:]})
                fields.append({"label": FIELD_LABELS[k], "segs": segs})
            out.append({"name": pr["name"], "fields": fields})
        return out

    def mark(self, m, surface):
        how = m["how"]
        cands = sorted(m.get("cands", []), key=lambda x: -(x[3] or 0))
        pid = m.get("page_id") or m.get("generic")
        u = self.row_of_pid.get(pid)
        alts = [x[1] for x in cands if x[0] != pid][:3]
        seg = {"t": surface, "how": how, "n": len(cands), "alts": alts}
        if u is not None and how != "unresolved":
            seg.update(self.concept(u))
        elif how == "unresolved":
            seg["title"] = None
        else:
            seg["title"] = m.get("title")
            seg["colour"] = OUTSIDE_COLOUR
        return seg

    def ambiguous_here(self, projects):
        """Words in this claim with more than one possible Wikipedia meaning: which was chosen, what else it could
        be, and what it means in other returns and industry codes."""
        seen, rows = set(), []
        for p in projects:
            for f in p["fields"]:
                for s in f["segs"]:
                    if s.get("how") != "embedding" or s.get("n", 0) < 2 or "u" not in s:
                        continue
                    key = s["t"].lower().rstrip("s")
                    if key in seen:
                        continue
                    seen.add(key)
                    elsewhere = []
                    d = self.dis_by_word.get(word_key(s["t"]))
                    if d:
                        for x in d["senses"]:
                            if x["node"] != s["u"]:
                                elsewhere.append(dict(self.concept(x["node"]), docs=x["docs"],
                                                      ex=[e["doc"] for e in x["ex"]][:3]))
                    rows.append({"word": s["t"], "chosen": {k: s[k] for k in ("u", "title", "desc", "colour", "wiki")},
                                 "alts": s["alts"], "elsewhere": elsewhere[:3]})
        rows.sort(key=lambda r: (-len(r["elsewhere"]), r["word"].lower()))
        return rows[:14]

    # ------------------------------------------------------------------ site page
    def site_page(self):
        if not self.ok:
            return None

        def sense(x):
            return dict(self.concept(x["node"]), docs=x["docs"], ex=x["ex"], sic=x.get("sic", []))
        words = [{"w": w["w"], "cross": w["cross_area"], "senses": [sense(x) for x in w["senses"]]}
                 for w in self.dis["words"] if w["cross_area"]][:18]
        concepts = [{"c": self.concept(x["node"]), "forms": x["forms"], "docs": x["docs"]} for x in self.dis["concepts"][:18]]
        fits = [c["fit"] for c in self.claims.values() if c.get("fit")]
        disagree = [(cid, c["fit"]) for cid, c in self.claims.items() if c.get("fit") and c["fit"].get("words")
                    and c["fit"]["words"][0]["code"] != c["fit"]["best"][0]["code"]]
        regs = [f["reg"] for f in fits if f.get("reg")]
        examples = []
        for cid, f in disagree:
            wcode = f["words"][0]["code"]
            examples.append({"cid": cid, "company": self.claims[cid]["company"], "word": self.sic_info(wcode),
                             "drivers": f["words"][0]["drivers"][:4], "meaning": self.sic_info(f["best"][0]["code"]),
                             "reg": f.get("reg", {}).get("code")})
        examples.sort(key=lambda e: (e["reg"] is None, e["cid"]))
        wd = json.loads((ROOT / "data/sic/wikidata_nace.json").read_text()) if (ROOT / "data/sic/wikidata_nace.json").exists() else {}
        n_linked = sum(1 for k in self.sic if self.sec.get("SIC:" + k, {}).get("w"))
        return {
            "words": words, "concepts": concepts, "n_words": self.dis.get("n_words_multi"),
            "n_concepts": self.dis.get("n_concepts_multi"),
            "n_claims": len(self.claims), "n_fit": len(fits), "n_disagree": len(disagree), "examples": examples[:14],
            "reg_median": int(np.median([r["rank"] for r in regs])) if regs else None,
            "reg_word_median": int(np.median([r["word_rank"] for r in regs])) if regs else None,
            "reg_top10": sum(r["rank"] <= 10 for r in regs), "n_reg": len(regs),
            "n_sic": len(self.sic), "n_sic_linked": n_linked,
            "sic_concepts_mean": round(float(np.mean([len(self.sec.get("SIC:" + k, {}).get("w", {})) for k in self.sic])), 1),
            "wd_reached": len(wd), "wd_class": sum(1 for c, v in wd.items() if any(x["level"] == c[:4] for x in v)),
        }


def word_key(surface):   # as explore.py
    w = surface.lower().replace("-", " ").strip()
    return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w
