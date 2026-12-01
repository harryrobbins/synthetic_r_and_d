"""Link every statement on the caseworker site to its evidence.

- evidence_for(kg, cid, findings, has_pack): for each finding, the facts behind it as {label, text, quote, href},
  where href points to where a caseworker can check it: the passage in the return's own text (#q=…), the passage
  in the claim pack as submitted (<cid>-pack.html#q=…), the table on the case page it comes from, or another
  return's project.
- legal_links(text): citations of statute, HMRC manuals and the DSIT Guidelines become links to the source.
- render_pack(path): the long-form claim pack as HTML, for the pack page.
"""
import html
import re
from collections import defaultdict
import hashlib
from urllib.parse import quote as urlquote
from urllib.parse import unquote as urlunquote

from markupsafe import Markup

ID = "https://rdtax.example/id/"
O = "https://rdtax.example/ontology#"

# which quote of the machine reading each assessment rule rests on
RULE_QUOTE = {"R09": "advanceQuote", "R10": "uncertaintyQuote", "R11": "baselineQuote", "R12": "thirdPartyQuote",
              "R13": "afterResolutionQuote", "R34": "customerQuote"}
# rules whose evidence is a table on the case page rather than a node: (anchor, what to look at)
RULE_TABLE = {
    "R19": ("costs", "the staff table and the recomputed staff costs"),
    "R21": ("scheme", "the R&D intensity figures"),
    "R22": ("scheme", "total relevant expenditure against the accounts"),
    "R26": ("history", "the version comparison"),
    "R28": ("history", "the version comparison"),
    "R29": ("history", "the projects in each version"),
    "R30": ("history", "the intensity figures in each version"),
    "R31": ("scheme", "the scheme and procedure checks"),
    "R33": ("history", "the project's earlier years"),
    "R38": ("concepts", "the industry comparison"),
}
SECTION_OF = {"Benchmark": "benchmarks", "CostLine": "costs", "DataCloudCost": "costs", "CostChange": "history",
              "SimilarityLink": "same-work", "Person": "connections", "Address": "connections", "Identifier": "connections"}


def q_href(text, page=""):
    """A link that opens `page` (this page if empty) and highlights `text` in it (see app.js evidence())."""
    t = re.sub(r"\s+", " ", (text or "")).strip()
    return f"{page}#q={urlquote(t[:160])}" if t else (page or None)


def short(v):
    return str(v).rsplit("/", 1)[-1].rsplit("#", 1)[-1]


def money(v):
    try:
        return "£{:,.0f}".format(float(v))
    except (TypeError, ValueError):
        return str(v)


PROVENANCE = {
    "ProjectAssessment": "Machine reading of the AIF text (kg/assess_aif.py, Gemini Flash); the quote is checked word for word against the return",
    "ResourceMention": "Machine reading of the AIF text (kg/assess_aif.py, Gemini Flash); the quote is checked word for word against the return",
    "LocationMention": "Place names found in the AIF text (gazetteer in kg/build.py)",
    "ClaimNotification": "Extracted from the claim pack (kg/extract_packs.py)",
    "Person": "Extracted from the claim pack (kg/extract_packs.py); names not found in the pack are dropped",
    "Identifier": "Extracted from the claim pack (kg/extract_packs.py)",
    "Address": "Extracted from the claim pack (kg/extract_packs.py)",
    "CostDetail": "Extracted from the claim pack (kg/extract_packs.py)",
    "SupplyArrangement": "Extracted from the claim pack (kg/extract_packs.py); names not found in the pack are dropped",
    "StaffAllocation": "Extracted from the claim pack (kg/extract_packs.py); names not found in the pack are dropped",
    "SimilarityLink": "Compared with every other return (text embeddings, or rare passages shared word for word)",
    "Benchmark": "Computed from the cost figures of the peer returns (robust z-score)",
    "CostLine": "The return's cost figures",
    "DataCloudCost": "The return's cost figures",
    "CostChange": "The return's cost figures, against the version it amends",
}


def _n(s):
    s = (s or "").translate(str.maketrans("‘’“”–—", "''\"\"--"))
    return re.sub(r"\s+", " ", re.sub(r"[*_`|>#]", " ", s)).strip().lower()


def locate_aif(quote, projects, labels):
    """Where in the return a quote comes from: 'AIF, project 2 "Name", Advance sought'."""
    q = _n(quote)[:60]
    if not q:
        return None
    for p in projects:
        for k, text in p["fields"].items():
            if q in _n(text):
                return f'AIF, project {int(p["index"]) + 1} “{p["name"]}”, {labels.get(k, k)}'
    return None


def locate_pack(quote, pack_text):
    """The section of the claim pack a passage sits in: 'Claim pack, § 6.4 Other qualifying expenditure'."""
    if not pack_text or not quote:
        return None
    lines = pack_text.splitlines()
    q = _n(quote)[:50]
    head = None
    for line in lines:
        if line.lstrip().startswith("#"):
            head = line.strip("# ").strip()
        if q and q in _n(line):
            return "Claim pack" + (f", § {head}" if head else "")
    return None


def trace_query(f):
    """SPARQL that shows a finding's own facts, its evidence and its rule (opened in the query console)."""
    return ("PREFIX rdt: <https://rdtax.example/ontology#>\n"
            "# Everything the graph holds about this finding: its own facts, its evidence and the rule that wrote it\n"
            "SELECT ?node ?property ?value WHERE {\n"
            f"  {{ BIND(<{f}> AS ?node) ?node ?property ?value }}\n"
            f"  UNION {{ <{f}> rdt:evidence ?node . ?node ?property ?value }}\n"
            f"  UNION {{ <{f}> rdt:rule ?node . ?node ?property ?value FILTER(?property != rdt:sparqlFile) }}\n"
            "} ORDER BY ?node ?property")


def evidence_for(kg, cid, findings, pack_path, projects, labels):
    rows = kg.select(f"""SELECT ?f ?e ?t ?p ?o ?ol WHERE {{ ?f rdt:aboutClaim <{ID}claim/{cid}> ; rdt:evidence ?e .
        ?e a ?t ; ?p ?o . OPTIONAL {{ ?o rdfs:label ?ol }} }}""")
    nodes = defaultdict(lambda: {"props": defaultdict(list)})
    by_f = defaultdict(list)
    for r in rows:
        n = nodes[r["e"]]
        n["type"] = short(r["t"])
        n["props"][short(r["p"])].append(r.get("ol") or r["o"])   # a party or claim node: its name, not its id
        if r["e"] not in by_f[r["f"]]:
            by_f[r["f"]].append(r["e"])
    pack = f"{cid}-pack.html" if pack_path else None
    pack_text = pack_path.read_text(encoding="utf-8") if pack_path else ""

    def in_pack(text):
        return q_href(text, pack) if pack and text else None

    for x in findings:
        items = []
        for e in by_f.get(x["f"], []):
            n0 = len(items)
            n, P = nodes[e], nodes[e]["props"]
            g = lambda k: (P.get(k) or [None])[0]  # noqa: E731
            t = n["type"]
            if t == "ProjectAssessment":
                qt = g(RULE_QUOTE.get(x["rid"], "")) if x["rid"] in RULE_QUOTE else None
                if qt:
                    items.append({"label": "The return says", "quote": qt, "href": q_href(qt), "where": "in the project text"})
                elif g("summary"):
                    items.append({"label": "Machine reading", "text": g("summary"), "href": "#is-it-rd"})
            elif t in ("ResourceMention", "LocationMention"):
                qt = g("quote")
                items.append({"label": "The return says", "quote": qt, "href": q_href(qt), "where": "in the project text",
                              "text": (g("item") or g("place") or "") + (f": {g('concern')}" if g("concern") else "")})
            elif t == "ClaimNotification":
                qt = g("quote")
                items.append({"label": "The claim pack says", "quote": qt, "href": in_pack(qt) or "#scheme", "where": "in the claim pack",
                              "text": f"Notification: {g('notificationStatus') or 'unknown'}" + (f", dated {g('notificationDate')}" if g("notificationDate") else "")})
            elif t == "Identifier":
                lab = g("label")
                items.append({"label": "Shared identifier", "text": f"{(g('identifierKind') or '').replace('_', ' ')} {lab}" + (f" ({g('context')})" if g("context") else ""),
                              "href": in_pack(lab) or "#connections", "where": "in the claim pack" if pack else "in the network"})
            elif t == "Person":
                lab = g("label")
                items.append({"label": "Person", "text": lab, "href": in_pack(lab) or "#connections", "where": "in the claim pack" if pack else "in the network"})
            elif t == "Address":
                lab = g("label")
                items.append({"label": "Address", "text": lab, "href": in_pack(g("postcode") or lab) or "#connections", "where": "in the claim pack" if pack else "in the network"})
            elif t == "SimilarityLink":
                tgt = g("target") or ""
                src = g("source") or ""
                other = tgt if f"/project/{cid}/" not in tgt else src
                m = re.search(r"/project/([^/]+)/(\d+)$", other)
                if m:
                    oc, pi = m.group(1), m.group(2)
                    pct = g("percentile")
                    items.append({"label": "Compare with", "text": f"{oc} project {int(pi) + 1}: similarity {float(g('score') or 0):.2f}"
                                  + (f", closer than {float(pct) * 100:.2f}% of pairs" if pct else ""),
                                  "href": f"{oc}.html#project-{pi}", "where": f"the text of {oc}"})
            elif t == "Benchmark":
                items.append({"label": "Benchmark", "text": f"{g('metric')}: {float(g('value') or 0):.2f} against a peer median of {float(g('peerMedian') or 0):.2f} ({g('peerCount')} peers, {g('peerGroup')})",
                              "href": "#benchmarks", "where": "the benchmark table"})
            elif t in ("CostLine", "DataCloudCost"):
                items.append({"label": "Cost", "text": f"{(g('category') or '').replace('_', ' ')}: {money(g('amount'))}", "href": "#costs", "where": "the cost table"})
            elif t == "CostDetail":
                items.append({"label": "Cost line in the pack", "text": f"{g('description') or ''} {('— ' + g('supplier')) if g('supplier') else ''}: {money(g('amount'))}".strip(),
                              "href": in_pack(g("supplier") or g("description")) or "#costs", "where": "in the claim pack" if pack else "the cost table"})
            elif t == "SupplyArrangement":
                sup = g("supplier") or ""
                items.append({"label": "Supplier", "text": f"{sup}: {g('description') or g('arrangementType') or ''} {money(g('amount')) if g('amount') else ''}".strip(),
                              "href": in_pack(sup) or "#costs", "where": "in the claim pack" if pack else "the cost table"})
            elif t == "StaffAllocation":
                w = g("worker") or ""
                items.append({"label": "Staff", "text": f"{w}, {g('role') or ''}" + (f", seconded from {g('secondedFrom')}" if g("secondedFrom") else "")
                              + (f": {money(g('amount'))} claimed" if g("amount") else ""),
                              "href": in_pack(w) or "#costs", "where": "in the claim pack" if pack else "the staff table"})
            elif t == "CostChange":
                items.append({"label": "Change", "text": f"{(g('category') or '').replace('_', ' ')}: {money(g('before'))} → {money(g('after'))}", "href": "#history", "where": "the version comparison"})
            elif t == "IndustryFit":
                items.append({"label": "Industry comparison", "text": "registered code against the work described", "href": "#concepts", "where": "Concepts and trade"})
            for it in items[n0:]:
                it["_t"] = t
        if not items and x["rid"] in RULE_TABLE:
            a, what = RULE_TABLE[x["rid"]]
            items.append({"label": "See", "text": what, "href": "#" + a, "where": "on this page"})
        if x.get("related") and not any(i.get("href", "").startswith(x["related"] + ".") for i in items):
            items.append({"label": "Related return", "text": f"{x['related']} ({x.get('relatedCompany') or ''})", "href": f"{x['related']}.html", "where": x["related"]})
        # where each fact comes from: the document and place (citation) and what produced it (provenance)
        for i in items:
            href = i.get("href") or ""
            txt = i.get("quote") or ""
            if href.startswith("#q="):
                i["cite"] = locate_aif(txt, projects, labels)
            elif pack and href.startswith(pack):
                i["cite"] = locate_pack(urlunquote(href.split("#q=", 1)[1]) if "#q=" in href else txt, pack_text)
        for i in items:
            i.setdefault("prov", PROVENANCE.get(i.pop("_t", ""), ""))
        x["ref"] = "F-" + x["rid"] + "-" + hashlib.md5(x["f"].encode()).hexdigest()[:6]
        x["trace"] = "../query.html?q=" + urlquote(trace_query(x["f"]))
        # one link per distinct target is enough
        seen, out = set(), []
        for i in items:
            k = (i.get("href"), i.get("quote"), i.get("text"))
            if k not in seen:
                seen.add(k)
                out.append(i)
        x["evidence"] = out[:6]


# ------------------------------------------------------------------ legal citations -> sources
LEG = "https://www.legislation.gov.uk/"
ACTS = {"CTA 2009": "ukpga/2009/4", "CTA09": "ukpga/2009/4", "CTA 2010": "ukpga/2010/4", "CTA10": "ukpga/2010/4",
        "ITA 2007": "ukpga/2007/3", "CAA 2001": "ukpga/2001/2", "FA 2024": "ukpga/2024/3", "FA 2025": "ukpga/2025/8",
        "FA 2026": "ukpga/2026/11"}
CIRD = "https://www.gov.uk/hmrc-internal-manuals/corporate-intangibles-research-and-development-manual/"
DSIT = ("https://www.gov.uk/government/publications/guidelines-on-the-meaning-of-research-and-development-for-tax-purposes/"
        "meaning-of-research-and-development-for-tax-purposes-guidelines")
FRASCATI = "https://www.oecd.org/en/publications/frascati-manual-2015_9789264239012-en.html"
TOKEN = re.compile(
    r"(?P<act>CTA 2009|CTA09|CTA 2010|CTA10|ITA 2007|CAA 2001|FA 2024|FA 2025|FA 2026)"
    r"|(?P<fa98>FA ?(?:19)?98,? Sch(?:edule)?\.? ?18,? para(?:graph)?s?\.? ?(?P<para>\d+[A-Z]*))"
    r"|(?P<si>SI (?P<siy>\d{4})/(?P<sin>\d+))"
    r"|(?P<sec>\bss?\.? ?(?P<num>\d{3,4}[A-Z]{0,3}))"
    r"|(?P<cird>CIRD ?(?P<cn>\d{5,6}))"
    r"|(?P<dsit>DSIT Guidelines(?: paras?\.? ?(?P<dp>\d+[A-Z]?))?)"
    r"|(?P<fras>Frascati(?: Manual)?(?: 2015)?)")


def legal_links(text):
    """Escape `text` and link each citation to its source. A bare "s.1042" takes the most recent Act named."""
    if not text:
        return Markup("")
    out, at, act = [], 0, "ukpga/2009/4"
    for m in TOKEN.finditer(text):
        out.append(html.escape(text[at:m.start()]))
        s = m.group(0)
        url = None
        if m.group("act"):
            act = ACTS[m.group("act")]
            url = LEG + act + "/contents"
        elif m.group("fa98"):
            url = f"{LEG}ukpga/1998/36/schedule/18/paragraph/{m.group('para')}"
        elif m.group("si"):
            url = f"{LEG}uksi/{m.group('siy')}/{m.group('sin')}"
        elif m.group("sec"):
            url = f"{LEG}{act}/section/{m.group('num')}"
        elif m.group("cird"):
            url = CIRD + "cird" + m.group("cn")
        elif m.group("dsit"):
            url = DSIT
        elif m.group("fras"):
            url = FRASCATI
        out.append(f'<a class="govuk-link app-cite" href="{url}" rel="noopener" target="_blank">{html.escape(s)}</a>' if url else html.escape(s))
        at = m.end()
    out.append(html.escape(text[at:]))
    return Markup("".join(out))


# ------------------------------------------------------------------ claim pack page
def render_pack(path):
    import markdown
    return Markup(markdown.markdown(path.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"]))
