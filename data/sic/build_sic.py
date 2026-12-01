#!/usr/bin/env python3
"""Build data/sic/sic2007.json from the untouched source files in data/sic/raw/.

Run from anywhere:
    uv run --with openpyxl --with pdfplumber python -I data/sic/build_sic.py

Inputs (raw/):
  SIC07_CH_condensed_list_en.csv                      Companies House condensed list (the codes companies register)
  publisheduksicsummaryofstructureworksheet.xlsx      ONS summary of structure (hierarchy + titles)
  uksic2007webamend8531.pdf                           ONS structure and explanatory notes (includes/excludes text)
  uksic2007indexeswithaddendumdecember2022newformatsept20241.xlsx   ONS alphabetical index (addenda already merged)
  companies_house_sic_page.html                       Companies House web list (only used to cross-check the CSV)
"""
import csv
import difflib
import json
import re
import sys
from pathlib import Path

import openpyxl
import pdfplumber

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
CH_CSV = RAW / "SIC07_CH_condensed_list_en.csv"
CH_HTML = RAW / "companies_house_sic_page.html"
STRUCT_XLSX = RAW / "publisheduksicsummaryofstructureworksheet.xlsx"
NOTES_PDF = RAW / "uksic2007webamend8531.pdf"
INDEX_XLSX = RAW / "uksic2007indexeswithaddendumdecember2022newformatsept20241.xlsx"
OUT = HERE / "sic2007.json"


def norm(s):
    """Normalise a title for comparison: lowercase, letters/digits only, 'n.e.c.' == 'nec'."""
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


def clean_ws(s):
    return re.sub(r"\s+", " ", str(s)).strip()


# --------------------------------------------------------------------------- Companies House
def load_ch():
    with open(CH_CSV, encoding="utf-8-sig", newline="") as f:
        rows = [(r["SIC Code"].strip(), clean_ws(r["Description"])) for r in csv.DictReader(f)]
    assert all(re.fullmatch(r"\d{5}", c) for c, _ in rows)
    html = CH_HTML.read_text(encoding="utf-8", errors="replace")
    html_codes = set(re.findall(r"<td[^>]*>\s*(\d{5})\s*</td>", html))
    if html_codes != {c for c, _ in rows}:
        print("WARNING: CH HTML page and CSV differ:", html_codes ^ {c for c, _ in rows}, file=sys.stderr)
    return rows


# --------------------------------------------------------------------------- ONS structure
def load_structure():
    wb = openpyxl.load_workbook(STRUCT_XLSX, read_only=True)
    ws = wb["reworked structure"]
    sections, divisions, groups, classes, subclasses = {}, {}, {}, {}, {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        desc, sec, div, grp, cls, sub = (clean_ws(x) if x is not None else "na" for x in row[:6])
        if desc == "na" or sec == "na":
            continue
        if div == "na":
            sections[sec] = desc
        elif grp == "na":
            divisions[div] = (sec, desc)
        elif cls == "na":
            groups[grp] = desc
        elif sub == "na":
            classes[cls] = desc
        else:
            subclasses[sub] = desc
    return sections, divisions, groups, classes, subclasses


# --------------------------------------------------------------------------- ONS explanatory notes (PDF)
HEAD_RES = [
    ("section", re.compile(r"^Section ([A-U]) (.+)$")),
    ("subclass", re.compile(r"^(\d{2}\.\d{2}/\d) (.+)$")),
    ("class", re.compile(r"^(\d{2}\.\d{2}) (.+)$")),
    ("group", re.compile(r"^(\d{2}\.\d) (.+)$")),
    ("division", re.compile(r"^(\d{2}) (.+)$")),
]


def pdf_code_to_key(level, code):
    if level == "section":
        return code
    return code.replace(".", "").replace("/", "")  # 62.01/2 -> 62012, 62.01 -> 6201, 62.0 -> 620


def pdf_lines():
    """Body text lines of the explanatory-notes part of the PDF, with running headers,
    page numbers and the large section side-tab letters removed."""
    out = []
    with pdfplumber.open(NOTES_PDF) as pdf:
        started = False
        for page in pdf.pages:
            h = page.height
            body = page.filter(
                lambda o: o.get("object_type") != "char"
                or (o.get("size", 0) < 12 and o["top"] > 35 and o["bottom"] < h - 40)
            )
            text = body.extract_text() or ""
            lines = [l.rstrip() for l in text.split("\n")]
            if not started:
                # the notes start at "Section A Agriculture..." after the summary of structure
                for i, l in enumerate(lines):
                    if l.startswith("Section A Agriculture") and "This section includes" in text:
                        started = True
                        lines = lines[i:]
                        break
                else:
                    continue
            out.extend(l for l in lines if l.strip())
    return out


def parse_notes(known):
    """known: dict level -> {key: title}. Returns dict (level, key) -> {'title': pdf title, 'lines': [...]}."""
    nodes = {}
    order = []
    cur = None
    lines = pdf_lines()
    i = 0
    while i < len(lines):
        line = lines[i]
        hit = None
        for level, rx in HEAD_RES:
            m = rx.match(line)
            if not m:
                continue
            key = pdf_code_to_key(level, m.group(1))
            if key not in known[level] or (level, key) in nodes:
                continue
            ref = norm(known[level][key])
            got = norm(m.group(2))
            # accept if the line text matches (the start of) the official title
            exact = ref.startswith(got[: max(8, len(got) - 2)]) or difflib.SequenceMatcher(None, ref, got).ratio() > 0.8
            # A few note headings use an older title than the structure (e.g. "41.20 Construction of
            # buildings"). Accept a looser match for numeric codes if the title starts with a capital
            # and shares its first two words or is broadly similar; such cases are reported.
            loose = (
                level != "section"
                and m.group(2)[:1].isupper()
                and (
                    m.group(2).lower().split()[:2] == known[level][key].lower().split()[:2]
                    or difflib.SequenceMatcher(None, ref, got).ratio() > 0.5
                )
            )
            if exact or loose:
                hit = (level, key, m.group(2))
                if not exact:
                    print(f"  note heading title differs from structure: {level} {key}: "
                          f"PDF {m.group(2)!r} vs xlsx {known[level][key]!r}", file=sys.stderr)
            break
        if hit:
            level, key, title = hit
            # wrapped heading: pull following lines while they continue the official title
            ref = norm(known[level][key])
            while i + 1 < len(lines) and len(norm(title)) < len(ref) - 3:
                nxt = lines[i + 1]
                if ref.startswith(norm(title + nxt)[: len(norm(title + nxt)) - 2]) and not any(
                    rx.match(nxt) for _, rx in HEAD_RES[1:]
                ):
                    title = title + " " + nxt
                    i += 1
                else:
                    break
            cur = (level, key)
            nodes[cur] = {"title": clean_ws(title), "lines": []}
            order.append(cur)
        elif cur is not None:
            nodes[cur]["lines"].append(line)
        i += 1
    return nodes, order


MARKER = re.compile(r"^(?:This|The) (section|division|group|class|subclass) (also )?(includes|excludes)\b:?\s*(.*)$")


def lines_to_items(lines):
    """Join wrapped PDF lines into logical items. Bullets: '–' (level 1) and '■' (level 2)."""
    items = []  # list of [kind, text]; kind in 'para', 'b1', 'b2', 'marker'
    for raw in lines:
        l = raw.strip()
        m = MARKER.match(l)
        if l.startswith("–"):
            items.append(["b1", l.lstrip("– ").strip()])
        elif l.startswith("■"):
            items.append(["b2", l.lstrip("■ ").strip()])
        elif m:
            # bare "This class includes:" is kept only as a switch (text ""), the raw line as 3rd element
            items.append(["marker:" + m.group(3), m.group(0) if m.group(4) else "", m.group(0)])
        elif items and not (items[-1][0].startswith("marker:") and not items[-1][1]):
            prev = items[-1]
            # continuation of previous item (hyphenated word break -> no space)
            if prev[1].endswith("-") and not prev[1].endswith(" -"):
                prev[1] += l
            else:
                prev[1] += " " + l
        else:
            items.append(["para", l])
    return items


def split_includes_excludes(lines):
    inc, exc = [], []
    state = "includes"
    for kind, text, *_ in lines_to_items(lines):
        if kind.startswith("marker:"):
            state = kind.split(":")[1]
            if not text:
                continue
            kind = "para"
        text = clean_ws(text)
        if not text:
            continue
        s = {"para": text, "b1": "- " + text, "b2": "  * " + text}[kind]
        (inc if state == "includes" else exc).append(s)
    return "\n".join(inc), "\n".join(exc)


def node_text(lines):
    """Whole note text of a section/division/group, markers ("This division excludes:") kept."""
    out = []
    for it in lines_to_items(lines):
        k, t = it[0], clean_ws(it[1] or (it[2] if len(it) > 2 else ""))
        if t:
            out.append({"b1": "- " + t, "b2": "  * " + t}.get(k, t))
    return "\n".join(out)


# --------------------------------------------------------------------------- ONS index
def load_index():
    wb = openpyxl.load_workbook(INDEX_XLSX, read_only=True)
    ws = wb["Alphabetical Index"]
    entries = []
    for row in ws.iter_rows(min_row=4, values_only=True):
        code, act = row[0], row[2]
        if code is None or act is None:
            continue
        code = str(code).strip()
        if re.fullmatch(r"\d{4}", code):  # leading zero lost
            code = "0" + code
        assert re.fullmatch(r"\d{5}", code), code
        entries.append((code, clean_ws(act)))
    return entries


# --------------------------------------------------------------------------- build
def main():
    ch = load_ch()
    ch_codes = [c for c, _ in ch]
    ch_set = set(ch_codes)
    sections, divisions, groups, classes, subclasses = load_structure()
    # Known error in the structure workbook: group 151 carries its division's title.
    # Use the title printed in the ONS structure/notes PDF instead.
    for g, t in list(groups.items()):
        if g[:2] in divisions and t == divisions[g[:2]][1] and g == "151":
            groups[g] = "Tanning and dressing of leather; manufacture of luggage, handbags, saddlery and harness; dressing and dyeing of fur"
            print(f"  fixed group {g} title (workbook repeated the division title)", file=sys.stderr)

    known = {
        "section": sections,
        "division": {k: v[1] for k, v in divisions.items()},
        "group": groups,
        "class": classes,
        "subclass": subclasses,
    }
    nodes, order = parse_notes(known)

    # index: map each index code to CH codes
    index = {c: [] for c in ch_codes}
    inherited = {c: [] for c in ch_codes}
    unmapped = []
    for code, act in load_index():
        if code in ch_set:
            targets, inh = [code], False
        else:
            targets, inh = [c for c in ch_codes if c[:4] == code[:4]], True
            if not targets:
                unmapped.append((code, act))
        for t in targets:
            if act not in index[t]:
                index[t].append(act)
                if inh:
                    inherited[t].append(code)
    if unmapped:
        print(f"WARNING: {len(unmapped)} index entries could not be mapped", file=sys.stderr)

    out = []
    for code, ch_title in ch:
        cls4, div2, grp3 = code[:4], code[:2], code[:3]
        flags = []
        is_sub = code in subclasses
        is_class = cls4 in classes and code == cls4 + "0" and not is_sub
        # CH-only codes: 74990 (non-trading) and 98000 (residents property management) are placed by
        # Companies House under divisions 74 and 98; 99999 (dormant) belongs to no ONS division.
        sec_letter = divisions.get(div2, (None,))[0] if code != "99999" else None
        rec = {
            "code": code,
            "title": ch_title,
            "ons_title": subclasses.get(code) or (classes.get(cls4) if is_class else None),
            "section": None,
            "division": None,
            "group": None,
            "class": None,
            "includes": "",
            "excludes": "",
            "index_entries": index[code],
            "ch_listed": True,
            "ons_matched": bool(is_sub or is_class),
        }
        if sec_letter:
            sn = nodes.get(("section", sec_letter))
            rec["section"] = {"letter": sec_letter, "title": sn["title"] if sn else sections[sec_letter].title()}
            dn = nodes.get(("division", div2))
            rec["division"] = {"code": div2, "title": divisions[div2][1], "notes": node_text(dn["lines"]) if dn else ""}
        if rec["ons_matched"]:
            gn = nodes.get(("group", grp3))
            rec["group"] = {"code": grp3, "title": groups[grp3], "notes": node_text(gn["lines"]) if gn else ""}
            rec["class"] = {"code": cls4, "title": classes[cls4]}
            parts_inc, parts_exc = [], []
            cn = nodes.get(("class", cls4))
            if cn:
                i_, e_ = split_includes_excludes(cn["lines"])
                parts_inc.append(i_)
                parts_exc.append(e_)
            else:
                flags.append("no explanatory note found for class " + cls4)
            if is_sub:
                sn_ = nodes.get(("subclass", code))
                if sn_:
                    i_, e_ = split_includes_excludes(sn_["lines"])
                    parts_inc.append(i_)
                    parts_exc.append(e_)
                else:
                    flags.append("no explanatory note found for subclass " + code)
            rec["includes"] = "\n".join(p for p in parts_inc if p)
            rec["excludes"] = "\n".join(p for p in parts_exc if p)
        else:
            flags.append("Companies House-only code: not in the ONS UK SIC 2007 structure, no ONS notes")
        if inherited[code]:
            flags.append(
                f"{len(inherited[code])} index entries inherited from class-level index code(s) "
                + ", ".join(sorted(set(inherited[code])))
            )
        if not index[code]:
            flags.append("no ONS index entries")
        rec["flags"] = flags
        out.append(rec)

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    n = len(out)
    with_notes = sum(1 for r in out if r["includes"] or r["excludes"])
    with_idx = sum(1 for r in out if r["index_entries"])
    tot_idx = sum(len(r["index_entries"]) for r in out)
    print(f"codes: {n}")
    print(f"ONS-matched: {sum(r['ons_matched'] for r in out)}")
    print(f"codes with includes/excludes text: {with_notes} (includes {sum(1 for r in out if r['includes'])}, excludes {sum(1 for r in out if r['excludes'])})")
    print(f"codes with index entries: {with_idx}; index entries total {tot_idx}; mean per code {tot_idx / n:.2f}; mean over codes with entries {tot_idx / max(with_idx, 1):.2f}")
    print(f"PDF note nodes parsed: {len(nodes)}  " + str({lv: sum(1 for k in nodes if k[0] == lv) for lv in known}))
    for lv in known:
        missing = [k for k in known[lv] if (lv, k) not in nodes]
        if missing:
            print(f"  {lv} headings not found in PDF: {missing}")
    for r in out:
        if r["flags"]:
            print("  FLAG", r["code"], "|", "; ".join(r["flags"]))


if __name__ == "__main__":
    main()
