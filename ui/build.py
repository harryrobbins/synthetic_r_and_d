# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Build the claim-fingerprint explorer pages (static, self-contained HTML).

    uv run ui/build.py                 # from the repo root; writes ui/dist/*.html

Reads only what the prototypes left on disk (no LLM or embedding calls):
    fingerprint/embeddings/  scores.csv, results.md, embeddings_cache.npz (for per-answer similarity)
    fingerprint/hardfacts/   fingerprints.jsonl, scores.csv, scores_all.csv, scores_narrative.csv, results.md
    fingerprint/claimcard/   cards.jsonl, scores.csv, results.md          (its cache/ is never read)
    letters/                 drafts/*.json, results.md (clarification letters, from letters/run.py; optional)
    data/aif_cohort/         claims.jsonl (claim text), spec.json / ground_truth.csv (organiser truth),
                             raw/*.json (only to look up embedding-cache keys)
Writes ui/dist/index.html, embeddings.html, hardfacts.html, claimcard.html, and changereport.html and
letters.html when their inputs exist. Every page inlines its data,
CSS and JS and works opened straight from file://.

Adding another page (e.g. the "Resubmission changes" page, changereport.html)
-------------------------------------------------------------------------------
The shared shell lives in the SHELL section below:
    page(title, active, body_html, data, page_js)  -> complete HTML document (nav, CSS, shared JS, data)
    nav_html(active)                              -> the top bar; NAV_PAGES lists the pages
    load_claims() / load_truth()                  -> claim list + organiser ground truth, as inlined
    SHELL_CSS, SHELL_JS                           -> styles and components: el(), ClaimList, SideBySide,
                                                     highlightText(), Hash, Truth, fmt helpers
The changereport slot in NAV_PAGES is shown only when ui/dist/changereport.html exists when this script
runs (or when that page itself is being rendered with active="changereport"). A generator for that page
can `sys.path.insert(0, "ui"); import build` and call build.page(...), build.load_claims(), etc.
"""
from __future__ import annotations

import csv
import html
import io
import json
import math
import re
import sys
import zipfile
import hashlib
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

UI = Path(__file__).resolve().parent
ROOT = UI.parent
DIST = UI / "dist"
DATA = ROOT / "data" / "aif_cohort"
FP = ROOT / "fingerprint"

TEXT_FIELDS = ["project_name", "field_science_technology", "knowledge_at_start", "advance_sought",
               "uncertainties", "work_to_overcome_uncertainties"]
AIF_FIELDS = TEXT_FIELDS[1:]
FIELD_LABELS = {"project_name": "Project name", "field_science_technology": "Field of science or technology",
                "knowledge_at_start": "Knowledge at the start (baseline)", "advance_sought": "Advance sought",
                "uncertainties": "Uncertainties", "work_to_overcome_uncertainties": "Work done to resolve them"}
HOLT = ["C08", "C09", "C10"]  # one project claimed by three connected companies (organiser truth)


def warn(msg):
    print("warning: " + msg, file=sys.stderr)


# =====================================================================================================
# SHELL: shared data loaders, CSS, JS components, page wrapper. Reuse these for any new page.
# =====================================================================================================

NAV_PAGES = [  # (key, file, label); a page is listed if it is built by this script or exists in dist/
    ("index", "index.html", "Overview"),
    ("embeddings", "embeddings.html", "Meaning similarity"),
    ("hardfacts", "hardfacts.html", "Shared hard facts"),
    ("claimcard", "claimcard.html", "Claim cards"),
    ("changereport", "changereport.html", "Resubmission changes"),  # optional slot: built elsewhere
    ("letters", "letters.html", "Clarification letters"),  # optional: built when letters/drafts exists
]
OPTIONAL_PAGES = {"changereport", "letters"}
BUILT_PAGES: set[str] = set()  # optional pages this run will write (so the nav lists them on every page)


def load_claims():
    """The 111 claims (C01-C11, N001-N100), in a stable order, with tool-visible metadata and AIF text.
    Tolerates missing or extra fields in data/aif_cohort (another session regenerates it)."""
    recs = {}
    p = DATA / "claims.jsonl"
    if p.exists():
        for line in p.open(encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                if re.fullmatch(r"[CN]\d+", r.get("claim_id", "")):
                    recs[r["claim_id"]] = r
    spec = {}
    agents = {}
    if (DATA / "spec.json").exists():
        s = json.loads((DATA / "spec.json").read_text())
        agents = {a["agent_id"]: a.get("name", a["agent_id"]) for a in s.get("agents", [])}
        spec = {c["claim_id"]: c for c in s.get("claims", [])}
    ids = sorted(recs, key=lambda c: (c[0] != "C", c))
    out = []
    for cid in ids:
        r = recs[cid]
        sp = spec.get(cid, {})
        agent = r.get("agent_firm") or agents.get(r.get("agent_id") or sp.get("agent_id") or "", "") or ""
        agent = agent.split(",")[0].strip() or "Unknown"
        if agent.lower().startswith("in-house") or agent.lower() == "in house":
            agent = "In-house (no agent)"
        sector = r.get("sector") or sp.get("sector") or ("Cohort 1 (long-form packs)" if cid.startswith("C") else "Unknown")
        version = r.get("version") or sp.get("version") or 1
        projects = []
        for pr in r.get("projects") or []:
            projects.append({f: str(pr.get(f) or "") for f in TEXT_FIELDS})
        out.append({"id": cid, "company": r.get("company_name") or sp.get("company_name") or "(name not given)",
                    "sector": sector, "agent": agent, "resub": int(version) > 1, "projects": projects})
    return out


def load_truth(claim_ids):
    """Organiser ground truth: resubmission -> original (spec.json `supersedes`), plus the Holt cluster."""
    ids = set(claim_ids)
    pairs = []
    if (DATA / "spec.json").exists():
        for c in json.loads((DATA / "spec.json").read_text()).get("claims", []):
            if c.get("supersedes") and c["claim_id"] in ids and c["supersedes"] in ids:
                rv = c.get("revision") or {}
                kind = (rv.get("type") or "").replace("_", " ")
                if rv.get("agent_changed") is not None:
                    kind += " (new agent)" if rv.get("agent_changed") else " (same agent)"
                pairs.append([c["claim_id"], c["supersedes"], kind.strip()])
    if not pairs and (DATA / "ground_truth.csv").exists():
        for r in csv.DictReader((DATA / "ground_truth.csv").open(encoding="utf-8")):
            if r.get("supersedes") and r["claim_id"] in ids and r["supersedes"] in ids:
                pairs.append([r["claim_id"], r["supersedes"], (r.get("revision_type") or "").replace("_", " ")])
    return {"pairs": pairs, "holt": [h for h in HOLT if h in ids]}


def read_scores(path, ids):
    """scores.csv -> flat upper-triangle list in `ids` order (pair i<j at pair_index(i, j, n))."""
    pos = {c: i for i, c in enumerate(ids)}
    n = len(ids)
    flat = [None] * (n * (n - 1) // 2)
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            a, b = r["claim_a"], r["claim_b"]
            if a in pos and b in pos and a != b:
                i, j = sorted((pos[a], pos[b]))
                flat[pair_index(i, j, n)] = round(float(r["score"]), 4)
    missing = sum(v is None for v in flat)
    if missing:
        warn(f"{path}: {missing} pairs missing, shown as 0")
        flat = [0.0 if v is None else v for v in flat]
    return flat


def pair_index(i, j, n):
    return i * n - i * (i + 1) // 2 + (j - i - 1)


def json_for_script(obj):
    """JSON safe to place inside <script type=application/json>."""
    return (json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
            .replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def nav_html(active):
    links = []
    for key, file, label in NAV_PAGES:
        if key in OPTIONAL_PAGES and key != active and key not in BUILT_PAGES and not (DIST / file).exists():
            # Slot for a page built elsewhere: hidden until ui/dist/<file> exists at build time.
            links.append(f'<!-- nav slot: {key} ({file}) hidden, file not present at build time -->')
            continue
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{file}" data-page="{key}"{cur}>{html.escape(label)}</a>')
    return ('<header class="topbar"><div class="brand">R&amp;D claim fingerprints</div>'
            f'<nav aria-label="Pages">{"".join(links)}</nav>'
            '<div class="synthetic" title="Every company, person and claim in this dataset is invented">'
            'Synthetic test data &mdash; all companies fictional</div></header>')


SHELL_CSS = r"""
:root{
  --bg:#f6f6f4;--panel:#ffffff;--panel2:#fafaf8;--text:#1b1d21;--muted:#565c66;--border:#d8dadf;--border2:#e8e9ec;
  --accent:#1f5fbf;--accent-text:#ffffff;--accent-weak:#e4ecf9;--track:#e6e8ec;--bar2:#8a93a3;
  --mark:#ffec8a;--mark-text:#1b1d21;--true:#17693a;--true-bg:#e3f2e8;--warn:#8a4b00;--warn-bg:#fdf0dc;
  --focus:#1f5fbf;--shadow:0 1px 2px rgba(0,0,0,.06);
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  font-size:13px;line-height:1.45;color:var(--text);background:var(--bg);
  color-scheme:light dark;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#141619;--panel:#1c1f23;--panel2:#202328;--text:#e7e9ec;--muted:#a6adb8;--border:#363a42;--border2:#2b2f35;
  --accent:#7eb0ff;--accent-text:#0d1726;--accent-weak:#23334d;--track:#2e333a;--bar2:#7d8696;
  --mark:#6b5a00;--mark-text:#fff8d6;--true:#7fdca3;--true-bg:#1b3a27;--warn:#ffc27a;--warn-bg:#3d2a10;
  --focus:#9cc2ff;--shadow:none;
}}
*{box-sizing:border-box}
html,body{margin:0;height:100%}
body{display:flex;flex-direction:column;min-height:100%}
a{color:var(--accent)}
:focus-visible{outline:2px solid var(--focus);outline-offset:1px}
button,select,input{font:inherit;color:inherit}
button{background:var(--panel);border:1px solid var(--border);border-radius:4px;padding:3px 9px;cursor:pointer}
button:hover{border-color:var(--muted)}
select,input[type=search]{background:var(--panel);border:1px solid var(--border);border-radius:4px;padding:3px 6px;min-width:0}
h1,h2,h3,h4{margin:0;font-weight:600}
h1{font-size:18px}h2{font-size:14px}h3{font-size:13px}h4{font-size:12px}
.muted{color:var(--muted)}
.small{font-size:12px}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px}
.topbar{display:flex;align-items:center;gap:18px;padding:0 14px;height:40px;background:var(--panel);
  border-bottom:1px solid var(--border);flex:none}
.topbar .brand{font-weight:650;white-space:nowrap}
.topbar nav{display:flex;gap:2px;flex:1;min-width:0}
.topbar nav a{padding:6px 10px;border-radius:4px;text-decoration:none;color:var(--text);white-space:nowrap}
.topbar nav a:hover{background:var(--accent-weak)}
.topbar nav a[aria-current=page]{background:var(--accent);color:var(--accent-text)}
.synthetic{font-size:11px;color:var(--warn);background:var(--warn-bg);border-radius:3px;padding:2px 7px;white-space:nowrap}
.badge{display:inline-block;font-size:11px;line-height:16px;padding:0 5px;border-radius:3px;border:1px solid var(--border);
  color:var(--muted);white-space:nowrap;vertical-align:baseline}
.badge.resub{border-color:var(--accent);color:var(--accent)}
.badge.truth{border-color:var(--true);color:var(--true);background:var(--true-bg)}
.bar{position:relative;height:8px;background:var(--track);border-radius:2px;overflow:hidden}
.bar>span{position:absolute;left:0;top:0;bottom:0;background:var(--accent);border-radius:2px}
.bar>i{position:absolute;top:-2px;bottom:-2px;width:2px;background:var(--text);opacity:.55}
mark{background:var(--mark);color:var(--mark-text);border-radius:2px;padding:0 1px}
/* claim list component */
.claimlist{display:flex;flex-direction:column;min-height:0;height:100%}
.claimlist .filters{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px;border-bottom:1px solid var(--border2)}
.claimlist .filters input{grid-column:1/-1}
.claimlist .count{padding:4px 10px;font-size:11px;color:var(--muted);border-bottom:1px solid var(--border2)}
.listbox{list-style:none;margin:0;padding:0;overflow:auto;scrollbar-gutter:stable;flex:1;min-height:0}
.listbox li{padding:5px 10px;border-bottom:1px solid var(--border2);cursor:pointer;display:grid;
  grid-template-columns:auto 1fr auto;column-gap:8px;align-items:baseline}
.listbox li:hover{background:var(--panel2)}
.listbox li[aria-selected=true]{background:var(--accent-weak);box-shadow:inset 3px 0 0 var(--accent)}
.listbox li .id{font-weight:600;font-variant-numeric:tabular-nums}
.listbox li .co{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.listbox li .sub{grid-column:2/4;font-size:11px;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
/* side by side */
.sbs{border:1px solid var(--border);border-radius:6px;background:var(--panel)}
.sbs .head,.sbs .row{display:grid;grid-template-columns:1fr 1fr}
.sbs .head>div{padding:8px 10px;border-bottom:1px solid var(--border);background:var(--panel2)}
.sbs .head>div+div,.sbs .row .cell+.cell{border-left:1px solid var(--border2)}
.sbs .label{grid-column:1/-1;display:flex;gap:10px;align-items:center;padding:6px 10px 2px;font-weight:600;font-size:12px;
  border-top:1px solid var(--border2)}
.sbs .label .note{flex:1;display:flex;justify-content:flex-end;font-weight:400}
.sbs .cell{padding:2px 10px 9px;white-space:pre-wrap;overflow-wrap:anywhere}
.sbs .cell.empty{color:var(--muted);font-style:italic}
.sbs select{max-width:100%;margin-top:4px}
"""

SHELL_JS = r"""
'use strict';
const DATA = JSON.parse(document.getElementById('page-data').textContent);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
/* el(tag, attrs, ...children): strings become text nodes, so claim text is never parsed as HTML */
function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  if (attrs) for (const [k, v] of Object.entries(attrs)) {
    if (v === null || v === undefined || v === false) continue;
    if (k === 'class') e.className = v;
    else if (k === 'style' && typeof v === 'object') Object.assign(e.style, v);
    else if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'text') e.textContent = v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids.flat(Infinity)) if (k !== null && k !== undefined && k !== false)
    e.append(k instanceof Node ? k : document.createTextNode(String(k)));
  return e;
}
const fmt = {
  s: (v, d = 3) => (v === null || v === undefined || Number.isNaN(v)) ? '–' : Number(v).toFixed(d),
  n: v => Number(v).toLocaleString('en-GB'),
  pct: v => Math.round(v * 100) + '%',
};
function bar(value, max = 1, marker = null, title = null) {
  const w = Math.max(0, Math.min(1, value / max)) * 100;
  const b = el('div', {class: 'bar', title}, el('span', {style: {width: w + '%'}}));
  if (marker !== null) b.append(el('i', {style: {left: `calc(${Math.max(0, Math.min(1, marker / max)) * 100}% - 1px)`}}));
  return b;
}
/* URL hash state: #claim=N059&other=N009&truth=1 */
const Hash = {
  get() { const o = {}; for (const [k, v] of new URLSearchParams(location.hash.slice(1))) o[k] = v; return o; },
  set(o, push = false) {
    const p = new URLSearchParams();
    for (const [k, v] of Object.entries(o)) if (v !== null && v !== undefined && v !== '') p.set(k, v);
    const h = '#' + p.toString().replace(/%2C/g, ',');
    if (h === location.hash) return;
    if (push) history.pushState(null, '', h); else history.replaceState(null, '', h);
  },
};
/* Organiser ground truth. Present in the page but only shown when the user turns it on. */
const Truth = (() => {
  const t = DATA.truth || {pairs: [], holt: []};
  const orig = {}, resubs = {}, kind = {};
  for (const [r, o, k] of t.pairs) { orig[r] = o; (resubs[o] = resubs[o] || []).push(r); kind[r] = k; }
  const holt = new Set(t.holt);
  return {
    related(a) {  // [{id, rel}] true matches of claim a
      const out = [];
      if (orig[a]) out.push({id: orig[a], rel: 'True original', kind: kind[a]});
      for (const r of resubs[a] || []) out.push({id: r, rel: 'True resubmission', kind: kind[r]});
      if (holt.has(a)) for (const h of t.holt) if (h !== a) out.push({id: h, rel: 'Same project, connected company'});
      return out;
    },
    rel(a, b) { const x = this.related(a).find(r => r.id === b); return x ? x.rel : null; },
    isPair(a, b) { return this.rel(a, b) !== null; },
    count() { return t.pairs.length + (t.holt.length * (t.holt.length - 1)) / 2; },
  };
})();
/* Highlight: returns a DocumentFragment of text with <mark> around matches of the given RegExps. */
function highlightText(text, regexes) {
  const frag = document.createDocumentFragment();
  const spans = [];
  for (const re of regexes || []) {
    re.lastIndex = 0; let m;
    while ((m = re.exec(text)) !== null) {
      if (m[0].length === 0) { re.lastIndex++; continue; }
      spans.push([m.index, m.index + m[0].length]);
    }
  }
  spans.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
  let pos = 0;
  for (const [s, e] of spans) {
    if (e <= pos) continue;
    const st = Math.max(s, pos);
    if (st > pos) frag.append(document.createTextNode(text.slice(pos, st)));
    frag.append(el('mark', null, text.slice(st, e)));
    pos = e;
  }
  if (pos < text.length) frag.append(document.createTextNode(text.slice(pos)));
  return frag;
}
const escRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/* Keyboard-navigable listbox helper: arrow keys, Home/End, roving focus. */
function makeListbox(ul, onPick) {
  ul.setAttribute('role', 'listbox');
  ul.tabIndex = 0;
  ul.addEventListener('keydown', e => {
    const items = $$('li[role=option]', ul);
    if (!items.length) return;
    let i = items.findIndex(li => li.getAttribute('aria-selected') === 'true');
    if (e.key === 'ArrowDown') i = Math.min(items.length - 1, i + 1);
    else if (e.key === 'ArrowUp') i = Math.max(0, i - 1);
    else if (e.key === 'Home') i = 0;
    else if (e.key === 'End') i = items.length - 1;
    else if (e.key === 'PageDown') i = Math.min(items.length - 1, i + 10);
    else if (e.key === 'PageUp') i = Math.max(0, i - 10);
    else return;
    e.preventDefault();
    if (i < 0) i = 0;
    onPick(items[i].dataset.id, items[i]);
  });
  ul.addEventListener('click', e => {
    const li = e.target.closest('li[role=option]');
    if (li) onPick(li.dataset.id, li);
  });
}
function markSelected(ul, id) {
  let sel = null;
  for (const li of $$('li[role=option]', ul)) {
    const on = li.dataset.id === id;
    li.setAttribute('aria-selected', on ? 'true' : 'false');
    if (on) sel = li;
  }
  if (sel) { ul.setAttribute('aria-activedescendant', sel.id); sel.scrollIntoView({block: 'nearest'}); }
}

/* ClaimList: searchable, filterable list of the claims.
   new ClaimList(container, claims, {onSelect(id), badges(claim) -> [Node]}) ; .select(id) ; .refresh() */
class ClaimList {
  constructor(container, claims, opts = {}) {
    this.claims = claims; this.opts = opts; this.selected = null;
    const uniq = k => [...new Set(claims.map(c => c[k]))].sort();
    this.q = el('input', {type: 'search', placeholder: 'Search id, company, sector, agent… ( / )', 'aria-label': 'Search claims'});
    this.sector = el('select', {'aria-label': 'Filter by sector'}, el('option', {value: ''}, 'All sectors'),
      uniq('sector').map(s => el('option', {value: s}, s)));
    this.agent = el('select', {'aria-label': 'Filter by agent'}, el('option', {value: ''}, 'All agents'),
      uniq('agent').map(s => el('option', {value: s}, s)));
    this.kind = el('select', {'aria-label': 'Filter by submission type'}, el('option', {value: ''}, 'Originals and resubmissions'),
      el('option', {value: 'orig'}, 'Original claims only'), el('option', {value: 'resub'}, 'Resubmissions only'));
    this.count = el('div', {class: 'count', 'aria-live': 'polite'});
    this.ul = el('ul', {class: 'listbox', 'aria-label': 'Claims'});
    container.append(el('div', {class: 'claimlist'},
      el('div', {class: 'filters'}, this.q, this.sector, this.agent, el('div', {style: {gridColumn: '1/-1'}}, this.kind)),
      this.count, this.ul));
    this.kind.style.width = '100%';
    for (const c of [this.q, this.sector, this.agent, this.kind]) c.addEventListener('input', () => this.refresh());
    makeListbox(this.ul, id => this.opts.onSelect && this.opts.onSelect(id));
    document.addEventListener('keydown', e => {
      if (e.key === '/' && !['INPUT', 'SELECT', 'TEXTAREA'].includes(document.activeElement.tagName)) { e.preventDefault(); this.q.focus(); }
    });
    this.refresh();
  }
  matches(c) {
    const q = this.q.value.trim().toLowerCase();
    if (q && !`${c.id} ${c.company} ${c.sector} ${c.agent}`.toLowerCase().includes(q)) return false;
    if (this.sector.value && c.sector !== this.sector.value) return false;
    if (this.agent.value && c.agent !== this.agent.value) return false;
    if (this.kind.value === 'orig' && c.resub) return false;
    if (this.kind.value === 'resub' && !c.resub) return false;
    return true;
  }
  refresh() {
    const shown = this.claims.filter(c => this.matches(c));
    this.ul.replaceChildren(...shown.map(c => el('li', {role: 'option', id: 'cl-' + c.id, 'data-id': c.id, 'aria-selected': 'false'},
      el('span', {class: 'id'}, c.id),
      el('span', {class: 'co', title: c.company}, c.company),
      el('span', null, c.resub ? el('span', {class: 'badge resub', title: 'Version 2 or later of a claim (visible on the return)'}, 'Resubmission')
        : el('span', {class: 'badge', title: 'First version of the claim'}, 'Original'),
        this.opts.badges ? this.opts.badges(c) : null),
      el('span', {class: 'sub'}, `${c.sector} · ${c.agent}`))));
    this.count.textContent = `${shown.length} of ${this.claims.length} claims`;
    if (this.selected) markSelected(this.ul, this.selected);
  }
  select(id) { this.selected = id; markSelected(this.ul, id); }
  focus() { this.ul.focus(); }
}

/* SideBySide: the two claims' AIF answers, one row per answer, for one project of each claim.
   renderSideBySide(container, claimA, claimB, {pa, pb, onProjects(pa, pb), note(field, pa, pb) -> Node,
                    highlightA: [RegExp], highlightB: [RegExp], titleA, titleB}) */
const FIELD_LABELS = DATA.fieldLabels;
const TEXT_FIELDS = DATA.textFields;
function renderSideBySide(container, A, B, o = {}) {
  const pa = o.pa || 0, pb = o.pb || 0;
  const projSel = (C, p, side) => C.projects.length > 1 ? el('select', {'aria-label': `Project shown for ${C.id}`,
      oninput: e => o.onProjects && o.onProjects(side === 'a' ? +e.target.value : pa, side === 'b' ? +e.target.value : pb)},
    C.projects.map((q, i) => el('option', {value: i, selected: i === p}, `Project ${i + 1} of ${C.projects.length}: ${q.project_name.slice(0, 70)}`))) : null;
  const head = C => el('div', null, el('div', null, el('strong', null, C.id), ' ', C.company),
    el('div', {class: 'small muted'}, `${C.sector} · ${C.agent}`));
  const wrap = el('div', {class: 'sbs'});
  const h = el('div', {class: 'head'}, el('div', null, head(A), projSel(A, pa, 'a')), el('div', null, head(B), projSel(B, pb, 'b')));
  wrap.append(h);
  const P = A.projects[pa] || {}, Q = B.projects[pb] || {};
  for (const f of TEXT_FIELDS) {
    const note = o.note ? o.note(f, pa, pb) : null;
    wrap.append(el('div', {class: 'row'}, el('div', {class: 'label'}, el('span', null, FIELD_LABELS[f]), el('span', {class: 'note'}, note))));
    const cell = (txt, hl) => txt ? el('div', {class: 'cell'}, highlightText(txt, hl)) : el('div', {class: 'cell empty'}, 'No answer');
    wrap.lastChild.append(cell(P[f] || '', o.highlightA), cell(Q[f] || '', o.highlightB));
  }
  container.append(wrap);
  return wrap;
}
"""


def page(title, active, body_html, data, page_js, extra_css=""):
    """Wrap a page body in the shared shell. `data` is inlined as JSON (available to JS as DATA)."""
    data = dict(data)
    data.setdefault("fieldLabels", FIELD_LABELS)
    data.setdefault("textFields", TEXT_FIELDS)
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>{SHELL_CSS}{extra_css}</style>
</head>
<body data-page="{html.escape(active)}">
{nav_html(active)}
{body_html}
<script type="application/json" id="page-data">{json_for_script(data)}</script>
<script>{SHELL_JS}
{page_js}</script>
</body>
</html>
"""


# =====================================================================================================
# EXPLORER: the three-column layout shared by the three fingerprint pages
# =====================================================================================================

EXPLORER_CSS = r"""
.toolbar{display:flex;align-items:center;gap:20px;padding:0 14px;background:var(--panel);border-bottom:1px solid var(--border);
  flex:none;height:62px;flex-wrap:nowrap}
.toolbar .sys{min-width:0;flex:1 1 0}
.toolbar .sys h1{font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.toolbar .sys p{margin:0;font-size:11.5px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.toggle{display:flex;align-items:center;gap:6px;white-space:nowrap;cursor:pointer}
.toggle input{width:15px;height:15px;accent-color:var(--true)}
.cutoff{display:grid;grid-template-columns:auto 170px auto;align-items:center;gap:2px 8px;flex:none;width:330px}
.cutoff label{font-weight:600;white-space:nowrap}
.cutoff input[type=range]{width:170px;accent-color:var(--accent)}
.cutoff output{font-variant-numeric:tabular-nums;font-weight:600;min-width:42px}
.cutoff .stats{grid-column:1/-1;font-size:11.5px;color:var(--muted);white-space:nowrap;font-variant-numeric:tabular-nums;overflow:hidden;text-overflow:ellipsis}
.histwrap{flex:none;width:260px;display:flex;flex-direction:column;gap:1px}
.histwrap .lg{font-size:10.5px;color:var(--muted);white-space:nowrap}
.histwrap .lg b{display:inline-block;width:8px;height:8px;border-radius:1px;margin:0 3px 0 6px;vertical-align:-1px}
.layout{flex:1;min-height:0;display:grid;grid-template-columns:290px 350px minmax(0,1fr)}
@media (min-width:1700px){.layout{grid-template-columns:330px 400px minmax(0,1fr)}}
.panel{min-height:0;display:flex;flex-direction:column;border-right:1px solid var(--border);background:var(--panel)}
.panel:last-child{border-right:0;background:var(--bg)}
.panel>.ph{padding:8px 10px;border-bottom:1px solid var(--border2);flex:none}
.scroll{overflow:auto;scrollbar-gutter:stable;flex:1;min-height:0}
.tabs{display:flex;gap:4px}
.tabs button[aria-selected=true]{background:var(--accent);border-color:var(--accent);color:var(--accent-text)}
.nb li{grid-template-columns:28px 46px 1fr 64px;row-gap:2px}
.nb li .rank{color:var(--muted);font-variant-numeric:tabular-nums;text-align:right}
.nb li .sc{text-align:right;font-variant-numeric:tabular-nums}
.nb li .bar{grid-column:2/5}
.nb li .sub{grid-column:2/5}
.nb li.below{opacity:.62}
.nb li.cut{display:block;cursor:default;padding:3px 10px;font-size:11px;color:var(--muted);text-align:center;
  border-bottom:1px dashed var(--muted);background:transparent}
.nb .more{padding:8px 10px}
.truthbox{margin:8px 10px 2px;padding:6px 8px;border-radius:4px;background:var(--true-bg);color:var(--true);font-size:12px}
.truthbox b{font-weight:650}
.detail{padding:12px 16px 40px;display:flex;flex-direction:column;gap:14px;max-width:1500px}
.card{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:10px 12px;box-shadow:var(--shadow)}
.card>h2{margin-bottom:6px}
.pairhead{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:baseline}
.pairhead .big{font-size:22px;font-weight:650;font-variant-numeric:tabular-nums}
.xlinks{display:flex;gap:10px;flex-wrap:wrap;font-size:12px}
.explain{font-size:12px;color:var(--muted);margin:2px 0 8px;max-width:95ch}
.empty-state{padding:30px;color:var(--muted)}
.pmatrix{border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:12px}
.pmatrix th,.pmatrix td{border:1px solid var(--border2);padding:3px 6px;text-align:left;vertical-align:top}
.pmatrix th{font-weight:600;background:var(--panel2);max-width:220px}
.pmatrix td button{border:0;background:transparent;padding:2px 4px;width:100%;text-align:right;border-radius:3px}
.pmatrix td.best button{font-weight:700}
.pmatrix td.sel{outline:2px solid var(--accent);outline-offset:-2px}
.fieldbars{display:grid;grid-template-columns:200px 1fr 54px;gap:5px 10px;align-items:center;max-width:720px}
.fieldbars .v{text-align:right;font-variant-numeric:tabular-nums}
.legend{font-size:11.5px;color:var(--muted);margin-top:6px}
.legend i{display:inline-block;width:2px;height:10px;background:var(--text);opacity:.55;vertical-align:middle;margin:0 4px}
.notes{font-size:12px;color:var(--muted)}
"""

EXPLORER_BODY = """
<div class="toolbar">
  <div class="sys"><h1 id="sys-title"></h1><p id="sys-blurb"></p></div>
  <div id="variant-slot"></div>
  <label class="toggle" title="Organiser truth: which claims really are the same project. Tools under test must not see this, so it is off by default.">
    <input type="checkbox" id="truth-toggle"> Show organiser ground truth</label>
  <div class="cutoff">
    <label for="cut">Cut-off score</label><input type="range" id="cut" min="0" max="1" step="0.001"><output id="cut-val" for="cut"></output>
    <div class="stats" id="cut-stats"></div>
  </div>
  <div class="histwrap"><svg class="hist" id="hist" width="260" height="38" role="img" aria-label="Distribution of pair scores"></svg>
    <div class="lg" id="hist-lg"></div></div>
</div>
<main class="layout">
  <section class="panel" aria-label="Claims"><div id="claims" style="height:100%"></div></section>
  <section class="panel" aria-label="Neighbours">
    <div class="ph"><div class="tabs" role="tablist">
      <button role="tab" id="tab-nb" aria-selected="true">Closest claims</button>
      <button role="tab" id="tab-pairs" aria-selected="false">All pairs above cut-off</button></div></div>
    <div id="truthbox-slot"></div>
    <div class="scroll" id="nb-scroll"></div>
  </section>
  <section class="panel" aria-label="Pair detail"><div class="scroll" id="detail-scroll"><div class="detail" id="detail"></div></div></section>
</main>
"""

EXPLORER_JS = r"""
/* ---------------------------------------------------------------- explorer (shared by the 3 systems) */
const SYS = DATA.system;          // {key, title, blurb, scoreHelp, variants: [{key,label,help}], others: [{key,file,label}]}
const CLAIMS = DATA.claims;
const N = CLAIMS.length;
const IDX = Object.fromEntries(CLAIMS.map((c, i) => [c.id, i]));
const byId = id => CLAIMS[IDX[id]];
const pidx = (i, j) => { if (i > j) [i, j] = [j, i]; return i * N - i * (i + 1) / 2 + (j - i - 1); };
const state = {claim: null, other: null, truth: false, variant: SYS.variants[0].key, tab: 'nb', cut: null, showAll: false, pa: null, pb: null};
const scoresOf = () => DATA.scores[state.variant];
const score = (a, b) => scoresOf()[pidx(IDX[a], IDX[b])];
function ranked(a) {
  const i = IDX[a], s = scoresOf();
  const out = [];
  for (let j = 0; j < N; j++) if (j !== i) out.push({id: CLAIMS[j].id, s: s[pidx(i, j)]});
  out.sort((x, y) => y.s - x.s || (x.id < y.id ? -1 : 1));
  return out;
}
function rankOf(a, b) {  // pessimistic: ties count against
  const sb = score(a, b); let r = 1;
  for (const c of CLAIMS) if (c.id !== a && c.id !== b && score(a, c.id) >= sb) r++;
  return r;
}
const range = {};
function variantRange() {
  if (range[state.variant]) return range[state.variant];
  const s = scoresOf(); let lo = Infinity, hi = -Infinity;
  for (const v of s) { if (v < lo) lo = v; if (v > hi) hi = v; }
  return (range[state.variant] = {lo, hi});
}
const barOf = (v, marker = null) => { const r = variantRange(); return bar(v - r.lo, r.hi - r.lo, marker === null ? null : marker - r.lo); };

/* ---- toolbar */
$('#sys-title').textContent = SYS.title;
$('#sys-blurb').textContent = SYS.blurb; $('#sys-blurb').title = SYS.blurb; $('#sys-title').title = SYS.title;
if (SYS.variants.length > 1) {
  const sel = el('select', {id: 'variant', 'aria-label': 'Which score to use', title: 'Which facts count towards the score',
    oninput: e => { state.variant = e.target.value; state.cut = null; state.cutSet = false; sync(); render(); }},
    SYS.variants.map(v => el('option', {value: v.key, title: v.help}, v.label)));
  $('#variant-slot').append(el('label', {class: 'small', style: {display: 'flex', flexDirection: 'column', gap: '2px'}},
    el('span', {class: 'muted'}, 'Score'), sel));
}
const truthToggle = $('#truth-toggle');
truthToggle.addEventListener('change', () => { state.truth = truthToggle.checked; sync(); render(); });
const cut = $('#cut');
cut.addEventListener('input', () => { state.cut = +cut.value; state.cutSet = true; renderCut(); renderNeighbours(); });
cut.addEventListener('change', () => sync());
$('#tab-nb').addEventListener('click', () => { state.tab = 'nb'; sync(); renderNeighbours(); });
$('#tab-pairs').addEventListener('click', () => { state.tab = 'pairs'; sync(); renderNeighbours(); });

function defaultCut() {  // a starting point only: the top 1% of all pair scores
  const s = [...scoresOf()].sort((a, b) => a - b);
  return s[Math.floor(s.length * 0.99)];
}
function renderCut() {
  const r = variantRange();
  cut.min = r.lo; cut.max = r.hi; cut.step = (r.hi - r.lo) / 1000;
  if (state.cut === null) state.cut = defaultCut();
  cut.value = state.cut;
  $('#cut-val').textContent = fmt.s(state.cut);
  const s = scoresOf();
  let above = 0, tAbove = 0, tAll = 0;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    const v = s[pidx(i, j)], t = state.truth && Truth.isPair(CLAIMS[i].id, CLAIMS[j].id);
    if (v >= state.cut) { above++; if (t) tAbove++; }
    if (t) tAll++;
  }
  const total = N * (N - 1) / 2;
  $('#cut-stats').textContent = state.truth
    ? `${fmt.n(above)} pairs at or above: ${tAbove} true, ${above - tAbove} false alarms · ${tAll - tAbove} of ${tAll} true missed`
    : `${fmt.n(above)} of ${fmt.n(total)} claim pairs at or above the cut-off`;
  $('#cut-stats').title = $('#cut-stats').textContent;
  drawHist();
}
function drawHist() {
  const svg = $('#hist'); const W = 260, H = 38, B = 50;
  const r = variantRange(), s = scoresOf();
  const all = new Array(B).fill(0), tru = new Array(B).fill(0);
  const bin = v => Math.min(B - 1, Math.floor((v - r.lo) / (r.hi - r.lo || 1) * B));
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    const v = s[pidx(i, j)];
    if (state.truth && Truth.isPair(CLAIMS[i].id, CLAIMS[j].id)) tru[bin(v)]++; else all[bin(v)]++;
  }
  const ns = 'http://www.w3.org/2000/svg';
  const mk = (t, a) => { const e = document.createElementNS(ns, t); for (const k in a) e.setAttribute(k, a[k]); return e; };
  svg.replaceChildren();
  const bw = W / B, rowH = state.truth ? 18 : 36;
  const amax = Math.max(...all.map(v => Math.sqrt(v))) || 1, tmax = Math.max(...tru) || 1;
  const t1 = mk('title', {}); t1.textContent = state.truth
    ? 'Top row: unrelated pairs (height on a square-root scale). Bottom row: true matches. The line is the cut-off.'
    : 'Number of claim pairs at each score (square-root scale). The line is the cut-off.';
  svg.append(t1);
  all.forEach((v, k) => { if (v) { const h = Math.max(1, Math.sqrt(v) / amax * rowH);
    svg.append(mk('rect', {x: k * bw, y: rowH - h, width: bw - 0.5, height: h, fill: 'var(--bar2)'})); } });
  if (state.truth) tru.forEach((v, k) => { if (v) { const h = Math.max(1.5, v / tmax * (rowH - 4));
    svg.append(mk('rect', {x: k * bw, y: H - h, width: bw - 0.5, height: h, fill: 'var(--true)'})); } });
  svg.append(mk('line', {x1: 0, x2: W, y1: rowH + .5, y2: rowH + .5, stroke: 'var(--border)'}));
  const x = (state.cut - r.lo) / (r.hi - r.lo || 1) * W;
  svg.append(mk('line', {x1: x, x2: x, y1: 0, y2: H, stroke: 'var(--accent)', 'stroke-width': 2}));
  $('#hist-lg').replaceChildren(...(state.truth
    ? [el('b', {style: {background: 'var(--bar2)'}}), 'unrelated pairs', el('b', {style: {background: 'var(--true)'}}), 'true matches']
    : [el('b', {style: {background: 'var(--bar2)'}}), 'all claim pairs by score', el('b', {style: {background: 'var(--accent)', width: '2px'}}), 'cut-off']));
}

/* ---- claim list */
const list = new ClaimList($('#claims'), CLAIMS, {
  onSelect: id => selectClaim(id, true),
  badges: c => state.truth && Truth.related(c.id).length ? el('span', {class: 'badge truth', title: 'Has a true match in the organiser ground truth: ' + Truth.related(c.id).map(r => r.id).join(', ')}, '✓') : null,
});
function selectClaim(id, keepFocus) {
  if (!byId(id) || id === state.claim) return;
  state.claim = id; state.showAll = false;
  const nb = ranked(id);
  state.other = nb[0].id; state.pa = state.pb = null;
  list.select(id); sync(); renderNeighbours(); renderDetail();
}
function selectOther(id) {
  if (!byId(id) || id === state.other) return;
  state.other = id; state.pa = state.pb = null; sync(); markSelected($('#nb-list'), id); renderDetail();
}

/* ---- neighbours / pairs above cut-off */
function renderNeighbours() {
  $('#tab-nb').setAttribute('aria-selected', state.tab === 'nb');
  $('#tab-pairs').setAttribute('aria-selected', state.tab === 'pairs');
  const box = $('#truthbox-slot'); box.replaceChildren();
  const sc = $('#nb-scroll'); sc.replaceChildren();
  if (state.tab === 'pairs') return renderPairsAbove(sc);
  if (!state.claim) return;
  const nb = ranked(state.claim);
  if (state.truth) {
    const rel = Truth.related(state.claim);
    box.append(el('div', {class: 'truthbox', role: 'note'}, rel.length
      ? rel.map((r, k) => [k ? el('br') : null, el('b', null, r.rel), ` ${r.id}: ranked `, el('b', null, rankOf(state.claim, r.id)),
        ` of ${N - 1} (score ${fmt.s(score(state.claim, r.id))})`, r.kind ? ` · ${r.kind}` : ''])
      : 'No true match: per the organiser this claim is unrelated to every other claim.'));
  }
  const ul = el('ul', {class: 'listbox nb', id: 'nb-list', 'aria-label': `Claims closest to ${state.claim}`});
  const limit = state.showAll ? nb.length : 25;
  let cutShown = false;
  nb.slice(0, limit).forEach((x, k) => {
    if (!cutShown && x.s < state.cut) { cutShown = true; ul.append(el('li', {class: 'cut', 'aria-hidden': 'true'}, `cut-off ${fmt.s(state.cut)}`)); }
    ul.append(nbItem(x, k + 1));
  });
  sc.append(ul);
  // pin true matches that fall outside the visible list
  const extra = state.truth ? Truth.related(state.claim).filter(r => nb.findIndex(x => x.id === r.id) >= limit) : [];
  if (extra.length) {
    ul.append(el('li', {class: 'cut', 'aria-hidden': 'true'}, '… true matches further down'));
    for (const r of extra) { const k = nb.findIndex(x => x.id === r.id); ul.append(nbItem(nb[k], k + 1)); }
  }
  if (!state.showAll) sc.append(el('div', {class: 'more'}, el('button', {onclick: () => { state.showAll = true; renderNeighbours(); }}, `Show all ${nb.length}`)));
  makeListbox(ul, id => selectOther(id));
  markSelected(ul, state.other);
}
function nbItem(x, rank) {
  const c = byId(x.id);
  const rel = state.truth ? Truth.rel(state.claim, x.id) : null;
  return el('li', {role: 'option', id: 'nb-' + x.id, 'data-id': x.id, 'aria-selected': 'false', class: x.s < state.cut ? 'below' : null},
    el('span', {class: 'rank'}, rank), el('span', {class: 'id'}, x.id),
    el('span', {class: 'co', title: c.company}, c.company, ' ', rel ? el('span', {class: 'badge truth'}, rel) : null),
    el('span', {class: 'sc'}, fmt.s(x.s)),
    barOf(x.s, state.cut),
    el('span', {class: 'sub'}, `${c.sector} · ${c.agent}`, c.resub ? ' · resubmission' : ''));
}
function renderPairsAbove(sc) {
  const s = scoresOf(), out = [];
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) if (s[pidx(i, j)] >= state.cut) out.push([s[pidx(i, j)], i, j]);
  out.sort((a, b) => b[0] - a[0]);
  const ul = el('ul', {class: 'listbox nb', id: 'nb-list', 'aria-label': 'Pairs above the cut-off'});
  out.slice(0, 300).forEach(([v, i, j], k) => {
    const a = CLAIMS[i], b = CLAIMS[j];
    const rel = state.truth ? Truth.rel(a.id, b.id) : null;
    ul.append(el('li', {role: 'option', id: 'pr-' + a.id + '-' + b.id, 'data-id': a.id + '|' + b.id, 'aria-selected': 'false'},
      el('span', {class: 'rank'}, k + 1), el('span', {class: 'id'}, a.id),
      el('span', {class: 'co'}, el('strong', null, b.id), ' ', rel ? el('span', {class: 'badge truth'}, 'true match')
        : state.truth ? el('span', {class: 'badge'}, 'unrelated') : null),
      el('span', {class: 'sc'}, fmt.s(v)), barOf(v, state.cut),
      el('span', {class: 'sub'}, `${a.company} · ${b.company}`)));
  });
  sc.append(el('div', {class: 'small muted', style: {padding: '6px 10px'}},
    out.length ? `${fmt.n(out.length)} pairs at or above ${fmt.s(state.cut)}` + (out.length > 300 ? ' (first 300 shown)' : '') : 'No pairs at or above the cut-off.'));
  sc.append(ul);
  makeListbox(ul, key => { const [a, b] = key.split('|'); state.claim = null; selectClaim(a); selectOther(b); markSelected(ul, key); state.tab = 'pairs'; sync(); renderNeighbours(); });
  if (state.claim && state.other) markSelected(ul, [state.claim, state.other].sort((x, y) => IDX[x] - IDX[y]).join('|'));
}

/* ---- pair detail */
function renderDetail() {
  const d = $('#detail'); d.replaceChildren();
  if (!state.claim || !state.other) { d.append(el('div', {class: 'empty-state'}, 'Pick a claim on the left.')); return; }
  const A = byId(state.claim), B = byId(state.other);
  const v = score(A.id, B.id);
  const rel = state.truth ? Truth.rel(A.id, B.id) : null;
  const hashFor = () => new URLSearchParams({claim: A.id, other: B.id, ...(state.truth ? {truth: 1} : {})}).toString();
  d.append(el('div', {class: 'card'},
    el('div', {class: 'pairhead'},
      el('h2', {tabindex: '-1', id: 'pair-title'}, `${A.id} vs ${B.id}`),
      el('span', null, el('span', {class: 'big'}, fmt.s(v)), ' ', el('span', {class: 'muted'}, SYS.scoreName)),
      el('span', {class: 'muted'}, `${B.id} is ${A.id}'s no. ${rankOf(A.id, B.id)} match; ${A.id} is ${B.id}'s no. ${rankOf(B.id, A.id)}`),
      el('span', null, v >= state.cut ? el('span', {class: 'badge resub'}, 'above cut-off') : el('span', {class: 'badge'}, 'below cut-off')),
      state.truth ? el('span', {class: rel ? 'badge truth' : 'badge'}, rel ? `Ground truth: ${rel}` : 'Ground truth: unrelated') : null),
    el('p', {class: 'explain'}, SYS.scoreHelp),
    el('div', {class: 'xlinks'}, el('span', {class: 'muted'}, 'Same pair in:'),
      SYS.others.map(o => el('a', {href: `${o.file}#${hashFor()}`}, o.label)))));
  const ctx = {A, B, state, rerender: renderDetail};
  SYS_RENDER(d, ctx);
}

/* ---- state <-> URL */
function sync() {
  Hash.set({claim: state.claim, other: state.other, truth: state.truth ? 1 : null,
    score: state.variant !== SYS.variants[0].key ? state.variant : null, tab: state.tab === 'pairs' ? 'pairs' : null,
    cut: state.cutSet && state.cut !== null ? state.cut.toFixed(4) : null});
}
function fromHash() {
  const h = Hash.get();
  state.truth = h.truth === '1'; truthToggle.checked = state.truth;
  if (h.score && SYS.variants.some(v => v.key === h.score)) state.variant = h.score;
  const vs = $('#variant'); if (vs) vs.value = state.variant;
  state.tab = h.tab === 'pairs' ? 'pairs' : 'nb';
  state.cutSet = h.cut !== undefined && !isNaN(+h.cut);
  state.cut = state.cutSet ? +h.cut : null;
  const c = h.claim && byId(h.claim) ? h.claim : CLAIMS.find(c => c.id === 'N059') ? 'N059' : CLAIMS[0].id;
  state.claim = c; list.select(c);
  state.other = h.other && byId(h.other) && h.other !== c ? h.other : ranked(c)[0].id;
  state.pa = state.pb = null;
}
function render() { list.refresh(); list.select(state.claim); renderCut(); renderNeighbours(); renderDetail(); }
window.addEventListener('hashchange', () => { fromHash(); render(); });
// keep the hash on nav links so the same pair opens on the other pages
for (const a of $$('.topbar nav a')) a.addEventListener('click', () => {
  if (['embeddings', 'hardfacts', 'claimcard'].includes(a.dataset.page)) a.href = a.getAttribute('href').split('#')[0] + location.hash;
});
"""

EXPLORER_INIT_JS = r"""
fromHash(); render(); sync();
"""


def explorer_page(key, title, data, sys_js, extra_css=""):
    others = [{"key": k, "file": f, "label": lab} for k, f, lab in NAV_PAGES
              if k in ("embeddings", "hardfacts", "claimcard") and k != key]
    data["system"]["others"] = others
    return page(f"{title} – R&D claim fingerprints", key, EXPLORER_BODY, data,
                EXPLORER_JS + "\n" + sys_js + "\n" + EXPLORER_INIT_JS, EXPLORER_CSS + extra_css)


# =====================================================================================================
# SYSTEM 1: per-answer embeddings
# =====================================================================================================

EMB_FIELDS = AIF_FIELDS
EMB_WEIGHTS = np.array([0.5, 1.0, 1.0, 1.0, 1.0])


def _load_npz(path):
    """Read an .npz of float32 vectors with the stdlib zip reader (no pickle)."""
    out = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            b = z.read(name)
            hl = int.from_bytes(b[8:10], "little")
            out[name[:-4]] = np.frombuffer(b[10 + hl:], dtype="<f4")
    return out


def embeddings_data(claims):
    """Per project pair, per AIF answer: cosine after the prototype's `pc1` adjustment (corpus-centred,
    top principal component removed, per field). Uses the on-disk cache only; missing texts -> null."""
    cache = _load_npz(FP / "embeddings" / "embeddings_cache.npz")
    model = "openai/text-embedding-3-small"
    key = lambda t: hashlib.sha1((model + "\0" + t).encode()).hexdigest()  # noqa: E731  (as run.py)
    rows = []  # (claim index, project index)
    for ci, c in enumerate(claims):
        raw_path = DATA / "raw" / (f"{c['id']}.json" if c["id"].startswith("N") else f"existing-{c['id']}.json")
        raw = json.loads(raw_path.read_text())["result"]["projects"] if raw_path.exists() else c["projects"]
        for pi in range(len(c["projects"])):
            rows.append((ci, pi, raw[pi] if pi < len(raw) else c["projects"][pi]))
    k = len(rows)
    out = {"rows": [[ci, pi] for ci, pi, _ in rows], "fields": {}, "ref": {}}
    missing = 0
    for f in EMB_FIELDS:
        vecs = [cache.get(key(str(p.get(f, "")))) for _, _, p in rows]
        have = [i for i, v in enumerate(vecs) if v is not None]
        missing += k - len(have)
        X = np.stack([vecs[i] for i in have]).astype(np.float64)
        X /= np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)
        Z = X - X.mean(0)
        _, _, vt = np.linalg.svd(Z, full_matrices=False)
        u = vt[0]
        Z = Z - np.outer(Z @ u, u)
        Z /= np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-12)
        C = np.full((k, k), np.nan)
        C[np.ix_(have, have)] = Z @ Z.T
        flat = []
        for i in range(k):
            for j in range(i + 1, k):
                flat.append(None if np.isnan(C[i, j]) else int(round(C[i, j] * 1000)))
        out["fields"][f] = flat
        diff = [C[i, j] for i in range(k) for j in range(i + 1, k) if rows[i][0] != rows[j][0] and not np.isnan(C[i, j])]
        out["ref"][f] = round(float(np.quantile(diff, 0.95)), 3)
    if missing:
        warn(f"embeddings: {missing} project answers not in the cache (text changed since the run); shown as n/a")
    out["weights"] = (EMB_WEIGHTS / EMB_WEIGHTS.sum()).round(4).tolist()
    return out


EMB_JS = r"""
const E = DATA.emb;
const K = E.rows.length;
const projRow = {};  // "ci:pi" -> row
E.rows.forEach(([ci, pi], r) => projRow[ci + ':' + pi] = r);
const ppIdx = (r, s) => { if (r > s) [r, s] = [s, r]; return r * K - r * (r + 1) / 2 + (s - r - 1); };
const SHORT = {field_science_technology: 'Field of science', knowledge_at_start: 'Knowledge at start', advance_sought: 'Advance sought',
  uncertainties: 'Uncertainties', work_to_overcome_uncertainties: 'Work done'};
function fieldCos(A, pa, B, pb, f) {
  const r = projRow[IDX[A.id] + ':' + pa], s = projRow[IDX[B.id] + ':' + pb];
  if (r === undefined || s === undefined) return null;
  const v = E.fields[f][ppIdx(r, s)];
  return v === null || v === undefined ? null : v / 1000;
}
function projScore(A, pa, B, pb) {
  let num = 0, den = 0;
  DATA.aifFields.forEach((f, k) => { const v = fieldCos(A, pa, B, pb, f); if (v !== null) { num += E.weights[k] * v; den += E.weights[k]; } });
  return den ? num / den : null;
}
function projectMatrix(A, B, scoreFn, selected, onPick, help) {
  const M = A.projects.map((_, i) => B.projects.map((_, j) => scoreFn(i, j)));
  let best = [0, 0];
  M.forEach((row, i) => row.forEach((v, j) => { if (v !== null && v > (M[best[0]][best[1]] ?? -9)) best = [i, j]; }));
  const t = el('table', {class: 'pmatrix'});
  t.append(el('tr', null, el('th', null, `${A.id} ↓  ${B.id} →`), B.projects.map((p, j) => el('th', {title: p.project_name}, `${j + 1}. ${p.project_name.slice(0, 42)}`))));
  M.forEach((row, i) => t.append(el('tr', null, el('th', {title: A.projects[i].project_name}, `${i + 1}. ${A.projects[i].project_name.slice(0, 42)}`),
    row.map((v, j) => el('td', {class: [(i === best[0] && j === best[1]) ? 'best' : '', (i === selected[0] && j === selected[1]) ? 'sel' : ''].join(' ')},
      el('button', {onclick: () => onPick(i, j), 'aria-label': `Compare project ${i + 1} of ${A.id} with project ${j + 1} of ${B.id}`,
        'aria-pressed': (i === selected[0] && j === selected[1]) ? 'true' : 'false'}, fmt.s(v)))))));
  return {node: el('div', null, el('p', {class: 'explain'}, help), t), best};
}
const SYS_RENDER = (d, {A, B, state}) => {
  const best = (() => { let b = [0, 0], bv = -9; A.projects.forEach((_, i) => B.projects.forEach((_, j) => { const v = projScore(A, i, B, j); if (v !== null && v > bv) { bv = v; b = [i, j]; } })); return b; })();
  if (state.pa === null) { state.pa = best[0]; state.pb = best[1]; }
  const pick = (i, j) => { state.pa = i; state.pb = j; renderDetail(); };
  const card = el('div', {class: 'card'}, el('h2', null, 'Similarity by AIF answer'));
  if (A.projects.length > 1 || B.projects.length > 1) {
    card.append(el('h3', {style: {margin: '4px 0'}}, 'Project-to-project matching'),
      projectMatrix(A, B, (i, j) => projScore(A, i, B, j), [state.pa, state.pb], pick,
        'Each cell is the average similarity of the five answers for one project of each claim (the field-of-science answer counts half). The bold cell is the best-matching pair; click a cell to compare those two projects below.').node);
  }
  card.append(el('h3', {style: {margin: '10px 0 4px'}}, `Project ${state.pa + 1} of ${A.id} vs project ${state.pb + 1} of ${B.id}`));
  const g = el('div', {class: 'fieldbars'});
  for (const f of DATA.aifFields) {
    const v = fieldCos(A, state.pa, B, state.pb, f);
    g.append(el('span', null, DATA.fieldLabels[f]), v === null ? el('span', {class: 'muted small'}, 'not available (text changed since the run)') : bar(Math.max(0, v), 1, E.ref[f],
      `${fmt.s(v)}; 95% of project pairs from different claims score below ${fmt.s(E.ref[f])}`), el('span', {class: 'v'}, fmt.s(v, 2)));
  }
  card.append(g, el('div', {class: 'legend'}, 'Bar: how alike the two answers are in meaning (0 = no more alike than a typical pair, 1 = identical).',
    el('i'), '95% of project pairs from different claims score below this mark.'));
  d.append(card);
  const sbs = el('div', {class: 'card'}, el('h2', null, 'The two claims side by side'),
    el('p', {class: 'explain'}, 'This method compares meaning, not wording, so it has no shared words to highlight. The bar beside each answer shows how alike it is.'));
  renderSideBySide(sbs, A, B, {pa: state.pa, pb: state.pb, onProjects: pick,
    note: (f, pa, pb) => { if (f === 'project_name') return el('span', {class: 'small muted'}, 'not compared (names are left out on purpose)');
      const v = fieldCos(A, pa, B, pb, f); return v === null ? null : el('span', {style: {display: 'flex', gap: '6px', alignItems: 'center', width: '200px'}},
        el('span', {style: {flex: 1}}, bar(Math.max(0, v), 1, E.ref[f])), el('span', {class: 'small', style: {fontVariantNumeric: 'tabular-nums'}}, fmt.s(v, 2))); }});
  d.append(sbs);
};
"""


# =====================================================================================================
# SYSTEM 2: hard facts
# =====================================================================================================

HF_FAMILY_LABELS = {
    "id_company": ("Company identity", "Company number, UTR, company name"),
    "id_address": ("Registered address", "Address parts and postcode"),
    "id_people": ("People", "Named officers and other people"),
    "id_orgs": ("Organisations named", "Companies named in the text"),
    "id_product": ("Declared product", "The product or platform field"),
    "agent": ("Agent", "The agent firm"),
    "context": ("Claim context", "Accounting period, SIC code, sector, size, scheme, number of projects"),
    "financials": ("Company financials", "Turnover, profit or loss, total R&D spend, headcount"),
    "costs": ("Cost figures", "Exact cost amounts, cost mix, qualifying expenditure, benefit"),
    "staff": ("Staff table", "Salaries, roles and R&D time shares"),
    "measurements": ("Measurements", "Numbers with units in the narrative (45 N/mm², 8 %)"),
    "numbers": ("Other numbers", "Distinctive bare numbers in the narrative"),
    "money": ("Money in the text", "£ amounts in the narrative"),
    "dates": ("Dates", "Days, months and quarters in the narrative"),
    "codes": ("Codes and IDs", "Experiment codes, part numbers, ticket references"),
    "standards": ("Standards", "Standards cited (ISO, BS EN …)"),
    "propernouns": ("Names and terms", "Capitalised names, acronyms and coined terms in the narrative"),
}
HF_CLASS_LABELS = {"identity": "Who the claimant is", "agent": "Agent", "structure": "Claim figures (not text)",
                   "narrative": "Facts in the project text"}
FAMILY_CLASS = {
    "id_company": "identity", "id_address": "identity", "id_people": "identity", "id_orgs": "identity",
    "id_product": "identity", "agent": "agent", "context": "structure", "financials": "structure",
    "costs": "structure", "staff": "structure", "measurements": "narrative", "numbers": "narrative",
    "money": "narrative", "dates": "narrative", "codes": "narrative", "standards": "narrative",
    "propernouns": "narrative",
}
FAMILIES = list(FAMILY_CLASS)
HF_SETS = {"content": [f for f in FAMILIES if FAMILY_CLASS[f] in ("structure", "narrative")],
           "all": FAMILIES,
           "narrative": [f for f in FAMILIES if FAMILY_CLASS[f] == "narrative"]}


def hardfacts_data(claims):
    fps = {}
    for line in (FP / "hardfacts" / "fingerprints.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        fps[r["claim_id"]] = {f: set(r.get(f) or []) for f in FAMILIES}
    n = len(fps)
    df = Counter((f, v) for fp in fps.values() for f, s in fp.items() for v in s)
    facts, fidx = [], {}
    for (f, v), d in sorted(df.items()):
        fidx[(f, v)] = len(facts)
        facts.append([FAMILIES.index(f), v, d])
    per_claim = []
    for c in claims:
        fp = fps.get(c["id"], {f: set() for f in FAMILIES})
        per_claim.append([sorted(fidx[(f, v)] for v in fp[f]) for f in FAMILIES])
    # self-check: re-scoring from the fingerprints must reproduce scores.csv (as the JS does)
    w = {k: math.log(n / d) for k, d in df.items()}
    ids = [c["id"] for c in claims]
    ref = {}
    with open(FP / "hardfacts" / "scores.csv") as fh:
        for r in csv.DictReader(fh):
            ref[(r["claim_a"], r["claim_b"])] = float(r["score"])
    worst = 0.0
    for a, b in combinations([i for i in ids if i in fps], 2):
        fams = HF_SETS["content"]
        num = sum(w[(f, v)] ** 2 for f in fams for v in fps[a][f] & fps[b][f])
        na = sum(w[(f, v)] ** 2 for f in fams for v in fps[a][f])
        nb = sum(w[(f, v)] ** 2 for f in fams for v in fps[b][f])
        s = num / math.sqrt(na * nb) if num else 0.0
        r = ref.get((a, b), ref.get((b, a)))
        if r is not None:
            worst = max(worst, abs(r - s))
    print(f"hardfacts: re-scored {len(ids) * (len(ids) - 1) // 2} pairs from fingerprints.jsonl, max |diff| vs scores.csv = {worst:.6f}")
    return {"n": n, "families": FAMILIES, "familyClass": FAMILY_CLASS, "familyLabels": HF_FAMILY_LABELS,
            "classLabels": HF_CLASS_LABELS, "sets": HF_SETS, "facts": facts, "claimFacts": per_claim}


HF_JS = r"""
const H = DATA.hf;
const W = H.facts.map(([, , df]) => Math.log(H.n / df));
const SET = () => H.sets[state.variant];
const MONTHS = ['january','february','march','april','may','june','july','august','september','october','november','december'];
function factRegexes(fam, v) {
  const nb = '(?<![\\w.])', ne = '(?![\\w]|\\.\\d)';
  const num = x => { const parts = x.split('.'); const int = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return (int === parts[0] ? escRe(x) : `(?:${escRe(x)}|${escRe(int + (parts[1] ? '.' + parts[1] : ''))})`); };
  if (fam === 'propernouns') return [new RegExp(`\\b${escRe(v).replace(/-/g, '[-‑ ]')}\\b`, 'gi')];
  if (fam === 'codes') return [new RegExp(`\\b${escRe(v)}\\b`, 'gi')];
  if (fam === 'standards') { const x = v.replace(/^std:/, ''); return [new RegExp(`${nb}${escRe(x)}${ne}`, 'g')]; }
  if (fam === 'numbers') return [new RegExp(`${nb}${num(v)}${ne}`, 'g')];
  if (fam === 'money') return [new RegExp(`£\\s?${num(v.replace(/^\D+/, ''))}`, 'g')];
  if (fam === 'measurements') { const nums = (v.split(' ')[0].match(/\d+(?:\.\d+)?/g) || []); return nums.map(x => new RegExp(`${nb}${num(x)}${ne}`, 'g')); }
  if (fam === 'dates') {
    let m = v.match(/^(\d{4})-(\d{2})(?:-(\d{2}))?$/);
    if (m) { const mon = MONTHS[+m[2] - 1], ab = mon.slice(0, 3);
      if (m[3]) return [new RegExp(`${escRe(v)}|\\b0?${+m[3]}(?:st|nd|rd|th)?\\s+(?:${mon}|${ab})\\.?,?\\s+${m[1]}\\b|\\b(?:${mon}|${ab})\\.?\\s+0?${+m[3]}(?:st|nd|rd|th)?,?\\s+${m[1]}\\b|\\b${m[3]}/${m[2]}/${m[1]}\\b`, 'gi')];
      return [new RegExp(`${escRe(v)}(?!-\\d)|\\b(?:${mon}|${ab})\\.?\\s+${m[1]}\\b`, 'gi')]; }
    m = v.match(/^(\d{4})Q(\d)$/); if (m) return [new RegExp(`\\bQ${m[2]}\\s+${m[1]}\\b|\\b${m[1]}\\s*Q${m[2]}\\b`, 'gi')];
  }
  return [];
}
const prettyFact = (fam, v) => {
  if (fam === 'standards') return v.replace(/^std:/, '');
  if (fam === 'staff') return v.replace(/#\d+$/, '').replace(/^role_sal_pct:(.*):(\d+):([\d.]+)$/, (_, r, s, p) => `${r}, £${fmt.n(+s)}, ${Math.round(p * 100)}% R&D`)
    .replace(/^role_sal:(.*):(\d+)$/, (_, r, s) => `${r}, £${fmt.n(+s)}`).replace(/^sal:(\d+)$/, (_, s) => `salary £${fmt.n(+s)}`).replace(/^n_staff:/, 'staff count ');
  if (fam === 'costs' || fam === 'financials') return v.replace(/^mix:([a-z_]+):(\d+)$/, (_, k, b) => `${k.replace(/_/g, ' ')} ≈ ${b * 2}% of costs`)
    .replace(/^headcount:(\d+)$/, 'headcount $1').replace(/^rd_intensity:([\d.]+)$/, (_, x) => `R&D intensity ${(+x * 100).toFixed(1)}%`)
    .replace(/^([a-z_]+):(-?\d{3,})$/, (_, k, s) => `${k.replace(/_/g, ' ')} £${fmt.n(+s)}`).replace(/_/g, ' ');
  return v.replace(/^(crn|utr|name|nameword|addr|pc|agent|org|w|product|pword|ap|field|nproj|sector|sic_code|size|scheme|categories):/, (_, k) => ({crn: 'company no. ', utr: 'UTR ', name: '', nameword: 'name word ', addr: '', pc: 'postcode ', agent: 'agent ', org: '', w: '', product: '', pword: 'product word ', ap: 'period ', field: 'field: ', nproj: 'projects: ', sector: 'sector: ', sic_code: 'SIC ', size: 'size: ', scheme: 'scheme: ', categories: 'cost categories: '})[k] ?? '');
};
function sharedFacts(A, B) {
  const fa = H.claimFacts[IDX[A.id]], fb = H.claimFacts[IDX[B.id]];
  const res = {}, normA = {}, normB = {};
  H.families.forEach((f, k) => {
    const sb = new Set(fb[k]);
    res[f] = fa[k].filter(x => sb.has(x)).sort((x, y) => W[y] - W[x]);
    normA[f] = fa[k].reduce((s, x) => s + W[x] * W[x], 0);
    normB[f] = fb[k].reduce((s, x) => s + W[x] * W[x], 0);
  });
  return {res, normA, normB, countA: fa.map(x => x.length), countB: fb.map(x => x.length)};
}
const css = document.createElement('style');
css.textContent = `.stack{display:flex;height:14px;border-radius:3px;overflow:hidden;background:var(--track);max-width:720px}
.stack span{display:block;height:100%;border-right:1px solid var(--panel)}
.fam{border-top:1px solid var(--border2);padding:7px 0}
.fam.off h4>span:first-child{font-weight:600}
.fam h4{display:flex;gap:10px;align-items:baseline}
.fam h4 .c{margin-left:auto;font-weight:400;font-variant-numeric:tabular-nums}
.chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:5px}
.chip{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--border);border-radius:3px;padding:1px 6px;font-size:12px;background:var(--panel2)}
.chip .w{display:inline-block;width:34px;height:5px;background:var(--track);border-radius:2px;position:relative;overflow:hidden}
.chip .w b{position:absolute;left:0;top:0;bottom:0;background:var(--accent)}
.chip .df{color:var(--muted);font-size:11px}
.clsh{margin-top:10px;font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.none{font-size:12px;color:var(--muted)}`;
document.head.append(css);
const FAM_SHADES = ['var(--accent)', 'var(--bar2)'];
const SYS_RENDER = (d, {A, B, state}) => {
  const sf = sharedFacts(A, B), set = new Set(SET());
  const na = SET().reduce((s, f) => s + sf.normA[f], 0), nb = SET().reduce((s, f) => s + sf.normB[f], 0);
  const den = Math.sqrt(na * nb) || 1;
  const contrib = f => sf.res[f].reduce((s, x) => s + W[x] * W[x], 0) / den;
  const total = SET().reduce((s, f) => s + contrib(f), 0);
  const card = el('div', {class: 'card'}, el('h2', null, 'Shared facts, by family'),
    el('p', {class: 'explain'}, 'Each fact gets a rarity weight: a fact found in only two claims weighs most; one found in most claims weighs almost nothing (weight = log of claims ÷ claims with the fact). The score is the share of both claims\' weighted facts that they have in common, so it splits exactly into the families below.'));
  // stacked contribution bar
  const order = SET().filter(f => contrib(f) > 0).sort((x, y) => contrib(y) - contrib(x));
  const stack = el('div', {class: 'stack', role: 'img', 'aria-label': 'Score split by family: ' + order.map(f => `${H.familyLabels[f][0]} ${fmt.s(contrib(f))}`).join(', ')});
  order.forEach((f, k) => stack.append(el('span', {style: {width: (contrib(f) * 100) + '%', background: FAM_SHADES[k % 2], opacity: 1 - Math.min(0.5, k * 0.06)}, title: `${H.familyLabels[f][0]}: ${fmt.s(contrib(f))}`})));
  card.append(el('div', {class: 'small', style: {margin: '4px 0'}}, `Score ${fmt.s(total)} = `, order.length ? order.map((f, k) => [k ? ' + ' : '', el('b', null, H.familyLabels[f][0]), ` ${fmt.s(contrib(f))}`]) : 'nothing shared'), stack);
  let lastCls = null;
  const empty = [];
  for (const f of H.families) {
    const cls = H.familyClass[f];
    const sh = sf.res[f];
    const k = H.families.indexOf(f);
    if (!sh.length) { empty.push(f); continue; }
    if (cls !== lastCls) { card.append(el('div', {class: 'clsh'}, H.classLabels[cls])); lastCls = cls; }
    const chips = el('div', {class: 'chips'});
    const showN = 40;
    sh.slice(0, showN).forEach(x => { const [, v, df] = H.facts[x];
      chips.append(el('span', {class: 'chip', title: `Found in ${df} of ${H.n} claims; rarity weight ${fmt.s(W[x], 2)}`},
        prettyFact(f, v), el('span', {class: 'w', 'aria-hidden': 'true'}, el('b', {style: {width: (W[x] / Math.log(H.n / 2) * 100) + '%'}})),
        el('span', {class: 'df'}, `in ${df}`))); });
    if (sh.length > showN) chips.append(el('span', {class: 'chip df'}, `+ ${sh.length - showN} more`));
    card.append(el('div', {class: 'fam' + (set.has(f) ? '' : ' off')},
      el('h4', null, H.familyLabels[f][0], el('span', {class: 'muted', style: {fontWeight: 400}}, H.familyLabels[f][1]),
        el('span', {class: 'c'}, set.has(f) ? `${sh.length} shared (of ${sf.countA[k]} / ${sf.countB[k]}) · adds ${fmt.s(contrib(f))}` : `${sh.length} shared · not counted in this score`)),
      chips));
  }
  if (empty.length) card.append(el('div', {class: 'none', style: {marginTop: '8px'}}, 'Nothing shared in: ' + empty.map(f => H.familyLabels[f][0]).join(', ') + '.'));
  card.append(el('p', {class: 'notes', style: {marginTop: '8px'}}, 'Caution: a resubmission copies the original\'s company number, UTR, staff table and cost figures, so identity and claim-figure facts find resubmissions trivially. "Facts in the project text only" is the honest test of rewording.'));
  d.append(card);
  // highlights: narrative facts found in the text
  const regs = [];
  for (const f of H.families) if (H.familyClass[f] === 'narrative') for (const x of sf.res[f]) regs.push(...factRegexes(f, H.facts[x][1]));
  const sbs = el('div', {class: 'card'}, el('h2', null, 'The two claims side by side'),
    el('p', {class: 'explain'}, 'Shared facts from the project text are highlighted where they can be found again in the wording (approximate: numbers are matched without their units, and dates in their common written forms).'));
  if (state.pa === null) { state.pa = 0; state.pb = 0; }
  renderSideBySide(sbs, A, B, {pa: state.pa, pb: state.pb, onProjects: (i, j) => { state.pa = i; state.pb = j; renderDetail(); }, highlightA: regs, highlightB: regs});
  d.append(sbs);
};
"""


# =====================================================================================================
# SYSTEM 3: claim cards
# =====================================================================================================

CC_SLOTS = ["domains", "sub_domain", "object_of_study", "key_concepts", "baseline", "advances", "uncertainties",
            "methods_and_activities", "materials_and_substances", "equipment_and_tools", "measured_targets",
            "failures_and_iterations", "outcomes"]
CC_SLOT_LABELS = {"domains": "Domains", "sub_domain": "Specific field", "object_of_study": "What is being developed",
                  "key_concepts": "Key concepts", "baseline": "Starting point (baseline)", "advances": "Advances sought",
                  "uncertainties": "Uncertainties", "methods_and_activities": "Methods and activities",
                  "materials_and_substances": "Materials and data", "equipment_and_tools": "Equipment and tools",
                  "measured_targets": "Measured targets", "failures_and_iterations": "Failures and iterations",
                  "outcomes": "Outcomes"}
STOP = {"the", "a", "an", "of", "and", "for", "to", "in", "on", "with", "by", "at", "or", "from", "per", "into", "under", "as"}


def _stem(w):
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def _tokens(s):
    return [_stem(w) for w in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", s.lower()) if w not in STOP]


def _slot_items(card, slot):
    v = card.get(slot)
    if slot == "measured_targets":
        return [" ".join(x for x in (t.get("metric", ""), t.get("value", ""), t.get("unit", "")) if x) for t in v or []]
    if isinstance(v, str):
        return [v] if v else []
    return list(v or [])


def _b1_project(ca, cb):
    """Port of b1_soft_token for one project pair (mirrors fingerprint/claimcard/run.py)."""
    tot, nslots = 0.0, 0
    for s in CC_SLOTS:
        A = [set(_tokens(x)) for x in _slot_items(ca, s)]
        B = [set(_tokens(x)) for x in _slot_items(cb, s)]
        if not A and not B:
            continue
        nslots += 1
        if not A or not B:
            continue
        j = lambda x, y: len(x & y) / len(x | y) if (x | y) else 0.0  # noqa: E731
        cov_a = sum(max(j(x, y) for y in B) for x in A) / len(A)
        cov_b = sum(max(j(y, x) for x in A) for y in B) / len(B)
        tot += (cov_a + cov_b) / 2
    return tot / nslots if nslots else 0.0


def claimcard_data(claims):
    cards = defaultdict(dict)
    for line in (FP / "claimcard" / "cards.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        cards[r["claim_id"]][r["project_index"]] = r["card"]
    out = []
    for c in claims:
        cc = cards.get(c["id"], {})
        out.append([{s: cc[k].get(s) for s in CC_SLOTS} for k in sorted(cc)])
    # self-check on a sample of pairs: the port must reproduce scores.csv
    ref = {}
    with open(FP / "claimcard" / "scores.csv") as fh:
        for r in csv.DictReader(fh):
            ref[frozenset((r["claim_a"], r["claim_b"]))] = float(r["score"])
    ids = [c["id"] for c in claims]
    sample = [(a, b) for a in ("N059", "N009", "C08", "N020", "N051") if a in cards for b in ids if b != a and b in cards]
    worst = 0.0
    for a, b in sample:
        s = max(_b1_project(x, y) for x in cards[a].values() for y in cards[b].values())
        r = ref.get(frozenset((a, b)))
        if r is not None:
            worst = max(worst, abs(r - s))
    print(f"claimcard: re-scored {len(sample)} sample pairs from cards.jsonl, max |diff| vs scores.csv = {worst:.6f}")
    return {"slots": CC_SLOTS, "slotLabels": CC_SLOT_LABELS, "cards": out, "stop": sorted(STOP)}


CC_JS = r"""
const CC = DATA.cc;
const STOP = new Set(CC.stop);
const stem = w => (w.length > 4 && w.endsWith('ies')) ? w.slice(0, -3) + 'y'
  : (w.length > 3 && w.endsWith('s') && !/(ss|us|is)$/.test(w)) ? w.slice(0, -1) : w;
const toks = s => (s.toLowerCase().match(/[a-z0-9]+(?:\.[0-9]+)?/g) || []).filter(w => !STOP.has(w)).map(stem);
const normKey = s => [...new Set(toks(s))].sort().join(' ');
const items = (card, slot) => { const v = card[slot];
  if (slot === 'measured_targets') return (v || []).map(t => [t.metric, t.value, t.unit].filter(Boolean).join(' '));
  if (typeof v === 'string') return v ? [v] : []; return v || []; };
const jac = (x, y) => { let i = 0; for (const t of x) if (y.has(t)) i++; const u = x.size + y.size - i; return u ? i / u : 0; };
function slotCompare(ca, cb, slot) {
  const ia = items(ca, slot), ib = items(cb, slot);
  if (!ia.length && !ib.length) return null;
  const ta = ia.map(s => new Set(toks(s))), tb = ib.map(s => new Set(toks(s)));
  let sim = 0;
  if (ia.length && ib.length) {
    const covA = ta.reduce((s, x) => s + Math.max(...tb.map(y => jac(x, y))), 0) / ta.length;
    const covB = tb.reduce((s, y) => s + Math.max(...ta.map(x => jac(y, x))), 0) / tb.length;
    sim = (covA + covB) / 2;
  }
  // diff: exact (same normalised key) / near (best word overlap >= 0.34) / only in one card
  const shared = [], near = [], onlyA = [], usedB = new Set();
  const kb = ib.map(normKey);
  ia.forEach((s, i) => { const k = kb.indexOf(normKey(s)); if (k >= 0 && !usedB.has(k)) { shared.push(s); usedB.add(k); } });
  ia.forEach((s, i) => { if (shared.includes(s)) return;
    let best = -1, bv = 0; tb.forEach((y, k) => { if (usedB.has(k)) return; const v = jac(ta[i], y); if (v > bv) { bv = v; best = k; } });
    if (best >= 0 && bv >= 0.34) { near.push([s, ib[best], bv]); usedB.add(best); } else onlyA.push(s); });
  const onlyB = ib.filter((_, k) => !usedB.has(k));
  return {sim, shared, near, onlyA, onlyB};
}
function projScore(ca, cb) {
  let tot = 0, n = 0;
  for (const s of CC.slots) { const r = slotCompare(ca, cb, s); if (r) { tot += r.sim; n++; } }
  return n ? tot / n : 0;
}
const css = document.createElement('style');
css.textContent = `.slots{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr) minmax(0,1fr);border:1px solid var(--border2);border-radius:4px}
.slots>div{padding:5px 8px;border-top:1px solid var(--border2)}
.slots .sh{grid-column:1/-1;display:grid;grid-template-columns:200px 1fr 50px;gap:10px;align-items:center;background:var(--panel2);font-weight:600;font-size:12px}
.slots .colh{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.04em;border-top:0;background:var(--panel2)}
.slots .mid{background:var(--accent-weak)}
.slots ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:2px}
.slots li{font-size:12px}
.slots li.n{color:var(--text)}
.slots li .sim{color:var(--muted);font-size:11px}
.slots .v{text-align:right;font-variant-numeric:tabular-nums;font-weight:400}`;
document.head.append(css);
const SYS_RENDER = (d, {A, B, state}) => {
  const CA = CC.cards[IDX[A.id]], CB = CC.cards[IDX[B.id]];
  if (!CA.length || !CB.length) { d.append(el('div', {class: 'card'}, 'No card was extracted for one of these claims.')); return; }
  let best = [0, 0], bv = -1;
  CA.forEach((x, i) => CB.forEach((y, j) => { const v = projScore(x, y); if (v > bv) { bv = v; best = [i, j]; } }));
  if (state.pa === null || state.pa >= CA.length || state.pb >= CB.length) { state.pa = best[0]; state.pb = best[1]; }
  const pick = (i, j) => { state.pa = i; state.pb = j; renderDetail(); };
  const card = el('div', {class: 'card'}, el('h2', null, 'Claim card comparison'),
    el('p', {class: 'explain'}, 'A language model condensed each project into a fixed card of short technical items (no names, codes or dates). For each slot, every item is matched to its closest item on the other card by shared words; the slot score is the average closeness both ways. A project pair\'s score is the average over slots, and the claim score is the best project pair.'));
  if (CA.length > 1 || CB.length > 1) {
    const M = CA.map(x => CB.map(y => projScore(x, y)));
    const t = el('table', {class: 'pmatrix'});
    t.append(el('tr', null, el('th', null, `${A.id} ↓  ${B.id} →`), B.projects.map((p, j) => el('th', {title: p.project_name}, `${j + 1}. ${(p.project_name || '').slice(0, 42)}`))));
    M.forEach((row, i) => t.append(el('tr', null, el('th', {title: (A.projects[i] || {}).project_name}, `${i + 1}. ${((A.projects[i] || {}).project_name || '').slice(0, 42)}`),
      row.map((v, j) => el('td', {class: [(i === best[0] && j === best[1]) ? 'best' : '', (i === state.pa && j === state.pb) ? 'sel' : ''].join(' ')},
        el('button', {onclick: () => pick(i, j), 'aria-pressed': (i === state.pa && j === state.pb) ? 'true' : 'false'}, fmt.s(v)))))));
    card.append(el('h3', {style: {margin: '4px 0'}}, 'Project-to-project matching'),
      el('p', {class: 'explain'}, 'One card per project. Bold = best pair (this sets the claim score); click a cell to compare those two cards.'), t);
  }
  const ca = CA[state.pa], cb = CB[state.pb];
  card.append(el('h3', {style: {margin: '10px 0 4px'}}, `Card for project ${state.pa + 1} of ${A.id} vs project ${state.pb + 1} of ${B.id}: ${fmt.s(projScore(ca, cb))}`));
  const g = el('div', {class: 'slots'},
    el('div', {class: 'colh'}, `Only in ${A.id}`), el('div', {class: 'colh mid'}, 'In both (exact, or ≈ sharing words)'), el('div', {class: 'colh'}, `Only in ${B.id}`));
  const hlWords = new Set();
  for (const s of CC.slots) {
    const r = slotCompare(ca, cb, s);
    if (!r) continue;
    g.append(el('div', {class: 'sh'}, el('span', null, CC.slotLabels[s]), bar(r.sim, 1), el('span', {class: 'v'}, fmt.s(r.sim, 2))));
    const ul = xs => el('ul', null, xs.length ? xs.map(x => el('li', null, x)) : el('li', {class: 'muted'}, '–'));
    const mid = el('ul', null, r.shared.map(x => el('li', null, el('strong', null, x))),
      r.near.map(([a, b, v]) => el('li', {class: 'n'}, a, ' ≈ ', b, ' ', el('span', {class: 'sim'}, `(${Math.round(v * 100)}% words shared)`))));
    if (!r.shared.length && !r.near.length) mid.append(el('li', {class: 'muted'}, 'nothing in common'));
    g.append(el('div', null, ul(r.onlyA)), el('div', {class: 'mid'}, mid), el('div', null, ul(r.onlyB)));
    if (s !== 'domains') for (const x of [...r.shared, ...r.near.flatMap(n => [n[0], n[1]])]) for (const w of toks(x)) if (w.length >= 3 && !/^\d/.test(w)) hlWords.add(w);
  }
  card.append(g);
  d.append(card);
  const regs = hlWords.size ? [new RegExp(`\\b(?:${[...hlWords].sort((a, b) => b.length - a.length).map(escRe).join('|')})(?:s|es|ies)?\\b`, 'gi')] : [];
  const sbs = el('div', {class: 'card'}, el('h2', null, 'The two claims side by side'),
    el('p', {class: 'explain'}, 'Words from the card items the two projects have in common are highlighted, so you can see where in each text the shared content sits.'));
  renderSideBySide(sbs, A, B, {pa: state.pa, pb: state.pb, onProjects: pick, highlightA: regs, highlightB: regs});
  d.append(sbs);
};
"""


# =====================================================================================================
# PAGE 4: Resubmission changes (changereport/reports/*.json, built by another pipeline; read-only here)
# =====================================================================================================

CR_ROOT = ROOT / "changereport"
CR_DIR = CR_ROOT / "reports"
CR_TYPE_LABEL = {  # as changereport/render.py TYPE_LABEL
    "cost_up_none": "Cost increase, no supporting text", "cost_up_weak": "Cost increase, only general wording",
    "cost_up_supported": "Cost increase with new text", "cost_down": "Cost reduction", "staff_recalc": "Staff cost recalculated",
    "threshold": "Intensity / scheme change", "project_added": "New project", "project_dropped": "Project dropped",
    "contradiction": "Versions contradict", "possible_contradiction": "Figure in text changed",
    "guideline_wording": "Guideline wording without new facts", "uncertainty_reframed": "Uncertainty reframed",
    "removal": "Convenient removal", "specificity_reduced": "Detail made vaguer", "text_without_cost": "Text change, no cost effect",
    "process": "Filing circumstances"}
CR_FIELD_LABEL = {"staffing_costs": "Staff costs", "externally_provided_workers": "Externally provided workers",
                  "contracted_out_rd": "Subcontracted R&D", "consumables": "Consumables", "software": "Software",
                  "cloud_computing": "Data and cloud computing", "other_costs": "Other costs",
                  "total_qualifying_expenditure": "Total qualifying expenditure",
                  "total_relevant_expenditure": "Total relevant expenditure (R&D-intensity denominator)",
                  "text_only": "Text only (no figure changed)"}


def changereport_data(fingerprint_ids):
    agents = {}
    if (DATA / "spec.json").exists():
        agents = {a["agent_id"]: a.get("name", a["agent_id"]) for a in json.loads((DATA / "spec.json").read_text()).get("agents", [])}
    full = {}
    if (DATA / "claims_full.jsonl").exists():
        for line in (DATA / "claims_full.jsonl").open(encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                full[r["claim_id"]] = r
    reports, truth = [], {}
    paths = [(p, False) for p in sorted(CR_DIR.glob("*.json"))]
    if (CR_DIR / "controls").exists():
        paths += [(p, True) for p in sorted((CR_DIR / "controls").glob("*.json"))]
    for path, control in paths:
        try:
            r = json.loads(path.read_text(encoding="utf-8"))
            h = r["header"]
        except (ValueError, KeyError) as e:
            warn(f"{path}: skipped ({e})")
            continue
        for k in ("agent_before", "agent_after"):
            v = h.get(k) or ""
            if re.fullmatch(r"AGT-\d+", v):
                h[k] = f"{agents.get(v, v)} ({v})"
        r.pop("quote_verification", None)
        r.pop("llm", None)
        r["control"] = control
        reports.append(r)
        t = full.get(h.get("amended_id"), {})
        rv = t.get("revision") or {}
        truth[h["amended_id"]] = {"control": control, "type": (rv.get("type") or "").replace("_", " "),
                                  "class": rv.get("class") or "", "agent_changed": rv.get("agent_changed"),
                                  "variant": t.get("variant"),
                                  "changes": [{"field": c.get("field"), "before": c.get("before"), "after": c.get("after"),
                                               "justified": bool(c.get("justified_by_text")),
                                               "instruction": c.get("text_instruction") or ""} for c in rv.get("changes") or []]}
    reports.sort(key=lambda r: (-(r.get("triage_score") or 0), r["header"]["amended_id"]))
    return {"reports": reports, "crTruth": truth, "typeLabels": CR_TYPE_LABEL, "figureLabels": CR_FIELD_LABEL,
            "fpIds": sorted(fingerprint_ids)}


CR_CSS = r"""
.layout.cr{grid-template-columns:400px minmax(0,1fr)}
@media (min-width:1700px){.layout.cr{grid-template-columns:460px minmax(0,1fr)}}
.trifilters{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px;border-bottom:1px solid var(--border2)}
.trifilters input{grid-column:1/-1}
.tri li{grid-template-columns:auto 1fr auto;row-gap:1px}
.tri li .sc{font-variant-numeric:tabular-nums;color:var(--muted);font-size:12px}
.tri li .money{grid-column:1/4;font-size:12px;font-variant-numeric:tabular-nums}
.tri li .flag{grid-column:1/4;font-size:11.5px;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.up{color:var(--warn)}.down{color:var(--true)}
.hdrgrid{display:grid;grid-template-columns:170px 1fr 1fr;border:1px solid var(--border2);border-radius:4px;font-variant-numeric:tabular-nums;margin-top:8px}
.hdrgrid>div{padding:4px 8px;border-top:1px solid var(--border2)}
.hdrgrid>div:nth-child(-n+3){border-top:0;background:var(--panel2);font-weight:600}
.hdrgrid .k{color:var(--muted)}
.hdrgrid .b{font-weight:650}
.item{border:1px solid var(--border);border-radius:6px;padding:9px 11px;margin-top:10px;background:var(--panel)}
.item .ih{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.item .ih .num{font-weight:700;color:var(--muted)}
.item .ih .imp{margin-left:auto;font-variant-numeric:tabular-nums;font-weight:600}
.item .q{margin:6px 0;padding:5px 9px;border-left:3px solid var(--accent);background:var(--accent-weak);border-radius:0 4px 4px 0}
.qa{display:grid;grid-template-columns:1fr 1fr;gap:0;border:1px solid var(--border2);border-radius:4px;margin-top:6px}
.qa>div{padding:5px 8px;white-space:pre-wrap;overflow-wrap:anywhere}
.qa>div+div{border-left:1px solid var(--border2)}
.qa .qh{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.04em;padding-bottom:0;white-space:normal}
.qa .none{color:var(--muted);font-style:italic}
.ev{margin-top:8px}
.ev .meta{font-size:12px;color:var(--muted)}
.ev .note{font-size:12px;color:var(--muted);margin-top:3px}
table.t{border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:12.5px;width:100%}
table.t th,table.t td{padding:4px 8px;border-bottom:1px solid var(--border2);text-align:right;vertical-align:top}
table.t th:first-child,table.t td:first-child{text-align:left}
table.t td.l,table.t th.l{text-align:left}
table.t thead th{background:var(--panel2);font-weight:600}
table.t tr.tot td{font-weight:650}
.wf text{font-size:10.5px;fill:var(--muted)}
.wf text.v{fill:var(--text);font-size:10.5px}
details.diff>summary{cursor:pointer;font-weight:600;padding:2px 0}
.lblfilter{display:flex;gap:12px;flex-wrap:wrap;margin:8px 0;font-size:12px}
.lblfilter label{display:flex;gap:4px;align-items:center;cursor:pointer}
.dgroup h3{margin:12px 0 2px}
.dgroup h4{margin:8px 0 2px;color:var(--muted);font-weight:600}
.stmt{border-top:1px solid var(--border2);padding:5px 0}
.lab{font-size:11px;border-radius:3px;padding:0 5px;border:1px solid var(--border);white-space:nowrap}
.lab.added,.lab.strengthened{border-color:var(--accent);color:var(--accent)}
.lab.removed,.lab.weakened{border-color:var(--warn);color:var(--warn)}
.lab.contradicted{background:var(--warn-bg);border-color:var(--warn);color:var(--warn);font-weight:600}
.tag{font-size:11px;color:var(--muted);margin-left:6px}
.truthpanel{background:var(--true-bg);color:var(--text);border:1px solid var(--true);border-radius:6px;padding:9px 12px}
.truthpanel h2{color:var(--true)}
.tb{font-size:11px;border-radius:3px;padding:0 5px;border:1px solid var(--true);color:var(--true);background:var(--true-bg);white-space:nowrap}
.tb.no{border-color:var(--border);color:var(--muted);background:transparent}
.toolbar .note{font-size:11.5px;color:var(--muted);max-width:52ch}
"""

CR_BODY = """
<div class="toolbar">
  <div class="sys"><h1>Resubmission changes</h1>
    <p title="For each amended claim: what changed against the original, what it does to the benefit, and the questions it raises">For each amended claim: what changed against the original, what it does to the benefit, and the questions it raises.</p></div>
  <p class="note">The tool frames questions for a specialist; it does not decide whether a change is justified.</p>
  <label class="toggle" title="Organiser truth: the revision type and the changes planted in each resubmission. Off by default.">
    <input type="checkbox" id="truth-toggle"> Show organiser ground truth</label>
</div>
<main class="layout cr">
  <section class="panel" aria-label="Amended claims, by triage score"><div class="claimlist" id="tri"></div></section>
  <section class="panel" aria-label="Change report"><div class="scroll" id="detail-scroll"><div class="detail" id="detail"></div></div></section>
</main>
"""

CR_JS = r"""
const R = DATA.reports, TT = DATA.crTruth, TL = DATA.typeLabels, FL = DATA.figureLabels;
const FP = new Set(DATA.fpIds);
const COST = ['staffing_costs', 'externally_provided_workers', 'contracted_out_rd', 'consumables', 'software', 'cloud_computing', 'other_costs'];
const LABELS = ['added', 'removed', 'strengthened', 'weakened', 'contradicted', 'reworded'];
const byPair = Object.fromEntries(R.map(r => [r.header.amended_id, r]));
const st = {pair: null, truth: false, labels: new Set(LABELS.filter(l => l !== 'reworded')), diffOpen: false};
const gbp = v => (v === null || v === undefined) ? '–' : (v < 0 ? '−£' : '£') + fmt.n(Math.abs(Math.round(v)));
const sgbp = v => v === 0 ? '£0' : (v > 0 ? '+' : '') + gbp(v);
const spct = (a, b) => b ? `${a - b >= 0 ? '+' : '−'}${Math.abs((a - b) / b * 100).toFixed(1)}%` : '';
const tl = t => TL[t] || t;
const allItems = r => [...r.items_to_decide, ...r.other_flags];
const topItem = r => r.items_to_decide[0] || r.other_flags.find(x => x.type !== 'process') || null;
const agentChanged = r => (r.header.agent_before || '') !== (r.header.agent_after || '');

/* ---- triage list (filters + keyboard listbox from the shell) */
const flagTypes = [...new Set(R.flatMap(r => allItems(r).map(i => i.type)))].sort((a, b) => tl(a).localeCompare(tl(b)));
const q = el('input', {type: 'search', placeholder: 'Search id, company, flag… ( / )', 'aria-label': 'Search pairs'});
const fFlag = el('select', {'aria-label': 'Filter by flag type'}, el('option', {value: ''}, 'Any flag'), flagTypes.map(t => el('option', {value: t}, tl(t))));
const fBen = el('select', {'aria-label': 'Filter by benefit change'}, el('option', {value: ''}, 'Benefit: any change'),
  el('option', {value: 'up'}, 'Benefit went up'), el('option', {value: 'down'}, 'Benefit went down'), el('option', {value: 'same'}, 'Benefit unchanged'));
const fAgent = el('select', {'aria-label': 'Filter by agent change'}, el('option', {value: ''}, 'Agent: changed or not'),
  el('option', {value: 'yes'}, 'Agent changed'), el('option', {value: 'no'}, 'Same agent'));
const fKind = el('select', {'aria-label': 'Filter by pair kind'}, el('option', {value: ''}, 'All pairs'),
  el('option', {value: 'amended'}, 'Amended claims only'), el('option', {value: 'control'}, 'Wording-variant controls only'));
const count = el('div', {class: 'count', 'aria-live': 'polite'});
const ul = el('ul', {class: 'listbox tri', 'aria-label': 'Pairs by triage score'});
$('#tri').append(el('div', {class: 'trifilters'}, q, fFlag, fBen, fAgent, fKind), count, ul);
for (const c of [q, fFlag, fBen, fAgent, fKind]) c.addEventListener('input', renderList);
document.addEventListener('keydown', e => { if (e.key === '/' && !['INPUT', 'SELECT', 'TEXTAREA'].includes(document.activeElement.tagName)) { e.preventDefault(); q.focus(); } });
makeListbox(ul, id => select(id));
function matches(r) {
  const h = r.header, t = topItem(r);
  const s = q.value.trim().toLowerCase();
  if (s && !`${h.amended_id} ${h.original_id} ${h.company} ${t ? tl(t.type) + ' ' + t.headline : ''}`.toLowerCase().includes(s)) return false;
  if (fFlag.value && !allItems(r).some(i => i.type === fFlag.value)) return false;
  const d = h.benefit_change || 0;
  if (fBen.value === 'up' && !(d > 0)) return false;
  if (fBen.value === 'down' && !(d < 0)) return false;
  if (fBen.value === 'same' && d !== 0) return false;
  if (fAgent.value === 'yes' && !agentChanged(r)) return false;
  if (fAgent.value === 'no' && agentChanged(r)) return false;
  if (fKind.value === 'amended' && r.control) return false;
  if (fKind.value === 'control' && !r.control) return false;
  return true;
}
function renderList() {
  const shown = R.filter(matches);
  ul.replaceChildren(...shown.map(r => {
    const h = r.header, t = topItem(r), d = h.benefit_change || 0;
    return el('li', {role: 'option', id: 'tri-' + h.amended_id, 'data-id': h.amended_id, 'aria-selected': 'false'},
      el('span', {class: 'id'}, `${h.original_id} → ${h.amended_id}`),
      el('span', {class: 'co', title: h.company}, h.company, ' ', r.control ? el('span', {class: 'badge', title: 'Same facts and figures, different wording: a control'}, 'wording variant') : null),
      el('span', {class: 'sc', title: 'Triage score: how much there is to look at (not a verdict)'}, fmt.s(r.triage_score, 1)),
      el('span', {class: 'money'}, `${gbp(h.benefit_before)} → ${gbp(h.benefit_after)} `,
        el('span', {class: d > 0 ? 'up' : d < 0 ? 'down' : 'muted'}, d ? `(${sgbp(d)}, ${spct(h.benefit_after, h.benefit_before)})` : '(no change)')),
      el('span', {class: 'flag', title: t ? t.headline : ''}, t ? `${tl(t.type)}: ${t.headline}` : 'Nothing flagged'));
  }));
  count.textContent = `${shown.length} of ${R.length} pairs · sorted by triage score`;
  if (st.pair) markSelected(ul, st.pair);
}

/* ---- ground truth matching (as changereport/eval.py: by the figure a report item is about) */
function itemMatchesChange(it, ch) {
  if (ch.field === 'text_only') return it.figure === null && it.type !== 'process';
  if (ch.field === 'total_qualifying_expenditure') return COST.includes(it.figure) || it.type === 'project_added';
  return it.figure === ch.field;
}
const realChanges = t => (t.changes || []).filter(c => c.field === 'text_only' || c.before !== c.after);
function truthBadge(r, it) {
  if (!st.truth || it.type === 'process') return null;
  const t = TT[r.header.amended_id];
  if (!t) return null;
  if (t.control) return el('span', {class: 'tb no', title: 'Control pair: same facts by construction'}, 'noise (control pair)');
  const ch = realChanges(t).filter(c => itemMatchesChange(it, c));
  return ch.length ? ch.map(c => el('span', {class: 'tb', title: c.instruction}, `planted: ${FL[c.field] || c.field} · justified by text: ${c.justified ? 'yes' : 'no'}`))
    : el('span', {class: 'tb no'}, 'no planted change');
}

/* ---- report */
function select(id, push) {
  if (!byPair[id]) return;
  st.pair = id; markSelected(ul, id); sync(); renderReport();
  if (push !== false) $('#detail-scroll').scrollTop = 0;
}
function quotes(ev, h) {
  const cell = (txt, what) => txt ? el('div', null, txt) : el('div', {class: 'none'}, `Not in the ${what}`);
  return el('div', {class: 'qa'}, el('div', {class: 'qh'}, `Original (${h.original_id})`), el('div', {class: 'qh'}, `Amended (${h.amended_id})`),
    cell(ev.old_quote, 'original'), cell(ev.new_quote, 'amended claim'));
}
function evidence(ev, h) {
  return el('div', {class: 'ev'}, el('div', {class: 'meta'}, el('span', {class: 'lab ' + ev.label}, ev.label), ' ',
      ev.field_label || DATA.fieldLabels[ev.field] || ev.field, ev.project ? ` · ${ev.project}` : '',
      (ev.tags || []).length ? el('span', {class: 'tag'}, ev.tags.map(x => x.replace(/_/g, ' ')).join(', ')) : null),
    quotes(ev, h), ev.note ? el('div', {class: 'note'}, ev.note) : null);
}
function itemCard(r, it, k) {
  const h = r.header;
  return el('article', {class: 'item'},
    el('div', {class: 'ih'}, el('span', {class: 'num'}, k + '.'), el('strong', null, tl(it.type)), truthBadge(r, it),
      el('span', {class: 'imp'}, it.impact ? `benefit effect ${sgbp(it.impact)}` : el('span', {class: 'muted'}, 'no direct £ effect'))),
    el('div', {class: 'small muted', style: {marginTop: '2px'}}, it.headline),
    el('div', {class: 'q'}, el('strong', null, 'Question: '), it.question),
    (it.evidence || []).slice(0, 4).map(ev => evidence(ev, h)),
    (it.evidence || []).length > 4 ? el('div', {class: 'small muted', style: {marginTop: '4px'}}, `+ ${it.evidence.length - 4} more quotes in the full diff below`) : null);
}
function waterfall(cb) {
  const rows = cb.rows.filter(x => x.delta);
  const steps = [{label: 'Original total', a: 0, b: cb.qe_before, kind: 'tot'}];
  let run = cb.qe_before;
  for (const x of rows) { steps.push({label: x.label, a: run, b: run + x.delta, kind: x.delta > 0 ? 'up' : 'down', d: x.delta}); run += x.delta; }
  steps.push({label: 'Amended total', a: 0, b: cb.qe_after, kind: 'tot'});
  const W = Math.max(360, 92 * steps.length), H = 210, top = 18, bot = 44, left = 8;
  const max = Math.max(...steps.map(s => Math.max(s.a, s.b))) || 1;
  const y = v => top + (H - top - bot) * (1 - v / max);
  const bw = (W - left * 2) / steps.length;
  const ns = 'http://www.w3.org/2000/svg';
  const mk = (t, a, txt) => { const e = document.createElementNS(ns, t); for (const k in a) e.setAttribute(k, a[k]); if (txt !== undefined) e.textContent = txt; return e; };
  const svg = mk('svg', {class: 'wf', width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: 'img',
    'aria-label': `Qualifying expenditure from ${gbp(cb.qe_before)} to ${gbp(cb.qe_after)}: ` + rows.map(x => `${x.label} ${sgbp(x.delta)}`).join(', ')});
  svg.append(mk('line', {x1: 0, x2: W, y1: y(0), y2: y(0), stroke: 'var(--border)'}));
  steps.forEach((s, i) => {
    const x = left + i * bw + bw * 0.18, w = bw * 0.64;
    const y1 = y(Math.max(s.a, s.b)), y2 = y(Math.min(s.a, s.b));
    const fill = s.kind === 'tot' ? 'var(--bar2)' : s.kind === 'up' ? 'var(--accent)' : 'var(--warn)';
    svg.append(mk('rect', {x, y: y1, width: w, height: Math.max(1.5, y2 - y1), fill, rx: 1}));
    if (i < steps.length - 1) svg.append(mk('line', {x1: x + w, x2: x + bw, y1: y(s.b), y2: y(s.b), stroke: 'var(--muted)', 'stroke-dasharray': '2 2'}));
    svg.append(mk('text', {x: x + w / 2, y: y1 - 4, 'text-anchor': 'middle', class: 'v'}, s.kind === 'tot' ? gbp(s.b) : sgbp(s.d)));
    const words = s.label.split(' '); let line = '', lines = [];
    for (const wd of words) { if ((line + ' ' + wd).trim().length > 14) { lines.push(line.trim()); line = wd; } else line += ' ' + wd; }
    lines.push(line.trim());
    lines.slice(0, 3).forEach((l, j) => svg.append(mk('text', {x: x + w / 2, y: H - bot + 14 + j * 12, 'text-anchor': 'middle'}, l)));
  });
  return svg;
}
function renderReport() {
  const d = $('#detail'); d.replaceChildren();
  const r = byPair[st.pair]; if (!r) { d.append(el('div', {class: 'empty-state'}, 'Pick a pair on the left.')); return; }
  const h = r.header, t = TT[h.amended_id];
  const d0 = h.benefit_change || 0;
  // header
  const fpLinks = FP.has(h.amended_id) && FP.has(h.original_id)
    ? [el('span', {class: 'muted'}, 'Compare the two claims in:'), ...['embeddings', 'hardfacts', 'claimcard'].map((k, i) =>
        el('a', {href: `${k}.html#claim=${h.amended_id}&other=${h.original_id}${st.truth ? '&truth=1' : ''}`}, ['Meaning similarity', 'Shared hard facts', 'Claim cards'][i]))]
    : [el('span', {class: 'muted'}, 'These claims are not in the fingerprint test set (cohort 3 long-form), so there is no fingerprint comparison.')];
  const row = (k, a, b, cls) => [el('div', {class: 'k'}, k), el('div', {class: cls}, a), el('div', {class: cls}, b)];
  d.append(el('div', {class: 'card'},
    el('div', {class: 'pairhead'}, el('h2', {id: 'pair-title', tabindex: '-1'}, h.company),
      r.control ? el('span', {class: 'badge'}, 'wording-variant control') : null,
      el('span', {class: 'muted'}, `Triage score ${fmt.s(r.triage_score, 1)}`, el('span', {class: 'small'}, ' (how much there is to look at, not a verdict)'))),
    el('div', {class: 'hdrgrid'},
      el('div', null, ''), el('div', null, 'Original'), el('div', null, 'Amended'),
      row('Claim', `${h.original_id} (version ${h.version_before}, filed ${h.filed_before || '–'})`, `${h.amended_id} (version ${h.version_after}, filed ${h.filed_after || '–'})`),
      row('Accounting period', h.period, 'same'),
      row('Agent', h.agent_before || '–', h.agent_after === h.agent_before ? 'same' : (h.agent_after || '–')),
      row('Scheme', h.scheme_before, h.scheme_after === h.scheme_before ? 'same' : h.scheme_after),
      row('Qualifying expenditure', gbp(h.qe_before), `${gbp(h.qe_after)} (${sgbp(h.qe_after - h.qe_before)})`),
      row('R&D intensity', h.intensity_before != null ? (h.intensity_before * 100).toFixed(1) + '%' : '–', h.intensity_after != null ? (h.intensity_after * 100).toFixed(1) + '%' : '–'),
      row('Benefit claimed', gbp(h.benefit_before), el('span', null, gbp(h.benefit_after), ' ',
        el('span', {class: d0 > 0 ? 'up' : d0 < 0 ? 'down' : 'muted'}, d0 ? `(${sgbp(d0)}, ${spct(h.benefit_after, h.benefit_before)})` : '(no change)')), 'b')),
    h.filing_notes ? el('p', {class: 'small', style: {margin: '6px 0 0'}}, el('strong', null, 'Filing circumstances: '), h.filing_notes) : null,
    el('div', {class: 'xlinks', style: {marginTop: '8px'}}, fpLinks)));
  // ground truth panel
  if (st.truth && t) {
    const tp = el('div', {class: 'truthpanel'}, el('h2', null, 'Organiser ground truth'));
    if (t.control) tp.append(el('p', {style: {margin: '4px 0'}}, 'Control pair: the amended text is a wording variant of the original with the same facts and figures by construction. Everything the report lists here is noise.'));
    else {
      tp.append(el('p', {style: {margin: '4px 0'}}, el('strong', null, 'Revision type: '), t.type || '–', ' · ', el('strong', null, 'Class: '), t.class || '–',
        t.agent_changed !== null && t.agent_changed !== undefined ? ` · agent ${t.agent_changed ? 'changed' : 'unchanged'}` : ''));
      const tbody = realChanges(t).map(c => {
        const hits = [];
        r.items_to_decide.forEach((it, k) => { if (itemMatchesChange(it, c)) hits.push(`item ${k + 1}`); });
        r.other_flags.forEach(it => { if (itemMatchesChange(it, c)) hits.push('other flags'); });
        const link = r.links.find(l => l.figure === c.field);
        return el('tr', null, el('td', null, FL[c.field] || c.field),
          el('td', null, c.field === 'text_only' ? '–' : `${gbp(c.before)} → ${gbp(c.after)}`),
          el('td', {class: 'l'}, c.justified ? 'yes' : el('strong', null, 'no')),
          el('td', {class: 'l'}, hits.length ? `raised: ${[...new Set(hits)].join(', ')}` : el('strong', {class: 'up'}, 'not raised (missed)'),
            link ? el('div', {class: 'small muted'}, `supporting text found: ${link.status}`) : null),
          el('td', {class: 'l small'}, c.instruction));
      });
      tp.append(el('table', {class: 't'}, el('thead', null, el('tr', null, el('th', null, 'Planted change'), el('th', null, 'Before → after'),
        el('th', {class: 'l'}, 'Justified by text'), el('th', {class: 'l'}, 'In this report'), el('th', {class: 'l'}, 'What the generator was told to write'))),
        el('tbody', null, tbody.length ? tbody : el('tr', null, el('td', {colspan: 5}, 'No planted changes recorded.')))));
    }
    d.append(tp);
  }
  // items to decide
  const items = el('div', {class: 'card'}, el('h2', null, `Items to decide (${r.items_to_decide.length})`),
    el('p', {class: 'explain'}, 'Questions for the specialist to put to the claimant or agent, ranked by money and kind of change. Quotes are verbatim from the two versions. The tool does not judge whether a change is justified.'));
  if (!r.items_to_decide.length) items.append(el('p', {class: 'muted'}, 'No items raised.'));
  r.items_to_decide.forEach((it, k) => items.append(itemCard(r, it, k + 1)));
  if (r.other_flags.length) {
    items.append(el('h3', {style: {margin: '14px 0 4px'}}, 'Other flagged items'),
      el('ul', {style: {margin: 0, paddingLeft: '18px'}}, r.other_flags.map(it => el('li', {style: {margin: '3px 0'}},
        el('strong', null, tl(it.type)), ` (${it.impact ? sgbp(it.impact) : 'no £ effect'}): `, it.question, ' ', truthBadge(r, it)))));
  }
  d.append(items);
  // cost bridge
  const cb = r.cost_bridge;
  const cbCard = el('div', {class: 'card'}, el('h2', null, 'Cost bridge'),
    el('p', {class: 'explain'}, `How qualifying expenditure moved, line by line. Benefit effect = change × the amended claim's benefit rate (${(cb.benefit_rate * 100).toFixed(1)}p per £1).`));
  const trs = cb.rows.map(x => el('tr', null, el('td', null, x.label), el('td', null, fmt.n(x.before)), el('td', null, fmt.n(x.after)),
    el('td', {class: x.delta > 0 ? 'up' : x.delta < 0 ? 'down' : ''}, x.delta ? sgbp(x.delta) : '–'), el('td', null, x.benefit_impact ? sgbp(x.benefit_impact) : '')));
  cbCard.append(el('div', {style: {display: 'flex', gap: '18px', flexWrap: 'wrap', alignItems: 'flex-start'}},
    el('table', {class: 't', style: {flex: '1 1 420px', width: 'auto'}},
      el('thead', null, el('tr', null, el('th', null, ''), el('th', null, 'Original'), el('th', null, 'Amended'), el('th', null, 'Change'), el('th', null, 'Benefit effect'))),
      el('tbody', null, trs,
        el('tr', {class: 'tot'}, el('td', null, 'Total qualifying expenditure'), el('td', null, fmt.n(cb.qe_before)), el('td', null, fmt.n(cb.qe_after)), el('td', null, sgbp(cb.qe_after - cb.qe_before)), el('td', null, '')),
        el('tr', {class: 'tot'}, el('td', null, 'Benefit claimed'), el('td', null, gbp(cb.benefit_before)), el('td', null, gbp(cb.benefit_after)), el('td', null, ''), el('td', null, sgbp(cb.benefit_after - cb.benefit_before))))),
    el('div', {style: {flex: '0 1 auto', overflowX: 'auto'}}, waterfall(cb),
      el('div', {class: 'legend'}, 'Grey: totals · blue: increases · amber: decreases'))));
  d.append(cbCard);
  // projects
  d.append(el('div', {class: 'card'}, el('h2', null, 'Project alignment'),
    el('p', {class: 'explain'}, 'How the projects in the two versions were paired up. Text similarity runs from 0 (unrelated) to 1 (identical).'),
    el('table', {class: 't'}, el('thead', null, el('tr', null, el('th', null, 'Status'), el('th', {class: 'l'}, 'Original project'), el('th', {class: 'l'}, 'Amended project'),
      el('th', null, 'Similarity'), el('th', null, 'Spend before'), el('th', null, 'Spend after'))),
      el('tbody', null, r.projects.map(p => el('tr', null, el('td', null, p.status, p.routine ? el('div', {class: 'small up'}, 'reads as routine work') : null),
        el('td', {class: 'l'}, p.old_name || '–'), el('td', {class: 'l'}, p.new_name || '–'), el('td', null, p.similarity != null ? fmt.s(p.similarity, 2) : '–'),
        el('td', null, gbp(p.spend_before)), el('td', null, gbp(p.spend_after))))))));
  // full statement diff
  d.append(diffCard(r));
}
function diffCard(r) {
  const h = r.header;
  const all = r.statement_diff.flatMap(g => g.items.map(it => ({...it, project: g.project, align: g.align_status})));
  const cnt = Object.fromEntries(LABELS.map(l => [l, all.filter(x => x.label === l).length]));
  const hid = r.hidden_counts || {};
  const det = el('details', {class: 'diff card'});
  det.open = st.diffOpen;
  det.addEventListener('toggle', () => { st.diffOpen = det.open; });
  det.append(el('summary', null, `Full statement-level diff: ${all.filter(x => x.label !== 'reworded').length} listed changes`,
    el('span', {class: 'muted', style: {fontWeight: 400}}, ` · ${(hid.reworded || 0) + cnt.reworded} reworded without a change of meaning, ${hid.unchanged || 0} sentences unchanged`)));
  const body = el('div');
  const filt = el('div', {class: 'lblfilter', role: 'group', 'aria-label': 'Show changes labelled'},
    LABELS.map(l => el('label', null, el('input', {type: 'checkbox', checked: st.labels.has(l), onchange: e => { e.target.checked ? st.labels.add(l) : st.labels.delete(l); fill(); }}),
      el('span', {class: 'lab ' + l}, l), ` ${l === 'reworded' ? (hid.reworded || 0) + cnt.reworded : cnt[l]}`)));
  const list = el('div');
  det.append(filt, el('p', {class: 'explain'}, `Reworded sentences are hidden by default. ${hid.reworded || 0} reworded sentences carry no detail in the report (only ${cnt.reworded} are listed, where figures differ).`), list);
  function fill() {
    list.replaceChildren();
    let curP = null, curF = null, n = 0;
    for (const it of all) {
      if (!st.labels.has(it.label)) continue;
      if (it.project !== curP) { list.append(el('h3', {class: 'dgroup', style: {margin: '12px 0 2px'}}, it.project, it.align && it.align !== 'kept' ? ` (${it.align})` : '')); curP = it.project; curF = null; }
      if (it.field !== curF) { list.append(el('h4', {style: {margin: '8px 0 2px', color: 'var(--muted)'}}, DATA.fieldLabels[it.field] || it.field)); curF = it.field; }
      list.append(el('div', {class: 'stmt'}, el('div', {class: 'meta small'}, el('span', {class: 'lab ' + it.label}, it.label),
        (it.tags || []).length ? el('span', {class: 'tag'}, it.tags.map(x => x.replace(/_/g, ' ')).join(', ')) : null,
        it.note ? el('span', {class: 'muted'}, ' · ' + it.note) : null), quotes(it, h)));
      n++;
    }
    if (!n) list.append(el('p', {class: 'muted'}, 'No changes with the selected labels.'));
  }
  fill();
  const figs = r.figures && r.figures.fields || [];
  if (figs.length) det.append(el('h3', {style: {margin: '16px 0 4px'}}, 'Every changed figure'),
    el('table', {class: 't'}, el('thead', null, el('tr', null, el('th', null, 'Field'), el('th', {class: 'l'}, 'Original'), el('th', {class: 'l'}, 'Amended'))),
      el('tbody', null, figs.map(f => el('tr', null, el('td', {class: 'mono'}, f.field), el('td', {class: 'l'}, JSON.stringify(f.before)), el('td', {class: 'l'}, JSON.stringify(f.after)))))));
  return det;
}

/* ---- state <-> URL; ground truth toggle */
const tt = $('#truth-toggle');
tt.addEventListener('change', () => { st.truth = tt.checked; sync(); renderReport(); });
function sync() { Hash.set({pair: st.pair, truth: st.truth ? 1 : null}); }
function fromHash() {
  const h = Hash.get();
  st.truth = h.truth === '1'; tt.checked = st.truth;
  st.pair = h.pair && byPair[h.pair] ? h.pair : R[0].header.amended_id;
}
window.addEventListener('hashchange', () => { fromHash(); renderList(); renderReport(); });
fromHash(); renderList(); markSelected(ul, st.pair); renderReport(); sync();
"""


def changereport_page():
    fp_ids = [c["id"] for c in load_claims()]
    return page("Resubmission changes – R&D claim fingerprints", "changereport", CR_BODY,
                changereport_data(fp_ids), CR_JS, EXPLORER_CSS + CR_CSS)


def changereport_card():
    h = headline(CR_ROOT / "results.md", {
        "recall": r"Every `revision.changes` entry with before ≠ after: \*\*([^*]+)\*\*",
        "flag": r"flag raised \(none or weak\) on \*\*([^*]+)\*\*",
        "link": r"supporting text correctly linked on \*\*([^*]+)\*\*",
        "false": r"false flag rate \(none or weak\) \*\*([^*]+)\*\*",
        "auc": r"^\| triage score \| ([\d.]+) \|",
        "auc_pct": r"^\| baseline: benefit change % \| ([\d.]+) \|",
        "pairs": r"Pairs evaluated: \*\*(\d+)\*\*"})
    g = lambda k: (h.get(k) or ["n/a"])[0]  # noqa: E731
    facts = [("Planted figure changes shown", g("recall")), ("Unsupported money changes flagged", g("flag")),
             ("Supported changes linked to their text", g("link")),
             ("Separates aggressive from legitimate (AUC)", f"{g('auc')} (benefit change % alone: {g('auc_pct')})")]
    dl = "".join(f"<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>" for k, v in facts)
    return ('<article class="syscard"><h2>Resubmission changes</h2><p class="what">For each amended claim, lists what changed '
            'against the original, what it does to the benefit, and the questions a specialist should ask.</p>'
            f'<dl>{dl}</dl><p class="note">{g("pairs")} amended claims plus wording-variant controls. It frames questions; it does not '
            f'judge whether a change is justified. False flags on justified changes: {html.escape(g("false"))}.</p>'
            '<a class="go" href="changereport.html">Open the change reports &rarr;</a></article>')


# =====================================================================================================
# PAGE 5: Clarification letters (letters/drafts/*.json, built by letters/run.py; read-only here)
# =====================================================================================================

LT_ROOT = ROOT / "letters"
LT_DIR = LT_ROOT / "drafts"
LT_COST = ["staffing_costs", "externally_provided_workers", "contracted_out_rd", "consumables", "software",
           "cloud_computing", "other_costs"]


def _lt_planted(full):
    """Organiser truth for one claim, as letters/eval.py: [(field, justified, source, instruction)]."""
    out = []
    rv = full.get("revision") or {}
    for c in rv.get("changes") or []:
        if c.get("field") == "text_only" or c.get("before") != c.get("after"):
            out.append({"field": c.get("field"), "justified": bool(c.get("justified_by_text")), "source": "revision",
                        "before": c.get("before"), "after": c.get("after"), "instruction": c.get("text_instruction") or ""})
    t = full.get("truth") or {}
    for i in t.get("engineered_issues") or []:
        if not isinstance(i, dict):
            continue
        desc = i.get("description") or ""
        if i.get("column"):
            out.append({"field": i["column"], "justified": False, "source": i.get("issue"), "instruction": desc})
        for k in (i.get("cost_deltas") or {}):
            out.append({"field": k, "justified": False, "source": i.get("issue"), "instruction": desc})
        if "stated_total_relevant_expenditure" in i:
            out.append({"field": "total_relevant_expenditure", "justified": False, "source": i.get("issue"), "instruction": desc})
    for p in full.get("plants") or []:
        if p.get("kind") == "near_eris":
            out.append({"field": "total_relevant_expenditure", "justified": False, "source": "near_eris",
                        "instruction": "R&D intensity placed just above the ERIS threshold"})
    return out


def letters_data(fingerprint_ids):
    agents = {}
    if (DATA / "spec.json").exists():
        agents = {a["agent_id"]: a.get("name", a["agent_id"]) for a in json.loads((DATA / "spec.json").read_text()).get("agents", [])}
    def agent_name(v):
        if isinstance(v, str) and re.fullmatch(r"AGT-\d+", v):
            return f"{agents.get(v, v)} ({v})" if v in agents else v
        return v
    full = {}
    if (DATA / "claims_full.jsonl").exists():
        for line in (DATA / "claims_full.jsonl").open(encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                full[r["claim_id"]] = r
    drafts, truth = [], {}
    for p in sorted(LT_DIR.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            d["claim_id"], d["clauses"]  # noqa: B018  required keys
        except (ValueError, KeyError) as e:
            warn(f"{p}: skipped ({e})")
            continue
        d["agent"] = agent_name(d.get("agent"))
        for side in ("before", "after"):
            f = (d.get("figures") or {}).get(side)
            if f:
                f["agent"] = agent_name(f.get("agent"))
        for n in d.get("internal_notes") or []:
            n["text"] = re.sub(r"AGT-\d+", lambda m: agent_name(m.group(0)), n.get("text") or "")
            for e in n.get("evidence") or []:
                for k in ("before", "after"):
                    e[k] = agent_name(e.get(k))
        drafts.append(d)
        t = full.get(d["claim_id"])
        if t:
            rv = t.get("revision") or {}
            truth[d["claim_id"]] = {"type": (rv.get("type") or "").replace("_", " "), "class": rv.get("class") or "",
                                    "agent_changed": rv.get("agent_changed"), "cohort": t.get("cohort"),
                                    "label": (t.get("truth") or {}).get("label"), "variant": t.get("variant"),
                                    "freeText": [i for i in (t.get("truth") or {}).get("engineered_issues") or [] if isinstance(i, str)],
                                    "planted": _lt_planted(t)}
    drafts.sort(key=lambda d: (-(d.get("impact_gbp") or 0), d["claim_id"]))
    cr_ids = sorted(p.stem for p in CR_DIR.glob("*.json")) if CR_DIR.exists() else []
    return {"drafts": drafts, "ltTruth": truth, "fpIds": sorted(fingerprint_ids), "crIds": cr_ids,
            "figureLabels": CR_FIELD_LABEL, "builtOn": __import__("datetime").date.today().isoformat()}


LT_CSS = r"""
.layout.lt{grid-template-columns:290px minmax(520px,1fr) 410px}
@media (min-width:1700px){.layout.lt{grid-template-columns:330px minmax(0,1fr) 520px}}
.toolbar .who{display:flex;align-items:center;gap:6px;white-space:nowrap}
.toolbar .who input{width:150px;background:var(--panel);border:1px solid var(--border);border-radius:4px;padding:3px 6px}
.toolbar .io{display:flex;gap:6px}
.qfilters{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px;border-bottom:1px solid var(--border2)}
.qfilters input,.qfilters .wide{grid-column:1/-1}
.q li{grid-template-columns:auto 1fr auto;row-gap:2px}
.q li .money{font-variant-numeric:tabular-nums;font-size:12px;font-weight:600}
.q li .meta{grid-column:1/4;display:flex;gap:6px;align-items:center;font-size:11.5px;color:var(--muted);min-width:0}
.q li .meta .rules{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chip{display:inline-block;font-size:11px;line-height:16px;padding:0 6px;border-radius:9px;border:1px solid var(--border);white-space:nowrap;color:var(--muted)}
.chip.approved{border-color:var(--true);color:var(--true);background:var(--true-bg);font-weight:600}
.chip.rejected{border-color:var(--warn);color:var(--warn);background:var(--warn-bg);font-weight:600}
.chip.changed{border-color:var(--warn);color:var(--warn)}
.chip.edited{border-color:var(--accent);color:var(--accent)}
.centre{display:flex;flex-direction:column;min-height:0;background:var(--bg);border-right:1px solid var(--border)}
.dbar{flex:none;background:var(--panel);border-bottom:1px solid var(--border);padding:8px 14px;display:flex;flex-direction:column;gap:6px}
.dbar .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.dbar .grow{flex:1}
.dbar .why{font-size:12px;color:var(--warn)}
.dbar .keys{font-size:11.5px;color:var(--muted)}
.dbar kbd,.keys kbd{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11px;border:1px solid var(--border);border-bottom-width:2px;border-radius:3px;padding:0 4px;background:var(--panel2);color:var(--text)}
button.primary{background:var(--accent);border-color:var(--accent);color:var(--accent-text);font-weight:600}
button.primary:hover{filter:brightness(1.08)}
button.danger{border-color:var(--warn);color:var(--warn)}
button:disabled{opacity:.55;cursor:not-allowed;filter:none}
.rejectform{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.rejectform input{flex:1;min-width:220px;background:var(--panel);border:1px solid var(--warn);border-radius:4px;padding:4px 7px}
.record{font-size:12px;padding:6px 9px;border-radius:4px;background:var(--panel2);border:1px solid var(--border2)}
.record.approved{border-color:var(--true);background:var(--true-bg)}
.record.rejected{border-color:var(--warn);background:var(--warn-bg)}
.banner{font-size:12px;padding:6px 9px;border-radius:4px;border:1px solid var(--warn);background:var(--warn-bg);color:var(--text)}
.sheetwrap{padding:18px 18px 10px;display:flex;justify-content:center}
.sheet{--sheet-muted:#4a5059;--sheet-rule:#d8dadf;background:#ffffff;color:#1b1d21;width:100%;max-width:720px;min-height:600px;padding:44px 52px 40px;border:1px solid var(--border);
  box-shadow:0 2px 10px rgba(0,0,0,.10);font-family:Arial,Helvetica,"Segoe UI",sans-serif;font-size:14px;line-height:1.5;position:relative}
@media (prefers-color-scheme:dark){.sheet{--sheet-muted:#b4bac4;--sheet-rule:#3a3f47;background:#23262b;color:#eceef1;border-color:#3a3f47;box-shadow:none}}
.sheet .top{display:flex;justify-content:space-between;gap:24px;align-items:flex-start;margin-bottom:22px}
.sheet .to{white-space:pre-line}
.sheet .from{font-size:12px;color:var(--sheet-muted);text-align:right;max-width:40%}
.sheet .refs{border-collapse:collapse;font-size:12.5px;margin:0 0 20px auto}
.sheet .refs th{text-align:left;font-weight:400;color:var(--sheet-muted);padding:1px 12px 1px 0;white-space:nowrap;vertical-align:top}
.sheet .refs td{padding:1px 0;font-variant-numeric:tabular-nums}
.sheet h2.subject{font-size:15px;margin:0 0 14px}
.sheet p{margin:0 0 12px;white-space:pre-line}
.sheet ol{margin:0 0 14px;padding-left:24px}
.sheet ol li{margin:0 0 10px;padding-left:4px;white-space:pre-line}
.sheet ol li.flash{animation:flash 1.2s ease-out}
@keyframes flash{from{background:var(--mark)}to{background:transparent}}
@media (prefers-reduced-motion:reduce){.sheet ol li.flash{animation:none}}
.sheet .empty{border:1px dashed currentColor;padding:10px 12px;margin:0 0 14px;font-style:italic;opacity:.8}
.sheet .proto{position:absolute;left:52px;right:52px;bottom:12px;font-size:10.5px;color:var(--sheet-muted);border-top:1px solid var(--sheet-rule);padding-top:4px}
.sheet .sig{margin-top:18px}
.context{padding:0 18px 30px;display:flex;flex-direction:column;gap:12px;max-width:756px;margin:0 auto;width:100%}
.clp{min-height:0;display:flex;flex-direction:column;background:var(--panel)}
.clp .scroll{padding:10px 12px 40px}
.clp h2.sec{margin:14px 0 6px;display:flex;gap:8px;align-items:baseline}
.clp h2.sec:first-child{margin-top:2px}
.clp .secnote{font-size:12px;color:var(--muted);margin:-2px 0 6px}
.clause{border:1px solid var(--border);border-radius:6px;padding:8px 10px;margin:0 0 8px;background:var(--panel)}
.clause.on{border-color:var(--accent);box-shadow:inset 3px 0 0 var(--accent)}
.clause.nm{background:var(--panel2)}
.clause .ch{display:flex;gap:8px;align-items:flex-start}
.clause .ch input[type=checkbox]{width:17px;height:17px;margin:1px 0 0;flex:none;accent-color:var(--accent)}
.clause .ch label{flex:1;cursor:pointer;font-weight:600}
.clause .ch .rid{font-weight:400;color:var(--muted);font-size:11.5px;margin-left:4px}
.clause .ch .imp{font-variant-numeric:tabular-nums;font-size:12px;white-space:nowrap;text-align:right}
.clause .short{font-size:12px;margin:4px 0 0 25px;color:var(--warn)}
.clause .cap{font-size:12px;margin:4px 0 0 25px;color:var(--muted)}
.clause table.ev{margin:6px 0 0 25px;border-collapse:collapse;font-size:12px;font-variant-numeric:tabular-nums;width:calc(100% - 25px)}
.clause table.ev td{padding:1px 6px 1px 0;vertical-align:top}
.clause table.ev td.l{color:var(--muted)}
.clause table.ev td.v{text-align:right;white-space:nowrap}
.clause textarea{display:block;width:calc(100% - 25px);margin:6px 0 0 25px;font:inherit;font-size:13px;line-height:1.45;color:var(--text);
  background:var(--panel);border:1px solid var(--border);border-radius:4px;padding:5px 7px;resize:vertical;min-height:64px}
.clause textarea:read-only{background:var(--panel2);color:var(--muted)}
.clause .tools{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin:6px 0 0 25px;font-size:12px}
.clause .tools button{padding:1px 7px;font-size:12px}
.clause .tools .pos{color:var(--muted);margin-left:auto}
.clause .edited{font-size:11px;color:var(--accent)}
.clause .tbs{margin:5px 0 0 25px;display:flex;gap:4px;flex-wrap:wrap}
.tb{font-size:11px;border-radius:3px;padding:0 5px;border:1px solid var(--true);color:var(--true);background:var(--true-bg);white-space:nowrap}
.tb.no{border-color:var(--border);color:var(--muted);background:transparent}
.tb.warn{border-color:var(--warn);color:var(--warn);background:var(--warn-bg)}
.addbtn{width:100%;padding:6px;border-style:dashed}
.internal{margin-top:16px;border:2px dashed var(--warn);border-radius:6px;padding:9px 11px;background:var(--warn-bg)}
.internal h2{color:var(--warn);font-size:13px}
.internal .lock{font-size:12px;margin:2px 0 6px}
.internal ul{margin:0;padding-left:18px}
.internal li{margin:4px 0}
.truthpanel{background:var(--true-bg);color:var(--text);border:1px solid var(--true);border-radius:6px;padding:8px 10px;margin-bottom:8px;font-size:12px}
.truthpanel h2{color:var(--true);font-size:13px;margin-bottom:3px}
.truthpanel ul{margin:3px 0 0;padding-left:16px}
table.fig{border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:12.5px;width:100%}
table.fig th,table.fig td{padding:3px 8px;border-bottom:1px solid var(--border2);text-align:right;vertical-align:top}
table.fig th:first-child,table.fig td:first-child{text-align:left}
table.fig thead th{background:var(--panel2);font-weight:600}
table.fig tr.diff td{font-weight:600}
table.fig td:last-child{white-space:nowrap}
table.fig td.up{color:var(--warn)}table.fig td.down{color:var(--true)}
.toast{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:var(--text);color:var(--bg);padding:7px 14px;border-radius:5px;
  font-size:13px;box-shadow:0 2px 8px rgba(0,0,0,.25);z-index:20;max-width:80vw}
.toast[hidden]{display:none}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media print{
  @page{margin:16mm 14mm}
  .topbar,.toolbar,.queue-panel,.clp,.dbar,.context,.toast,.no-print{display:none!important}
  html,body{height:auto!important;background:#fff!important}
  body{display:block!important}
  main.layout.lt{display:block!important;height:auto!important;overflow:visible!important}
  .centre,.centre>.scroll{display:block!important;height:auto!important;overflow:visible!important;border:0!important;background:#fff!important}
  .sheetwrap{padding:0!important;display:block!important}
  .sheet{box-shadow:none!important;border:0!important;max-width:none!important;min-height:0!important;padding:0 0 28px!important;
    background:#fff!important;color:#000!important}
  .sheet .refs th,.sheet .from,.sheet .proto{color:#333!important}
  .sheet .proto{position:static!important;margin-top:24px}
  .sheet ol li.flash{animation:none!important}
}
"""

LT_BODY = """
<div class="toolbar">
  <div class="sys"><h1>Clarification letters</h1>
    <p title="Automatic checks drafted these letters. Untick what you disagree with, tick near misses you want to ask about, edit the wording, then approve or reject.">Automatic checks drafted these letters. Untick what you disagree with, tick near misses worth asking about, edit the wording, then approve or reject.</p></div>
  <label class="who" for="reviewer">Reviewer <input id="reviewer" type="text" autocomplete="name" placeholder="Your name"></label>
  <div class="io"><button type="button" id="export">Export decisions</button>
    <button type="button" id="import">Import decisions</button>
    <input type="file" id="importfile" accept="application/json,.json" class="vh" tabindex="-1" aria-hidden="true"></div>
  <label class="toggle" title="Organiser truth: whether each clause matches a change the generator planted, and whether the generator marked it justified. Off by default.">
    <input type="checkbox" id="truth-toggle"> Show organiser ground truth</label>
</div>
<main class="layout lt">
  <section class="panel queue-panel" aria-label="Draft letters, by money at stake"><div class="claimlist" id="queue"></div></section>
  <section class="centre" aria-label="Letter">
    <div class="dbar" id="dbar"></div>
    <div class="scroll" id="centre-scroll"><div class="sheetwrap"><article class="sheet" id="sheet" aria-label="Letter preview, as it would be sent"></article></div>
      <div class="context" id="context"></div></div>
  </section>
  <section class="clp" aria-label="Clauses"><div class="scroll" id="clauses"></div></section>
</main>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
"""

LT_JS = r"""
const D = DATA.drafts, LTT = DATA.ltTruth, FL = DATA.figureLabels;
const FPIDS = new Set(DATA.fpIds), CRIDS = new Set(DATA.crIds);
const byId = Object.fromEntries(D.map(d => [d.claim_id, d]));
const KEY = 'rd-letters:decisions:v1', RKEY = 'rd-letters:reviewer';
const STATUS = {to_review: 'To review', approved: 'Approved', rejected: 'Rejected'};
const COSTS = ['staffing_costs', 'externally_provided_workers', 'contracted_out_rd', 'consumables', 'software', 'cloud_computing', 'other_costs'];
const COST_NAMES = {staffing_costs: 'Staff costs', externally_provided_workers: 'Externally provided workers', contracted_out_rd: 'Subcontracted R&D',
  consumables: 'Consumable items', software: 'Software', cloud_computing: 'Data and cloud computing', other_costs: 'Other costs'};
const gbp = v => (v === null || v === undefined) ? '–' : (v < 0 ? '−£' : '£') + fmt.n(Math.abs(Math.round(v)));
const sgbp = v => v === 0 ? '£0' : (v > 0 ? '+' : '') + gbp(v);
const pctv = v => (v === null || v === undefined) ? '–' : (v * 100).toFixed(1).replace(/\.0$/, '') + '%';
const longDate = d => d.toLocaleDateString('en-GB', {day: 'numeric', month: 'long', year: 'numeric'});
const ruleNames = {};
for (const d of D) for (const c of d.clauses) ruleNames[c.rule] = c.rule_name;
for (const d of D) for (const n of d.internal_notes || []) ruleNames[n.rule] = n.rule_name;

/* ---------- storage: one record per claim id, kept in this browser */
function loadStore() {
  try { const o = JSON.parse(localStorage.getItem(KEY) || '{}'); return o && typeof o === 'object' && !Array.isArray(o) ? o : {}; }
  catch (e) { return {}; }
}
let S = loadStore();
function saveStore() {
  try { localStorage.setItem(KEY, JSON.stringify(S)); }
  catch (e) { toast('Could not save in this browser: ' + e.message); }
}
function fresh(d) {
  return {claim_id: d.claim_id, draft_hash: d.draft_hash, status: 'to_review', ticked: Object.fromEntries(d.clauses.map(c => [c.id, !!c.ticked])),
          edits: {}, custom: [], order: d.clauses.map(c => c.id), reason: '', history: []};
}
/* A saved record may come from an older build of the drafts: keep what still applies, never crash. */
function normalise(r, d) {
  const o = (r && typeof r === 'object') ? JSON.parse(JSON.stringify(r)) : fresh(d);
  o.claim_id = d.claim_id;
  if (!STATUS[o.status]) o.status = 'to_review';
  o.ticked = o.ticked && typeof o.ticked === 'object' ? o.ticked : {};
  o.edits = o.edits && typeof o.edits === 'object' ? o.edits : {};
  o.custom = Array.isArray(o.custom) ? o.custom.filter(c => c && typeof c.id === 'string').map(c => ({id: c.id, text: String(c.text || '')})) : [];
  o.history = Array.isArray(o.history) ? o.history : [];
  const ids = [...d.clauses.map(c => c.id), ...o.custom.map(c => c.id)];
  const known = new Set(ids);
  const order = (Array.isArray(o.order) ? o.order : []).filter(x => known.has(x));
  for (const id of ids) if (!order.includes(id)) order.push(id);
  o.order = order;
  for (const c of d.clauses) if (!Object.prototype.hasOwnProperty.call(o.ticked, c.id)) o.ticked[c.id] = !!c.ticked;
  for (const c of o.custom) if (!Object.prototype.hasOwnProperty.call(o.ticked, c.id)) o.ticked[c.id] = true;
  o.orphans = Object.keys(o.edits).filter(k => !known.has(k)).length + (Array.isArray(r && r.order) ? r.order.filter(x => !known.has(x)).length : 0);
  return o;
}
const recOf = id => normalise(S[id], byId[id]);
const isChanged = id => !!S[id] && S[id].draft_hash !== byId[id].draft_hash;
const statusOf = id => (S[id] && STATUS[S[id].status]) ? S[id].status : 'to_review';
const hasEdits = id => { const r = S[id]; return !!r && r.status === 'to_review' && ((r.custom || []).length || Object.keys(r.edits || {}).length ||
  byId[id].clauses.some(c => r.ticked && Object.prototype.hasOwnProperty.call(r.ticked, c.id) && !!r.ticked[c.id] !== !!c.ticked)); };

/* ---------- undo: snapshots of the current claim's record */
const undo = {};
function mutate(fn, label) {
  const id = st.id, d = byId[id];
  const r = recOf(id);
  (undo[id] = undo[id] || []).push(S[id] ? JSON.stringify(S[id]) : null);
  if (undo[id].length > 100) undo[id].shift();
  fn(r);
  delete r.orphans;
  r.updated_at = new Date().toISOString();
  S[id] = r; saveStore();
  renderAll();
  if (label) toast(label);
}
function doUndo() {
  const id = st.id, u = undo[id];
  if (!u || !u.length) { toast('Nothing to undo for this letter'); return; }
  const prev = u.pop();
  if (prev === null) delete S[id]; else S[id] = JSON.parse(prev);
  saveStore(); renderAll(); toast('Undone');
}

/* ---------- clause helpers */
const draftClause = (d, id) => d.clauses.find(c => c.id === id);
function clauseText(d, r, id) {
  const cu = r.custom.find(c => c.id === id);
  if (cu) return cu.text;
  const c = draftClause(d, id);
  return Object.prototype.hasOwnProperty.call(r.edits, id) ? r.edits[id] : (c ? c.text : '');
}
const letterIds = (d, r) => r.order.filter(id => r.ticked[id] && (draftClause(d, id) || r.custom.some(c => c.id === id)));
function letterParts(d, r) {
  const items = letterIds(d, r).map(id => ({id, text: clauseText(d, r, id).trim()})).filter(x => x.text);
  const decided = r.status !== 'to_review' && r.decided_at ? new Date(r.decided_at) : new Date();
  return {items, date: longDate(decided)};
}
function letterRefs(d, date) {
  return [['Company', d.company || '–'], ['Company number', d.company_number || '–'], ['Unique Taxpayer Reference', d.utr || '–'],
          ['Accounting period', d.period || '–'], ['Claim reference', d.claim_id], ['Date', date]];
}
function addressee(d) {
  const ag = (d.agent || '').replace(/\s*\(AGT-\d+\)$/, '');
  const inHouse = /in-house|in house/i.test(ag);
  return ['The Directors', d.company || ''].concat(ag && !inHouse ? ['c/o ' + ag] : []);
}
function letterText(d, r) {
  const {items, date} = letterParts(d, r);
  const L = [...addressee(d), ''];
  for (const [k, v] of letterRefs(d, date)) L.push(`${k}: ${v}`);
  L.push('', 'Request for clarification: research and development tax relief claim', '', d.salutation || '', '', d.opening, '');
  items.forEach((x, i) => L.push(`${i + 1}. ${x.text}`, ''));
  L.push(d.closing, '', d.sign_off || '', '', d.signatory || '');
  return L.join('\n').replace(/\n{3,}/g, '\n\n').trim() + '\n';
}
function summarise(d, r) {
  const t = id => !!r.ticked[id];
  const sug = d.clauses.filter(c => c.status === 'suggested'), near = d.clauses.filter(c => c.status === 'near_miss');
  return {
    kept: sug.filter(c => t(c.id)).map(c => ({id: c.id, rule: c.rule})),
    dropped: sug.filter(c => !t(c.id)).map(c => ({id: c.id, rule: c.rule})),
    added: [...near.filter(c => t(c.id)).map(c => ({id: c.id, rule: c.rule, from: 'near miss'})),
            ...r.custom.filter(c => t(c.id)).map(c => ({id: c.id, rule: 'own', from: 'reviewer', text: c.text}))],
    edited: d.clauses.filter(c => Object.prototype.hasOwnProperty.call(r.edits, c.id) && r.edits[c.id] !== c.text)
      .map(c => ({id: c.id, rule: c.rule, suggested: c.text, final: r.edits[c.id], in_letter: t(c.id)})),
  };
}

/* ---------- ground truth (as letters/eval.py) */
const EXT = new Set(['externally_provided_workers', 'contracted_out_rd']);
const COST_RULES = new Set(['R1', 'R2', 'R3', 'R5', 'R6', 'S1', 'S3', 'S4']);
function matches(c, field) {
  const r = c.rule, f = c.field;
  if (field === 'text_only') return r === 'R7' || r === 'S5';
  if (field === 'total_relevant_expenditure') return r === 'R4' || r === 'S2';
  if (field === 'total_qualifying_expenditure') return COST_RULES.has(r);
  if (COSTS.includes(field)) {
    if ((r === 'R2' || r === 'S4') && f === field) return true;
    if (field === 'staffing_costs' && (r === 'R6' || r === 'S3')) return true;
    if (EXT.has(field) && r === 'R3') return true;
    if (r === 'R1' || r === 'S1') return true;
    if (r === 'R5' && f.startsWith('project+')) return true;
  }
  return false;
}
const plantLabel = p => p.field === 'text_only' ? 'text only' : (FL[p.field] || COST_NAMES[p.field] || p.field);
function truthBadges(d, c) {
  if (!st.truth) return null;
  const t = LTT[d.claim_id];
  if (!t) return el('span', {class: 'tb no'}, 'no organiser truth for this claim');
  if (t.cohort === 'cohort1') return el('span', {class: 'tb no', title: 'Cohort 1 issues are recorded as free text only'}, 'issues recorded as free text only');
  const hit = t.planted.filter(p => matches(c, p.field));
  if (!hit.length) return el('span', {class: 'tb no'}, 'no planted change');
  const seen = new Set();
  return hit.filter(p => { const k = p.field + p.justified + p.source; if (seen.has(k)) return false; seen.add(k); return true; })
    .map(p => el('span', {class: 'tb' + (p.justified ? ' warn' : ''), title: p.instruction || ''},
      `planted: ${plantLabel(p)}${p.source === 'revision' ? ` · justified by text: ${p.justified ? 'yes' : 'no'}` : ` · ${String(p.source || '').replace(/_/g, ' ')}`}`));
}

/* ---------- queue */
const st = {id: null, truth: false, rejecting: false};
const q = el('input', {type: 'search', placeholder: 'Search id, company, rule, wording… ( / )', 'aria-label': 'Search drafts'});
const fStatus = el('select', {'aria-label': 'Filter by status'}, el('option', {value: ''}, 'Any status'),
  Object.entries(STATUS).map(([k, v]) => el('option', {value: k}, v)));
const fKind = el('select', {'aria-label': 'Filter by what the draft contains'}, el('option', {value: ''}, 'All drafts'),
  el('option', {value: 'sug'}, 'With suggested clauses'), el('option', {value: 'near'}, 'Near misses only'), el('option', {value: 'changed'}, 'Draft changed since review'));
const ruleIds = Object.keys(ruleNames).sort((a, b) => (a[0] === b[0] ? a.localeCompare(b) : a[0] === 'R' ? -1 : 1));
const fRule = el('select', {class: 'wide', 'aria-label': 'Filter by rule'}, el('option', {value: ''}, 'Any rule'),
  ruleIds.map(r => el('option', {value: r}, `${r} · ${ruleNames[r]}`)));
const qcount = el('div', {class: 'count', 'aria-live': 'polite'});
const ul = el('ul', {class: 'listbox q', 'aria-label': 'Draft letters'});
$('#queue').append(el('div', {class: 'qfilters'}, q, fStatus, fKind, fRule), qcount, ul);
for (const c of [q, fStatus, fKind, fRule]) c.addEventListener('input', renderQueue);
makeListbox(ul, id => select(id));
function qmatch(d) {
  const s = q.value.trim().toLowerCase();
  if (s) {
    const hay = `${d.claim_id} ${d.earlier_claim_id || ''} ${d.company} ${d.agent || ''} ${d.clauses.map(c => c.rule + ' ' + c.rule_name + ' ' + c.text).join(' ')}`.toLowerCase();
    if (!hay.includes(s)) return false;
  }
  if (fStatus.value && statusOf(d.claim_id) !== fStatus.value) return false;
  if (fKind.value === 'sug' && !d.n_suggested) return false;
  if (fKind.value === 'near' && d.n_suggested) return false;
  if (fKind.value === 'changed' && !isChanged(d.claim_id)) return false;
  if (fRule.value && !d.clauses.some(c => c.rule === fRule.value) && !(d.internal_notes || []).some(n => n.rule === fRule.value)) return false;
  return true;
}
function chips(id) {
  const s = statusOf(id);
  return [el('span', {class: 'chip ' + s}, STATUS[s]), isChanged(id) ? el('span', {class: 'chip changed', title: 'The draft was rebuilt after this review was saved'}, 'draft changed') : null,
    hasEdits(id) ? el('span', {class: 'chip edited', title: 'You have changed this draft but not decided yet'}, 'edited') : null];
}
function renderQueue() {
  const shown = D.filter(qmatch);
  ul.replaceChildren(...shown.map(d => el('li', {role: 'option', id: 'q-' + d.claim_id, 'data-id': d.claim_id, 'aria-selected': 'false'},
    el('span', {class: 'id'}, d.claim_id),
    el('span', {class: 'co', title: d.company}, d.company),
    el('span', {class: 'money', title: 'Estimated benefit at stake in the suggested clauses'}, d.impact_gbp ? gbp(d.impact_gbp) : '–'),
    el('span', {class: 'meta'}, chips(d.claim_id),
      el('span', {class: 'rules'}, `${d.n_suggested} suggested · ${d.n_near_miss} near miss${d.n_near_miss === 1 ? '' : 'es'} · ${[...new Set(d.clauses.map(c => c.rule))].join(' ')}`)))));
  const cnt = {to_review: 0, approved: 0, rejected: 0};
  for (const d of D) cnt[statusOf(d.claim_id)]++;
  qcount.textContent = `${shown.length} of ${D.length} drafts · ${cnt.to_review} to review · ${cnt.approved} approved · ${cnt.rejected} rejected`;
  if (st.id) markSelected(ul, st.id);
}

/* ---------- letter preview */
function renderLetter() {
  const d = byId[st.id], r = recOf(st.id);
  const {items, date} = letterParts(d, r);
  const sheet = $('#sheet');
  sheet.replaceChildren(
    el('div', {class: 'top'}, el('div', {class: 'to'}, addressee(d).join('\n')),
      el('div', {class: 'from'}, d.signatory || '')),
    el('table', {class: 'refs'}, el('tbody', null, letterRefs(d, date).map(([k, v]) => el('tr', null, el('th', {scope: 'row'}, k), el('td', null, v))))),
    el('h2', {class: 'subject'}, 'Request for clarification: research and development tax relief claim'),
    el('p', null, d.salutation || ''),
    el('p', null, d.opening),
    items.length ? el('ol', null, items.map(x => el('li', {'data-id': x.id}, x.text)))
      : el('div', {class: 'empty no-print'}, 'No clauses are ticked, so there is nothing to ask. Tick at least one clause to send this letter.'),
    el('p', null, d.closing),
    el('p', {class: 'sig'}, d.sign_off || ''),
    el('p', null, d.signatory || ''),
    el('div', {class: 'proto'}, 'Prototype on synthetic test data: all companies are fictional and this letter has not been sent.'));
}
function flashLetterItem(id) {
  const li = $(`#sheet li[data-id="${CSS.escape(id)}"]`);
  if (li) { li.classList.remove('flash'); void li.offsetWidth; li.classList.add('flash'); }
}

/* ---------- decision bar */
function approveBlock(d, r) {
  if (r.status !== 'to_review') return 'Already decided: reopen to change it.';
  if (!letterParts(d, r).items.length) return 'Tick at least one clause before approving.';
  if (!$('#reviewer').value.trim()) return 'Enter your name as reviewer (top right) before approving.';
  return null;
}
function renderBar() {
  const d = byId[st.id], r = recOf(st.id), bar = $('#dbar');
  const block = approveBlock(d, r);
  const decided = r.status !== 'to_review';
  const approve = el('button', {type: 'button', class: 'primary', id: 'btn-approve', disabled: !!block, 'aria-describedby': block ? 'why' : null,
    title: block || 'Approve this letter for sending (a)', onclick: approveNow}, 'Approve for sending');
  const reject = el('button', {type: 'button', class: 'danger', id: 'btn-reject', disabled: decided, title: decided ? 'Already decided: reopen to change it' : 'Reject this draft, with a reason (r)',
    onclick: () => { st.rejecting = true; renderBar(); $('#reject-reason').focus(); }}, 'Reject…');
  const reopen = el('button', {type: 'button', id: 'btn-reopen', disabled: !decided, title: 'Reopen the decision (o)', onclick: reopenNow}, 'Reopen');
  const undoB = el('button', {type: 'button', id: 'btn-undo', disabled: !(undo[st.id] || []).length, title: 'Undo the last change to this letter (u)', onclick: doUndo}, 'Undo');
  const copy = el('button', {type: 'button', id: 'btn-copy', title: 'Copy the letter as plain text (c)', onclick: copyLetter}, 'Copy text');
  const print = el('button', {type: 'button', id: 'btn-print', title: 'Print only the letter', onclick: () => window.print()}, 'Print');
  const rows = [el('div', {class: 'row'}, el('h2', {id: 'letter-title', tabindex: '-1'}, `${d.claim_id} · ${d.company}`), ...chips(d.claim_id),
      d.earlier_claim_id ? el('span', {class: 'muted small'}, `compared with earlier submission ${d.earlier_claim_id}`) : el('span', {class: 'muted small'}, 'first submission for this period')),
    el('div', {class: 'row'}, approve, reject, reopen, undoB, copy, print)];
  if (block && !decided) rows.push(el('div', {class: 'why', id: 'why'}, block));
  if (st.rejecting && !decided) {
    const inp = el('input', {type: 'text', id: 'reject-reason', placeholder: 'Reason for rejecting (required)', 'aria-label': 'Reason for rejecting', maxlength: 500});
    const ok = el('button', {type: 'button', class: 'danger', disabled: true, onclick: () => rejectNow(inp.value)}, 'Confirm rejection');
    inp.addEventListener('input', () => { ok.disabled = inp.value.trim().length < 3; });
    inp.addEventListener('keydown', e => { if (e.key === 'Enter' && !ok.disabled) rejectNow(inp.value); if (e.key === 'Escape') { st.rejecting = false; renderBar(); } });
    rows.push(el('div', {class: 'rejectform'}, inp, ok, el('button', {type: 'button', onclick: () => { st.rejecting = false; renderBar(); }}, 'Cancel')));
  }
  if (isChanged(d.claim_id)) rows.push(el('div', {class: 'banner', role: 'note'}, el('strong', null, 'Draft changed since review. '),
    'The checks were rerun after this review was saved. Your ticks, edits and own clauses are kept where the clauses still exist; check the letter before relying on the saved decision. ',
    el('button', {type: 'button', onclick: () => mutate(x => { x.draft_hash = d.draft_hash; }, 'Marked as checked against the new draft')}, 'Mark as checked'), ' ',
    el('button', {type: 'button', onclick: () => { if (confirm('Discard your review of this letter and start again from the new draft?')) mutate(x => { Object.assign(x, fresh(d)); }, 'Started again from the new draft'); }}, 'Start again from the new draft')));
  if (decided) {
    const s = r.summary || summarise(d, r);
    rows.push(el('div', {class: 'record ' + r.status}, el('strong', null, r.status === 'approved' ? 'Approved for sending' : 'Rejected'),
      ` by ${r.reviewer || 'unknown reviewer'} on ${r.decided_at ? new Date(r.decided_at).toLocaleString('en-GB', {dateStyle: 'medium', timeStyle: 'short'}) : '–'}.`,
      r.status === 'rejected' ? el('span', null, ' Reason: ', el('em', null, r.reason || '–')) :
        ` Kept ${s.kept.length}, dropped ${s.dropped.length}, added ${s.added.length}, edited ${s.edited.length}.`,
      ' The clauses are locked until you reopen.'));
  }
  rows.push(el('div', {class: 'keys'}, 'Keys: ', el('kbd', null, 'j'), '/', el('kbd', null, 'k'), ' next/previous letter · ', el('kbd', null, '1'), '–', el('kbd', null, '9'),
    ' tick or untick a clause · ', el('kbd', null, 'a'), ' approve · ', el('kbd', null, 'r'), ' reject · ', el('kbd', null, 'o'), ' reopen · ',
    el('kbd', null, 'u'), ' undo · ', el('kbd', null, 'c'), ' copy · ', el('kbd', null, '/'), ' search'));
  bar.replaceChildren(...rows);
}
function approveNow() {
  const d = byId[st.id], r = recOf(st.id);
  if (approveBlock(d, r)) { toast(approveBlock(d, r)); return; }
  mutate(x => {
    x.status = 'approved'; x.reviewer = $('#reviewer').value.trim(); x.decided_at = new Date().toISOString(); x.reason = '';
    x.draft_hash = d.draft_hash; x.summary = summarise(d, x); x.letter_text = letterText(d, x);
    x.history.push({action: 'approved', at: x.decided_at, reviewer: x.reviewer});
  }, 'Approved for sending');
}
function rejectNow(reason) {
  reason = String(reason || '').trim();
  if (reason.length < 3) { toast('Give a short reason for rejecting'); return; }
  const d = byId[st.id];
  st.rejecting = false;
  mutate(x => {
    x.status = 'rejected'; x.reviewer = $('#reviewer').value.trim(); x.decided_at = new Date().toISOString(); x.reason = reason;
    x.draft_hash = d.draft_hash; x.summary = summarise(d, x); x.letter_text = null;
    x.history.push({action: 'rejected', at: x.decided_at, reviewer: x.reviewer, reason});
  }, 'Rejected');
}
function reopenNow() {
  const r = recOf(st.id);
  if (r.status === 'to_review') return;
  mutate(x => { x.history.push({action: 'reopened', at: new Date().toISOString(), reviewer: $('#reviewer').value.trim(), was: x.status});
    x.status = 'to_review'; x.decided_at = null; x.letter_text = null; x.summary = null; x.reason = ''; }, 'Reopened');
}
async function copyLetter() {
  const txt = letterText(byId[st.id], recOf(st.id));
  try { await navigator.clipboard.writeText(txt); toast('Letter text copied'); }
  catch (e) {
    const ta = el('textarea', {style: {position: 'fixed', left: '-9999px'}}); ta.value = txt; document.body.append(ta); ta.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch (e2) { ok = false; }
    ta.remove(); toast(ok ? 'Letter text copied' : 'Copy failed: your browser blocked the clipboard');
  }
}

/* ---------- clause panel */
function autosize(ta) { ta.style.height = 'auto'; ta.style.height = Math.min(320, ta.scrollHeight + 2) + 'px'; }
function move(id, dir) {
  const d = byId[st.id], r = recOf(st.id);
  const ticked = letterIds(d, r);
  const i = ticked.indexOf(id), j = i + dir;
  if (i < 0 || j < 0 || j >= ticked.length) return;
  mutate(x => { const a = x.order.indexOf(id), b = x.order.indexOf(ticked[j]); [x.order[a], x.order[b]] = [x.order[b], x.order[a]]; });
  flashLetterItem(id);
}
function clauseCard(d, r, c, num, locked) {
  const id = c.id, custom = !c.rule;
  const on = !!r.ticked[id];
  const pos = letterIds(d, r).indexOf(id);
  const cb = el('input', {type: 'checkbox', id: 'cb-' + id, checked: on, disabled: locked, 'data-fk': 'cb-' + id,
    onchange: e => { mutate(x => { x.ticked[id] = e.target.checked; }); if (e.target.checked) flashLetterItem(id); }});
  const edited = !custom && Object.prototype.hasOwnProperty.call(r.edits, id) && r.edits[id] !== c.text;
  const ta = el('textarea', {'aria-label': custom ? 'Wording of your own clause' : `Wording of clause: ${c.rule_name}`, readonly: locked, 'data-fk': 'ta-' + id, rows: 3});
  ta.value = clauseText(d, r, id);
  let snap = false;
  ta.addEventListener('focus', () => { snap = false; });
  ta.addEventListener('input', () => {
    const id0 = st.id;
    if (!snap) { (undo[id0] = undo[id0] || []).push(S[id0] ? JSON.stringify(S[id0]) : null); snap = true; }
    const x = recOf(id0);
    if (custom) { const cu = x.custom.find(k => k.id === id); if (cu) cu.text = ta.value; }
    else if (ta.value === c.text) delete x.edits[id]; else x.edits[id] = ta.value;
    delete x.orphans; x.updated_at = new Date().toISOString(); S[id0] = x; saveStore();
    autosize(ta); renderLetter(); renderBar(); renderQueue();
    const ed = card.querySelector('.edited'); if (ed) ed.hidden = custom || ta.value === c.text;
    const rs = card.querySelector('.reset'); if (rs) rs.disabled = locked || ta.value === c.text;
  });
  const tools = el('div', {class: 'tools'},
    custom ? el('button', {type: 'button', disabled: locked, onclick: () => mutate(x => { x.custom = x.custom.filter(k => k.id !== id); x.order = x.order.filter(k => k !== id); delete x.ticked[id]; }, 'Your clause was removed')}, 'Remove')
      : el('button', {type: 'button', class: 'reset', disabled: locked || !edited, 'data-fk': 'rs-' + id, onclick: () => mutate(x => { delete x.edits[id]; }, 'Wording reset to the suggested text')}, 'Reset to suggested wording'),
    el('button', {type: 'button', disabled: locked || pos <= 0, 'aria-label': 'Move up in the letter', title: 'Move up in the letter', 'data-fk': 'up-' + id, onclick: () => move(id, -1)}, '↑ Up'),
    el('button', {type: 'button', disabled: locked || pos < 0 || pos >= letterIds(d, r).length - 1, 'aria-label': 'Move down in the letter', title: 'Move down in the letter', 'data-fk': 'dn-' + id, onclick: () => move(id, 1)}, '↓ Down'),
    el('span', {class: 'pos'}, pos >= 0 ? `Point ${pos + 1} in the letter` : 'Not in the letter'));
  const card = el('article', {class: 'clause' + (on ? ' on' : '') + (c.status === 'near_miss' ? ' nm' : '')},
    el('div', {class: 'ch'}, cb, el('label', {for: 'cb-' + id}, num ? el('span', {class: 'muted'}, num + '. ') : null, custom ? 'Your own clause' : c.rule_name,
      custom ? null : el('span', {class: 'rid'}, c.rule)),
      custom ? null : el('span', {class: 'imp', title: 'Estimated effect on the benefit claimed'}, c.impact_gbp === null || c.impact_gbp === undefined ? el('span', {class: 'muted'}, 'no direct £ effect') : sgbp(c.impact_gbp))),
    c.status === 'near_miss' && c.shortfall ? el('div', {class: 'short'}, 'Fell short: ' + c.shortfall) : null,
    c.over_cap ? el('div', {class: 'cap'}, 'Not ticked: the letter already has five suggested clauses.') : null,
    custom || !(c.evidence || []).length ? null : el('table', {class: 'ev'}, el('tbody', null, c.evidence.map(e => el('tr', null, el('td', {class: 'l'}, e.label),
      el('td', {class: 'v'}, e.before ? `${e.before} → ${e.after}` : e.after))))),
    ta,
    custom ? null : el('div', {class: 'edited', hidden: !edited, style: {margin: '2px 0 0 25px'}}, 'Wording edited'),
    tools,
    custom ? null : el('div', {class: 'tbs'}, truthBadges(d, c)));
  requestAnimationFrame(() => autosize(ta));
  return card;
}
function renderPanel() {
  const d = byId[st.id], r = recOf(st.id), box = $('#clauses');
  const locked = r.status !== 'to_review';
  const sorted = list => list.slice().sort((a, b) => r.order.indexOf(a.id) - r.order.indexOf(b.id));
  const sug = sorted(d.clauses.filter(c => c.status === 'suggested')), near = sorted(d.clauses.filter(c => c.status === 'near_miss'));
  const own = sorted(r.custom.map(c => ({id: c.id, text: c.text})));
  let n = 0;
  const kids = [];
  if (st.truth) kids.push(truthPanel(d));
  kids.push(el('h2', {class: 'sec'}, `Suggested (${sug.length})`),
    el('p', {class: 'secnote'}, 'These met the threshold and are ticked. Untick any you disagree with.'),
    sug.length ? sug.map(c => clauseCard(d, r, c, ++n, locked)) : el('p', {class: 'muted small'}, 'No clause met its threshold. Tick a near miss below or add your own if a letter is needed.'));
  kids.push(el('h2', {class: 'sec'}, `Did not quite meet the threshold (${near.length})`),
    el('p', {class: 'secnote'}, 'Close to the threshold, or about a figure that went down. Tick any you want to ask about.'),
    near.length ? near.map(c => clauseCard(d, r, c, ++n, locked)) : el('p', {class: 'muted small'}, 'None.'));
  kids.push(el('h2', {class: 'sec'}, `Your own clauses (${own.length})`),
    own.map(c => clauseCard(d, r, c, ++n, locked)),
    el('button', {type: 'button', class: 'addbtn', disabled: locked, 'data-fk': 'add', onclick: addOwn}, '+ Add your own clause'));
  const notes = d.internal_notes || [];
  kids.push(el('section', {class: 'internal', 'aria-label': 'Internal notes, not included in the letter'},
    el('h2', null, 'Internal notes: not included in the letter'),
    el('p', {class: 'lock'}, 'Context for you only. These concern other taxpayers or are inferences, so they never go to the claimant.'),
    notes.length ? el('ul', null, notes.map(nn => el('li', null, el('strong', null, nn.rule_name), ` (${nn.rule}): `, nn.text))) : el('p', {class: 'muted small', style: {margin: 0}}, 'No internal notes for this submission.')));
  box.replaceChildren(...kids.flat());
}
function addOwn() {
  const nid = 'own-' + Date.now().toString(36);
  mutate(x => { x.custom.push({id: nid, text: ''}); x.ticked[nid] = true; x.order.push(nid); });
  const ta = $(`[data-fk="ta-${CSS.escape(nid)}"]`); if (ta) { ta.focus(); ta.scrollIntoView({block: 'nearest'}); }
}
function truthPanel(d) {
  const t = LTT[d.claim_id];
  const p = el('div', {class: 'truthpanel'}, el('h2', null, 'Organiser ground truth'));
  if (!t) { p.append('No organiser record for this claim.'); return p; }
  if (t.type) p.append(el('div', null, el('strong', null, 'Revision: '), `${t.type} · ${t.class}`, t.agent_changed != null ? ` · agent ${t.agent_changed ? 'changed' : 'unchanged'}` : ''));
  else p.append(el('div', null, el('strong', null, 'Original claim'), t.label ? ` · labelled ${t.label}` : ''));
  if (t.planted.length) p.append(el('ul', null, t.planted.map(x => el('li', null, `${plantLabel(x)}: `,
    x.source === 'revision' ? `changed${x.field !== 'text_only' ? ` ${gbp(x.before)} → ${gbp(x.after)}` : ''}, justified by text: ${x.justified ? 'yes' : 'no'}` : String(x.source || '').replace(/_/g, ' ')))));
  else if (t.freeText.length) p.append(el('ul', null, t.freeText.map(x => el('li', null, x))));
  else p.append(el('div', null, 'Nothing planted.'));
  return p;
}

/* ---------- context: figures before and after, links */
function renderContext() {
  const d = byId[st.id], box = $('#context');
  const b = d.figures.before, a = d.figures.after;
  const links = [];
  if (CRIDS.has(d.claim_id)) links.push(el('a', {href: `changereport.html#pair=${encodeURIComponent(d.claim_id)}${st.truth ? '&truth=1' : ''}`}, 'Resubmission changes for this pair'));
  if (FPIDS.has(d.claim_id)) {
    const other = d.earlier_claim_id && FPIDS.has(d.earlier_claim_id) ? `&other=${encodeURIComponent(d.earlier_claim_id)}` : '';
    [['embeddings', 'Meaning similarity'], ['hardfacts', 'Shared hard facts'], ['claimcard', 'Claim cards']].forEach(([k, lab]) =>
      links.push(el('a', {href: `${k}.html#claim=${encodeURIComponent(d.claim_id)}${other}${st.truth ? '&truth=1' : ''}`}, lab)));
  }
  const rows = [];
  const row = (k, f, show, cls) => {
    const va = a ? f(a) : null, vb = b ? f(b) : null;
    const diff = b && JSON.stringify(va) !== JSON.stringify(vb);
    rows.push(el('tr', {class: diff ? 'diff' : null}, el('td', null, k), b ? el('td', null, show(vb)) : null, el('td', {class: diff && cls ? cls(vb, va) : null}, show(va)),
      b ? el('td', null, diff && typeof va === 'number' && typeof vb === 'number' ? (show === money ? sgbp(va - vb) : `${va > vb ? '+' : '−'}${Math.abs(va - vb)}`) : '') : null));
  };
  function money(v) { return (v === null || v === undefined) ? '–' : gbp(v); }
  const updown = (x, y) => typeof x === 'number' && typeof y === 'number' ? (y > x ? 'up' : y < x ? 'down' : null) : null;
  row('Submission', f => `${f.claim_id}, version ${f.version || 1}, filed ${f.submission_date || '–'}`, v => v);
  row('Agent', f => f.agent || '–', v => v);
  row('Scheme', f => f.scheme || '–', v => v);
  rows.push(el('tr', null, el('td', null, 'R&D intensity'), b ? el('td', null, pctv(b.rd_intensity)) : null, el('td', null, pctv(a.rd_intensity)),
    b ? el('td', null, b.rd_intensity != null && a.rd_intensity != null && b.rd_intensity !== a.rd_intensity ? `${a.rd_intensity > b.rd_intensity ? '+' : '−'}${Math.abs((a.rd_intensity - b.rd_intensity) * 100).toFixed(1)} pts` : '') : null));
  row('Total relevant expenditure', f => f.total_relevant_expenditure ?? null, money, updown);
  for (const k of COSTS) row(COST_NAMES[k], f => (f.costs || {})[k] ?? 0, money, updown);
  row('Total qualifying expenditure', f => f.total_qualifying_expenditure, money, updown);
  row('Staff listed', f => f.staff_listed ?? null, v => v === null ? '–' : String(v));
  row('Salary × R&D share of staff listed', f => f.staff_implied ?? null, money, updown);
  row('Projects', f => (f.projects || []).length, v => String(v));
  row('Benefit claimed', f => f.claimed_benefit, money, updown);
  box.replaceChildren(
    el('div', {class: 'card'}, el('h2', null, b ? 'Figures before and after' : 'Figures in this submission'),
      el('p', {class: 'explain'}, b ? `Earlier submission ${b.claim_id} for the same company and period, against this one. Changed rows are in bold.`
        : 'This is the first submission for this company and period, so only single-submission checks ran.'),
      el('table', {class: 'fig'}, el('thead', null, el('tr', null, el('th', null, ''), b ? el('th', null, 'Earlier') : null, el('th', null, b ? 'This submission' : 'Value'), b ? el('th', null, 'Change') : null)),
        el('tbody', null, rows)),
      el('div', {class: 'xlinks', style: {marginTop: '8px'}}, links.length ? [el('span', {class: 'muted'}, 'Open this claim in:'), ...links]
        : el('span', {class: 'muted'}, 'This claim is not in the change report or the fingerprint explorers.'))));
}

/* ---------- import / export */
function exportDecisions() {
  const blob = new Blob([JSON.stringify({page: 'clarification-letters', format: 1, exported_at: new Date().toISOString(),
    reviewer: $('#reviewer').value.trim(), drafts_built_on: DATA.builtOn,
    decisions: Object.fromEntries(Object.entries(S).map(([id, r]) => {
      const d = byId[id]; const o = {...r};
      if (d && !o.letter_text && o.status === 'approved') o.letter_text = letterText(d, normalise(r, d));
      return [id, o];
    }))}, null, 1)], {type: 'application/json'});
  const a = el('a', {href: URL.createObjectURL(blob), download: `clarification-letter-decisions-${new Date().toISOString().slice(0, 10)}.json`});
  document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  toast(`Exported ${Object.keys(S).length} saved review${Object.keys(S).length === 1 ? '' : 's'}`);
}
function importDecisions(file) {
  const fr = new FileReader();
  fr.onload = () => {
    let o;
    try { o = JSON.parse(fr.result); } catch (e) { toast('That file is not valid JSON'); return; }
    const dec = o && typeof o === 'object' ? (o.decisions && typeof o.decisions === 'object' ? o.decisions : null) : null;
    if (!dec || Array.isArray(dec)) { toast('No decisions found in that file'); return; }
    let n = 0, skipped = 0, unknown = 0;
    for (const [id, r] of Object.entries(dec)) {
      if (!r || typeof r !== 'object') { skipped++; continue; }
      const cur = S[id];
      if (cur && (cur.updated_at || '') > (r.updated_at || '')) { skipped++; continue; }
      S[id] = r; n++;
      if (!byId[id]) unknown++;
    }
    saveStore(); renderAll();
    toast(`Imported ${n} review${n === 1 ? '' : 's'}` + (skipped ? `; kept ${skipped} newer one${skipped === 1 ? '' : 's'} already here` : '') + (unknown ? `; ${unknown} for drafts not in this build` : ''));
  };
  fr.readAsText(file);
}
$('#export').addEventListener('click', exportDecisions);
$('#import').addEventListener('click', () => $('#importfile').click());
$('#importfile').addEventListener('change', e => { if (e.target.files[0]) importDecisions(e.target.files[0]); e.target.value = ''; });

/* ---------- misc */
let toastT = null;
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { t.hidden = true; }, 2600); }
const rv = $('#reviewer');
try { rv.value = localStorage.getItem(RKEY) || ''; } catch (e) { /* storage blocked */ }
rv.addEventListener('input', () => { try { localStorage.setItem(RKEY, rv.value); } catch (e) { /* ignore */ } renderBar(); });
const tt = $('#truth-toggle');
tt.addEventListener('change', () => { st.truth = tt.checked; sync(); renderPanel(); renderContext(); });
function renderAll() {
  const fk = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.fk : null;
  renderQueue(); renderBar(); renderLetter(); renderPanel(); renderContext();
  if (fk) { const e = $(`[data-fk="${CSS.escape(fk)}"]`); if (e && !e.disabled) e.focus({preventScroll: true}); }
}
function select(id, keepScroll) {
  if (!byId[id]) return;
  if (st.id !== id) st.rejecting = false;
  st.id = id; sync(); renderAll();
  if (!keepScroll) { $('#centre-scroll').scrollTop = 0; $('#clauses').scrollTop = 0; }
}
function sync() { Hash.set({claim: st.id, truth: st.truth ? 1 : null}); }
function step(dir) {
  const ids = $$('li[role=option]', ul).map(li => li.dataset.id);
  if (!ids.length) return;
  const i = ids.indexOf(st.id);
  select(ids[Math.max(0, Math.min(ids.length - 1, i < 0 ? 0 : i + dir))]);
}
document.addEventListener('keydown', e => {
  const tag = document.activeElement ? document.activeElement.tagName : '';
  if (['INPUT', 'TEXTAREA', 'SELECT'].includes(tag) || e.ctrlKey || e.metaKey || e.altKey) return;
  const k = e.key;
  if (k === '/') { e.preventDefault(); q.focus(); }
  else if (k === 'j') step(1);
  else if (k === 'k') step(-1);
  else if (k === 'a') { e.preventDefault(); approveNow(); }
  else if (k === 'r') { const r = recOf(st.id); if (r.status === 'to_review') { e.preventDefault(); st.rejecting = true; renderBar(); $('#reject-reason').focus(); } }
  else if (k === 'o') reopenNow();
  else if (k === 'u') doUndo();
  else if (k === 'c') copyLetter();
  else if (/^[1-9]$/.test(k)) {
    const cbs = $$('#clauses .clause input[type=checkbox]');
    const cb = cbs[+k - 1];
    if (cb && !cb.disabled) { cb.checked = !cb.checked; cb.dispatchEvent(new Event('change')); cb.focus({preventScroll: true}); cb.scrollIntoView({block: 'nearest'}); }
  }
});
window.addEventListener('storage', e => { if (e.key === KEY) { S = loadStore(); renderAll(); } });
function fromHash() {
  const h = Hash.get();
  st.truth = h.truth === '1'; tt.checked = st.truth;
  st.id = h.claim && byId[h.claim] ? h.claim : (D.find(d => d.n_suggested) || D[0]).claim_id;
}
window.addEventListener('hashchange', () => { const prev = st.id; fromHash(); if (prev !== st.id) st.rejecting = false; renderAll(); });
if (D.length) { fromHash(); renderAll(); sync(); }
else { $('main').replaceChildren(el('div', {class: 'empty-state'}, 'No draft letters found. Run uv run letters/run.py and rebuild.')); }
"""


def letters_page():
    fp_ids = [c["id"] for c in load_claims()]
    return page("Clarification letters – R&D claim fingerprints", "letters", LT_BODY,
                letters_data(fp_ids), LT_JS, EXPLORER_CSS + LT_CSS)


def letters_card():
    h = headline(LT_ROOT / "results.md", {
        "rate": r"^\| Letter rate: submissions with at least one suggested clause \| ([^|]+?) \|",
        "prec": r"^\| Clause precision: [^|]+\| ([^|]+?) \|",
        "cov": r"^\| Coverage: aggressive revisions with a suggested clause on an unjustified planted change \| ([^|]+?) \|",
        "legit": r"^\| Legitimate revisions \(all changes justified by the text\) that get any suggested clause \| ([^|]+?) \|",
        "ctrl": r"produce \*\*(\d+) figure clauses\*\*",
        "subs": r"Submissions: \*\*(\d+)\*\*. Drafts written: \*\*(\d+)\*\*"})
    g = lambda k, i=0: (h.get(k) or ["n/a"] * (i + 1))[i]  # noqa: E731
    facts = [("Submissions that get a letter", g("rate")), ("Suggested clauses on a planted change", g("prec")),
             ("Aggressive revisions asked about", g("cov")), ("Legitimate revisions that still get a letter", g("legit"))]
    dl = "".join(f"<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>" for k, v in facts)
    return ('<article class="syscard"><h2>Clarification letters</h2><p class="what">Cheap fixed checks on every submission draft a '
            'letter asking the claimant to clarify figures. A reviewer unticks, adds and edits clauses, then approves or rejects.</p>'
            f'<dl>{dl}</dl><p class="note">No model calls: arithmetic on the AIF figures and shared wording only. '
            f'{html.escape(g("subs", 1))} drafts from {html.escape(g("subs", 0))} submissions; same-facts rewording controls raise '
            f'{html.escape(g("ctrl"))} figure questions.</p>'
            '<a class="go" href="letters.html">Review the draft letters &rarr;</a></article>')


# =====================================================================================================
# INDEX: overview, headline numbers, comparison table
# =====================================================================================================

def _shingles(text, k=3):
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def baseline_scores(claims):
    sh = [_shingles(" ".join(str(p.get(c, "")) for p in c_["projects"] for c in TEXT_FIELDS)) for c_ in claims]
    n = len(claims)
    flat = []
    for i in range(n):
        for j in range(i + 1, n):
            flat.append(len(sh[i] & sh[j]) / max(1, len(sh[i] | sh[j])))
    return flat


def evaluate(flat, ids, truth):
    n = len(ids)
    pos = {c: i for i, c in enumerate(ids)}
    S = np.zeros((n, n))
    iu = np.triu_indices(n, 1)
    S[iu] = flat
    S = S + S.T
    np.fill_diagonal(S, -np.inf)
    pairs = [(r, o) for r, o, _ in truth["pairs"]]
    ranks = {}
    for r, o in pairs:
        i, j = pos[r], pos[o]
        others = np.delete(S[i], [i, j])
        ranks[r] = 1 + int((others >= S[i, j]).sum())
    rk = np.array(list(ranks.values()))
    holt = {frozenset(p) for p in combinations(truth["holt"], 2)}
    true = {frozenset(p) for p in pairs}
    tv, nv = [], []
    for a, b in combinations(range(n), 2):
        key = frozenset((ids[a], ids[b]))
        if key in holt:
            continue
        (tv if key in true else nv).append(S[a, b])
    tv, nv = np.array(tv), np.array(nv)
    # AUC with ties as half
    allv = np.concatenate([tv, nv])
    order = allv.argsort(kind="mergesort")
    ranks_all = np.empty(len(allv))
    sv = allv[order]
    i = 0
    while i < len(sv):
        j = i
        while j < len(sv) and sv[j] == sv[i]:
            j += 1
        ranks_all[order[i:j]] = (i + j + 1) / 2
        i = j
    auc = (ranks_all[:len(tv)].sum() - len(tv) * (len(tv) + 1) / 2) / (len(tv) * len(nv))
    holt_r1 = 0
    for h in truth["holt"]:
        i = pos[h]
        best = max((x for x in range(n) if x != i), key=lambda x: S[i, x])
        holt_r1 += ids[best] in truth["holt"]
    return {"r1": float((rk <= 1).mean()), "mrr": float((1 / rk).mean()), "auc": float(auc),
            "below": int((tv < nv.max()).sum()), "n_true": len(tv), "n059": ranks.get("N059"),
            "holt": f"{holt_r1}/{len(truth['holt'])}"}


def headline(path, patterns):
    """Pull a few headline lines/numbers out of a results.md (tolerant: returns what it finds)."""
    if not path.exists():
        return {}
    t = path.read_text(encoding="utf-8")
    out = {}
    for k, pat in patterns.items():
        m = re.search(pat, t, re.M)
        if m:
            out[k] = m.groups()
    return out


INDEX_CSS = r"""
.wrap{max-width:1180px;margin:0 auto;padding:22px 20px 40px;display:flex;flex-direction:column;gap:18px;width:100%}
.lede{max-width:90ch;color:var(--muted);margin:4px 0 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.syscard{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:14px 16px;display:flex;flex-direction:column;gap:8px;box-shadow:var(--shadow)}
.syscard h2{font-size:15px}
.syscard .what{margin:0}
.syscard dl{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin:0;font-size:12px}
.syscard dt{color:var(--muted)}
.syscard dd{margin:0;font-variant-numeric:tabular-nums;font-weight:600}
.syscard .note{font-size:12px;color:var(--muted);margin:0}
.syscard .go{margin-top:auto;font-weight:600}
table.cmp{border-collapse:collapse;width:100%;background:var(--panel);border:1px solid var(--border);border-radius:6px;font-variant-numeric:tabular-nums}
table.cmp th,table.cmp td{padding:6px 10px;border-bottom:1px solid var(--border2);text-align:right}
table.cmp th:first-child,table.cmp td:first-child{text-align:left}
table.cmp thead th{font-size:12px;font-weight:600;vertical-align:bottom;background:var(--panel2)}
table.cmp tr.base td{color:var(--muted)}
.gloss{font-size:12px;color:var(--muted);max-width:110ch}
.gloss dt{font-weight:600;color:var(--text);display:inline}
.gloss dd{display:inline;margin:0}
.gloss div{margin:3px 0}
"""


def index_page(claims, truth, scores, extra_cards=()):
    ids = [c["id"] for c in claims]
    base = baseline_scores(claims)
    rows = [("Shared wording (baseline)", "Overlap of three-word phrases in the raw text", base, None),
            ("Meaning similarity", "Embeddings, whole claim", scores["embeddings"], "embeddings.html"),
            ("Shared hard facts", "Claim figures and text facts (no identity)", scores["hf_content"], "hardfacts.html"),
            ("Shared hard facts", "Facts in the project text only", scores["hf_narrative"], "hardfacts.html#score=narrative"),
            ("Claim cards", "Word overlap of card items", scores["claimcard"], "claimcard.html")]
    ev = [(a, b, evaluate(s, ids, truth), link) for a, b, s, link in rows]
    emb = headline(FP / "embeddings" / "results.md", {
        "best": r"\*\*Best variant \(used for scores.csv\): `([^`]+)`",
        "row": r"^\| `whole/pc1` \*\*\(best\)\*\* \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|.*?\| (\d+)/50 \|",
        "top": r"Highest unrelated-pair score anywhere: ([\d.]+); true pairs scoring below it: (\d+)/50"})
    hf = headline(FP / "hardfacts" / "results.md", {
        "content": r"^\| content only \(scores.csv\) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|",
        "narr": r"^\| narrative facts only \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|",
        "ident": r"company_number (\d+/50), utr (\d+/50)"})
    cc = headline(FP / "claimcard" / "results.md", {
        "best": r"\*\*Best method \(used for scores.csv\): `([^`]+)`",
        "row": r"^\| b1_soft_token \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|",
        "stress": r"^\| b1_soft_token \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| [\d ]+\|$",
        "calls": r"\*\*Total: about (\d+) chat calls"})
    g = lambda d, k, i, default="n/a": (d.get(k) or [default] * (i + 1))[i]  # noqa: E731

    def pc(v):
        try:
            return f"{float(v) * 100:.0f}%"
        except ValueError:
            return v

    def card(title, what, facts, note, link):
        dl = "".join(f"<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>" for k, v in facts)
        return (f'<article class="syscard"><h2>{html.escape(title)}</h2><p class="what">{html.escape(what)}</p>'
                f'<dl>{dl}</dl><p class="note">{html.escape(note)}</p><a class="go" href="{link}">Open the explorer &rarr;</a></article>')

    cards = [
        card("Meaning similarity", "Turns each AIF answer into a numeric summary of its meaning with an embedding model and "
             "compares claims by how close those summaries are, so reworded text still matches.",
             [("Original found first", f"{pc(g(emb, 'row', 0))} of resubmissions"), ("Ranking quality (MRR)", g(emb, "row", 2)),
              ("Separation (ROC-AUC)", g(emb, "row", 3)),
              ("True pairs below the top unrelated pair", f"{g(emb, 'top', 1)} of 50")],
             "Ranks every original first, but same-topic claims from different companies score above several true pairs.",
             "embeddings.html"),
        card("Shared hard facts", "Pulls checkable facts out of each claim with fixed rules (measurements, dates, codes, "
             "names, cost and staff figures) and scores pairs by the rare facts they share.",
             [("Original found first (all facts)", f"{pc(g(hf, 'content', 0))} of resubmissions"),
              ("Original found first (text facts only)", pc(g(hf, "narr", 0))),
              ("Separation, text facts only (ROC-AUC)", g(hf, "narr", 3)),
              ("Identity copied into resubmission", f"company no. {g(hf, 'ident', 0)}")],
             "No model and fully explainable; the claim figures make resubmissions easy, the text-only score is the real test.",
             "hardfacts.html"),
        card("Claim cards", "Has a language model condense each project into a fixed card of short technical items, "
             "then compares cards slot by slot on shared words.",
             [("Original found first", f"{pc(g(cc, 'row', 0))} of resubmissions"), ("Ranking quality (MRR)", g(cc, "row", 2)),
              ("Separation (ROC-AUC)", g(cc, "row", 3)),
              ("Heavily reworded pairs found first", pc(g(cc, "row", 4)))],
             f"Widest margin for the weakest true pair; cards vary run to run, so they are compared loosely. "
             f"About {g(cc, 'calls', 0)} model calls in total.", "claimcard.html"),
    ]
    trs = []
    for a, b, e, link in ev:
        name = f'<a href="{link}">{html.escape(a)}</a>' if link else html.escape(a)
        trs.append(f'<tr class="{"base" if not link else ""}"><td>{name}<div class="small muted">{html.escape(b)}</div></td>'
                   f'<td>{e["r1"] * 100:.0f}%</td><td>{e["mrr"]:.3f}</td><td>{e["auc"]:.4f}</td>'
                   f'<td>{e["below"]} / {e["n_true"]}</td><td>{e["n059"]}</td><td>{e["holt"]}</td></tr>')
    body = f"""
<div class="scroll" style="flex:1;overflow:auto"><div class="wrap">
<div><h1>Which claims are the same R&amp;D project?</h1>
<p class="lede">Three prototype “fingerprints” for spotting when two Additional Information Form (AIF) submissions describe
the same project, for example a resubmission of an earlier claim reworded by a new agent. The test set has {len(claims)} claims:
{len(truth['pairs'])} resubmissions of an earlier claim, and one project claimed by three connected companies (C08, C09, C10).
Each explorer shows a claim's closest matches and, for any pair, <em>why</em> the method thinks they match.</p></div>
<section class="cards">{''.join(cards)}{''.join(extra_cards)}</section>
<section>
<h2 style="margin-bottom:6px">How the methods compare</h2>
<table class="cmp">
<thead><tr><th>Method</th><th>Original found first</th><th>Ranking quality (MRR)</th><th>Separation (ROC-AUC)</th>
<th>True pairs scoring below the highest unrelated pair</th><th>Rank of N009 for N059 (hardest rewrite)</th><th>Holt claims finding a sibling first</th></tr></thead>
<tbody>{''.join(trs)}</tbody></table>
<dl class="gloss">
<div><dt>Original found first:</dt> <dd>share of the {len(truth['pairs'])} resubmissions whose top-scoring other claim is their true original.</dd></div>
<div><dt>Ranking quality (MRR):</dt> <dd>average of 1 ÷ rank of the true original (1.000 = always first).</dd></div>
<div><dt>Separation (ROC-AUC):</dt> <dd>chance that a random true pair scores above a random unrelated pair (1 = perfect).</dd></div>
<div><dt>True pairs below the highest unrelated pair:</dt> <dd>how many true pairs no single cut-off can catch without also flagging an unrelated pair. Ranking works for every method; picking one cut-off is the hard part.</dd></div>
<div><dt>Note:</dt> <dd>computed here from each method's scores file with the same rules (ties count against the method), so small differences from the prototypes' own write-ups are possible. Ground truth is the organiser's; the tools never saw it.</dd></div>
</dl>
</section>
</div></div>"""
    return page("R&D claim fingerprints – overview", "index", body, {}, "", INDEX_CSS)


# =====================================================================================================
# main
# =====================================================================================================

def main():
    DIST.mkdir(parents=True, exist_ok=True)
    if CR_DIR.exists() and any(CR_DIR.glob("*.json")):
        BUILT_PAGES.add("changereport")  # decided up front so every page's nav links to it
    else:
        warn("changereport/reports not found: skipping changereport.html")
    if LT_DIR.exists() and any(LT_DIR.glob("*.json")):
        BUILT_PAGES.add("letters")
    else:
        warn("letters/drafts not found (run uv run letters/run.py): skipping letters.html")
    claims = load_claims()
    ids = [c["id"] for c in claims]
    if len(ids) != 111:
        warn(f"expected 111 claims, found {len(ids)}")
    truth = load_truth(ids)
    print(f"{len(claims)} claims, {len(truth['pairs'])} resubmission pairs, Holt cluster {truth['holt']}")
    scores = {
        "embeddings": read_scores(FP / "embeddings" / "scores.csv", ids),
        "hf_content": read_scores(FP / "hardfacts" / "scores.csv", ids),
        "hf_all": read_scores(FP / "hardfacts" / "scores_all.csv", ids),
        "hf_narrative": read_scores(FP / "hardfacts" / "scores_narrative.csv", ids),
        "claimcard": read_scores(FP / "claimcard" / "scores.csv", ids),
    }
    common = {"claims": claims, "truth": truth, "aifFields": AIF_FIELDS}
    pages = {}
    pages["embeddings.html"] = explorer_page("embeddings", "Meaning similarity", {**common,
        "system": {"key": "embeddings", "title": "Meaning similarity (embeddings)",
                   "blurb": "Each AIF answer is turned into a numeric summary of its meaning; claims whose answers mean the same thing score high even when reworded.",
                   "scoreName": "similarity (0–1)",
                   "scoreHelp": "Whole-claim similarity of meaning, from an embedding model (text-embedding-3-small), after removing the part all claims share. 0.5 is roughly unrelated; most true resubmissions score above 0.75, but so do some unrelated claims on the same topic.",
                   "variants": [{"key": "main", "label": "Whole claim", "help": ""}]},
        "scores": {"main": scores["embeddings"]}, "emb": embeddings_data(claims)}, EMB_JS)
    pages["hardfacts.html"] = explorer_page("hardfacts", "Shared hard facts", {**common,
        "system": {"key": "hardfacts", "title": "Shared hard facts",
                   "blurb": "Fixed rules pull out measurements, dates, codes, names, cost and staff figures; pairs score by the rare facts they share.",
                   "scoreName": "share of weighted facts in common (0–1)",
                   "scoreHelp": "The share of the two claims' rarity-weighted facts that they have in common. The score picker chooses which facts count: claim figures plus text facts (default), everything including identity (company number, UTR, name), or only facts in the project text.",
                   "variants": [{"key": "content", "label": "Claim figures + text facts", "help": "No identity, no agent (scores.csv)"},
                                {"key": "all", "label": "Everything, incl. identity", "help": "scores_all.csv"},
                                {"key": "narrative", "label": "Facts in the project text only", "help": "scores_narrative.csv"}]},
        "scores": {"content": scores["hf_content"], "all": scores["hf_all"], "narrative": scores["hf_narrative"]},
        "hf": hardfacts_data(claims)}, HF_JS)
    pages["claimcard.html"] = explorer_page("claimcard", "Claim cards", {**common,
        "system": {"key": "claimcard", "title": "Claim cards",
                   "blurb": "A language model condensed each project into a fixed card of short technical items; cards are compared slot by slot on shared words.",
                   "scoreName": "card overlap (0–1)",
                   "scoreHelp": "How much the best-matching pair of project cards overlap, averaged over the card's slots. Unrelated claims usually score below 0.2; same-topic claims from different companies reach about 0.3.",
                   "variants": [{"key": "main", "label": "Best project pair", "help": ""}]},
        "scores": {"main": scores["claimcard"]}, "cc": claimcard_data(claims)}, CC_JS)
    extra = []
    if "changereport" in BUILT_PAGES:
        pages["changereport.html"] = changereport_page()
        extra.append(changereport_card())
    if "letters" in BUILT_PAGES:
        pages["letters.html"] = letters_page()
        extra.append(letters_card())
    pages["index.html"] = index_page(claims, truth, scores, extra)
    for name, content in pages.items():
        (DIST / name).write_text(content, encoding="utf-8")
        print(f"wrote ui/dist/{name}  {len(content.encode()) / 1e6:.2f} MB")
    if (DIST / "changereport.html").exists():
        print("changereport.html present: linked in the nav")


if __name__ == "__main__":
    main()
