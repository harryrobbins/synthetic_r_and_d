"""One-off: de-duplicate names that the ten parallel company designers chose independently.

Programme codenames, people and places that collided across companies (or with cohorts 1-3) would create
spurious cross-claim links. Each company keeps or renames per the map below (whole-word, case variants).
Intentional shared names are untouched: the HELIX transfer (Haltby, Okonjo, Brekke), the shared advisers.
Usage: python3 scripts/large_cohort/rename_collisions.py   (idempotent)
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "data" / "large_cohort" / "companies"
CODENAMES = {  # company: {OLD: NEW}; title-case variants handled automatically
    "cindral": {"MERIDIAN": "OPALINE", "SENTINEL": "WATCHTOWER", "HALCYON": "VEILMIST", "LANTERN": "LAMPLIGHTER",
                "BASTION": "PORTCULLIS", "TIDEWAY": "SLIPSTREAM", "KEYSTONE": "LINCHPIN"},
    "lumarch": {"MERIDIAN": "CANTILEVER", "HALCYON": "EMBERLIGHT", "LANTERN": "FOXGLOVE", "KESTREL": "MERLINWAVE"},
    "ostmark": {"KESTREL": "SWIFTCURRENT"},
    "veltrane": {"MERIDIAN": "TAMARISK", "SENTINEL": "BULWARK", "KESTREL": "OSPREYLINE", "LANTERN": "CANDLEWICK",
                 "HALCYON": "KINGFISHER"},
    "voltaine": {"MERIDIAN": "STATOR", "SENTINEL": "FIREBREAK", "ATLAS": "ALMANAC"},
    "amberlay": {"SENTINEL": "TRIPLOCK", "HALCYON": "SOLSTICE", "LANTERN": "PRISMATIC"},
}
PLAIN = {  # exact strings
    "cindral": {"Pellow Finance": "Pelbrook Finance", "Pellow": "Pelbrook", "Northgate": "Northcrest",
                "Northmoor": "Ellismoor", "Harrowmere": "Thrushmere", "Tomasz Wieczorek": "Marek Wieczny",
                "Achterberg": "Brandsma"},
    "lumarch": {"Dr Kofi Mensah": "Dr Kojo Amankwah", "Kofi Mensah": "Kojo Amankwah", "Mensah": "Amankwah",
                "Dr Tomasz Wierzbicki": "Dr Pawel Grabowski", "Tomasz Wierzbicki": "Pawel Grabowski",
                "Wierzbicki": "Grabowski", "Daniel Okafor": "Daniel Ekwueme"},
    "ostmark": {"Dr Priya Ramanathan": "Dr Anjali Subramaniam", "Priya Ramanathan": "Anjali Subramaniam",
                "Ramanathan": "Subramaniam", "Kelbridge": "Kelstone"},
    "voltaine": {"Dr Priya Ramanathan": "Dr Revathi Iyengar", "Priya Ramanathan": "Revathi Iyengar",
                 "Ramanathan": "Iyengar", "Tomasz Wierzbicki": "Tadeusz Bielawski", "Wierzbicki": "Bielawski",
                 "Kestrel Quay": "Plover Quay", "Achterberg": "Halvorsen"},
    "amberlay": {"Harrowfield": "Haverfield", "Kestrel Quay": "Sandpiper Quay", "Northgate": "Northwold",
                 "Dr Helena Strand": "Dr Helena Vasquez-Ridley", "Gareth Llewellyn": "Gareth Pryderi",
                 "Calderbridge": "Calvermoor", "Achterberg": "Hartigan"},
    "arkwell": {"Dr Priya Ramanathan": "Dr Meenakshi Raghavan", "Priya Ramanathan": "Meenakshi Raghavan",
                "Ramanathan": "Raghavan", "Dr Kofi Mensah": "Dr Ebo Quansah", "Kofi Mensah": "Ebo Quansah",
                "Mensah": "Quansah", "Dr Tomasz Wierzbicki": "Dr Jakub Sobczak", "Tomasz Wierzbicki": "Jakub Sobczak",
                "Wierzbicki": "Sobczak", "Dr Fiona Gallacher": "Dr Fiona Laidlaw", "Gallacher": "Laidlaw",
                "Rachel Ingham": "Rachel Dunstable", "Achterberg": "Oosterhuis"},
    "kestrelfall": {"Dr Tomasz Wierzbicki": "Dr Bartosz Lewandowicz", "Tomasz Wierzbicki": "Bartosz Lewandowicz",
                    "Wierzbicki": "Lewandowicz", "Priya Venkataraman": "Priya Raghunathan",
                    "Venkataraman": "Raghunathan"},
    "pellucid": {"Harrowfield": "Ashenfield", "Northgate": "Northwick", "Tomasz Wierzbicki": "Tomasz Kaczmarczyk",
                 "Wierzbicki": "Kaczmarczyk", "Wexcombe": "Wexholt"},
    "ferngrove": {"Harrowfield": "Larchfield", "Northmoor": "Fellmoor", "Bethany Coles": "Bethany Colwyn",
                  "Simon Achterberg": "Simon Vreeland", "Achterberg": "Vreeland", "Calderwick": "Ambleworth",
                  "Brightwell": "Brightmead"},
}


def apply(text, slug):
    for old, new in CODENAMES.get(slug, {}).items():
        text = re.sub(rf"\b{old}\b", new, text)
        text = re.sub(rf"\b{old.title()}\b", new.title(), text)
    for old, new in sorted(PLAIN.get(slug, {}).items(), key=lambda kv: -len(kv[0])):
        text = re.sub(rf"\b{re.escape(old)}\b", new, text)
    return text


def main():
    for slug in sorted(set(CODENAMES) | set(PLAIN)):
        for f in ("bible.md", "bible.json"):
            p = BASE / slug / f
            t = p.read_text()
            n = apply(t, slug)
            if f.endswith(".json"):
                json.loads(n)  # must still parse
            if n != t:
                p.write_text(n)
                print(f"{slug}/{f}: renamed")


if __name__ == "__main__":
    main()
