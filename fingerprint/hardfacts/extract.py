"""Deterministic hard-fact extraction for claim fingerprints (stdlib only, no LLM, no embeddings).

Every feature is a string; features are grouped into families so a match can be explained.
Families are tagged with a class:
  identity  - who the claimant is (company number/UTR/name, address, people, named organisations,
              the declared product line). A fraudster re-using a project under another company changes these.
  agent     - the agent / adviser.
  structure - structured claim facts that are not identity (period, sector, costs, staff, financials).
  narrative - facts pulled out of the free-text project narrative.
"""
import re
from collections import Counter

FAMILY_CLASS = {
    "id_company": "identity", "id_address": "identity", "id_people": "identity",
    "id_orgs": "identity", "id_product": "identity",
    "agent": "agent",
    "context": "structure", "financials": "structure", "costs": "structure", "staff": "structure",
    "measurements": "narrative", "numbers": "narrative", "money": "narrative", "dates": "narrative",
    "codes": "narrative", "standards": "narrative", "propernouns": "narrative",
}
FAMILIES = list(FAMILY_CLASS)

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september",
     "october", "november", "december"], 1)}
MON_RE = r"(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"


def _mon(s):
    s = s.lower()
    return next(i for m, i in MONTHS.items() if m.startswith(s[:3]))


# words that are generic in company names / addresses, so they are not identity markers on their own
GENERIC = set("""ltd limited llp plc lp co company group holdings holding the and of uk services service systems system
solutions technologies technology tech engineering engineers data labs lab software precision bioscience biosciences
sciences science intelligence analytics digital consulting consultants consultancy partners advisory tax accountants
chartered innovation innovations research development rd r&d international global industries industrial
manufacturing materials energy power structures structural thermal mobility learning ledger regulatory fermentation
provisions foods food kitchens joinery groundworks hydrogen freight clinical cell health medical diagnostics devices
robotics automation networks network platforms platform cloud ai labs studio studios works unit suite floor house
road street lane park estate yard approach way avenue close court industrial business centre center building
science-park first second third ground 1st 2nd 3rd 4th trading associates chartered-accountants advisers
mr mrs ms miss dr prof professor director chief executive officer managing head of scientific""".split())

TITLES = r"(?:Dr|Mr|Mrs|Ms|Miss|Prof|Professor)"

# ---------------------------------------------------------------- text normalisation


def norm_text(t):
    t = t or ""
    for a, b in (("–", "-"), ("—", " - "), ("−", "-"), ("‑", "-"), (" ", " "),
                 (" ", " "), ("²", "2"), ("³", "3"), ("µ", "u"), ("μ", "u"),
                 ("±", " +/- "), ("°", " deg "), ("×", "x"), (" ", " "),
                 ("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"')):
        t = t.replace(a, b)
    t = re.sub(r"\bplus or minus\b", "+/-", t, flags=re.I)
    return t


def norm_num(s, dec=None):
    s = s.replace(",", "")
    if dec:
        dec = dec.rstrip("0")
        return s + ("." + dec if dec else "")
    return str(int(s)) if s.isdigit() else s


# canonical unit -> regex alternatives (matched case-insensitively unless listed in CASE_UNITS)
UNITS = [
    ("%", r"%|per\s?cent|percent"), ("pp", r"percentage points?|pp"),
    ("degC", r"deg\s?C|degrees?\s?(?:C|Celsius|centigrade)\b|degC|℃"), ("K", r"kelvin"),
    ("N/mm2", r"N/mm2"), ("kNm", r"kNm"), ("kN", r"kN"), ("MPa", r"MPa"), ("GPa", r"GPa"), ("kPa", r"kPa"),
    ("bar", r"bar"), ("psi", r"psi"),
    ("kgCO2e/m3", r"kg\s?CO2e?\s?(?:per|/)\s?m3"), ("kgCO2e", r"kg\s?CO2e?"), ("tCO2e", r"t\s?CO2e?|tonnes CO2e?"),
    ("W/mK", r"W/mK"), ("W/m2K", r"W/m2K"), ("kWh", r"kWh"), ("MWh", r"MWh"), ("kW", r"kW"), ("MW", r"MW"),
    ("W", r"W|watts?"), ("mV", r"mV"), ("kV", r"kV"), ("V", r"V|volts?"), ("mAh", r"mAh"), ("Ah", r"Ah"),
    ("mA", r"mA"), ("A", r"amps?"),
    ("GHz", r"GHz"), ("MHz", r"MHz"), ("kHz", r"kHz"), ("Hz", r"Hz"), ("dB", r"dB"),
    ("TB", r"TB"), ("GB", r"GB"), ("MB", r"MB"), ("PB", r"PB"),
    ("ms", r"ms|milliseconds?"), ("us", r"us|microseconds?"), ("s", r"s|secs?|seconds?"),
    ("min", r"mins?|minutes?"), ("h", r"h|hrs?|hours?"), ("day", r"days?"), ("wk", r"weeks?"),
    ("mo", r"months?"), ("yr", r"years?"),
    ("nm", r"nm|nanometres?"), ("um", r"um|microns?|micrometres?"), ("mm", r"mm|millimetres?"),
    ("cm", r"cm|centimetres?"), ("km", r"km|kilometres?"), ("m2", r"m2|sq\.? ?m"), ("m3", r"m3"),
    ("m", r"m|metres?"),
    ("mg", r"mg"), ("kg", r"kg|kilograms?"), ("g", r"g|grams?"), ("t", r"tonnes?"),
    ("ml", r"ml|mL|millilitres?"), ("L", r"L|litres?|liters?"), ("uL", r"uL|ul"),
    ("mM", r"mM"), ("uM", r"uM"), ("ppm", r"ppm"), ("ppb", r"ppb"), ("rpm", r"rpm"), ("lux", r"lux"),
    ("x", r"x\b|fold|times\b"),
    ("rps", r"requests? per second|rps|req/s"), ("fps", r"fps|frames per second"),
    ("count", r"(?:samples?|runs?|cells?|participants?|patients?|sites?|lanes?|users?|iterations?|epochs?|"
              r"trials?|variants?|specimens?|batches|batch|tests?|cycles?|prototypes?|configurations?|"
              r"experiments?|builds?|subjects?|nodes?|sensors?|vehicles?|images?|records?|documents?|"
              r"tickets?|models?|candidates?|formulations?|mixes|strains?|panels?|parts?|units?|layers?|"
              r"parameters?|features?|classes?|languages?|customers?|clients?|stores?|routes?|shipments?|"
              r"queries|transactions?|events?|files?|tokens?|points?|readings?|wells?|plates?|channels?)\b"),
]
CASE_SENSITIVE = {"N/mm2", "kNm", "kN", "MPa", "GPa", "kPa", "W/mK", "W/m2K", "kWh", "MWh", "kW", "MW", "W",
                  "mV", "kV", "V", "mAh", "Ah", "mA", "GHz", "MHz", "kHz", "Hz", "dB", "TB", "GB", "MB", "PB",
                  "ms", "us", "s", "nm", "um", "mm", "cm", "km", "m", "mg", "kg", "g", "ml", "L", "uL", "mM", "uM",
                  "h", "t"}
_unit_parts = []
for canon, alt in UNITS:
    _unit_parts.append(f"(?P<u_{len(_unit_parts)}>{alt})" if canon in CASE_SENSITIVE else f"(?P<u_{len(_unit_parts)}>(?i:{alt}))")
UNIT_RE = "(?:" + "|".join(_unit_parts) + ")"
NUM = r"(?<![\w.,/])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?"
MEAS_RE = re.compile(
    NUM + r"(?:\s?(?:-|to|and)\s?" + r"(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?)?" + r"\s?" + UNIT_RE + r"(?![A-Za-z0-9])")
MONEY_RE = re.compile(r"£\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s?(k|m|bn|million|billion)?\b", re.I)
DATE_DMY = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+" + MON_RE + r"\.?,?\s+((?:19|20)\d{2})\b", re.I)
DATE_MY = re.compile(r"\b" + MON_RE + r"\.?\s+((?:19|20)\d{2})\b")
DATE_ISO = re.compile(r"\b((?:19|20)\d{2})-(\d{2})-(\d{2})\b")
DATE_SLASH = re.compile(r"\b(\d{1,2})/(\d{1,2})/((?:19|20)\d{2})\b")
QUARTER = re.compile(r"\bQ([1-4])\s?((?:19|20)\d{2}|FY\d{2,4})\b")
STD_RE = re.compile(
    r"\b(?:BS\s?EN\s?ISO|BS\s?EN|EN\s?ISO|BS\s?ISO|ISO/IEC|ISO/TS|ISO|IEC|BS|EN|ASTM|IEEE|PAS|ASME|ANSI|UL|IPC|DIN|"
    r"NIST\s?SP|RFC|ICH|IATF|ETSI|ITU-T|SAE|EC)\s?([A-Z]?\d{1,6}(?:[-.:/][A-Z0-9]+)*)\b")
CODE_RES = [
    re.compile(r"\b(?=[A-Za-z0-9/_.-]*\d)(?=[A-Za-z0-9/_.-]*[A-Z])[A-Z0-9][A-Za-z0-9]*(?:[-_/.][A-Za-z0-9]+)+\b"),
    re.compile(r"\b[A-Z]{2,}(?:-[A-Z0-9]{2,})+\b"),
    re.compile(r"\b[A-Z]{1,6}\d{1,6}[A-Za-z]{0,2}\b"),
    re.compile(r"\b[a-z]{2,6}-[a-z]+-\d{1,4}\b"),          # lower-case run ids like lod-base-06
]
COMPANY_NO = re.compile(r"\bZZ\d{6}\b")
UTR_RE = re.compile(r"\b9{4}\d{6}\b")
POSTCODE = re.compile(r"\b(ZZ\d{1,2}[A-Z]?\s?\d[A-Z]{2})\b")
ORG_RE = re.compile(r"\b((?:[A-Z][\w'&-]*|&)(?:\s+(?:[A-Z][\w'&-]*|&|and|of)){0,5}\s+(?:Ltd|Limited|LLP|plc|PLC))\b")
TITLED = re.compile(r"\b" + TITLES + r"\.?\s+([A-Z][a-z]+(?:[-'][A-Z][a-z]+)?(?:\s+[A-Z][a-z]+(?:[-'][A-Z][a-z]+)?)?)\b")
WORD = re.compile(r"[A-Za-z][A-Za-z0-9'&-]*[A-Za-z0-9]|[A-Za-z]")

STOP_CAP = set("""a an the this that these those our we us i it its in on at of for to from by with as and or but if
when while where which who what why how is was were be been are has have had not no yes all any each every some
such there their they them he she his her you your one two three four five six seven eight nine ten first second
third fourth fifth final initial however therefore although because after before during until within across
following following, also further finally overall phase stage project projects programme work section appendix
table figure note see company team uncertainty uncertainties advance knowledge baseline objective objectives
monday tuesday wednesday thursday friday saturday sunday january february march april may june july august
september october november december q1 q2 q3 q4 mr mrs ms dr prof ltd limited llp plc uk""".split())


def mask(text, spans):
    """Blank out consumed spans so later extractors do not reuse them."""
    if not spans:
        return text
    chars = list(text)
    for a, b in spans:
        for i in range(a, b):
            if chars[i] != "\n":
                chars[i] = " "
    return "".join(chars)


def unit_of(m):
    for k, v in m.groupdict().items():
        if v is not None and k.startswith("u_"):
            return UNITS[int(k[2:])][0]


SECTION_REF = re.compile(
    r"(?i)\b(?:sections?|paras?\.?|paragraphs?|appendix|appendices|annex|tables?|figures?|fig\.|steps?|clauses?|"
    r"rows?|items?|parts?|\u00a7)\s*[A-Z]?\d+(?:\.\d+)*(?:\s*(?:-|to|and|,|&)\s*[A-Z]?\d+(?:\.\d+)*)*")
HEADING_NUM = re.compile(r"(?m)^(\s*#*\s*\**)\d+(?:\.\d+)*\.?(?=\s)")


def strip_refs(t):
    """Remove document-structure numbers (section/table refs, heading numbers) that are not facts."""
    t = SECTION_REF.sub(" ", t)
    return HEADING_NUM.sub(lambda m: m.group(1), t)


def harvest_people(text, common_lower):
    """Untitled 'Firstname Surname' mentions: known first name, or a two-word table cell of non-dictionary words."""
    t = norm_text(text)
    out = set()
    for m in re.finditer(r"\b([A-Z][a-z]+) ([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\b", t):
        a, b = m.group(1).lower(), m.group(2).lower()
        if a in FIRST_NAMES and b not in common_lower and b not in STOP_CAP:
            out.add(f"{a} {b}")
    for m in re.finditer(r"(?m)\|\s*([A-Z][a-z]+) ([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s*(?=\|)", t):
        a, b = m.group(1).lower(), m.group(2).lower()
        if a not in common_lower and b not in common_lower and b not in ("ltd", "limited", "llp"):
            out.add(f"{a} {b}")
    return out


def lowercase_vocab(texts):
    """Every word seen in all-lower-case anywhere in the corpus: such a word is not a proper noun when capitalised."""
    v = set()
    for t in texts:
        v.update(w for w in WORD.findall(norm_text(t)) if w.islower())
    return v


def extract_narrative(text, identity_vocab=frozenset(), known_people=frozenset(), common_lower=frozenset()):
    """Return {family: Counter} for one claim's narrative text, plus identity features found in the text."""
    t = strip_refs(norm_text(text))
    f = {k: Counter() for k in ("measurements", "numbers", "money", "dates", "codes", "standards", "propernouns",
                                "id_company", "id_address", "id_people", "id_orgs")}
    spans = []
    # identity found in text
    for m in COMPANY_NO.finditer(t):
        f["id_company"]["crn:" + m.group(0)] += 1
        spans.append(m.span())
    for m in UTR_RE.finditer(t):
        f["id_company"]["utr:" + m.group(0)] += 1
        spans.append(m.span())
    for m in POSTCODE.finditer(t):
        f["id_address"]["pc:" + m.group(1).replace(" ", "")] += 1
        spans.append(m.span())
    for m in ORG_RE.finditer(t):
        name = org_key(m.group(1))
        if name:
            f["id_orgs"][name] += 1
        spans.append(m.span())
    for m in TITLED.finditer(t):
        f["id_people"][person_key(m.group(1), known_people)] += 1
        spans.append(m.span())
    for full in known_people:  # untitled mentions of people named elsewhere with a title / in a structured field
        if " " in full:
            for m in re.finditer(r"\b" + re.escape(full) + r"\b", t, flags=re.I):
                f["id_people"][full.lower()] += 1
                spans.append(m.span())
    t = mask(t, spans)
    spans = []
    # money
    for m in MONEY_RE.finditer(t):
        v = float(m.group(1).replace(",", "") + ("." + m.group(2) if m.group(2) else ""))
        mult = {"k": 1e3, "m": 1e6, "million": 1e6, "bn": 1e9, "billion": 1e9}.get((m.group(3) or "").lower(), 1)
        f["money"]["gbp:" + format(round(v * mult), "d")] += 1
        spans.append(m.span())
    t = mask(t, spans)
    spans = []
    # dates
    for m in DATE_DMY.finditer(t):
        d, mo, y = int(m.group(1)), _mon(m.group(2)), m.group(3)
        if 1 <= d <= 31:
            f["dates"][f"{y}-{mo:02d}-{d:02d}"] += 1
            f["dates"][f"{y}-{mo:02d}"] += 1
        spans.append(m.span())
    for m in DATE_ISO.finditer(t):
        f["dates"][m.group(0)] += 1
        f["dates"][m.group(0)[:7]] += 1
        spans.append(m.span())
    for m in DATE_SLASH.finditer(t):
        d, mo, y = int(m.group(1)), int(m.group(2)), m.group(3)
        if 1 <= mo <= 12 and 1 <= d <= 31:
            f["dates"][f"{y}-{mo:02d}-{d:02d}"] += 1
            f["dates"][f"{y}-{mo:02d}"] += 1
        spans.append(m.span())
    t = mask(t, spans)
    spans = []
    for m in DATE_MY.finditer(t):
        f["dates"][f"{m.group(2)}-{_mon(m.group(1)):02d}"] += 1
        spans.append(m.span())
    for m in QUARTER.finditer(t):
        f["dates"][f"{m.group(2)}Q{m.group(1)}"] += 1
        spans.append(m.span())
    t = mask(t, spans)
    spans = []
    # standards
    for m in STD_RE.finditer(t):
        num = m.group(1)
        if re.fullmatch(r"(19|20)\d{2}", num) or not re.search(r"\d{3}|\d[-.:/]", num):
            continue  # years and bare 1-2 digit numbers ("EC 2") are not distinctive standard references
        f["standards"]["std:" + num] += 1
        base = re.split(r"[-.:/]", num)[0]
        if base != num:
            f["standards"]["std:" + base] += 1
        spans.append(m.span())
    t = mask(t, spans)
    spans = []
    # measurements (number + unit, ranges emit both ends and the range)
    for m in MEAS_RE.finditer(t):
        u = unit_of(m)
        if u is None:
            continue
        a = norm_num(m.group(1), m.group(2))
        b = norm_num(m.group(3), m.group(4)) if m.group(3) else None
        if u == "yr" and re.fullmatch(r"(19|20)\d{2}", a):
            continue
        f["measurements"][f"{a} {u}"] += 1
        if b:
            f["measurements"][f"{b} {u}"] += 1
            f["measurements"][f"{a}-{b} {u}"] += 1
        spans.append(m.span())
    t = mask(t, spans)
    spans = []
    # codes / ids / model numbers
    for rx in CODE_RES:
        for m in rx.finditer(t):
            c = m.group(0).strip(".-/")
            if re.fullmatch(r"[\d.,/-]+", c) or len(c) < 2:
                continue
            f["codes"][c.upper()] += 1
            spans.append(m.span())
        t = mask(t, spans)
        spans = []
    # bare distinctive numbers: decimals or >= 3 significant digits, not years
    for m in re.finditer(NUM, t):
        a = norm_num(m.group(1), m.group(2))
        if re.fullmatch(r"(19|20)\d{2}", a):
            continue
        digits = a.replace(".", "").lstrip("0")
        if "." in a or len(digits) >= 3:
            f["numbers"][a] += 1
    # proper nouns / acronyms / camel-case product names
    for line in t.split("\n"):
        prev_end = None
        for m in WORD.finditer(line):
            w = m.group(0)
            before = line[:m.start()].rstrip()
            sent_start = (not before) or before[-1] in ".!?:;|#*>\"(" or re.search(r"(^|\s)\d+[.)]$", before)
            is_acr = re.fullmatch(r"[A-Z][A-Z0-9&]{1,7}s?", w) is not None
            is_camel = re.fullmatch(r"[A-Za-z]*[a-z][A-Z][A-Za-z0-9]*", w) is not None
            is_cap = w[0].isupper() and any(ch.islower() for ch in w)
            lw = re.sub(r"'s?$", "", w.lower().strip("'"))
            if lw in STOP_CAP or len(lw) < 2:
                continue
            if is_acr or is_camel or (is_cap and not sent_start and lw not in common_lower):
                if lw in identity_vocab:
                    f["id_people" if lw in PEOPLE_WORDS else "id_orgs"]["w:" + lw] += 1
                else:
                    f["propernouns"][lw] += 1
    return f


PEOPLE_WORDS = set()  # filled by run.build_fingerprints

FIRST_NAMES = set("""aaron abdul adam adrian aisha alan alex alexander alice alison amelia amir amira amy andrew
angela anna anne aoife arjun ashley ben benjamin beth bethany bilal callum carl carmen caroline catherine charles
charlotte chen chloe chris christopher claire craig daniel darren david dean deborah declan dev diana dominic
eleanor elena eliza elizabeth ella ellie emily emma eric ewa faisal farah felix fiona francesca freya gareth gary
gavin george grace graham hamza hannah harriet harry hassan helen helena henry ian imogen imran isaac isabel isla
jack jade jake james jamie jane jasmine jason jessica joanna joe joel john jonathan joseph josh joshua julia
karen kate katie kevin kieran kwame laura lauren leo leon liam lily lisa louise lucy luke marcus maria mark martin
matthew megan mei michael michelle mohammed naomi nadia natalie natasha neil nicholas nicola niamh oliver olivia
omar owen patrick paul peter philip priya priyanka rachel rajesh ravi rebecca richard robert rosie ross ruth ryan
sam samuel sara sarah scott sean simon sophie stephen steven stuart susan thomas tobias tom victoria wei william
yusuf zara zoe""".split())


def org_key(s):
    s = re.sub(r"^(?:The|At|By|To|From|With|And|For|Of|In|On)\s+", "", s.strip())
    s = re.sub(r"\b(Limited|Ltd|LLP|plc|PLC)\b\.?", "", s)
    words = [w.lower() for w in re.findall(r"[A-Za-z0-9&']+", s)]
    words = [w for w in words if w not in ("and", "&", "of", "the")]
    return "org:" + " ".join(words) if words else None


def person_key(name, known_people=()):
    n = name.strip().lower()
    if " " not in n:  # surname only: map to a known full name if unique
        hits = [k for k in known_people if k.split()[-1] == n]
        if len(hits) == 1:
            return hits[0]
    return n


def person_from_field(s):
    """'Dr Simon Achterberg, Head of Data Science' -> 'simon achterberg'"""
    if not s:
        return None
    s = s.split(",")[0]
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"^\s*" + TITLES + r"\.?\s+", "", s.strip())
    words = re.findall(r"[A-Z][a-z]+(?:[-'][A-Z][a-z]+)?", s)
    return " ".join(words[:3]).lower() if words else None


def address_tokens(addr):
    out = set()
    if not addr:
        return out
    a = norm_text(addr)
    m = POSTCODE.search(a)
    if m:
        out.add("pc:" + m.group(1).replace(" ", ""))
    for part in a.split(","):
        part = POSTCODE.sub("", part).strip().lower()
        part = re.sub(r"\s+", " ", part)
        if part:
            out.add("addr:" + part)
    return out


def distinctive_words(s):
    return {w for w in re.findall(r"[a-z][a-z'-]+", (s or "").lower()) if w not in GENERIC and len(w) > 2}
