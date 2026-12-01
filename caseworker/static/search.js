/* Worklist search and filters: everything runs in the browser from data/search_index.json (written by kg/export.py).
   Facets with counts, a search box with field operators and a concept sense picker (MiniSearch for the words),
   "like this" lists, saved views and case status in localStorage, CSV, and the SPARQL that defines each list.
   The state lives in the URL query string, so any view can be bookmarked or sent. */
var Worklist = (function () {
  'use strict';
  var IDX, R = [], BY = {}, MS = null, MS_FULL = false, TEXT = null, TEXT_P = null, TEXT_URL = '', PIECES = {}, TITLE2PID = {}, DOCS = {}, ST, F = [], SEM = null, LAST = [];
  var API = { embed: false };
  var PER_PAGE = 50;
  var DEFAULT_COLS = ['company', 'scheme', 'qe', 'benefit', 'score', 'reasons'];
  var COLS = {
    company: { label: 'Company and period' }, scheme: { label: 'Scheme' },
    qe: { label: 'Qualifying expenditure', num: true, sort: 'qe' }, benefit: { label: 'Relief claimed', num: true, sort: 'benefit' },
    vq: { label: 'Value in question', num: true, sort: 'vq' }, score: { label: 'Score', num: true, sort: 'score' },
    reasons: { label: 'Main reasons' }, agent: { label: 'Agent', sort: 'agent' }, period: { label: 'Period end', sort: 'end' },
    sic: { label: 'SIC code and fit', sort: 'fit' }, status: { label: 'My status' }
  };
  var SORTS = [['score', 'Score (highest first)'], ['qe', 'Qualifying expenditure'], ['benefit', 'Relief claimed'], ['vq', 'Value in question'],
    ['end', 'Period end (latest first)'], ['fit', 'SIC fit (poorest first)'], ['company', 'Company (A to Z)'], ['agent', 'Agent (A to Z)'], ['cid', 'Return id']];
  var STATUS = { none: 'Not started', progress: 'In progress', closed: 'Closed' };
  var SEVL = { 3: 'High', 2: 'Medium', 1: 'Note', 0: 'None' };
  var ARR = ['ch', 'rule', 'scheme', 'pop', 'size', 'sec', 'sic', 'fit', 'area', 'agent', 'ver', 'status', 'cols'];
  var ONE = ['q', 'chm', 'sev', 'areamin', 'pe_from', 'pe_to', 'qe_min', 'qe_max', 'ben_min', 'ben_max', 'vq_min', 'vq_max',
    'eris_min', 'eris_max', 'conn', 'pack', 'sort', 'group', 'page', 'all', 'like', 'sem'];
  var PFX = 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nPREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n';

  // ------------------------------------------------------------------ small helpers
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function money(v) { if (v == null || v === '') return '–'; v = +v; return (v < 0 ? '-£' : '£') + Math.abs(Math.round(v)).toLocaleString('en-GB'); }
  function short(v) { v = +v; return v >= 1e6 ? '£' + (v / 1e6).toFixed(v % 1e6 ? 1 : 0) + 'm' : v >= 1e3 ? '£' + Math.round(v / 1e3) + 'k' : '£' + v; }
  var MONTHS = 'January February March April May June July August September October November December'.split(' ');
  function ukdate(d) { if (!d) return '–'; var p = String(d).slice(0, 10).split('-'); return +p[2] + ' ' + MONTHS[+p[1] - 1] + ' ' + p[0]; }
  function num(s) {   // "500k", "1.5m", "£1,000,000" -> number
    if (s == null || s === '') return null;
    var m = String(s).trim().toLowerCase().replace(/[£,\s]/g, '').match(/^(-?\d*\.?\d+)([km%]?)$/);
    if (!m) return null;
    return +m[1] * ({ k: 1e3, m: 1e6, '%': 0.01 }[m[2]] || 1);
  }
  function sq(s) { return '"' + String(s).replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"'; }
  function wordKey(w) { w = w.toLowerCase().replace(/-/g, ' ').trim(); return w.length > 4 && /s$/.test(w) && !/ss$/.test(w) ? w.slice(0, -1) : w; }
  function debounce(fn, ms) { var t; return function () { clearTimeout(t); t = setTimeout(fn, ms); }; }
  function store(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { /* private mode */ } }
  function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function statusOf(cid) { return load('rdcase-status-' + cid) || 'none'; }

  // ------------------------------------------------------------------ state <-> URL
  function blank() { var s = {}; ARR.forEach(function (k) { s[k] = []; }); ONE.forEach(function (k) { s[k] = ''; }); return s; }
  function parseQS(qs) {
    var p = new URLSearchParams(qs), s = blank();
    ARR.forEach(function (k) { var v = p.get(k); s[k] = v ? v.split(',').filter(Boolean) : []; });
    ONE.forEach(function (k) { s[k] = p.get(k) || ''; });
    if (p.get('challenge') && !s.ch.length) s.ch = [p.get('challenge')];   // older links
    return s;
  }
  function toQS(s, opts) {
    var p = new URLSearchParams();
    ONE.concat(ARR).forEach(function (k) {
      if (opts && opts.noPage && (k === 'page' || k === 'all')) return;
      var v = s[k];
      if (Array.isArray(v)) { if (v.length && !(k === 'cols' && v.join() === DEFAULT_COLS.join())) p.set(k, v.join(',')); }
      else if (v !== '' && v != null && !(k === 'page' && +v <= 1)) p.set(k, v);
    });
    return p.toString().replace(/%2C/g, ',');
  }
  function sync() { var q = toQS(ST); history.replaceState(null, '', location.pathname + (q ? '?' + q : '')); }

  // ------------------------------------------------------------------ the index
  function prepare(idx) {
    IDX = idx; R = idx.returns;
    R.forEach(function (r) { BY[r.cid] = r; });
    Object.keys(idx.concepts).forEach(function (pid) { TITLE2PID[idx.concepts[pid][0].toLowerCase()] = pid; DOCS[pid] = 0; });
    R.forEach(function (r) { r.concepts.forEach(function (p) { DOCS[p] = (DOCS[p] || 0) + 1; }); });
    R.forEach(function (r) {
      r._areas = {};
      (idx.labels.areas || []).forEach(function (a, i) { r._areas[a] = r.areas[i] || 0; });
      r.projects.forEach(function (p) { p.fields = p.fields || {}; });
      allText(r);
    });
  }
  function allText(r) {   // what quoted phrases and -words look in
    var t = [r.cid, r.company, r.agent || '', r.trade || ''];
    r.projects.forEach(function (p) { t.push(p.name); Object.keys(p.fields).forEach(function (k) { t.push(p.fields[k]); }); });
    r.findings.forEach(function (f) { t.push(f.message); });
    r._all = t.join('\n').toLowerCase();
  }
  // the projects' text is most of the bytes: fetched on the first word search (at once on wide screens)
  function loadText() {
    if (TEXT_P) return TEXT_P;
    function got(t) {
      TEXT = t;
      R.forEach(function (r) {
        (t.returns[r.cid] || []).forEach(function (x) { var p = r.projects.filter(function (q) { return q.index === x.index; })[0]; if (p) p.fields = x.fields; });
        allText(r); delete PIECES[r.cid];
      });
      MS = null;
    }
    TEXT_P = fetch(TEXT_URL).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(function () {
      return window.SEARCH_TEXT || new Promise(function (ok) {
        var s = document.createElement('script'); s.src = TEXT_URL.replace(/\.json$/, '.js');
        s.onload = function () { ok(window.SEARCH_TEXT); }; s.onerror = function () { ok({ returns: {} }); };
        document.head.appendChild(s);
      });
    }).then(function (t) { got(t); if (CUR && (CUR.hits || CUR.parsed.phrases.length || CUR.parsed.neg.length)) update(); });
    return TEXT_P;
  }
  function ms() {   // full-text index, built on first use; rebuilt once the projects' text has arrived
    if (MS && MS_FULL === !!TEXT) return MS;
    MS_FULL = !!TEXT;
    MS = new MiniSearch({
      idField: 'cid', fields: ['cid', 'company', 'agent', 'projects', 'findings', 'text', 'trade'],
      searchOptions: { boost: { cid: 5, company: 3, agent: 2, projects: 2, findings: 1.5 }, combineWith: 'AND',
        prefix: function (t) { return t.length >= 3; }, fuzzy: function (t) { return t.length >= 6 ? 0.15 : false; } }
    });
    MS.addAll(R.map(function (r) {
      var text = [];
      r.projects.forEach(function (p) { Object.keys(p.fields).forEach(function (k) { text.push(p.fields[k]); }); });
      return { cid: r.cid, company: r.company, agent: r.agent || '', projects: r.projects.map(function (p) { return p.name; }).join(' · '),
        findings: r.findings.map(function (f) { return f.message; }).join(' · '), text: text.join('\n'), trade: r.trade || '' };
    }));
    return MS;
  }
  function pieces(r) {   // the passages a snippet can come from, each with a link to the place on the case page
    if (PIECES[r.cid]) return PIECES[r.cid];
    var out = [], base = 'case/' + r.cid + '.html';
    r.findings.forEach(function (f) { out.push({ label: 'Finding (' + f.rule + ')', text: f.message, href: base + '#' + f.anchor }); });
    r.projects.forEach(function (p) {
      out.push({ label: 'Project name', text: p.name, q: true, href: base });
      Object.keys(IDX.labels.fields).forEach(function (k) {
        if (p.fields[k]) out.push({ label: p.name + ': ' + IDX.labels.fields[k], text: p.fields[k], q: true, href: base });
      });
    });
    if (r.trade) out.push({ label: "Company's description of its trade", text: r.trade, q: true, href: base });
    PIECES[r.cid] = out;
    return out;
  }
  function snippets(r, terms, max) {
    terms = terms.filter(Boolean).sort(function (a, b) { return b.length - a.length; });
    if (!terms.length) return [];
    var re = new RegExp('(^|[^a-z0-9])(' + terms.map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'i');
    var out = [], wre = terms.map(function (t) { return new RegExp('(^|[^a-z0-9])' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'i'); });
    // passages with more of the search terms first
    var ps = pieces(r).map(function (p, i) { return { p: p, i: i, n: wre.filter(function (x) { return x.test(p.text); }).length }; })
      .filter(function (x) { return x.n; }).sort(function (a, b) { return b.n - a.n || a.i - b.i; }).map(function (x) { return x.p; });
    ps.some(function (p) {
      var m = re.exec(p.text);
      if (!m) return false;
      var at = m.index + m[1].length, a = Math.max(0, at - 70), b = Math.min(p.text.length, at + m[2].length + 110);
      if (a > 0) { var sp = p.text.indexOf(' ', a); if (sp > 0 && sp < at) a = sp + 1; }
      if (b < p.text.length) { var sp2 = p.text.lastIndexOf(' ', b); if (sp2 > at + m[2].length) b = sp2; }
      var win = p.text.slice(a, b);
      var hi = esc(win).replace(new RegExp('(^|[^a-z0-9])(' + terms.map(function (t) { return esc(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'ig'), '$1<mark>$2</mark>');
      out.push({ label: p.label, html: (a > 0 ? '…' : '') + hi + (b < p.text.length ? '…' : ''), href: p.q ? p.href + '#q=' + encodeURIComponent(win) : p.href });
      return out.length >= max;
    });
    return out;
  }

  // ------------------------------------------------------------------ search box: words, phrases, -words, field:value
  var OPS = {
    cid: 'Return id', id: 'Return id', company: 'Company name contains', agent: 'Agent name contains', rule: 'Risk rule fired',
    challenge: 'Challenge', sev: 'Highest severity', sic: 'SIC code', fit: 'Fit with the registered activity', area: 'Technology area',
    concept: 'Mentions a concept', fy: 'Accounting period ends in', qe: 'Qualifying expenditure', relief: 'Relief claimed',
    benefit: 'Relief claimed', vq: 'Value in question', score: 'Score', has: 'has:pack', is: 'is:amended, is:amendment, is:original, is:linked',
    status: 'My status', group: 'In the same linked group as'
  };
  function parse(q) {
    var out = { words: [], phrases: [], neg: [], ops: [], raw: q || '' }, re = /(-?)(?:([a-z]+):)?("([^"]*)"?|[^\s"]+)/gi, m;
    while ((m = re.exec(q || ''))) {
      var neg = !!m[1], field = (m[2] || '').toLowerCase(), quoted = m[4] != null, val = quoted ? m[4] : m[3];
      if (!val && !field) continue;
      if (field && OPS[field]) { out.ops.push({ field: field, value: val, neg: neg, text: m[0], quoted: quoted }); continue; }
      if (field) val = m[2] + ':' + val;   // not an operator: keep the word
      if (quoted) (neg ? out.neg : out.phrases).push(val.toLowerCase());
      else if (neg) out.neg.push(val.toLowerCase());
      else out.words.push(val);
    }
    return out;
  }
  function cmp(val) {   // ">500k", "<=10", "1m..5m", "2022" -> {min, max, minEx, maxEx}
    var m = String(val).match(/^(>=|<=|>|<|=)?(.+)$/), a;
    if (/\.\./.test(val)) { a = val.split('..'); return { min: num(a[0]), max: num(a[1]) }; }
    var n = num(m[2]);
    if (n == null) return null;
    return { '>': { min: n, minEx: true }, '>=': { min: n }, '<': { max: n, maxEx: true }, '<=': { max: n } }[m[1]] || { min: n, max: n };
  }
  function inRange(v, c) {
    if (v == null) return false;
    return (c.min == null || (c.minEx ? v > c.min : v >= c.min)) && (c.max == null || (c.maxEx ? v < c.max : v <= c.max));
  }
  function rangeSparql(path, c) {
    var f = [];
    if (c.min != null) f.push('?v ' + (c.minEx ? '>' : '>=') + ' ' + c.min);
    if (c.max != null) f.push('?v ' + (c.maxEx ? '<' : '<=') + ' ' + c.max);
    return 'EXISTS { ?c ' + path + ' ?v . FILTER(' + f.join(' && ') + ') }';
  }
  // a concept value -> {pids, ambiguous, word}
  function senseOf(val, quoted) {   // a quoted article title is one sense; a bare word may have several
    var v = String(val).trim(), lv = v.toLowerCase();
    if (/^\d+$/.test(v)) return { pids: IDX.concepts[v] ? [v] : [], word: v };
    if (quoted && TITLE2PID[lv]) return { pids: [TITLE2PID[lv]], word: v, exact: true };
    var s = IDX.senses[wordKey(v)];
    if (s) return { pids: s.slice(), ambiguous: s.length > 1, word: v };
    if (TITLE2PID[lv]) return { pids: [TITLE2PID[lv]], word: v, exact: true };
    var hits = Object.keys(IDX.concepts).filter(function (p) {
      var t = IDX.concepts[p][0].toLowerCase();
      return t.indexOf(lv) === 0 || t.indexOf(' ' + lv) >= 0 || t.indexOf('(' + lv) >= 0;
    }).sort(function (a, b) { return DOCS[b] - DOCS[a]; }).slice(0, 8);
    return { pids: hits, ambiguous: hits.length > 1, word: v };
  }
  function ctitle(pid) { return (IDX.concepts[pid] || ['?'])[0]; }
  function areaName(v) {
    var lv = v.toLowerCase();
    return (IDX.labels.areas || []).filter(function (a) { return a.toLowerCase().indexOf(lv) >= 0; })[0];
  }
  // each operator -> {test(r), sparql (or null: browser only), label}
  function opFilter(o) {
    var v = o.value, lv = String(v).toLowerCase(), c, t, s, x;
    switch (o.field) {
      case 'cid': case 'id':
        return { test: function (r) { return r.cid.toLowerCase() === lv; }, sparql: '?cid = ' + sq(BY[v.toUpperCase()] ? v.toUpperCase() : v) };
      case 'company':
        return { test: function (r) { return r.company.toLowerCase().indexOf(lv) >= 0; }, sparql: 'EXISTS { ?c rdt:claimant/rdfs:label ?v . FILTER(CONTAINS(LCASE(?v), ' + sq(lv) + ')) }' };
      case 'agent':
        return { test: function (r) { return (r.agent || '').toLowerCase().indexOf(lv) >= 0; }, sparql: 'EXISTS { ?c rdt:preparedBy/rdfs:label ?v . FILTER(CONTAINS(LCASE(?v), ' + sq(lv) + ')) }' };
      case 'rule':
        t = v.toUpperCase().split(',').filter(Boolean);
        return { test: function (r) { return t.some(function (x) { return r.rules.indexOf(x) >= 0; }); },
          sparql: 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:ruleId ?v . FILTER(?v IN (' + t.map(sq).join(', ') + ')) }' };
      case 'challenge':
        t = Object.keys(IDX.labels.challenges).filter(function (k) { return k.toLowerCase() === lv || IDX.labels.challenges[k].toLowerCase().indexOf(lv) >= 0; });
        return { test: function (r) { return t.some(function (x) { return r.challenges.indexOf(x) >= 0; }); },
          sparql: t.length ? 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:addresses ?v . VALUES ?v { ' + t.map(function (k) { return 'rdt:' + k; }).join(' ') + ' } }' : 'false' };
      case 'sev':
        x = { high: 3, medium: 2, note: 1, none: 0 }[lv]; if (x == null) x = +v || 0;
        return { test: function (r) { return x === 0 ? r.max_severity === 0 : r.max_severity >= x; }, sparql: sevSparql(String(x)) };
      case 'sic':
        s = v.replace(/\*$/, '');
        return { test: function (r) { return !!r.sic && (/\*$/.test(v) ? r.sic.indexOf(s) === 0 : r.sic === s); },
          sparql: 'EXISTS { ?c rdt:claimant/rdt:sicCode ?v . FILTER(' + (/\*$/.test(v) ? 'STRSTARTS(?v, ' + sq(s) + ')' : '?v = ' + sq(s)) + ') }' };
      case 'fit':
        return { test: function (r) { return r.fit === lv; }, sparql: fitSparql(lv) };
      case 'area':
        t = areaName(v); x = (num(ST.areamin) || 25) / 100;
        return { test: function (r) { return !!t && r._areas[t] >= x; }, sparql: null, note: 'area ' + (t || v) + ' at least ' + Math.round(x * 100) + '%' };
      case 'concept':
        s = senseOf(v, o.quoted);
        return { test: function (r) { return s.pids.some(function (p) { return r.concepts.indexOf(p) >= 0; }); }, sense: s,
          sparql: s.pids.length ? 'EXISTS { ?c rdt:hasProject/rdt:hasStatement/rdt:mentions ?k . ?k rdt:wikipediaPageId ?v . FILTER(?v IN (' + s.pids.join(', ') + ')) }' : 'false' };
      case 'fy':
        c = cmp(v);
        return { test: function (r) { return !!c && inRange(r.fy, c); }, sparql: c ? 'EXISTS { ?c rdt:periodEnd ?e . BIND(YEAR(?e) AS ?v) FILTER(' + rangeExpr(c) + ') }' : 'false' };
      case 'qe': case 'relief': case 'benefit': case 'vq': case 'score':
        c = cmp(v);
        x = { qe: 'qe', relief: 'benefit', benefit: 'benefit', vq: 'value_in_question', score: 'score' }[o.field];
        return { test: function (r) { return !!c && inRange(r[x], c); }, needs: o.field === 'vq' ? 'vq' : o.field === 'score' ? 'score' : null,
          sparql: !c ? 'false' : o.field === 'qe' ? rangeSparql('rdt:totalQualifyingExpenditure', c) : x === 'benefit' ? rangeSparql('rdt:claimedBenefit', c)
            : o.field === 'vq' ? 'BOUND(?vq) && ' + rangeExpr(c, '?vq') : rangeExpr(c, 'COALESCE(?score, 0)') };
      case 'has':
        return { test: function (r) { return lv === 'pack' ? r.pack : false; }, sparql: lv === 'pack' ? PACK : 'false' };
      case 'is':
        if (lv === 'linked') return { test: function (r) { return r.linked.length > 0; }, sparql: LINKED };
        return { test: function (r) { return r.version.indexOf(lv) >= 0; }, sparql: verSparql(lv) };
      case 'status':
        t = /progress/.test(lv) ? 'progress' : /closed|done/.test(lv) ? 'closed' : 'none';
        return { test: function (r) { return statusOf(r.cid) === t; }, sparql: null, note: 'my status ' + STATUS[t] };
      case 'group':
        x = BY[v.toUpperCase()]; t = x && x.group;
        return { test: function (r) { return !!t && r.group === t; }, sparql: null, note: 'linked group of ' + v };
    }
    return { test: function () { return true; }, sparql: null };
  }
  function rangeExpr(c, varname) {
    var v = varname || '?v', f = [];
    if (c.min != null) f.push(v + ' ' + (c.minEx ? '>' : '>=') + ' ' + c.min);
    if (c.max != null) f.push(v + ' ' + (c.maxEx ? '<' : '<=') + ' ' + c.max);
    return '(' + (f.join(' && ') || 'true') + ')';
  }
  var PACK = 'EXISTS { ?c rdt:hasStaffAllocation/rdt:listedIn "pack" }';
  var LINKED;   // set once the index is loaded (the rules that link returns)
  function sevSparql(v) {
    return v === '0' ? 'NOT EXISTS { ?f rdt:aboutClaim ?c }' : 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:severity ?v . FILTER(?v >= ' + (+v) + ') }';
  }
  function fitSparql(b) {
    var fb = IDX.fit_bands, e = { good: '?v <= ' + fb.good_max, typical: '?v > ' + fb.good_max + ' && ?v <= ' + fb.typical_max,
      loose: '?v > ' + fb.typical_max + ' && ?v < ' + fb.loose_below, poor: '?v >= ' + fb.loose_below }[b];
    if (b === 'none') return 'NOT EXISTS { ?c rdt:hasIndustryFit/rdt:registeredCodeRank ?v }';
    return e ? 'EXISTS { ?c rdt:hasIndustryFit/rdt:registeredCodeRank ?v . FILTER(' + e + ') }' : 'false';
  }
  function verSparql(v) {
    return { original: '(NOT EXISTS { ?c rdt:supersedes ?v } && NOT EXISTS { ?v rdt:supersedes ?c })', amended: 'EXISTS { ?v rdt:supersedes ?c }',
      amendment: 'EXISTS { ?c rdt:supersedes ?v }', 'amendment-up': 'EXISTS { ?c rdt:supersedes ?v ; rdt:qeChangePct ?d . FILTER(?d > 0) }' }[v] || 'false';
  }

  // ------------------------------------------------------------------ facets
  function multi(key, label, opts) {   // opts: values(r) -> [], options() -> [[value, label, group?]], sparql(value), open
    return Object.assign({ key: key, label: label, type: 'multi', test: function (r) {
      var sel = ST[key], vs = opts.values(r);
      if (!sel.length) return true;
      if (key === 'ch' && ST.chm === 'all') return sel.every(function (s) { return vs.indexOf(s) >= 0; });
      return sel.some(function (s) { return vs.indexOf(s) >= 0; });
    }, active: function () { return ST[key].length > 0; } }, opts);
  }
  function range(key, label, opts) {   // min/max inputs; opts: value(r), unit ('£' | '%' | 'date'), sparqlPath
    return Object.assign({ key: key, label: label, type: 'range', test: function (r) {
      var c = rc(key, opts.unit);
      return !c || inRange(opts.value(r), c);
    }, active: function () { return !!rc(key, opts.unit); } }, opts);
  }
  function rc(key, unit) {   // the range a range facet holds now, or null
    var lo = ST[key + '_min'], hi = ST[key + '_max'];
    if (unit === 'date') { lo = ST.pe_from; hi = ST.pe_to; }
    if (!lo && !hi) return null;
    if (unit === 'date') return { min: lo || null, max: hi || null };
    var a = num(lo), b = num(hi);
    if (unit === '%') { a = a == null ? null : a / 100; b = b == null ? null : b / 100; }
    return a == null && b == null ? null : { min: a, max: b };
  }
  function buildFacets() {
    var L = IDX.labels, chOrder = Object.keys(L.challenges);
    var ruleIds = Object.keys(IDX.rules).sort(function (a, b) {   // grouped by challenge, in the challenges' order
      return chOrder.indexOf(IDX.rules[a].challenge) - chOrder.indexOf(IDX.rules[b].challenge) || (a < b ? -1 : 1);
    });
    LINKED = 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:relatedClaim ?o ; rdt:rule/rdt:ruleId ?v . FILTER(?v IN (' + IDX.link_rules.map(sq).join(', ') + ')) }';
    function uniq(fn) { var s = {}; R.forEach(function (r) { var v = fn(r); if (v != null && v !== '') s[v] = 1; }); return Object.keys(s).sort(); }
    var secs = uniq(function (r) { return r.sic_section; });
    F = [
      multi('status', 'My case status', { values: function (r) { return [statusOf(r.cid)]; }, options: function () { return Object.keys(STATUS).map(function (k) { return [k, STATUS[k]]; }); },
        sparql: null, browserNote: 'your case status (kept in this browser)' }),
      multi('ch', 'Challenge', { open: true, values: function (r) { return r.challenges; },
        options: function () { return Object.keys(L.challenges).map(function (k) { return [k, L.challenges[k]]; }); },
        sparql: function (v) { return 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:addresses rdt:' + v + ' }'; }, all: true }),
      multi('rule', 'Risk rule', { values: function (r) { return r.rules; },
        options: function () { return ruleIds.map(function (k) { return [k, k + ' ' + IDX.rules[k].title, L.challenges[IDX.rules[k].challenge]]; }); },
        sparql: function (v) { return 'EXISTS { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:ruleId ' + sq(v) + ' }'; } }),
      { key: 'sev', label: 'Highest severity', type: 'radio', open: true,
        options: function () { return [['', 'Any'], ['3', 'High'], ['2', 'Medium or high'], ['1', 'Any finding'], ['0', 'No findings']]; },
        values: function (r) { var s = r.max_severity, o = ['']; if (s >= 3) o.push('3'); if (s >= 2) o.push('2'); if (s >= 1) o.push('1'); if (!s) o.push('0'); return o; },
        test: function (r) { return !ST.sev || this.values(r).indexOf(ST.sev) >= 0; }, active: function () { return !!ST.sev; }, sparql: sevSparql },
      multi('scheme', 'Scheme', { open: true, values: function (r) { return [r.scheme]; },
        options: function () { return Object.keys(L.schemes).map(function (k) { return [k, L.schemes[k]]; }); },
        sparql: function (v) { return 'EXISTS { ?c rdt:schemeCode ' + sq(v) + ' }'; } }),
      multi('pop', 'Population', { values: function (r) { return [r.cohort]; }, options: function () { return [['sme', L.cohort.sme], ['large', L.cohort.large]]; },
        sparql: function (v) { return v === 'large' ? 'EXISTS { ?c rdt:cohort "large" }' : 'NOT EXISTS { ?c rdt:cohort "large" }'; } }),
      multi('size', 'Company size', { values: function (r) { return [r.size || 'none']; },
        options: function () { return Object.keys(L.size).map(function (k) { return [k, L.size[k]]; }).concat([['none', 'Not stated']]); },
        sparql: function (v) { return v === 'none' ? 'NOT EXISTS { ?c rdt:claimant/rdt:sizeBand ?v }' : 'EXISTS { ?c rdt:claimant/rdt:sizeBand ' + sq(v) + ' }'; } }),
      { key: 'sic', label: 'Registered activity (SIC)', type: 'tree',
        sections: secs.concat(['none']),
        codes: function (sec) { return uniq(function (r) { return (r.sic_section || 'none') === sec ? r.sic : null; }); },
        test: function (r) { return sicTest(r); }, active: function () { return ST.sec.length + ST.sic.length > 0; } },
      multi('fit', 'Fit with the registered activity', { values: function (r) { return [r.fit || 'none']; },
        options: function () { return Object.keys(L.fit).map(function (k) { return [k, L.fit[k]]; }).concat([['none', 'No SIC code']]); }, sparql: fitSparql,
        hint: 'How the return\'s work ranks the company\'s SIC code among all 731 codes.' }),
      multi('area', 'Technology area', { type: 'multi', values: function (r) { var m = (num(ST.areamin) || 25) / 100; return (L.areas || []).filter(function (a) { return r._areas[a] >= m; }); },
        options: function () { return (L.areas || []).map(function (a) { return [a, a]; }); }, sparql: null, browserNote: 'technology area share (concept data)', threshold: true }),
      multi('agent', 'Agent', { values: function (r) { return [r.agent || '']; }, searchable: true,
        options: function () { return uniq(function (r) { return r.agent; }).map(function (a) { return [a, a]; }); },
        sparql: function (v) { return 'EXISTS { ?c rdt:preparedBy/rdfs:label ' + sq(v) + ' }'; } }),
      range('pe', 'Accounting period end', { unit: 'date', value: function (r) { return r.end; }, sparqlPath: 'rdt:periodEnd' }),
      range('qe', 'Qualifying expenditure', { unit: '£', value: function (r) { return r.qe; }, sparqlPath: 'rdt:totalQualifyingExpenditure' }),
      range('ben', 'Relief claimed', { unit: '£', value: function (r) { return r.benefit; }, sparqlPath: 'rdt:claimedBenefit' }),
      range('vq', 'Value in question', { unit: '£', value: function (r) { return r.value_in_question; }, needs: 'vq',
        hint: 'Expenditure named in findings, capped at the claim.' }),
      range('eris', 'R&D intensity stated (ERIS)', { unit: '%', value: function (r) { return r.eris_intensity; }, sparqlPath: 'rdt:rdIntensity' }),
      multi('ver', 'Version', { values: function (r) { return r.version; },
        options: function () { return Object.keys(L.version).map(function (k) { return [k, L.version[k]]; }); }, sparql: verSparql }),
      { key: 'conn', label: 'Connected to another return', type: 'radio', options: function () { return [['', 'Any'], ['yes', 'Yes'], ['no', 'No']]; },
        values: function (r) { return ['', r.linked.length ? 'yes' : 'no']; }, test: function (r) { return !ST.conn || this.values(r).indexOf(ST.conn) >= 0; },
        active: function () { return !!ST.conn; }, sparql: function (v) { return v === 'yes' ? LINKED : '!(' + LINKED + ')'; } },
      { key: 'pack', label: 'Has a claim pack', type: 'radio', options: function () { return [['', 'Any'], ['yes', 'Yes'], ['no', 'No']]; },
        values: function (r) { return ['', r.pack ? 'yes' : 'no']; }, test: function (r) { return !ST.pack || this.values(r).indexOf(ST.pack) >= 0; },
        active: function () { return !!ST.pack; }, sparql: function (v) { return v === 'yes' ? PACK : '!(' + PACK + ')'; } }
    ];
  }
  function sicTest(r) {
    if (!ST.sec.length && !ST.sic.length) return true;
    var sec = r.sic_section || 'none';
    if (ST.sic.indexOf(r.sic) >= 0) return true;
    if (ST.sec.indexOf(sec) < 0) return false;
    var codesHere = F.filter(function (f) { return f.key === 'sic'; })[0].codes(sec);
    return !ST.sic.some(function (c) { return codesHere.indexOf(c) >= 0; });   // a code chosen in a section narrows it
  }
  function sicSparql() {
    var parts = [], tree = F.filter(function (f) { return f.key === 'sic'; })[0];
    ST.sec.forEach(function (s) {
      var codes = tree.codes(s).filter(function (c) { return ST.sic.indexOf(c) >= 0; });
      if (codes.length) return;
      parts.push(s === 'none' ? 'NOT EXISTS { ?c rdt:claimant/rdt:registeredActivity/rdt:sicSection ?v }' : 'EXISTS { ?c rdt:claimant/rdt:registeredActivity/rdt:sicSection ' + sq(s) + ' }');
    });
    ST.sic.forEach(function (c) { parts.push('EXISTS { ?c rdt:claimant/rdt:sicCode ' + sq(c) + ' }'); });
    return parts;
  }

  // ------------------------------------------------------------------ the pipeline
  function run() {
    var p = parse(ST.q), notes = [];
    var opf = p.ops.map(function (o) { var f = opFilter(o); f.op = o; return f; });
    var hits = null, words = p.words.slice();
    // a bare claim id goes straight to that return
    if (words.length === 1 && !p.phrases.length && !p.ops.length && BY[words[0].toUpperCase()]) {
      opf.push(Object.assign(opFilter({ field: 'cid', value: words[0] }), { op: { field: 'cid', value: words[0], text: words[0] } }));
      words = [];
    }
    if ((words.length || p.phrases.length || p.neg.length) && !TEXT) loadText();
    if (words.length) {
      hits = {};
      ms().search(words.join(' ')).forEach(function (h) { hits[h.id] = h; });
    }
    var like = ST.like && BY[ST.like] ? BY[ST.like] : null, likeMap = {};
    if (like) like.like.forEach(function (x, i) { likeMap[x.cid] = Object.assign({ order: i }, x); });
    var semMap = null;
    if (ST.sem && SEM && SEM.query === ST.sem && SEM.results) { semMap = {}; SEM.results.forEach(function (x) { semMap[x.cid] = x; }); }
    var base = R.filter(function (r) {
      if (hits && !hits[r.cid]) return false;
      if (p.phrases.some(function (ph) { return r._all.indexOf(ph) < 0; })) return false;
      if (p.neg.some(function (w) { return new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(r._all); })) return false;
      if (like && !likeMap[r.cid]) return false;
      if (semMap && !semMap[r.cid]) return false;
      return opf.every(function (f) { return f.op.neg ? !f.test(r) : f.test(r); });
    });
    var counts = {};
    F.forEach(function (f) {
      var others = F.filter(function (g) { return g !== f && g.active(); });
      var pool = base.filter(function (r) { return others.every(function (g) { return g.test(r); }); });
      var c = counts[f.key] = {};
      if (f.type === 'tree') {
        pool.forEach(function (r) { var s = r.sic_section || 'none'; c['S:' + s] = (c['S:' + s] || 0) + 1; if (r.sic) c['C:' + r.sic] = (c['C:' + r.sic] || 0) + 1; });
      } else if (f.values) {
        pool.forEach(function (r) { f.values(r).forEach(function (v) { c[v] = (c[v] || 0) + 1; }); });
      } else if (f.type === 'range') {
        c.n = pool.length;
      }
    });
    var active = F.filter(function (f) { return f.active(); });
    var rows = base.filter(function (r) { return active.every(function (f) { return f.test(r); }); });
    var termsFor = {};
    if (hits) Object.keys(hits).forEach(function (cid) { termsFor[cid] = hits[cid].terms; });
    return { rows: rows, counts: counts, parsed: p, ops: opf, hits: hits, termsFor: termsFor, likeMap: like ? likeMap : null, like: like, semMap: semMap };
  }
  function sortRows(res) {
    var key = ST.sort || (res.likeMap ? 'similar' : res.semMap ? 'meaning' : res.hits ? 'relevance' : 'score'), rows = res.rows.slice();
    var desc = { score: 1, qe: 1, benefit: 1, vq: 1, end: 1, relevance: 1 };
    var fitOrder = { poor: 4, loose: 3, typical: 2, good: 1 };
    function v(r) {
      switch (key) {
        case 'relevance': return res.hits ? res.hits[r.cid].score : 0;
        case 'similar': return res.likeMap[r.cid].order;
        case 'meaning': return -res.semMap[r.cid].score;
        case 'vq': return r.value_in_question || 0;
        case 'fit': return -(fitOrder[r.fit] || 0) * 1000 - (r.fit_rank || 0) / 1000;
        case 'company': return r.company.toLowerCase();
        case 'agent': return (r.agent || '~').toLowerCase();
        case 'cid': return r.cid;
        default: return r[key] == null ? -Infinity : r[key];
      }
    }
    rows.sort(function (a, b) {
      var x = v(a), y = v(b), d = x < y ? -1 : x > y ? 1 : 0;
      if (desc[key]) d = -d;
      return d || b.score - a.score || (a.cid < b.cid ? -1 : 1);
    });
    var g = ST.group;
    if (g) {
      var gk = groupKeyFn(g), order = {};
      if (g === 'challenge') {   // a return with several challenges appears under each
        var out = [];
        Object.keys(IDX.labels.challenges).concat(['']).forEach(function (ch) {
          rows.forEach(function (r) { if (ch ? r.challenges.indexOf(ch) >= 0 : !r.challenges.length) out.push({ r: r, g: ch ? IDX.labels.challenges[ch] : 'No findings' }); });
        });
        return out;
      }
      rows.forEach(function (r, i) { var k = gk(r); if (!(k in order)) order[k] = i; });
      return rows.map(function (r) { return { r: r, g: gk(r) }; }).sort(function (a, b) {
        var ga = a.g === NOGROUP[g] ? 1e9 : order[a.g], gb = b.g === NOGROUP[g] ? 1e9 : order[b.g];
        return ga - gb || rows.indexOf(a.r) - rows.indexOf(b.r);
      });
    }
    return rows.map(function (r) { return { r: r }; });
  }
  var NOGROUP = { agent: 'No agent named', group: 'Not linked to another return', section: 'No SIC code' };
  function groupKeyFn(g) {
    return function (r) {
      if (g === 'agent') return r.agent || NOGROUP.agent;
      if (g === 'group') return r.group ? IDX.groups[r.group].label + ': ' + IDX.groups[r.group].members.join(', ') : NOGROUP.group;
      if (g === 'section') return r.sic_section || NOGROUP.section;
      return '';
    };
  }

  // ------------------------------------------------------------------ rendering: facets (built once, counts updated)
  function facetHTML(f) {
    var id = 'fc-' + f.key, h = '<details class="app-facet" data-facet="' + f.key + '" id="' + id + '"' + (f.open || f.active() ? ' open' : '') + '>' +
      '<summary class="app-facet__summary"><span class="app-facet__name">' + esc(f.label) + '</span> <span class="app-facet__sel" data-sel></span></summary><div class="app-facet__body">';
    if (f.hint) h += '<p class="govuk-hint govuk-!-font-size-16">' + esc(f.hint) + '</p>';
    if (f.type === 'multi') {
      if (f.all) h += '<div class="govuk-radios govuk-radios--small govuk-radios--inline app-facet__mode" data-module="govuk-radios">' +
        ['any', 'all'].map(function (m) { return '<div class="govuk-radios__item"><input class="govuk-radios__input" type="radio" id="chm-' + m + '" name="chm" value="' + m + '"' + ((ST.chm || 'any') === m ? ' checked' : '') + '><label class="govuk-label govuk-radios__label" for="chm-' + m + '">' + (m === 'any' ? 'Any of these' : 'All of these') + '</label></div>'; }).join('') + '</div>';
      if (f.threshold) h += '<div class="govuk-form-group app-facet__thr"><label class="govuk-label govuk-!-font-size-16" for="areamin">Share of the return\'s concepts at least</label><select class="govuk-select app-select-s" id="areamin" name="areamin">' +
        [10, 25, 50].map(function (n) { return '<option value="' + n + '"' + ((+ST.areamin || 25) === n ? ' selected' : '') + '>' + n + '%</option>'; }).join('') + '</select></div>';
      if (f.searchable) h += '<label class="govuk-label govuk-!-font-size-16" for="' + id + '-find">Find an agent</label><input class="govuk-input app-facet__find" id="' + id + '-find" type="search" autocomplete="off">';
      h += '<fieldset class="govuk-fieldset"><legend class="govuk-fieldset__legend govuk-visually-hidden">' + esc(f.label) + '</legend><div class="govuk-checkboxes govuk-checkboxes--small' + (f.searchable ? ' app-facet__scroll' : '') + '">';
      var lastGroup = null;
      f.options().forEach(function (o, i) {
        if (o[2] && o[2] !== lastGroup) { h += '<p class="app-facet__group">' + esc(o[2]) + '</p>'; lastGroup = o[2]; }
        h += cb(f.key, o[0], o[1], i);
      });
      h += '</div></fieldset>';
    } else if (f.type === 'radio') {
      h += '<fieldset class="govuk-fieldset"><legend class="govuk-fieldset__legend govuk-visually-hidden">' + esc(f.label) + '</legend><div class="govuk-radios govuk-radios--small">';
      f.options().forEach(function (o, i) {
        h += '<div class="govuk-radios__item" data-opt="' + esc(o[0]) + '"><input class="govuk-radios__input" type="radio" id="' + id + '-' + i + '" name="' + f.key + '" value="' + esc(o[0]) + '"' + ((ST[f.key] || '') === o[0] ? ' checked' : '') + '>' +
          '<label class="govuk-label govuk-radios__label" for="' + id + '-' + i + '">' + esc(o[1]) + ' <span class="app-facet__count" data-count></span></label></div>';
      });
      h += '</div></fieldset>';
    } else if (f.type === 'tree') {
      h += '<fieldset class="govuk-fieldset"><legend class="govuk-fieldset__legend govuk-visually-hidden">SIC sections and codes</legend><div class="govuk-checkboxes govuk-checkboxes--small">';
      f.sections.forEach(function (s, i) {
        h += cb('sec', s, s === 'none' ? 'No SIC code' : s, 's' + i);
        var codes = f.codes(s);
        if (codes.length) {
          h += '<div class="app-facet__sub" data-sub="' + esc(s) + '"' + (ST.sec.indexOf(s) >= 0 ? '' : ' hidden') + '>';
          codes.forEach(function (c, j) {
            var r = R.filter(function (x) { return x.sic === c; })[0];
            h += cb('sic', c, c + ' ' + (r && r.sic_title ? r.sic_title.replace(/^\d+\s*/, '') : ''), 's' + i + '-' + j);
          });
          h += '</div>';
        }
      });
      h += '</div></fieldset>';
    } else if (f.type === 'range') {
      var lo = f.unit === 'date' ? 'pe_from' : f.key + '_min', hi = f.unit === 'date' ? 'pe_to' : f.key + '_max';
      var typ = f.unit === 'date' ? 'date' : 'text', pre = f.unit === '£' ? '<div class="govuk-input__prefix" aria-hidden="true">£</div>' : '';
      var suf = f.unit === '%' ? '<div class="govuk-input__suffix" aria-hidden="true">%</div>' : '';
      [[lo, 'From'], [hi, 'To']].forEach(function (x) {
        h += '<div class="govuk-form-group app-range"><label class="govuk-label govuk-!-font-size-16" for="' + x[0] + '">' + x[1] + '</label><div class="govuk-input__wrapper">' + pre +
          '<input class="govuk-input app-range__in" id="' + x[0] + '" name="' + x[0] + '" type="' + typ + '"' + (typ === 'text' ? ' inputmode="decimal" spellcheck="false"' : '') + ' value="' + esc(ST[x[0]]) + '">' + suf + '</div></div>';
      });
      if (f.unit === '£') h += '<p class="govuk-hint govuk-!-font-size-14">You can type 500k or 1.5m.</p>';
    }
    return h + '</div></details>';
  }
  function cb(name, value, label, i) {
    var id = 'f-' + name + '-' + String(i).replace(/\W/g, '');
    var on = (ST[name] || []).indexOf(value) >= 0;
    return '<div class="govuk-checkboxes__item" data-opt="' + esc(value) + '" data-name="' + name + '"><input class="govuk-checkboxes__input" type="checkbox" id="' + id + '" name="' + name + '" value="' + esc(value) + '"' + (on ? ' checked' : '') + '>' +
      '<label class="govuk-label govuk-checkboxes__label" for="' + id + '">' + esc(label) + ' <span class="app-facet__count" data-count></span></label></div>';
  }
  function renderFacets() {
    $('#facets').innerHTML = F.map(facetHTML).join('');
    $$('#facets input, #facets select').forEach(function (el) {
      if (el.classList.contains('app-facet__find')) {
        el.addEventListener('input', function () {
          var t = el.value.toLowerCase();
          $$('.govuk-checkboxes__item', el.parentNode).forEach(function (it) { it.hidden = t && it.dataset.opt.toLowerCase().indexOf(t) < 0; });
        });
        return;
      }
      var on = function () {
        var n = el.name;
        if (el.type === 'checkbox') {
          var arr = ST[n].filter(function (v) { return v !== el.value; });
          if (el.checked) arr.push(el.value);
          ST[n] = arr;
          if (n === 'sec') { var sub = $('[data-sub="' + CSS.escape(el.value) + '"]'); if (sub) { sub.hidden = !el.checked; if (!el.checked) $$('input', sub).forEach(function (i) { i.checked = false; ST.sic = ST.sic.filter(function (c) { return c !== i.value; }); }); } }
        } else ST[n] = el.value === 'any' && n === 'chm' ? '' : (n === 'areamin' && el.value === '25' ? '' : el.value);
        ST.page = '';
        update();
      };
      if (el.classList.contains('app-range__in')) el.addEventListener('input', debounce(on, 400));
      el.addEventListener('change', on);
    });
  }
  function updateFacets(res) {
    F.forEach(function (f) {
      var box = $('#fc-' + f.key), c = res.counts[f.key] || {};
      if (!box) return;
      var nsel = f.type === 'tree' ? ST.sec.length + ST.sic.length : f.type === 'multi' ? ST[f.key].length : f.active() ? 1 : 0;
      $('[data-sel]', box).textContent = nsel ? nsel + ' selected' : '';
      $$('[data-opt]', box).forEach(function (it) {
        var key = f.type === 'tree' ? (it.dataset.name === 'sec' ? 'S:' : 'C:') + it.dataset.opt : it.dataset.opt;
        var n = c[key] || 0, span = $('[data-count]', it);
        if (span) span.textContent = '(' + n + ')';
        it.classList.toggle('is-empty', !n);
        var inp = $('input', it);
        if (inp) inp.checked = f.type === 'radio' ? (ST[f.key] || '') === it.dataset.opt : (ST[it.dataset.name || f.key] || []).indexOf(it.dataset.opt) >= 0;
      });
    });
    $$('.js-count').forEach(function (e) { e.textContent = res.rows.length; });
  }

  // ------------------------------------------------------------------ rendering: selected-filter tags
  function tags(res) {
    var out = [];
    F.forEach(function (f) {
      if (!f.active()) return;
      if (f.type === 'multi') ST[f.key].forEach(function (v) {
        var o = f.options().filter(function (x) { return x[0] === v; })[0];
        out.push({ label: f.label + ': ' + (o ? o[1] : v) + (f.key === 'ch' && ST.chm === 'all' && ST.ch.length > 1 ? ' (all)' : ''), rm: function () { ST[f.key] = ST[f.key].filter(function (x) { return x !== v; }); } });
      });
      else if (f.type === 'radio') { var o = f.options().filter(function (x) { return x[0] === ST[f.key]; })[0]; out.push({ label: f.label + ': ' + (o ? o[1] : ST[f.key]), rm: function () { ST[f.key] = ''; } }); }
      else if (f.type === 'tree') {
        ST.sec.forEach(function (s) { out.push({ label: 'SIC section: ' + (s === 'none' ? 'No SIC code' : s), rm: function () { ST.sec = ST.sec.filter(function (x) { return x !== s; }); } }); });
        ST.sic.forEach(function (s) { out.push({ label: 'SIC code: ' + s, rm: function () { ST.sic = ST.sic.filter(function (x) { return x !== s; }); } }); });
      } else if (f.type === 'range') {
        var c = rc(f.key, f.unit), fmt = f.unit === '£' ? short : f.unit === '%' ? function (v) { return Math.round(v * 100) + '%'; } : ukdate;
        out.push({ label: f.label + ': ' + (c.min != null && c.max != null ? fmt(c.min) + ' to ' + fmt(c.max) : c.min != null ? 'from ' + fmt(c.min) : 'up to ' + fmt(c.max)),
          rm: function () { if (f.unit === 'date') { ST.pe_from = ST.pe_to = ''; } else { ST[f.key + '_min'] = ST[f.key + '_max'] = ''; } } });
      }
    });
    res.ops.forEach(function (f) {
      var o = f.op;
      out.push({ label: (o.neg ? 'Not ' : '') + (OPS[o.field] || o.field) + ': ' + o.value + (f.sense && f.sense.pids.length === 1 ? ' (' + ctitle(f.sense.pids[0]) + ')' : ''),
        rm: function () { ST.q = removeToken(ST.q, o.text); $('#f-text').value = ST.q; } });
    });
    var box = $('#selected'), ul = $('#selected-list');
    box.hidden = !out.length;
    ul.innerHTML = '';
    out.forEach(function (t) {
      var li = document.createElement('li'), b = document.createElement('button');
      b.type = 'button'; b.className = 'app-tagbtn';
      b.innerHTML = '<span class="govuk-visually-hidden">Remove filter </span>' + esc(t.label) + ' <span aria-hidden="true" class="app-tagbtn__x">✕</span>';
      b.addEventListener('click', function () { t.rm(); ST.page = ''; renderFacetsState(); update(); var n = $('#selected-list button'); (n || $('#f-text')).focus(); });
      li.appendChild(b); ul.appendChild(li);
    });
    var n = out.length;
    $('#filters-n').textContent = n ? ' (' + n + ')' : '';
  }
  function renderFacetsState() { $$('.app-facet__sub').forEach(function (s) { s.hidden = ST.sec.indexOf(s.dataset.sub) < 0; }); var a = $('#areamin'); if (a) a.value = ST.areamin || '25'; $$('.app-range__in').forEach(function (i) { i.value = ST[i.name] || ''; }); }
  function removeToken(q, tok) { var i = q.indexOf(tok); return i < 0 ? q : (q.slice(0, i) + q.slice(i + tok.length)).replace(/\s+/g, ' ').trim(); }

  // ------------------------------------------------------------------ rendering: the list
  function sevTag(s) { return s ? '<strong class="govuk-tag app-sev app-sev--' + s + '">' + SEVL[s] + '</strong>' : ''; }
  function cell(col, r, res) {
    var L = IDX.labels;
    switch (col) {
      case 'company':
        var h = esc(r.company) + '<br><span class="app-muted">' + ukdate(r.start) + ' to ' + ukdate(r.end) + '</span>';
        if (r.amends) h += '<br><span class="app-link-note">Amends <a class="govuk-link" href="case/' + r.amends + '.html">' + r.amends + '</a></span>';
        if (r.group && ST.group !== 'group') h += '<br><span class="app-link-note">' + esc(IDX.groups[r.group].label) + ': ' + IDX.groups[r.group].members.filter(function (m) { return m !== r.cid; }).slice(0, 5).map(function (m) { return '<a class="govuk-link" href="case/' + m + '.html">' + m + '</a>'; }).join(', ') + '</span>';
        return h;
      case 'scheme': return esc(L.schemes[r.scheme] || r.scheme);
      case 'qe': return money(r.qe);
      case 'benefit': return money(r.benefit);
      case 'vq': return r.value_in_question ? money(r.value_in_question) : '<span class="app-muted">–</span>';
      case 'score': return '<span class="app-score">' + r.score + '</span>';
      case 'reasons':
        return r.reasons.length ? r.reasons.map(function (rid, i) { var x = IDX.rules[rid]; return '<span class="app-reason' + (i > 1 ? ' app-reason--3' : '') + '">' + sevTag(x.severity) + ' ' + esc(x.title) + '</span>'; }).join('') : '<span class="app-muted">No findings</span>';
      case 'agent': return esc(r.agent || '–');
      case 'period': return ukdate(r.end);
      case 'sic': return r.sic ? esc(r.sic) + ' <span class="app-muted">' + esc((r.sic_title || '').replace(/^\d+\s*/, '')) + '</span><br>' + (r.fit ? 'Fit: ' + esc(r.fit) + (r.fit_rank ? ' (rank ' + r.fit_rank + ')' : '') : '') : '<span class="app-muted">No SIC code</span>';
      case 'status': var s = statusOf(r.cid); return s === 'none' ? '<span class="app-muted">Not started</span>' : '<strong class="govuk-tag ' + (s === 'closed' ? 'govuk-tag--grey' : 'govuk-tag--blue') + '">' + STATUS[s] + '</strong>';
    }
    return '';
  }
  function why(r, res) {
    var out = [];
    if (res.likeMap && res.likeMap[r.cid]) {
      var x = res.likeMap[r.cid];
      out.push('<span class="app-why__k">Like ' + esc(res.like.cid) + ':</span> wording ' + Math.round(x.text * 100) + '%, concepts ' + Math.round(x.concepts * 100) + '%' +
        (x.shared.length ? '; shares ' + x.shared.slice(0, 4).map(function (p) { return '<span class="app-chip">' + esc(ctitle(p)) + '</span>'; }).join(' ') : ''));
    }
    if (res.semMap && res.semMap[r.cid]) {
      var s = res.semMap[r.cid];
      out.push('<span class="app-why__k">Closest project:</span> <a class="govuk-link" href="case/' + r.cid + '.html#project-' + s.project + '">' + esc(s.pname) + '</a> <span class="app-muted">(similarity ' + s.score.toFixed(2) + ')</span>');
    }
    var terms = (res.termsFor[r.cid] || []).concat(res.parsed.phrases);
    if (terms.length) snippets(r, terms, 2).forEach(function (s) {
      out.push('<a class="govuk-link app-why__k" href="' + esc(s.href) + '">' + esc(s.label) + '</a>: <span class="app-snip">' + s.html + '</span>');
    });
    res.ops.forEach(function (f) {
      if (f.op.field === 'concept' && !f.op.neg) {
        var p = f.sense.pids.filter(function (p) { return r.concepts.indexOf(p) >= 0; })[0];
        if (p) out.push('<span class="app-why__k">Concept:</span> ' + esc(ctitle(p)));
      }
    });
    return out.length ? '<ul class="app-why">' + out.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' : '';
  }
  function render(res) {
    var cols = ST.cols.length ? ST.cols.filter(function (c) { return COLS[c]; }) : DEFAULT_COLS;
    var items = sortRows(res), total = items.length;
    var showWhy = !!(res.hits || res.likeMap || res.semMap || res.parsed.phrases.length || res.ops.some(function (f) { return f.op.field === 'concept'; }));
    var page = Math.max(1, +ST.page || 1), pages = Math.max(1, Math.ceil(total / PER_PAGE));
    if (page > pages) page = pages;
    var slice = ST.all ? items : items.slice((page - 1) * PER_PAGE, page * PER_PAGE);
    var sortKey = ST.sort || (res.likeMap ? 'similar' : res.semMap ? 'meaning' : res.hits ? 'relevance' : 'score');
    var h = '<table class="govuk-table app-worklist app-list" id="worklist"><caption class="govuk-table__caption govuk-visually-hidden">Returns, ' + esc(sortLabel(sortKey)) + '</caption>' +
      '<thead class="govuk-table__head"><tr class="govuk-table__row"><th scope="col" class="govuk-table__header">Return</th>';
    cols.forEach(function (c) {
      var d = COLS[c], s = d.sort, cls = 'govuk-table__header' + (d.num ? ' govuk-table__header--numeric' : '');
      h += '<th scope="col" class="' + cls + '" data-col="' + c + '"' + (s ? ' aria-sort="' + (sortKey === s ? (s === 'company' || s === 'agent' || s === 'fit' ? 'ascending' : 'descending') : 'none') + '"' : '') + '>' +
        (s ? '<button type="button" class="app-sort" data-key="' + s + '">' + esc(d.label) + '</button>' : esc(d.label)) + '</th>';
    });
    h += '</tr></thead><tbody class="govuk-table__body">';
    var lastG = null, ncol = cols.length + 1;
    slice.forEach(function (it) {
      var r = it.r;
      if (ST.group && it.g !== lastG) {
        var n = items.filter(function (x) { return x.g === it.g; }).length;
        h += '<tr class="app-group-row"><th scope="rowgroup" colspan="' + ncol + '" class="govuk-table__header">' + esc(it.g) + ' <span class="app-muted">(' + n + ')</span></th></tr>';
        lastG = it.g;
      }
      var st = statusOf(r.cid), w = showWhy ? why(r, res) : '';
      h += '<tr class="govuk-table__row app-row app-row--sev' + r.max_severity + (w ? ' app-row--why' : '') + '" data-cid="' + r.cid + '"><td class="govuk-table__cell" data-col="return"><a class="govuk-link govuk-!-font-weight-bold" href="case/' + r.cid + '.html">' + r.cid + '</a>' +
        (st !== 'none' ? ' <strong class="govuk-tag app-status-tag ' + (st === 'closed' ? 'govuk-tag--grey' : 'govuk-tag--blue') + '">' + STATUS[st] + '</strong>' : '') +
        '<span class="app-card-only app-card__co">' + esc(r.company) + '</span><span class="app-card-only app-card__score">' + sevTag(r.max_severity) + ' score ' + r.score + '</span></td>';
      cols.forEach(function (c) {
        h += '<td class="govuk-table__cell' + (COLS[c].num ? ' govuk-table__cell--numeric' : '') + '" data-col="' + c + '" data-label="' + esc(COLS[c].label) + '">' + cell(c, r, res) + '</td>';
      });
      h += '</tr>';
      if (w) h += '<tr class="app-why-row app-row--sev' + r.max_severity + '"><td class="govuk-table__cell" colspan="' + ncol + '"><span class="govuk-visually-hidden">Why ' + r.cid + ' is here: </span>' + w + '</td></tr>';
    });
    h += '</tbody></table>';
    if (!total) h = '<div class="app-empty"><p class="govuk-body govuk-!-font-weight-bold">No returns match.</p><p class="govuk-body">Try fewer words, remove a filter, or <a class="govuk-link" href="index.html">clear all filters</a>.</p></div>';
    $('#results').innerHTML = h;
    $$('#results .app-sort').forEach(function (b) { b.addEventListener('click', function () { ST.sort = b.dataset.key; ST.page = ''; $('#f-sort').value = ST.sort; update(); }); });
    pager(page, pages, total);
    var n = res.rows.length;
    $('#f-count').textContent = n;
    $('#f-count-of').textContent = (n === 1 ? 'return' : 'returns') + (ST.group === 'challenge' && total > n ? ' (each listed under each of its challenges)' : '') +
      (pages > 1 && !ST.all ? ', showing ' + ((page - 1) * PER_PAGE + 1) + ' to ' + Math.min(total, page * PER_PAGE) + (total > n ? ' of ' + total + ' rows' : '') : '');
    LAST = items.map(function (x) { return x.r; }).filter(function (r, i, a) { return a.indexOf(r) === i; });
  }
  function sortLabel(k) { var o = SORTS.concat([['relevance', 'best match first'], ['similar', 'most similar first'], ['meaning', 'closest in meaning first']]).filter(function (s) { return s[0] === k; })[0]; return 'sorted by ' + (o ? o[1] : k); }
  function pager(page, pages, total) {
    var nav = $('#pager');
    if (pages <= 1 && !ST.all) { nav.hidden = true; nav.innerHTML = ''; return; }
    nav.hidden = false;
    function link(p, label, rel) { var s = Object.assign({}, ST, { page: p > 1 ? String(p) : '', all: '' }); return '<a class="govuk-link govuk-pagination__link" href="?' + toQS(s) + '" data-page="' + p + '"' + (rel ? ' rel="' + rel + '"' : '') + '>' + label + '</a>'; }
    var h = '';
    if (ST.all) {
      h = '<p class="govuk-body">Showing all ' + total + '. <a class="govuk-link" href="?' + toQS(Object.assign({}, ST, { all: '', page: '' })) + '" data-page="1">Show ' + PER_PAGE + ' a page</a></p>';
    } else {
      if (page > 1) h += '<div class="govuk-pagination__prev">' + link(page - 1, '<svg class="govuk-pagination__icon govuk-pagination__icon--prev" xmlns="http://www.w3.org/2000/svg" height="13" width="15" aria-hidden="true" focusable="false" viewBox="0 0 15 13"><path d="m6.5938-0.0078125-6.7266 6.7266 6.7441 6.4062 1.377-1.449-4.1856-3.9768h12.896v-2h-12.984l4.2931-4.293-1.414-1.414z"></path></svg><span class="govuk-pagination__link-title">Previous<span class="govuk-visually-hidden"> page</span></span>', 'prev') + '</div>';
      h += '<ul class="govuk-pagination__list">';
      for (var p = 1; p <= pages; p++) {
        if (p === 1 || p === pages || Math.abs(p - page) <= 1) {
          h += '<li class="govuk-pagination__item' + (p === page ? ' govuk-pagination__item--current' : '') + '">' + link(p, String(p)).replace('<a ', p === page ? '<a aria-current="page" aria-label="Page ' + p + '" ' : '<a aria-label="Page ' + p + '" ') + '</li>';
        } else if (Math.abs(p - page) === 2) h += '<li class="govuk-pagination__item govuk-pagination__item--ellipses">&ctdot;</li>';
      }
      h += '</ul>';
      if (page < pages) h += '<div class="govuk-pagination__next">' + link(page + 1, '<span class="govuk-pagination__link-title">Next<span class="govuk-visually-hidden"> page</span></span><svg class="govuk-pagination__icon govuk-pagination__icon--next" xmlns="http://www.w3.org/2000/svg" height="13" width="15" aria-hidden="true" focusable="false" viewBox="0 0 15 13"><path d="m8.107-0.0078125-1.4136 1.414 4.2926 4.293h-12.986v2h12.896l-4.1855 3.9766 1.377 1.4492 6.7441-6.4062-6.7246-6.7266z"></path></svg>', 'next') + '</div>';
      h += '<p class="govuk-body-s app-pager__all"><a class="govuk-link" href="?' + toQS(Object.assign({}, ST, { all: '1', page: '' })) + '" data-all="1">Show all ' + total + '</a></p>';
    }
    nav.innerHTML = h;
    $$('a', nav).forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        if (a.dataset.all) { ST.all = '1'; ST.page = ''; } else { ST.all = ''; ST.page = a.dataset.page > 1 ? a.dataset.page : ''; }
        update(); $('#f-count-wrap').scrollIntoView(); $('#results a') && $('#results a').focus({ preventScroll: true });
      });
    });
  }

  // ------------------------------------------------------------------ concept sense picker and mode banners
  function banner(res) {
    var h = '';
    var amb = res.ops.filter(function (f) { return f.op.field === 'concept' && f.sense && f.sense.ambiguous; })[0];
    if (amb) {
      h += '<div class="app-senses" role="group" aria-labelledby="senses-h"><h2 class="govuk-heading-s" id="senses-h">‘' + esc(amb.op.value) + '’ has more than one meaning in these returns. Which do you mean?</h2>' +
        '<p class="govuk-body-s">Until you choose, returns with any of these meanings are shown. Each meaning is a Wikipedia article the linker chose from the words around it.</p><ul class="app-senses__list">';
      amb.sense.pids.forEach(function (p) {
        var n = R.filter(function (r) { return r.concepts.indexOf(p) >= 0; }).length, c = IDX.concepts[p];
        h += '<li><button type="button" class="govuk-button govuk-button--secondary app-sense" data-pid="' + p + '" data-tok="' + esc(amb.op.text) + '">' + esc(c[0]) +
          ' <span class="app-muted">(' + n + ' return' + (n === 1 ? '' : 's') + (IDX.labels.areas[c[1]] ? ', ' + esc(IDX.labels.areas[c[1]]) : '') + ')</span></button></li>';
      });
      h += '</ul></div>';
    }
    if (res.like) h += '<div class="govuk-inset-text app-mode">Returns most like <a class="govuk-link" href="case/' + res.like.cid + '.html">' + res.like.cid + ' ' + esc(res.like.company) + '</a>, by the wording of their projects and the concepts they share (from the concept map). ' +
      '<a class="govuk-link" href="#" data-clear="like">Show all returns</a></div>';
    if (ST.sem) {
      var msg = !API.embed ? 'Search by meaning needs the local server (<code>uv run kg/serve.py</code>). ' : !SEM || SEM.query !== ST.sem || (!SEM.results && !SEM.error) ? 'Searching…' :
        SEM.error ? 'Could not search by meaning: ' + esc(SEM.error) + '. ' : 'Returns whose projects are closest in meaning to ‘' + esc(ST.sem) + '’ (the ' + SEM.results.length + ' closest, by embeddings). ';
      h += '<div class="govuk-inset-text app-mode" aria-live="polite">' + msg + ' <a class="govuk-link" href="#" data-clear="sem">Stop searching by meaning</a></div>';
    }
    if (!TEXT && (res.hits || res.parsed.phrases.length || res.parsed.neg.length)) h += '<p class="govuk-body-s app-muted" aria-live="polite">Searching names, findings and trade descriptions; loading the returns’ full text…</p>';
    var box = $('#mode-banner');
    box.innerHTML = h;
    $$('.app-sense', box).forEach(function (b) {
      b.addEventListener('click', function () {
        var t = IDX.concepts[b.dataset.pid][0];
        ST.q = ST.q.replace(b.dataset.tok, 'concept:"' + t + '"');
        $('#f-text').value = ST.q; ST.page = ''; update(); $('#f-text').focus();
      });
    });
    $$('[data-clear]', box).forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); ST[a.dataset.clear] = ''; if (ST.sort === 'similar' || ST.sort === 'meaning') ST.sort = ''; update(); }); });
  }

  // ------------------------------------------------------------------ suggestions while typing
  function suggest() {
    var inp = $('#f-text'), list = $('#f-suggest'), pos = inp.selectionStart || inp.value.length;
    var before = inp.value.slice(0, pos), m = before.match(/(-?)([a-z]*)(:?)("?)([^\s"]*)$/i), items = [];
    if (!m || (!m[2] && !m[5])) return close();
    var field = m[2].toLowerCase(), val = m[5].toLowerCase(), tokStart = pos - m[0].length + m[1].length;
    if (!m[3]) {
      Object.keys(OPS).filter(function (k) { return k.indexOf(field) === 0 && k !== 'id' && k !== 'benefit' && field.length >= 1; }).slice(0, 8).forEach(function (k) {
        items.push({ text: k + ':', label: '<b>' + k + ':</b> <span class="app-muted">' + esc(OPS[k]) + '</span>' });
      });
    } else if (field === 'concept' && val.length >= 2) {
      var s = senseOf(val);
      s.pids.slice(0, 8).forEach(function (p) {
        var n = DOCS[p] || 0;
        items.push({ text: 'concept:"' + ctitle(p) + '"', label: '<b>' + esc(ctitle(p)) + '</b> <span class="app-muted">' + n + ' return' + (n === 1 ? '' : 's') + (IDX.labels.areas[IDX.concepts[p][1]] ? ' · ' + esc(IDX.labels.areas[IDX.concepts[p][1]]) : '') + '</span>' });
      });
    } else if (field === 'rule') {
      Object.keys(IDX.rules).filter(function (k) { return k.toLowerCase().indexOf(val) === 0 || IDX.rules[k].title.toLowerCase().indexOf(val) >= 0; }).slice(0, 8).forEach(function (k) {
        items.push({ text: 'rule:' + k, label: '<b>' + k + '</b> ' + esc(IDX.rules[k].title) });
      });
    } else if (field === 'agent') {
      uniqAgents().filter(function (a) { return a.toLowerCase().indexOf(val) >= 0; }).slice(0, 8).forEach(function (a) { items.push({ text: 'agent:"' + a + '"', label: esc(a) }); });
    } else if (field === 'area') {
      (IDX.labels.areas || []).filter(function (a) { return a.toLowerCase().indexOf(val) >= 0; }).forEach(function (a) { items.push({ text: 'area:"' + a + '"', label: esc(a) }); });
    } else if (field === 'challenge') {
      Object.keys(IDX.labels.challenges).filter(function (k) { return (k + ' ' + IDX.labels.challenges[k]).toLowerCase().indexOf(val) >= 0; }).forEach(function (k) { items.push({ text: 'challenge:' + k, label: '<b>' + k + '</b> ' + esc(IDX.labels.challenges[k]) }); });
    } else if (field === 'sic' && val) {
      var seen = {};
      R.forEach(function (r) { if (r.sic && r.sic.indexOf(val) === 0 && !seen[r.sic]) { seen[r.sic] = 1; items.push({ text: 'sic:' + r.sic, label: '<b>' + r.sic + '</b> ' + esc((r.sic_title || '').replace(/^\d+\s*/, '')) }); } });
      items = items.slice(0, 8);
    } else if (field === 'is' || field === 'has' || field === 'fit' || field === 'sev') {
      ({ is: ['amended', 'amendment', 'amendment-up', 'original', 'linked'], has: ['pack'], fit: ['good', 'typical', 'loose', 'poor'], sev: ['high', 'medium', 'note', 'none'] })[field]
        .filter(function (v) { return v.indexOf(val) === 0; }).forEach(function (v) { items.push({ text: field + ':' + v, label: field + ':<b>' + v + '</b>' }); });
    }
    if (!items.length) return close();
    list.innerHTML = items.map(function (it, i) { return '<li role="option" id="sg-' + i + '" class="app-combo__opt" data-text="' + esc(it.text) + '">' + it.label + '</li>'; }).join('');
    list.hidden = false; inp.setAttribute('aria-expanded', 'true');
    list.dataset.start = tokStart; list.dataset.end = pos;
    $$('li', list).forEach(function (li) { li.addEventListener('mousedown', function (e) { e.preventDefault(); pick(li); }); });
    function close() { list.hidden = true; list.innerHTML = ''; inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); }
  }
  var _agents;
  function uniqAgents() { if (!_agents) { var s = {}; R.forEach(function (r) { if (r.agent) s[r.agent] = 1; }); _agents = Object.keys(s).sort(); } return _agents; }
  function pick(li) {
    var inp = $('#f-text'), list = $('#f-suggest'), a = +list.dataset.start, b = +list.dataset.end, t = li.dataset.text;
    var after = inp.value.slice(b).replace(/^[^\s]*/, '');
    inp.value = inp.value.slice(0, a) + t + (/:$/.test(t) ? '' : ' ') + after.replace(/^\s+/, '');
    var caret = a + t.length + (/:$/.test(t) ? 0 : 1);
    inp.setSelectionRange(caret, caret); inp.focus();
    list.hidden = true; inp.setAttribute('aria-expanded', 'false');
    if (/:$/.test(t)) suggest(); else { ST.q = inp.value.trim(); ST.page = ''; update(); }
  }
  function comboKeys(e) {
    var list = $('#f-suggest'), opts = $$('li', list), cur = opts.findIndex(function (o) { return o.getAttribute('aria-selected') === 'true'; });
    if (list.hidden || !opts.length) { if (e.key === 'Enter') { e.preventDefault(); go(); } return; }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      if (cur >= 0) opts[cur].setAttribute('aria-selected', 'false');
      cur = e.key === 'ArrowDown' ? (cur + 1) % opts.length : (cur <= 0 ? opts.length - 1 : cur - 1);
      opts[cur].setAttribute('aria-selected', 'true'); $('#f-text').setAttribute('aria-activedescendant', opts[cur].id);
    } else if (e.key === 'Enter') { e.preventDefault(); if (cur >= 0) pick(opts[cur]); else { list.hidden = true; go(); } }
    else if (e.key === 'Escape') { list.hidden = true; $('#f-text').setAttribute('aria-expanded', 'false'); }
  }
  function go() { ST.q = $('#f-text').value.trim(); ST.page = ''; if (ST.sort === 'relevance' && !ST.q) ST.sort = ''; update(); }

  // ------------------------------------------------------------------ SPARQL that defines the list
  function sparql(res) {
    var filters = [], browser = [], needs = {};
    F.forEach(function (f) {
      if (!f.active()) return;
      if (f.type === 'tree') { filters.push({ label: 'SIC', exprs: sicSparql() }); return; }
      if (f.sparql === null || (f.type === 'range' && !f.sparqlPath && !f.needs)) { browser.push(f.browserNote || f.label); return; }
      if (f.type === 'multi') {
        var ex = ST[f.key].map(function (v) { return f.sparql(v); });
        if (f.key === 'ch' && ST.chm === 'all') ex.forEach(function (e) { filters.push({ label: f.label, exprs: [e] }); });
        else filters.push({ label: f.label, exprs: ex });
      } else if (f.type === 'radio') filters.push({ label: f.label, exprs: [f.sparql(ST[f.key])] });
      else if (f.type === 'range') {
        var c = rc(f.key, f.unit);
        if (f.unit === 'date') {
          var e = [];
          if (c.min) e.push('?v >= "' + c.min + '"^^xsd:date');
          if (c.max) e.push('?v <= "' + c.max + '"^^xsd:date');
          filters.push({ label: f.label, exprs: ['EXISTS { ?c rdt:periodEnd ?v . FILTER(' + e.join(' && ') + ') }'] });
        } else if (f.needs === 'vq') { needs.vq = 1; filters.push({ label: f.label, exprs: ['BOUND(?vq) && ' + rangeExpr(c, '?vq')] }); }
        else filters.push({ label: f.label, exprs: [rangeSparql(f.sparqlPath, c)] });
      }
    });
    res.ops.forEach(function (f) {
      if (f.sparql === null) { browser.push(f.note || f.op.text); return; }
      if (f.needs) needs[f.needs] = 1;
      filters.push({ label: f.op.text, exprs: [f.op.neg ? '!(' + f.sparql + ')' : f.sparql] });
    });
    var p = res.parsed;
    if (p.words.length && res.hits) browser.push('words ' + p.words.map(function (w) { return '"' + w + '"'; }).join(' ') + ' (MiniSearch: all words, prefixes, small typos)');
    if (p.phrases.length) browser.push('phrases ' + p.phrases.map(function (w) { return '"' + w + '"'; }).join(' '));
    if (p.neg.length) browser.push('without ' + p.neg.join(', '));
    if (ST.like) browser.push('returns most like ' + ST.like + ' (concept map similarity)');
    if (ST.sem) browser.push('closest in meaning to "' + ST.sem + '" (embeddings, local server)');
    var q = PFX + 'SELECT ?cid ?company WHERE {\n  ?c a rdt:RDClaim ; rdt:claimId ?cid ; rdt:claimant/rdfs:label ?company .\n';
    if (needs.vq) q += '  ?c rdt:totalQualifyingExpenditure ?qe .\n  OPTIONAL { { SELECT ?c (SUM(?a) AS ?vs) WHERE { SELECT DISTINCT ?c ?rid ?m ?a WHERE {\n      ?f rdt:aboutClaim ?c ; rdt:rule/rdt:ruleId ?rid ; rdt:message ?m ; rdt:valueAtStake ?a . FILTER(?a > 0) } } GROUP BY ?c } }\n  BIND(IF(?vs < ?qe, ?vs, ?qe) AS ?vq)\n';
    if (needs.score) q += '  OPTIONAL { { SELECT ?c (SUM(?w) AS ?score) WHERE { SELECT DISTINCT ?c ?rid ?w WHERE {\n      ?f rdt:aboutClaim ?c ; rdt:rule ?r . ?r rdt:ruleId ?rid ; rdt:severity ?s . BIND(IF(?s = 3, 6, IF(?s = 2, 3, 1)) AS ?w) } } GROUP BY ?c } }\n';
    filters.forEach(function (x) {
      if (!x.exprs.length) return;
      q += '  # ' + x.label.replace(/\n/g, ' ') + '\n  FILTER(' + (x.exprs.length > 1 ? '\n    ' + x.exprs.join('\n    || ') + '\n  ' : x.exprs[0]) + ')\n';
    });
    browser.forEach(function (b) { q += '  # applied in the browser only: ' + b + '\n'; });
    q += '}\nORDER BY ?cid';
    $('#how-sparql').textContent = q;
    $('#how-run').href = 'query.html?q=' + encodeURIComponent(q);
    return q;
  }

  // ------------------------------------------------------------------ views, columns, CSV
  function views() {
    var saved = [];
    try { saved = JSON.parse(load('rdcase-views') || '[]'); } catch (e) { saved = []; }
    var here = toQS(ST, { noPage: true });
    var h = '<details class="app-facet app-views__box"' + (saved.length ? ' open' : '') + ' id="views-box"><summary class="app-facet__summary"><span class="app-facet__name">Views</span></summary><div class="app-facet__body">';
    if (saved.length) {
      h += '<h3 class="govuk-heading-s govuk-!-margin-bottom-1">Your saved views</h3><ul class="govuk-list app-views__list">';
      saved.forEach(function (v, i) {
        h += '<li' + (v.qs === here ? ' class="is-current"' : '') + '><a class="govuk-link" href="index.html' + (v.qs ? '?' + esc(v.qs) : '') + '" data-qs="' + esc(v.qs) + '">' + esc(v.name) + '</a> ' +
          '<button type="button" class="app-linkbtn" data-rm="' + i + '">Remove<span class="govuk-visually-hidden"> ' + esc(v.name) + '</span></button></li>';
      });
      h += '</ul>';
    }
    h += '<h3 class="govuk-heading-s govuk-!-margin-bottom-1">Starter views</h3><ul class="govuk-list app-views__list">';
    IDX.starter_views.forEach(function (v) {
      h += '<li' + (v.query === here ? ' class="is-current"' : '') + '><a class="govuk-link" href="index.html?' + esc(v.query) + '" data-qs="' + esc(v.query) + '" data-view="' + v.id + '">' + esc(v.name) + '</a><br><span class="govuk-body-s app-muted">' + esc(v.description) + '</span></li>';
    });
    h += '</ul></div></details>';
    $('#views').innerHTML = h;
    $$('#views a[data-qs]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); ST = parseQS(a.dataset.qs); $('#f-text').value = ST.q; renderFacets(); update(); closeDrawer(); $('#filter-layout').scrollIntoView(); });
    });
    $$('#views [data-rm]').forEach(function (b) {
      b.addEventListener('click', function () { saved.splice(+b.dataset.rm, 1); store('rdcase-views', JSON.stringify(saved)); views(); $('#tool-status').textContent = 'View removed.'; });
    });
  }
  function saveView() {
    var name = $('#save-name').value.trim();
    if (!name) { $('#save-name').focus(); return; }
    var saved = [];
    try { saved = JSON.parse(load('rdcase-views') || '[]'); } catch (e) { saved = []; }
    saved = saved.filter(function (v) { return v.name !== name; });
    saved.unshift({ name: name, qs: toQS(ST, { noPage: true }), saved: new Date().toISOString() });
    store('rdcase-views', JSON.stringify(saved));
    $('#save-form').hidden = true; $('#save-view').setAttribute('aria-expanded', 'false');
    $('#tool-status').textContent = 'Saved ‘' + name + '’. It is under Views, in this browser only.';
    views();
  }
  function columns() {
    var cur = ST.cols.length ? ST.cols : DEFAULT_COLS;
    $('#cols-list').innerHTML = Object.keys(COLS).map(function (k, i) {
      return '<div class="govuk-checkboxes__item"><input class="govuk-checkboxes__input" type="checkbox" id="col-' + k + '" value="' + k + '"' + (cur.indexOf(k) >= 0 ? ' checked' : '') + '><label class="govuk-label govuk-checkboxes__label" for="col-' + k + '">' + esc(COLS[k].label) + '</label></div>';
    }).join('');
    $$('#cols-list input').forEach(function (i) {
      i.addEventListener('change', function () {
        ST.cols = Object.keys(COLS).filter(function (k) { return $('#col-' + k).checked; });
        if (ST.cols.join() === DEFAULT_COLS.join()) ST.cols = [];
        update();
      });
    });
  }
  function csv() {
    var res = run(), rows = sortRows(res).map(function (x) { return x.r; }).filter(function (r, i, a) { return a.indexOf(r) === i; });
    var head = ['Return', 'Company', 'Period start', 'Period end', 'Scheme', 'Qualifying expenditure', 'Relief claimed', 'Value in question', 'Score',
      'Highest severity', 'Rules', 'Agent', 'SIC code', 'SIC fit', 'Linked returns', 'My status', 'Link'];
    var base = location.href.replace(/index\.html.*$|\?.*$/, '').replace(/\/?$/, '/');
    function q(v) { v = v == null ? '' : String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
    var lines = ['# R&D relief returns; filters: ' + (summary(res) || 'none') + '; ' + rows.length + ' returns; exported ' + new Date().toISOString().slice(0, 16).replace('T', ' ') + '; ' + location.href, head.join(',')];
    rows.forEach(function (r) {
      lines.push([r.cid, r.company, r.start, r.end, IDX.labels.schemes[r.scheme] || r.scheme, r.qe, r.benefit, r.value_in_question, r.score, SEVL[r.max_severity],
        r.rules.join(' '), r.agent, r.sic, r.fit, r.linked.join(' '), STATUS[statusOf(r.cid)], base + 'case/' + r.cid + '.html'].map(q).join(','));
    });
    var blob = new Blob([lines.join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' }), a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'rd-returns-' + new Date().toISOString().slice(0, 10) + '.csv';
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    $('#tool-status').textContent = 'Downloaded ' + rows.length + ' returns as CSV.';
  }
  function summary(res) { return $$('#selected-list button').map(function (b) { return b.textContent.replace(/^Remove filter /, '').replace(/ ✕$/, ''); }).concat(res.parsed.words.length ? ['words: ' + res.parsed.words.join(' ')] : []).join('; '); }

  // ------------------------------------------------------------------ semantic search (local server only)
  function semFetch() {
    if (!ST.sem || !API.embed || (SEM && SEM.query === ST.sem)) return;
    var q = ST.sem;
    SEM = { query: q, results: null };
    fetch('/api/embed_search?q=' + encodeURIComponent(q) + '&k=30').then(function (r) { return r.json(); }).then(function (j) {
      if (SEM.query !== q) return;
      SEM = j.error ? { query: q, error: j.error, results: [] } : { query: q, results: j.results };
      update();
    }).catch(function (e) { SEM = { query: q, error: String(e), results: [] }; update(); });
  }

  // ------------------------------------------------------------------ drawer (phones)
  function openDrawer() { var f = $('#filters'); f.classList.add('is-open'); document.body.classList.add('app-drawer-open'); $('#filters-open').setAttribute('aria-expanded', 'true'); $('.app-filter__title', f).setAttribute('tabindex', '-1'); $('.app-filter__title', f).focus(); }
  function closeDrawer() { var f = $('#filters'); if (!f.classList.contains('is-open')) return; f.classList.remove('is-open'); document.body.classList.remove('app-drawer-open'); $('#filters-open').setAttribute('aria-expanded', 'false'); $('#filters-open').focus(); }

  // ------------------------------------------------------------------ main
  var CUR = null;
  function update() {
    semFetch();
    var res = run();
    CUR = res;
    updateFacets(res);
    tags(res);
    banner(res);
    render(res);
    sparql(res);
    var so = $('#f-sort'), auto = res.likeMap ? 'similar' : res.semMap || ST.sem ? 'meaning' : res.hits ? 'relevance' : '';
    so.innerHTML = (auto ? '<option value="">' + { similar: 'Most similar first', meaning: 'Closest in meaning first', relevance: 'Best match first' }[auto] + '</option>' : '') +
      SORTS.map(function (s) { return '<option value="' + s[0] + '">' + s[1] + '</option>'; }).join('');
    so.value = ST.sort || (auto ? '' : 'score');
    $('#f-group').value = ST.group || '';
    sync();
  }
  function start(idx) {
    prepare(idx);
    ST = parseQS(location.search);
    buildFacets();
    $('#search').hidden = false; $('#filter-layout').hidden = false; $('#static-list').hidden = true;
    $('#f-text').value = ST.q;
    renderFacets(); views(); columns();
    var inp = $('#f-text'), live = debounce(function () { if (inp.value.trim() !== ST.q) go(); }, 250);
    inp.addEventListener('input', function () { suggest(); live(); });
    inp.addEventListener('keydown', comboKeys);
    inp.addEventListener('blur', function () { setTimeout(function () { $('#f-suggest').hidden = true; inp.setAttribute('aria-expanded', 'false'); }, 150); });
    $('#f-go').addEventListener('click', go);
    $('#f-sort').addEventListener('change', function () { ST.sort = this.value === 'score' && !CUR.hits && !CUR.likeMap && !ST.sem ? '' : this.value; ST.page = ''; update(); });
    $('#f-group').addEventListener('change', function () { ST.group = this.value; ST.page = ''; update(); });
    $('#filter-form').addEventListener('submit', function (e) { e.preventDefault(); update(); closeDrawer(); });
    $('#filters-open').addEventListener('click', openDrawer);
    $('#filters-close').addEventListener('click', closeDrawer);
    $('#filters-done').addEventListener('click', closeDrawer);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDrawer(); });
    $('#clear-all').addEventListener('click', function (e) { e.preventDefault(); var keep = { cols: ST.cols, group: ST.group }; ST = blank(); ST.cols = keep.cols; ST.group = keep.group; inp.value = ''; renderFacets(); update(); inp.focus(); });
    $('#csv').addEventListener('click', csv);
    $('#save-view').addEventListener('click', function () { var f = $('#save-form'); f.hidden = !f.hidden; this.setAttribute('aria-expanded', String(!f.hidden)); if (!f.hidden) $('#save-name').focus(); });
    $('#save-ok').addEventListener('click', saveView);
    $('#save-name').addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); saveView(); } });
    $('#f-sem-go').addEventListener('click', function () { ST.sem = $('#f-sem').value.trim(); ST.page = ''; ST.sort = ''; update(); });
    $('#f-sem').addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); $('#f-sem-go').click(); } });
    addEventListener('storage', function (e) { if (/^rdcase-(status|views)/.test(e.key || '')) { views(); update(); } });
    addEventListener('pageshow', function (e) { if (e.persisted) update(); });   // back from a case page: statuses may have changed
    update();
    // optional: search by meaning, only when the local server offers it
    if (location.protocol.indexOf('http') === 0) {
      fetch('/api/status').then(function (r) { return r.ok ? r.json() : { routes: [] }; }).then(function (j) {
        API.embed = (j.routes || []).indexOf('/api/embed_search') >= 0;
        $('#sem').hidden = !API.embed;
        if (ST.sem) { $('#f-sem').value = ST.sem; $('#sem-details').open = true; }
        if (ST.sem) update();
      }).catch(function () { if (ST.sem) update(); });
    }
    if (matchMedia('(min-width: 48em)').matches) setTimeout(function () { loadText().then(function () { (window.requestIdleCallback || setTimeout)(function () { ms(); }); }); }, 300);
  }
  function init(url) {
    TEXT_URL = url.replace(/[^/]*$/, 'search_text.json');
    fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(start).catch(function () {
      if (window.SEARCH_INDEX) return start(window.SEARCH_INDEX);
      var s = document.createElement('script');   // opened from disk (file://): the same index as a script
      s.src = url.replace(/\.json$/, '.js');
      s.onload = function () { start(window.SEARCH_INDEX); };
      document.head.appendChild(s);
    });
  }
  return { init: init, ready: function () { return !!CUR; }, textReady: function () { return !!TEXT; }, results: function () { return LAST.map(function (r) { return r.cid; }); }, sparql: function () { return $('#how-sparql').textContent; }, state: function () { return ST; } };
})();
