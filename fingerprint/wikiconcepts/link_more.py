# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Link more text to Wikipedia concepts with the same linker as link.py, leaving concepts.jsonl untouched.

    uv run fingerprint/wikiconcepts/link_more.py large    # 88 large-company returns -> concepts_large.jsonl
    uv run fingerprint/wikiconcepts/link_more.py sic      # UK SIC 2007 codes      -> concepts_sic.jsonl
    uv run fingerprint/wikiconcepts/link_more.py trade    # the company's own description of its trade (packs)
                                                          #                        -> concepts_trade.jsonl

Same mention finding, candidate filters and disambiguation as link.py (imported, not copied), same embedding cache.
Generic vocabulary: a concept marked generic in concepts.jsonl (linked in claims of 5+ sectors) is generic here too,
so the fingerprints of the new documents are comparable with the 171 AIF claims'.

SIC documents (data/sic/sic2007.json, ONS UK SIC 2007): one per 5-digit code. Paragraphs are the title, the
explanatory note's "includes" text and the ONS alphabetical index entries for the code. The "excludes" text is
not linked: it names activities that belong to *other* codes, so its concepts would point the wrong way.

Trade documents (kg/data/trade/<claim>.json, written by kg/extract_trade.py): the company's own words about its
business, quoted from the claim pack.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import link as L  # noqa: E402

ROOT = HERE.parents[1]


def large_records():
    """The 88 large-company returns in the shape of data/aif_cohort/claims.jsonl records (tool-visible fields only)."""
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    out = []
    for c in spec["companies"]:
        for y in c["years"]:
            p = ROOT / "data/large_cohort/companies" / c["slug"] / str(y["fy"]) / "aif.json"
            if not p.exists():
                continue
            rows = json.loads(p.read_text())
            rows = rows.get("projects", rows) if isinstance(rows, dict) else rows
            f = y["financials"]
            out.append({"claim_id": y["claim_id"], "company_name": c["name"], "sector": c["sector"],
                        "sic_code": c["sic"], "scheme": y["scheme"], "cohort": "large",
                        "accounting_period_start": y["period_start"], "accounting_period_end": y["period_end"],
                        "employees": f.get("headcount"), "turnover": f.get("turnover_gbp"),
                        "total_qualifying_expenditure": y["qe"], "claimed_benefit": y["credit"],
                        "costs": y["cost_categories"], "agent_firm": c["adviser_name"], "projects": rows})
    return out


def large_docs():
    spec = json.loads((ROOT / "data/large_cohort/spec.json").read_text())
    docs = []
    for c in spec["companies"]:
        for y in c["years"]:
            p = ROOT / "data/large_cohort/companies" / c["slug"] / str(y["fy"]) / "aif.json"
            if not p.exists():
                continue
            rows = json.loads(p.read_text())
            rows = rows.get("projects", rows) if isinstance(rows, dict) else rows
            for pi, r in enumerate(rows):
                docs.append({"claim_id": y["claim_id"], "source": "aif", "project": pi,
                             "paras": [(f, L.norm_text(str(r.get(f) or ""))) for f in L.FIELDS]})
    return docs


def sic_docs():
    codes = json.loads((ROOT / "data/sic/sic2007.json").read_text())
    docs = []
    for s in codes:
        paras = [("title", L.norm_text(s["title"]))]
        if s.get("includes"):
            paras.append(("includes", L.norm_text(s["includes"])))
        if s.get("index_entries"):
            paras.append(("index", L.norm_text("; ".join(s["index_entries"]))))
        docs.append({"claim_id": "SIC:" + s["code"], "source": "sic", "project": None, "paras": paras})
    return docs


def trade_docs():
    docs = []
    for p in sorted((ROOT / "kg/data/trade").glob("*.json")):
        t = json.loads(p.read_text())
        if t.get("trade"):
            docs.append({"claim_id": p.stem, "source": "trade", "project": None,
                         "paras": [("trade", L.norm_text(t["trade"]))]})
    return docs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["large", "sic", "trade"])
    ap.add_argument("--aliases", default=str(Path.home() / "data/wikipedia/20261101/aliases.sqlite"))
    a = ap.parse_args()
    docs = {"large": large_docs, "sic": sic_docs, "trade": trade_docs}[a.what]()
    lex = L.Lexicon(Path(a.aliases).expanduser())
    norms = set()
    for d in docs:
        for _, text in d["paras"]:
            norms.update(n for _, _, n in L.ngrams(*L.tokens_of(text)))
    norms |= {v for v in map(L.us_variant, sorted(norms)) if v}
    lex.load(norms)
    cache = L.EmbedCache(HERE / "cache" / "embeddings.sqlite")
    stats = Counter()
    out = L.link(docs, lex, cache, stats)
    generic = set()
    for line in (HERE / "concepts.jsonl").open(encoding="utf-8"):
        generic.update(m["generic"] for m in json.loads(line)["mentions"] if m.get("generic"))
    for o in out:
        for m in o["mentions"]:
            if m["page_id"] in generic:
                m["generic"] = m["page_id"]
                m["page_id"], m["title"], m["how"] = None, None, "generic"
    L.write_jsonl(HERE / f"concepts_{a.what}.jsonl", out)
    how = Counter(m["how"] for o in out for m in o["mentions"])
    print(json.dumps({"documents": len(out), "mentions": dict(how), "api_calls": cache.api_calls,
                      "tokens": cache.tokens_this_run}, indent=1))


if __name__ == "__main__":
    main()
