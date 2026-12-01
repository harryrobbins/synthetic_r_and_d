/* Caseworker prototype: worklist filters, network view, case notes, SPARQL console. No dependencies. */
var App = (function () {
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  function worklist() {
    var rows = $$('#worklist tbody tr');
    var f = { t: $('#f-text'), ch: $('#f-challenge'), sev: $('#f-sev'), co: $('#f-cohort') };
    var params = new URLSearchParams(location.search);
    if (params.get('challenge')) f.ch.value = params.get('challenge');
    function apply() {
      var t = f.t.value.trim().toLowerCase(), ch = f.ch.value, sev = +f.sev.value, co = f.co.value, n = 0;
      rows.forEach(function (r) {
        var ok = (!t || r.dataset.text.indexOf(t) >= 0) && (!ch || (' ' + r.dataset.ch + ' ').indexOf(' ' + ch + ' ') >= 0)
          && (+r.dataset.sev >= sev) && (!co || r.dataset.cohort === co);
        r.hidden = !ok; if (ok) n++;
      });
      $('#f-count').textContent = n;
    }
    ['input', 'change'].forEach(function (e) { Object.keys(f).forEach(function (k) { f[k].addEventListener(e, apply); }); });
    apply();
    var tbody = $('#worklist tbody');
    $$('.app-sort').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var th = btn.parentNode, key = btn.dataset.key, desc = th.getAttribute('aria-sort') !== 'descending';
        $$('#worklist th[aria-sort]').forEach(function (h) { h.setAttribute('aria-sort', 'none'); });
        th.setAttribute('aria-sort', desc ? 'descending' : 'ascending');
        rows.sort(function (a, b) { return (desc ? -1 : 1) * (+a.dataset[key] - +b.dataset[key]); });
        rows.forEach(function (r) { tbody.appendChild(r); });
      });
    });
  }

  var COLOURS = { Company: '#257de0', Person: '#f47230', Address: '#00b894', BankAccount: '#f2a600', Identifier: '#ee7fac', TaxAgent: '#008a17', RDClaim: '#6a4ce2' };

  function network() {
    var el = $('#network-data'); if (!el) return;
    var data = JSON.parse(el.textContent), svg = $('#network');
    var W = svg.clientWidth || 800, H = svg.clientHeight || 520, NS = 'http://www.w3.org/2000/svg';
    var byId = {}, nodes = data.nodes.map(function (n, i) {
      var a = 2 * Math.PI * i / data.nodes.length;
      var o = { id: n.id, label: n.label, type: n.type, centre: !!n.centre, x: W / 2 + (n.centre ? 0 : Math.cos(a) * W / 3), y: H / 2 + (n.centre ? 0 : Math.sin(a) * H / 3), vx: 0, vy: 0, deg: 0 };
      byId[n.id] = o; return o;
    });
    var edges = data.edges.filter(function (e) { return byId[e.s] && byId[e.o] && e.s !== e.o; }).map(function (e) {
      byId[e.s].deg++; byId[e.o].deg++; return { s: byId[e.s], o: byId[e.o], rel: e.rel };
    });
    var tip = document.createElement('div'); tip.className = 'app-tip'; document.body.appendChild(tip);
    var gl = document.createElementNS(NS, 'g'), gn = document.createElementNS(NS, 'g');
    svg.appendChild(gl); svg.appendChild(gn);
    edges.forEach(function (e) {
      e.el = document.createElementNS(NS, 'line');
      if (e.rel === 'also linked to' || e.rel === 'files claim') e.el.setAttribute('class', 'is-shared');
      gl.appendChild(e.el);
    });
    nodes.forEach(function (n) {
      var g = document.createElementNS(NS, 'g'), c = document.createElementNS(NS, 'circle'), t = document.createElementNS(NS, 'text');
      var r = n.centre ? 12 : (n.type === 'Company' || n.type === 'RDClaim' ? 9 : 6);
      c.setAttribute('r', r); c.setAttribute('fill', COLOURS[n.type] || '#505a5f'); if (n.centre) c.setAttribute('class', 'is-centre');
      t.setAttribute('x', r + 4); t.setAttribute('y', 4);
      t.textContent = n.label.length > 30 ? n.label.slice(0, 28) + '…' : n.label;
      g.appendChild(c); g.appendChild(t); gn.appendChild(g); n.el = g;
      g.addEventListener('mousemove', function (ev) {
        var rels = edges.filter(function (e) { return e.s === n || e.o === n; }).map(function (e) { return (e.s === n ? '→ ' + e.rel + ' ' + e.o.label : '← ' + e.rel + ' ' + e.s.label); });
        tip.innerHTML = '<strong></strong><br><span></span>'; tip.firstChild.textContent = n.label + ' (' + n.type + ')';
        tip.lastChild.textContent = rels.slice(0, 8).join(' · '); tip.style.display = 'block';
        tip.style.left = (ev.clientX + 14) + 'px'; tip.style.top = (ev.clientY + 14) + 'px';
      });
      g.addEventListener('mouseleave', function () { tip.style.display = 'none'; });
      g.addEventListener('mousedown', function (ev) { drag = n; ev.preventDefault(); });
    });
    var drag = null;
    svg.addEventListener('mousemove', function (ev) { if (!drag) return; var b = svg.getBoundingClientRect(); drag.x = ev.clientX - b.left; drag.y = ev.clientY - b.top; drag.fixed = true; alpha = Math.max(alpha, 0.3); });
    window.addEventListener('mouseup', function () { drag = null; });
    var alpha = 1;
    function tick() {
      var k = Math.sqrt(W * H / Math.max(nodes.length, 1)) * 0.55;
      for (var i = 0; i < nodes.length; i++) for (var j = i + 1; j < nodes.length; j++) {
        var a = nodes[i], b = nodes[j], dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy + 0.01, f = Math.min(k * k / d2 * 0.05, 2) * alpha;
        a.vx += dx * f; a.vy += dy * f; b.vx -= dx * f; b.vy -= dy * f;
      }
      edges.forEach(function (e) {
        var dx = e.o.x - e.s.x, dy = e.o.y - e.s.y, d = Math.sqrt(dx * dx + dy * dy) + 0.01, f = (d - k * 0.9) / d * 0.04 * alpha;
        e.s.vx += dx * f; e.s.vy += dy * f; e.o.vx -= dx * f; e.o.vy -= dy * f;
      });
      nodes.forEach(function (n) {
        n.vx += (W / 2 - n.x) * 0.004 * alpha; n.vy += (H / 2 - n.y) * 0.004 * alpha;
        if (n.centre && !n.fixed) { n.x += (W / 2 - n.x) * 0.1; n.y += (H / 2 - n.y) * 0.1; }
        if (!n.fixed) { n.x += n.vx; n.y += n.vy; }
        n.vx *= 0.6; n.vy *= 0.6;
        n.x = Math.max(16, Math.min(W - 160, n.x)); n.y = Math.max(16, Math.min(H - 16, n.y));
        n.el.setAttribute('transform', 'translate(' + n.x.toFixed(1) + ',' + n.y.toFixed(1) + ')');
      });
      edges.forEach(function (e) { e.el.setAttribute('x1', e.s.x); e.el.setAttribute('y1', e.s.y); e.el.setAttribute('x2', e.o.x); e.el.setAttribute('y2', e.o.y); });
      alpha *= 0.985;
      if (alpha > 0.02 || drag) requestAnimationFrame(tick); else alpha = 0.02;
    }
    svg.addEventListener('mousedown', function () { if (alpha <= 0.02) { alpha = 0.3; requestAnimationFrame(tick); } });
    tick();
  }

  function subnav() {
    var links = $$('.app-subnav__list a'), secs = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    function on() {
      var y = window.scrollY + 120, cur = 0;
      secs.forEach(function (s, i) { if (s && s.offsetTop <= y) cur = i; });
      links.forEach(function (a, i) { a.classList.toggle('is-active', i === cur); });
    }
    window.addEventListener('scroll', on, { passive: true }); on();
  }

  function notes() {
    var cid = $('.app-case').dataset.cid, ta = $('#notes-text'), key = 'rdcase-notes-' + cid;
    ta.value = localStorage.getItem(key) || '';
    ta.addEventListener('input', function () { localStorage.setItem(key, ta.value); });
    // my status (not started / in progress / closed): a worklist filter, kept in this browser like the notes
    var skey = 'rdcase-status-' + cid, names = { none: 'Not started', progress: 'In progress', closed: 'Closed' };
    function showStatus() {
      var v = localStorage.getItem(skey) || 'none', r = document.getElementById('status-' + v);
      if (r) r.checked = true;
      if ($('#status-label')) $('#status-label').textContent = names[v];
    }
    $$('input[name="case-status"]').forEach(function (r) {
      r.addEventListener('change', function () {
        if (r.value === 'none') localStorage.removeItem(skey); else localStorage.setItem(skey, r.value);
        showStatus();
      });
    });
    showStatus();
    $('#copy-summary').addEventListener('click', function () {
      var s = JSON.parse($('#case-summary').textContent), sev = { 3: 'HIGH', 2: 'MEDIUM', 1: 'NOTE' };
      var lines = ['R&D relief return ' + s.cid + ': ' + s.company, 'Period ' + s.period + '; scheme ' + s.scheme + '; QE ' + s.qe + '; relief claimed ' + s.benefit, 'Triage score ' + s.score, '', 'Findings:'];
      s.findings.forEach(function (m, i) { lines.push('- [' + sev[s.sev[i]] + '] ' + s.rules[i] + ' ' + s.titles[i] + ': ' + m + ' (Basis: ' + s.legal[i] + ')'); });
      if (ta.value.trim()) { lines.push('', 'Caseworker notes:', ta.value.trim()); }
      lines.push('', 'Risk indicators from the R&D knowledge graph prototype (synthetic data); to be tested against evidence.', location.href);
      navigator.clipboard.writeText(lines.join('\n')).then(function () { $('#copy-status').textContent = 'Copied ' + s.findings.length + ' findings to the clipboard.'; },
        function () { $('#copy-status').textContent = 'Could not copy (clipboard blocked).'; });
    });
    $('#copy-request').addEventListener('click', function () {
      var s = JSON.parse($('#case-summary').textContent);
      var lines = ['Information request: R&D relief return ' + s.cid + ', ' + s.company + ' (' + s.period + ')', '',
        'To help us check this claim, please provide:'];
      s.asks.forEach(function (a, i) { lines.push((i + 1) + '. ' + a); });
      lines.push('', 'DRAFT generated from risk indicators (synthetic data prototype). Review before sending.');
      navigator.clipboard.writeText(lines.join('\n')).then(function () { $('#copy-status').textContent = 'Copied a draft request with ' + s.asks.length + ' items.'; },
        function () { $('#copy-status').textContent = 'Could not copy (clipboard blocked).'; });
    });
  }

  // concepts and trade: tooltips on linked words, the small map lit from the text and back, and the zoom into the full map
  function concepts() {
    var sec = $('#concepts');
    if (!sec) return;
    var tip = document.createElement('div');
    tip.className = 'app-tip'; tip.hidden = true; tip.setAttribute('role', 'tooltip');
    document.body.appendChild(tip);
    function light(u, on) {
      $$('[data-u="' + u + '"]', sec).forEach(function (el) { el.classList.toggle('is-hot', on); });
    }
    function show(el) {
      tip.textContent = el.getAttribute('data-tip') || '';
      tip.hidden = false;
      var r = el.getBoundingClientRect();
      tip.style.left = Math.max(8, Math.min(innerWidth - tip.offsetWidth - 8, r.left)) + 'px';
      tip.style.top = (r.bottom + 6 + tip.offsetHeight > innerHeight ? r.top - tip.offsetHeight - 6 : r.bottom + 6) + 'px';
    }
    $$('.app-mark, .app-cmap__node', sec).forEach(function (el) {
      var u = el.getAttribute('data-u');
      function on() { if (el.classList.contains('app-mark')) show(el); if (u) light(u, true); }
      function off() { tip.hidden = true; if (u) light(u, false); }
      el.addEventListener('mouseenter', on); el.addEventListener('focus', on);
      el.addEventListener('mouseleave', off); el.addEventListener('blur', off);
    });
    // a click on a dot finds the word in the text
    $$('.app-cmap__node', sec).forEach(function (el) {
      el.addEventListener('click', function () {
        var m = $('.app-mark[data-u="' + el.getAttribute('data-u') + '"]', sec);
        if (!m) return;
        var d = m.closest('details'); if (d) d.open = true;
        m.scrollIntoView({ block: 'center', behavior: 'smooth' }); m.focus({ preventScroll: true });
      });
    });
    // zoom: grow the small map from the claim's ring, then open the full map at the same spot
    var btn = $('#cmap-zoom'), fig = $('#cmap');
    if (btn && fig) btn.addEventListener('click', function (e) {
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      e.preventDefault();
      var svg = $('svg', fig), ring = $('.app-cmap__claim', fig);
      if (ring) {
        var vb = svg.viewBox.baseVal;
        svg.style.transformOrigin = (ring.cx.baseVal.value / vb.width * 100) + '% ' + (ring.cy.baseVal.value / vb.height * 100) + '%';
      }
      svg.style.transform = 'scale(7)';
      fig.classList.add('is-zooming');
      setTimeout(function () { location.href = btn.getAttribute('href'); }, 620);
    });
    addEventListener('pageshow', function () {
      if (!fig) return;
      fig.classList.toggle('is-zooming', false);
      $('svg', fig).style.transform = '';
    });
  }

  // evidence links: #q=<text> highlights that passage (opening its <details>), #project-N opens a project's text
  function norm(s) { return s.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, '-').replace(/\s+/g, ' ').toLowerCase(); }
  function highlight(root, text) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var nodes = [], full = '', map = [], n;
    while ((n = walker.nextNode())) {
      if (n.parentNode.closest('script, style, .app-findings')) continue;
      var raw = n.nodeValue;
      for (var i = 0; i < raw.length; i++) {
        var ch = /\s/.test(raw[i]) ? ' ' : raw[i];
        if (ch === ' ' && full.slice(-1) === ' ') continue;
        full += ch; map.push([nodes.length, i]);
      }
      nodes.push(n);
    }
    var hay = norm(full), needle = norm(text).trim(), at = hay.indexOf(needle);
    // a quote cut short or lightly reworded by the reader: fall back to its opening words
    while (at < 0 && needle.length > 24) {
      needle = needle.slice(0, Math.floor(needle.length * 0.6));
      at = hay.indexOf(needle);
    }
    if (at < 0 || !needle) return null;
    var a = map[at], b = map[Math.min(map.length - 1, at + needle.length - 1)], first = null;
    for (var k = a[0]; k <= b[0]; k++) {
      var node = nodes[k], s = k === a[0] ? a[1] : 0, e = k === b[0] ? b[1] + 1 : node.nodeValue.length;
      if (e <= s) continue;
      var mid = node.splitText(s);
      mid.splitText(e - s);
      var mark = document.createElement('mark');
      mark.className = 'app-ev';
      mid.parentNode.replaceChild(mark, mid);
      mark.appendChild(mid);
      if (!first) first = mark;
    }
    return first;
  }
  function openTo(el) {
    for (var d = el.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true;
  }
  function evidence() {
    function go() {
      var h = location.hash.slice(1);
      $$('mark.app-ev').forEach(function (m) { m.outerHTML = m.innerHTML; });
      if (h.indexOf('q=') === 0) {
        var text = decodeURIComponent(h.slice(2));
        var root = $('#text') || $('#pack') || document.body;
        var m = highlight(root, text) || highlight(document.querySelector('main') || document.body, text);
        if (m) {
          openTo(m); m.setAttribute('tabindex', '-1');
          setTimeout(function () { m.scrollIntoView({ block: 'center' }); m.focus({ preventScroll: true }); }, 30);
        }
      } else if (/^project-\d+$/.test(h)) {
        var d = document.getElementById(h);
        if (d) { d.open = true; d.scrollIntoView(); }
      }
    }
    go();
    addEventListener('hashchange', go);
  }

  function casePage() { network(); subnav(); notes(); concepts(); evidence(); }

  var EXAMPLES = {
    ex1: 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nSELECT DISTINCT ?a ?b ?how WHERE {\n  ?ca rdt:claimant ?x . ?cb rdt:claimant ?y . FILTER(STR(?x) < STR(?y))\n  ?x rdt:linkedCompany ?y ; rdt:linkedVia ?how .\n  ?x rdfs:label ?a . ?y rdfs:label ?b .\n} ORDER BY ?a',
    ex2: 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nSELECT ?claim ?msg WHERE {\n  ?f rdt:rule <https://rdtax.example/id/rule/R06> ; rdt:aboutClaim/rdt:claimId ?claim ; rdt:message ?msg .\n}',
    ex3: 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nSELECT ?rule ?title (COUNT(DISTINCT ?c) AS ?returns) WHERE {\n  ?r a rdt:RiskRule ; rdt:ruleId ?rule ; rdfs:label ?title .\n  OPTIONAL { ?f rdt:rule ?r ; rdt:aboutClaim ?c }\n} GROUP BY ?rule ?title ORDER BY DESC(?returns)',
    ex4: 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nSELECT ?claim ?project ?years ?baselineRepeat WHERE {\n  ?c rdt:claimId ?claim ; rdt:hasProject ?p . ?p rdfs:label ?project ; rdt:yearsClaimedToDate ?years ; rdt:baselineJaccardPrev ?baselineRepeat .\n  FILTER(?years >= 3)\n} ORDER BY DESC(?baselineRepeat) LIMIT 50',
    ex5: 'PREFIX rdt: <https://rdtax.example/ontology#>\nPREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\nSELECT ?agent (COUNT(DISTINCT ?c) AS ?returns) (COUNT(DISTINCT ?ch) AS ?withHigh) WHERE {\n  ?c rdt:preparedBy/rdfs:label ?agent .\n  OPTIONAL { ?f rdt:aboutClaim ?c ; rdt:rule/rdt:severity 3 . BIND(?c AS ?ch) }\n} GROUP BY ?agent ORDER BY DESC(?withHigh)'
  };

  function queryPage() {
    var lib = JSON.parse($('#q-library').textContent).queries, sel = $('#q-example'), ta = $('#q-text');
    function load() { ta.value = EXAMPLES[sel.value] || (lib[sel.value] && lib[sel.value].text) || ''; }
    sel.addEventListener('change', load); load();
    var online = location.protocol.indexOf('http') === 0;
    if (online) $('#sparql-offline').hidden = true;
    $('#q-run').addEventListener('click', function () {
      if (!online) { $('#q-status').textContent = 'Start the local server to run queries (see above).'; return; }
      var q = ta.value.split('$claim').join('<https://rdtax.example/id/claim/' + $('#q-claim').value.trim() + '>');
      $('#q-status').textContent = 'Running…'; var t0 = performance.now();
      fetch('/sparql', { method: 'POST', headers: { 'Content-Type': 'application/sparql-query' }, body: q })
        .then(function (r) { return r.json(); }).then(function (j) {
          if (j.error) { $('#q-status').textContent = 'Error: ' + j.error; $('#q-result').innerHTML = ''; return; }
          $('#q-status').textContent = j.rows.length + ' rows in ' + Math.round(performance.now() - t0) + ' ms' + (j.truncated ? ' (first 500 shown)' : '');
          var t = document.createElement('table'); t.className = 'govuk-table app-small';
          var h = t.createTHead().insertRow(); j.vars.forEach(function (v) { var th = document.createElement('th'); th.className = 'govuk-table__header'; th.textContent = v; h.appendChild(th); });
          var b = t.createTBody(); j.rows.forEach(function (r) { var tr = b.insertRow(); j.vars.forEach(function (v) { var td = tr.insertCell(); td.className = 'govuk-table__cell'; td.textContent = r[v] == null ? '' : r[v]; }); });
          $('#q-result').innerHTML = ''; $('#q-result').appendChild(t);
        }).catch(function (e) { $('#q-status').textContent = 'Error: ' + e; });
    });
    // opened from a finding's "Trace in the graph" link: show that query and run it
    var given = new URLSearchParams(location.search).get('q');
    if (given) { ta.value = given; sel.value = ''; $('#q-run').click(); }
  }
  return { worklist: worklist, casePage: casePage, queryPage: queryPage, evidence: evidence };
})();
