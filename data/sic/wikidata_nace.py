"""Wikidata's links from industry classification codes to English Wikipedia articles.

    python3 -I data/sic/wikidata_nace.py [--refresh]

UK SIC 2007 is NACE Rev. 2 down to the 4-digit class (the 5th digit is a UK subclass). Wikidata has an item for
most NACE codes (property P4496) and ISIC Rev. 4 codes (P1796), but very few of those items have an English
Wikipedia article. So two routes are kept:
  direct  the NACE/ISIC item itself has an enwiki article (e.g. 70.22 -> Management consulting)
  hop     one statement away: the item's "product or material produced" (P1056), "subclass of" (P279),
          "has part" (P527), "said to be the same as" (P460), "industry" (P452), "facet of" (P1269) or
          "main subject" (P921) has an enwiki article (e.g. 27.9 -> Capacitor, Uninterruptible power supply)
ISIC Rev. 4 classes equal NACE Rev. 2 classes for most codes at 4 digits; used only where NACE has no link.

Writes data/sic/wikidata_nace.json: {sic5: [{"title", "route": direct|hop|isic, "via": property, "level": code}]}
for every 5-digit SIC code whose class, group or division has a link. Raw query results go to raw_wikidata/.
Source: Wikidata (CC0), query.wikidata.org.
"""
import csv
import json
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw_wikidata"
UA = "rd-research-prototype/0.1 (generic client)"
PROPS = {"P1056": "product or material produced", "P279": "subclass of", "P527": "has part",
         "P460": "said to be the same as", "P452": "industry", "P1269": "facet of", "P921": "main subject"}
Q = {
    "nace_direct": """SELECT ?item ?code ?article WHERE { ?item wdt:P4496 ?code .
        ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> }""",
    "isic_direct": """SELECT ?item ?code ?article WHERE { ?item wdt:P1796 ?code .
        ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> }""",
    # every direct statement to an item with an enwiki article; the properties are filtered here, not in the query
    # (a VALUES filter on the property makes the endpoint time out)
    "nace_hop": """SELECT ?code ?prop ?article WHERE { ?item wdt:P4496 ?code . ?item ?p ?o .
        ?prop wikibase:directClaim ?p .
        ?article schema:about ?o ; schema:isPartOf <https://en.wikipedia.org/> }""",
    "nace_items": """SELECT (COUNT(DISTINCT ?item) AS ?n) WHERE { ?item wdt:P4496 ?code }""",
}


def fetch(name, refresh):
    p = RAW / f"{name}.csv"
    if refresh or not p.exists():
        url = "https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"query": Q[name]})
        req = urllib.request.Request(url, headers={"Accept": "text/csv", "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            p.write_bytes(r.read())
    return list(csv.DictReader(p.open(encoding="utf-8")))


def title(url):
    return urllib.parse.unquote(url.rsplit("/wiki/", 1)[1]).replace("_", " ")


def digits(code):
    return code.replace(".", "").strip()


def main():
    refresh = "--refresh" in sys.argv
    RAW.mkdir(exist_ok=True)
    codes = [s["code"] for s in json.loads((HERE / "sic2007.json").read_text())]
    links = defaultdict(list)   # nace digits (2-4) -> [(title, route, via)]
    for r in fetch("nace_direct", refresh):
        links[digits(r["code"])].append((title(r["article"]), "direct", "NACE item"))
    for r in fetch("nace_hop", refresh):
        pid = r["prop"].rsplit("/", 1)[1]
        if pid not in PROPS:
            continue
        links[digits(r["code"])].append((title(r["article"]), "hop", PROPS[pid]))
    for r in fetch("isic_direct", refresh):
        d = digits(r["code"])
        if d.isdigit() and not any(x[1] != "isic" for x in links.get(d, [])):
            links[d].append((title(r["article"]), "isic", "ISIC Rev. 4 item"))
    n_items = int(fetch("nace_items", refresh)[0]["n"])
    out = {}
    for c in codes:
        rows, seen = [], set()
        for lev in (c[:4], c[:3], c[:2]):
            for t, route, via in links.get(lev, []):
                if t not in seen and not t.startswith(("Category:", "List of", "Template:")):
                    seen.add(t)
                    rows.append({"title": t, "route": route, "via": via, "level": lev})
        if rows:
            out[c] = rows
    (HERE / "wikidata_nace.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    direct = sum(1 for v in links.values() if any(x[1] == "direct" for x in v))
    print(json.dumps({"nace_items": n_items, "nace_codes_with_direct_article": direct,
                      "nace_codes_with_any_link": len(links), "sic_codes_reached": len(out),
                      "sic_codes_reached_at_class_level": sum(1 for c, v in out.items() if any(x["level"] == c[:4] for x in v)),
                      "sic_codes": len(codes)}, indent=1))


if __name__ == "__main__":
    main()
