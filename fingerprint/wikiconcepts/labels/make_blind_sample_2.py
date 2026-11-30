# /// script
# requires-python = ">=3.11"
# ///
# Build labels/blind_sample_2.jsonl from label_sample_2.csv: mention, context, sector, all candidates (sorted by
# title so the pipeline's choice is not signalled). Same format as labels/blind_sample.jsonl.
import csv, json, sqlite3, collections
from pathlib import Path
H = Path(__file__).resolve().parents[1]
db = sqlite3.connect("file:" + str(Path.home() / "data/wikipedia/20261101/aliases.sqlite") + "?mode=ro", uri=True)
ms = collections.defaultdict(list)
for line in open(H / "concepts.jsonl", encoding="utf-8"):
    o = json.loads(line)
    for m in o["mentions"]:
        ms[(o["claim_id"], m["surface"], m["page_id"])].append(m)
rows = list(csv.DictReader(open(H / "label_sample_2.csv", encoding="utf-8")))
amb = 0
with open(H / "labels/blind_sample_2.jsonl", "w", encoding="utf-8") as fh:
    for i, r in enumerate(rows):
        cand_sets = {tuple(sorted(c[0] for c in m["cands"])) for m in ms[(r["claim_id"], r["surface"], int(r["chosen_page_id"]))]}
        assert cand_sets, r
        if len(cand_sets) > 1:
            amb += 1
        ids = max(cand_sets, key=len) if len(cand_sets) > 1 else next(iter(cand_sets))
        assert len(ids) == int(r["n_candidates"]) or len(cand_sets) > 1, (r, ids)
        cands = [{"page_id": p, "title": t, "description": d or ""} for p, t, d in
                 (db.execute("select page_id,title,short_desc from article where page_id=?", (p,)).fetchone() for p in ids)]
        cands.sort(key=lambda c: c["title"].lower())
        fh.write(json.dumps({"id": f"m{i:03d}", "sector": r["sector"], "surface": r["surface"],
                             "context": r["context"], "candidates": cands}, ensure_ascii=False) + "\n")
print("rows", len(rows), "mentions with differing candidate sets", amb)
