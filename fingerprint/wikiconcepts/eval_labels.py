# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Score linker output against a hand-labelled mention sample.

    uv run fingerprint/wikiconcepts/eval_labels.py                       # current concepts.jsonl vs dev labels
    uv run fingerprint/wikiconcepts/eval_labels.py --grid                # sweep the choice parameters (no API)
    uv run fingerprint/wikiconcepts/eval_labels.py --lam 0.01 --beta 0.1 --tau 0.25 --spread 4 --list

Inputs: a labels file (jsonl: id, verdict link / none_correct / not_a_concept, page_id, confidence), the sample it
labels (csv in label_sample.csv format; row i is id m{i:03d}), and the blind sample jsonl (the candidates the labeller
saw). Each labelled mention is located in the AIF text from its context snippet and matched to the mention in
concepts.jsonl that overlaps it. The choice is recomputed from the stored candidate cosines with link.choose(), and the
sector-spread filter from concepts.jsonl + concepts_longform.jsonl, so any parameter setting is scored without API calls.

Outcomes per labelled mention:
  link (gold page g)  : right (chosen g) / wrong (another page) / removed (mention gone, unresolved, nil or generic)
  not_a_concept       : kept_junk (still linked) / removed_junk
  none_correct        : still_wrong (linked to a page the labeller saw and rejected) / new_unverified (linked to a
                        page that was not among the labelled candidates; needs a look) / removed_wrong
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import link as L  # noqa: E402


def load(path):
    return [json.loads(line) for line in Path(path).open(encoding="utf-8")]


def locate(rows, recs):
    """For each sample row: (claim_id, project, field, start, end) in the AIF text, or None."""
    by = {r["claim_id"]: r for r in recs}
    out = []
    for r in rows:
        ctx = r["context"]
        a, b = ctx.index("[["), ctx.index("]]")
        left, surf, right = ctx[:a], ctx[a + 2:b], ctx[b + 2:]
        hit = None
        for pi, p in enumerate(by[r["claim_id"]]["projects"]):
            text = L.norm_text(str(p.get(r["field"]) or "")).replace("\n", " ")
            i = text.find(left + surf + right)
            if i >= 0:
                s = i + len(left)
                hit = (r["claim_id"], pi, r["field"], s, s + len(surf))
                break
        out.append(hit)
    return out


def chooser(lam, margin, beta, tau, spread, docs_all, sector):
    """page id chosen per mention (id(m) -> pid or None) under the given parameters."""
    pick = {}
    for d in docs_all:
        for m in d["mentions"]:
            pick[id(m)] = L.choose(m["cands"], lam, margin, beta, tau)[0]
    if spread < 99:
        sp = defaultdict(set)
        for d in docs_all:
            for m in d["mentions"]:
                if pick[id(m)] is not None:
                    sp[pick[id(m)]].add(sector[d["claim_id"]])
        gen = {p for p, s in sp.items() if len(s) >= spread}
        for k, v in pick.items():
            if v in gen:
                pick[k] = None
    return pick


def score(rows, labels, blind, where, aif_index, pick, soft=False):
    res = defaultdict(Counter)
    detail = []
    for i, (r, lab, bl, w) in enumerate(zip(rows, labels, blind, where)):
        if soft and lab["confidence"] == "low":
            continue
        kind = r["sample"]
        m = None
        if w:
            for mm in aif_index.get((w[0], w[1], w[2]), []):
                if mm["span"][0] < w[4] and w[3] < mm["span"][1]:
                    m = mm
                    break
        pid = pick[id(m)] if m is not None else None
        v = lab["verdict"]
        seen = {c["page_id"] for c in bl["candidates"]}
        if v == "link":
            o = "removed" if pid is None else "right" if pid == lab["page_id"] else "wrong"
        elif v == "not_a_concept":
            o = "removed_junk" if pid is None else "kept_junk"
        else:
            o = "removed_wrong" if pid is None else "still_wrong" if pid in seen else "new_unverified"
        res[kind][o] += 1
        detail.append((i, kind, v, o, r["surface"], m["surface"] if m else None, pid,
                       (m and next((c[1] for c in m["cands"] if c[0] == pid), None)), lab["note"][:80]))
    return res, detail


def before(rows, labels, soft=False):
    res = defaultdict(Counter)
    for r, lab in zip(rows, labels):
        if soft and lab["confidence"] == "low":
            continue
        v, pid = lab["verdict"], int(r["chosen_page_id"])
        o = ("right" if pid == lab["page_id"] else "wrong") if v == "link" else \
            "kept_junk" if v == "not_a_concept" else "still_wrong"
        res[r["sample"]][o] += 1
    return res


ORDER = ["right", "wrong", "removed", "kept_junk", "removed_junk", "still_wrong", "new_unverified", "removed_wrong"]


def table(title, res):
    lines = [f"**{title}**\n", "| sample | " + " | ".join(ORDER) + " | linked | precision of kept links |",
             "|---|" + "---|" * (len(ORDER) + 2)]
    for kind in ("unambiguous", "ambiguous", "all"):
        c = sum(res.values(), Counter()) if kind == "all" else res[kind]
        linked = c["right"] + c["wrong"] + c["kept_junk"] + c["still_wrong"] + c["new_unverified"]
        prec = c["right"] / linked if linked else 0
        lines.append(f"| {kind} | " + " | ".join(str(c[o]) for o in ORDER) + f" | {linked} | {prec:.2f} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--concepts", default=str(HERE / "concepts.jsonl"))
    ap.add_argument("--longform", default=str(HERE / "concepts_longform.jsonl"))
    ap.add_argument("--labels", default=str(HERE / "labels" / "labels.jsonl"))
    ap.add_argument("--sample", default=str(HERE / "labels" / "label_sample.frozen.csv"))
    ap.add_argument("--blind", default=str(HERE / "labels" / "blind_sample.jsonl"))
    ap.add_argument("--lam", type=float, default=L.LAMBDA)
    ap.add_argument("--margin", type=float, default=L.MARGIN)
    ap.add_argument("--beta", type=float, default=L.BETA)
    ap.add_argument("--tau", type=float, default=L.TAU)
    ap.add_argument("--spread", type=int, default=L.SECTOR_SPREAD)
    ap.add_argument("--grid", action="store_true")
    ap.add_argument("--list", action="store_true", help="print every labelled mention's outcome")
    ap.add_argument("--markdown", action="store_true", help="print before/after tables as markdown")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.sample, encoding="utf-8")))
    labels, blind = load(args.labels), load(args.blind)
    assert [x["id"] for x in labels] == [f"m{i:03d}" for i in range(len(rows))] == [x["id"] for x in blind]
    recs = L.load_records()
    sector = {r["claim_id"]: r.get("sector") or "(cohort 1)" for r in recs}
    where = locate(rows, recs)
    aif = load(args.concepts)
    docs_all = aif + (load(args.longform) if Path(args.longform).exists() else [])
    aif_index = defaultdict(list)
    for d in aif:
        for m in d["mentions"]:
            aif_index[(d["claim_id"], d["project"], m["field"])].append(m)
    if args.grid:
        print("lam margin beta tau spread | right wrong removed | kept_junk removed_junk | still_wrong new removed_wrong "
              "| precision")
        for lam, mg, beta, tau, sp in product([0, 0.01, 0.02], [0, 0.01, 0.02], [0, 0.05, 0.1, 0.2],
                                              [0, 0.2, 0.25, 0.3], [99, 5, 4, 3]):
            res, _ = score(rows, labels, blind, where, aif_index, chooser(lam, mg, beta, tau, sp, docs_all, sector))
            c = sum(res.values(), Counter())
            linked = c["right"] + c["wrong"] + c["kept_junk"] + c["still_wrong"] + c["new_unverified"]
            print(f"{lam} {mg} {beta} {tau} {sp} | {c['right']} {c['wrong']} {c['removed']} | {c['kept_junk']} "
                  f"{c['removed_junk']} | {c['still_wrong']} {c['new_unverified']} {c['removed_wrong']} | "
                  f"{c['right'] / max(1, linked):.3f}")
        return
    pick = chooser(args.lam, args.margin, args.beta, args.tau, args.spread, docs_all, sector)
    res, detail = score(rows, labels, blind, where, aif_index, pick)
    ress, _ = score(rows, labels, blind, where, aif_index, pick, soft=True)
    print(f"located {sum(w is not None for w in where)}/{len(rows)} labelled mentions in the text; parameters "
          f"lam={args.lam} margin={args.margin} beta={args.beta} tau={args.tau} spread={args.spread}\n")
    print(table("Before (the sampled links as labelled)", before(rows, labels)) + "\n")
    print(table("After (current concepts.jsonl)", res) + "\n")
    print(table("After, low-confidence labels left out", ress) + "\n")
    if args.list:
        for x in detail:
            print(*x, sep=" | ")
    else:
        for x in detail:
            if x[3] in ("new_unverified", "wrong", "removed"):
                print(*x, sep=" | ")


if __name__ == "__main__":
    main()
