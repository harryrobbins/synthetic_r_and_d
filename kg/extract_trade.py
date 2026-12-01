"""The company's own description of its trade, quoted from each long-form claim pack (71 packs).

    python3 kg/extract_trade.py [--only C05 C08] [--workers 6]

Writes kg/data/trade/<claim>.json: {"trade": verbatim quote, "sic_stated": "62090" | null, "_source_pack": path}.
The quote must appear in the pack word for word (whitespace and markdown emphasis aside), or the call is retried.
Used to compare what a company says it does with the R&D it claims (CTA 2009 s1042: relevant R&D is R&D related
to the company's trade), alongside the registered SIC code where the return gives one. Cached by llm_json.
"""
import argparse
import concurrent.futures as cf
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
from common import llm_json  # noqa: E402

OUT = ROOT / "kg" / "data" / "trade"
RAW = ROOT / "kg" / "data" / "trade_raw"
MODEL = "gemini/gemini-3.7-flash"

SYSTEM = """You read UK R&D tax relief claim packs. Copy text exactly as written. Return only a JSON object."""
USER = """From the claim pack below, copy the passage in which the company describes its own business: what it
does or sells as its trade, and for whom. Not the R&D projects, not the claim, not the agent.

Return {{"trade": "<one to three consecutive sentences copied word for word from the pack, at most 80 words>",
         "sic_stated": "<the 5-digit SIC code if the pack states one, else null>"}}
If the pack never describes the business, return {{"trade": null, "sic_stated": null}}.

PACK:
{pack}"""


def norm(s):
    s = re.sub(r"[*_`|>#]", " ", s)
    s = s.replace("’", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def check(text):
    low = norm(text)

    def f(obj):
        t = obj.get("trade")
        if t and norm(t) not in low:
            raise ValueError("quote not found verbatim in the pack")
        s = obj.get("sic_stated")
        if s and not re.fullmatch(r"\d{5}", str(s)):
            raise ValueError("sic_stated is not a 5-digit code")
    return f


def extract(item):
    cid, path = item
    text = path.read_text()
    obj = llm_json("trade-" + cid, SYSTEM, USER.format(pack=text), model=MODEL, max_tokens=2000,
                   check=check(text), meta={"pack": str(path.relative_to(ROOT))}, raw_dir=RAW)
    obj["_source_pack"] = str(path.relative_to(ROOT))
    (OUT / f"{cid}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False))
    return cid, (obj.get("trade") or "")[:90], obj.get("sic_stated")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    items = []
    for p in sorted((ROOT / "kg/data/packs").glob("*.json")):
        cid = p.stem
        if a.only and cid not in a.only:
            continue
        items.append((cid, ROOT / json.loads(p.read_text())["_source_pack"]))
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(extract, it): it[0] for it in items}
        for f in cf.as_completed(futs):
            try:
                print(*f.result(), sep=" | ")
            except Exception as e:  # noqa: BLE001
                print(futs[f], "FAILED", e, file=sys.stderr)


if __name__ == "__main__":
    main()
