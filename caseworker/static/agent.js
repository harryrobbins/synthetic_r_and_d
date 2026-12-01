/* Case assistant: a chat drawer that asks the server-side agent (kg/agent) questions about a return.
   Appears only when the server offers /api/agent and has a model configured. Answers stream in as events:
   tool calls ("What I looked at"), charts (Vega-Lite, drawn from data the tools returned), and the answer, whose
   [c3] citations become links to the evidence. Conversations are kept per return in this browser. */
(function () {
  'use strict';
  var ROOT = window.APP_ROOT || '';
  var caseEl = document.querySelector('.app-case');
  var CLAIM = caseEl ? caseEl.dataset.cid : null;
  var KEY = 'rdagent-' + (CLAIM || 'worklist');
  var cfg = null, busy = false, state = load();

  function $(s, r) { return (r || document).querySelector(s); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || { turns: [], cites: {}, model: null }; } catch (e) { return { turns: [], cites: {}, model: null }; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify({ turns: state.turns.slice(-20), cites: state.cites, model: state.model })); } catch (e) { /* full */ } }

  fetch('/api/agent/config' + (CLAIM ? '?claim=' + encodeURIComponent(CLAIM) : ''))
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (c) { if (c && c.available) { cfg = c; build(); } })
    .catch(function () { /* static site: no assistant */ });

  // ------------------------------------------------------------------ layout
  var drawer, log, input, modelSel;
  function build() {
    var btn = el('button', 'app-agent-open', '<span aria-hidden="true">✦</span> Ask about ' + (CLAIM ? 'this return' : 'these returns'));
    btn.type = 'button';
    btn.setAttribute('aria-controls', 'agent-drawer');
    document.body.appendChild(btn);
    drawer = el('section', 'app-agent');
    drawer.id = 'agent-drawer';
    drawer.setAttribute('aria-label', 'Case assistant');
    drawer.hidden = true;
    drawer.innerHTML =
      '<div class="app-agent__head"><h2 class="govuk-heading-s">Case assistant' + (CLAIM ? ' · ' + esc(CLAIM) : '') + '</h2>' +
      '<label class="govuk-visually-hidden" for="agent-model">Model</label><select class="govuk-select app-agent__model" id="agent-model"></select>' +
      '<button type="button" class="app-agent__close" aria-label="Close the assistant">✕</button></div>' +
      '<p class="app-agent__note">Answers come from the knowledge graph, with each fact linked to its evidence. Check the evidence before relying on it. Synthetic data only.</p>' +
      '<div class="app-agent__log" aria-live="polite"></div>' +
      '<form class="app-agent__form"><label class="govuk-visually-hidden" for="agent-q">Your question</label>' +
      '<textarea class="govuk-textarea" id="agent-q" rows="2" placeholder="Ask about ' + (CLAIM ? 'this return' : 'the returns') + '…"></textarea>' +
      '<div class="app-agent__actions"><button type="submit" class="govuk-button govuk-!-margin-bottom-0" data-module="govuk-button">Ask</button>' +
      '<button type="button" class="govuk-button govuk-button--secondary govuk-!-margin-bottom-0 app-agent__clear">New conversation</button></div></form>';
    document.body.appendChild(drawer);
    log = $('.app-agent__log', drawer); input = $('#agent-q', drawer); modelSel = $('#agent-model', drawer);
    cfg.models.forEach(function (m) { var o = el('option', null, esc(m.label)); o.value = m.key; modelSel.appendChild(o); });
    modelSel.value = state.model && cfg.models.some(function (m) { return m.key === state.model; }) ? state.model : cfg.default;
    modelSel.addEventListener('change', function () { state.model = modelSel.value; save(); });
    btn.addEventListener('click', function () { drawer.hidden = false; btn.hidden = true; document.body.classList.add('app-agent-on'); input.focus(); });
    $('.app-agent__close', drawer).addEventListener('click', function () { drawer.hidden = true; btn.hidden = false; document.body.classList.remove('app-agent-on'); btn.focus(); });
    $('.app-agent__clear', drawer).addEventListener('click', function () { state = { turns: [], cites: {}, model: modelSel.value }; save(); log.innerHTML = ''; welcome(); });
    $('form', drawer).addEventListener('submit', function (e) { e.preventDefault(); ask(input.value); });
    input.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(input.value); } });
    if (state.turns.length) state.turns.forEach(function (t) { t.role === 'user' ? userBubble(t.content) : restoreAnswer(t); });
    welcome();
    if (location.hash === '#ask') btn.click();
  }

  function welcome() {
    if (log.querySelector('.app-agent__sugg')) log.querySelector('.app-agent__sugg').remove();
    if (state.turns.length) return;
    var box = el('div', 'app-agent__sugg', '<p class="govuk-body-s govuk-!-margin-bottom-1">Try:</p>');
    cfg.suggestions.forEach(function (s) {
      var b = el('button', 'app-agent__chip', esc(s)); b.type = 'button';
      b.addEventListener('click', function () { ask(s); });
      box.appendChild(b);
    });
    log.appendChild(box);
  }

  function userBubble(text) { log.appendChild(el('div', 'app-agent__msg app-agent__msg--user', esc(text))); }

  // ------------------------------------------------------------------ asking
  function ask(q) {
    q = (q || '').trim();
    if (!q || busy) return;
    busy = true; input.value = '';
    var sugg = log.querySelector('.app-agent__sugg'); if (sugg) sugg.remove();
    userBubble(q);
    var box = el('div', 'app-agent__msg app-agent__msg--bot');
    var trail = el('details', 'app-agent__trail', '<summary>What I looked at <span class="app-agent__status">working…</span></summary><ol></ol>');
    trail.open = true;
    var charts = el('div', 'app-agent__charts'), answer = el('div', 'app-agent__answer');
    box.appendChild(trail); box.appendChild(charts); box.appendChild(answer);
    log.appendChild(box); box.scrollIntoView({ block: 'end' });
    var history = state.turns.map(function (t) { return { role: t.role, content: t.content }; });
    var chartSpecs = [];
    fetch('/api/agent', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question: q, claim: CLAIM, model: modelSel.value, history: history, cites: state.cites }) })
      .then(function (r) {
        var reader = r.body.getReader(), dec = new TextDecoder(), buf = '';
        function pump() {
          return reader.read().then(function (x) {
            if (x.done) return;
            buf += dec.decode(x.value, { stream: true });
            var parts = buf.split('\n\n'); buf = parts.pop();
            parts.forEach(function (p) { if (p.indexOf('data: ') === 0) handle(JSON.parse(p.slice(6))); });
            return pump();
          });
        }
        return pump();
      })
      .catch(function (e) { answer.innerHTML = '<p class="govuk-error-message">' + esc(e) + '</p>'; })
      .then(function () { busy = false; $('.app-agent__status', trail).textContent = ''; });

    function handle(ev) {
      var ol = $('ol', trail);
      if (ev.type === 'tool') {
        var li = el('li', 'is-running', '<strong>' + esc(TOOL_LABEL[ev.name] || ev.name) + '</strong> ' + esc(argText(ev.args)));
        li.dataset.name = ev.name; ol.appendChild(li);
      } else if (ev.type === 'tool_done') {
        var items = ol.querySelectorAll('li.is-running'), li2 = items[items.length - 1];
        if (!li2) return;
        li2.className = ev.ok ? '' : 'is-error';
        var extra = ev.ok ? (ev.rows != null ? ' · ' + ev.rows + ' row' + (ev.rows === 1 ? '' : 's') : '') : ' · ' + esc(ev.error || 'failed');
        li2.insertAdjacentHTML('beforeend', '<span class="app-muted">' + extra + ' · ' + ev.ms + ' ms</span>');
        if (ev.sparql) li2.appendChild(queryLink(ev.sparql));
        if (ev.query_file) li2.insertAdjacentHTML('beforeend', ' <span class="app-muted">(' + esc(ev.query_file) + '.rq)</span>');
      } else if (ev.type === 'thinking') {
        ol.appendChild(el('li', 'app-agent__think', esc(ev.text)));
      } else if (ev.type === 'progress') {
        $('.app-agent__status', trail).textContent = 'working… step ' + ev.round;
      } else if (ev.type === 'chart') {
        chartSpecs.push(ev);
        var old = ev.replaces && charts.querySelector('[data-chart="' + ev.replaces + '"]');
        drawChart(charts, ev, old);
      } else if (ev.type === 'answer') {
        trail.open = false;
        Object.assign(state.cites, ev.all_citations || {});
        answer.innerHTML = render(ev.text, state.cites) + checksHtml(ev) + sourcesHtml(ev.text, state.cites) +
          '<p class="app-agent__meta">' + esc(modelName(ev.model)) + ' · ' + ev.tool_calls + ' tool call' + (ev.tool_calls === 1 ? '' : 's') +
          ' · ' + ev.seconds + ' s' + (ev.cost ? ' · $' + ev.cost.toFixed(3) : '') + '</p>';
        addActions(answer, ev.text);
        state.turns.push({ role: 'user', content: q });
        state.turns.push({ role: 'assistant', content: ev.text, charts: chartSpecs.map(function (c) { return { title: c.title, caption: c.caption }; }) });
        save();
      } else if (ev.type === 'error') {
        answer.innerHTML = '<p class="govuk-error-message">' + esc(ev.message) + '</p>';
      }
      box.scrollIntoView({ block: 'end' });
    }
  }

  var TOOL_LABEL = { case_overview: 'Return overview', findings: 'Findings and evidence', use_case: 'Case query', company_history: "Company's other returns",
    similar_returns: 'Similar returns', peers: 'Peer group', technology_profile: 'Technology profile', related_technology_returns: 'Related technology',
    search_text: 'Text search', concept_lookup: 'Word meanings', sparql: 'Graph query', rule_info: 'Rule', draft_request: 'Information request',
    load_skill: 'Playbook', make_chart: 'Chart' };
  function argText(a) { return Object.keys(a || {}).filter(function (k) { return k !== 'query'; }).map(function (k) { return k + ' ' + a[k]; }).join(', ') + (a && a.query ? ': ' + String(a.query).slice(0, 80) : ''); }
  function modelName(k) { var m = (cfg.models || []).filter(function (x) { return x.key === k; })[0]; return m ? m.label.replace(/ \(.*\)/, '') : k; }
  function queryLink(q) {
    var a = el('a', 'govuk-link app-agent__qlink', 'open in query console');
    a.href = ROOT + 'query.html?q=' + encodeURIComponent(q); a.target = '_blank'; return a;
  }

  // ------------------------------------------------------------------ answer rendering
  function inline(s, cites) {
    s = esc(s).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    return s.replace(/\[(c\d+(?:\s*,\s*c\d+)*)\]/g, function (_, ids) {
      return ids.split(',').map(function (id) {
        id = id.trim(); var c = cites[id];
        return c ? '<a class="app-agent__cite" href="' + esc(href(c.href)) + '" title="' + esc(c.label) + '">' + esc(id.slice(1)) + '</a>'
                 : '<span class="app-agent__cite app-agent__cite--bad" title="Unknown citation">?</span>';
      }).join('');
    });
  }
  function href(h) { return /^https?:/.test(h) ? h : h; }
  function render(text, cites) {
    var out = [], list = null;
    String(text || '').split('\n').forEach(function (line) {
      var m;
      if ((m = line.match(/^\s*[-*•]\s+(.*)/))) { if (!list) { list = []; } list.push('<li>' + inline(m[1], cites) + '</li>'); return; }
      if ((m = line.match(/^\s*\d+[.)]\s+(.*)/))) { if (!list) { list = []; } list.push('<li>' + inline(m[1], cites) + '</li>'); return; }
      if (list) { out.push('<ul class="govuk-list govuk-list--bullet">' + list.join('') + '</ul>'); list = null; }
      if ((m = line.match(/^#{1,4}\s+(.*)/))) { out.push('<h3 class="govuk-heading-s">' + inline(m[1], cites) + '</h3>'); return; }
      if (line.trim()) out.push('<p class="govuk-body">' + inline(line, cites) + '</p>');
    });
    if (list) out.push('<ul class="govuk-list govuk-list--bullet">' + list.join('') + '</ul>');
    return out.join('');
  }
  function sourcesHtml(text, cites) {
    var ids = [], seen = {};
    (String(text).match(/c\d+/g) || []).forEach(function (id) { if (cites[id] && !seen[id]) { seen[id] = 1; ids.push(id); } });
    if (!ids.length) return '';
    return '<details class="app-agent__sources"><summary>Sources (' + ids.length + ')</summary><ol>' + ids.map(function (id) {
      return '<li value="' + id.slice(1) + '"><a class="govuk-link" href="' + esc(cites[id].href) + '">' + esc(cites[id].label) + '</a></li>';
    }).join('') + '</ol></details>';
  }
  function checksHtml(ev) {
    var c = ev.checks || {}, bits = [];
    if ((c.unmatched_figures || []).length) bits.push((c.unmatched_figures.length) + ' figure' + (c.unmatched_figures.length > 1 ? 's' : '') + ' could not be matched to the data retrieved: ' + esc(c.unmatched_figures.join(', ')));
    if ((c.unknown_citations || []).length) bits.push('unknown citations: ' + esc(c.unknown_citations.join(', ')));
    if ((c.uncited_sentences_with_figures || []).length) bits.push(c.uncited_sentences_with_figures.length + ' sentence' + (c.uncited_sentences_with_figures.length > 1 ? 's' : '') + ' with figures have no citation');
    return bits.length ? '<div class="app-agent__check" role="note"><strong>Check:</strong> ' + bits.join('; ') + '.</div>' : '';
  }
  function restoreAnswer(t) {
    var box = el('div', 'app-agent__msg app-agent__msg--bot');
    box.innerHTML = '<div class="app-agent__answer">' + render(t.content, state.cites) + sourcesHtml(t.content, state.cites) +
      ((t.charts || []).length ? '<p class="app-agent__meta">Charts from this answer are not kept; ask again to redraw them.</p>' : '') + '</div>';
    addActions($('.app-agent__answer', box), t.content);
    log.appendChild(box);
  }
  function addActions(node, text) {
    var notes = document.getElementById('notes-text');
    if (!notes) return;
    var b = el('button', 'govuk-button govuk-button--secondary app-agent__tonotes', 'Add to case notes'); b.type = 'button';
    b.addEventListener('click', function () {
      var plain = String(text).replace(/\[(c\d+(?:\s*,\s*c\d+)*)\]/g, function (_, ids) {
        return '[' + ids.split(',').map(function (id) { var c = state.cites[id.trim()]; return c ? c.label : id; }).join('; ') + ']';
      });
      notes.value = (notes.value ? notes.value + '\n\n' : '') + 'Case assistant (' + new Date().toLocaleString('en-GB') + '):\n' + plain;
      notes.dispatchEvent(new Event('input'));
      b.textContent = 'Added to case notes';
    });
    node.appendChild(b);
  }

  // ------------------------------------------------------------------ charts
  var vegaReady = null;
  function loadVega() {
    if (vegaReady) return vegaReady;
    var files = ['vega.min.js', 'vega-lite.min.js', 'vega-embed.min.js'];
    vegaReady = files.reduce(function (p, f) {
      return p.then(function () { return new Promise(function (ok, bad) {
        var s = document.createElement('script'); s.src = ROOT + 'static/vendor/vega/' + f; s.onload = ok; s.onerror = bad; document.head.appendChild(s);
      }); });
    }, Promise.resolve());
    return vegaReady;
  }
  function drawChart(host, ev, replace) {
    var fig = el('figure', 'app-agent__chart');
    fig.dataset.chart = ev.id;
    var holder = el('div', 'app-agent__vega');
    holder.setAttribute('role', 'img'); holder.setAttribute('aria-label', ev.spec.description || ev.title || 'Chart');
    fig.appendChild(holder);
    var ds = ev.dataset;
    var tools = el('div', 'app-agent__charttools');
    var tbl = el('details', null, '<summary>Show data (' + ds.rows.length + ' rows)</summary>' + table(ds));
    var src = el('p', 'app-agent__meta', 'Data: ' + esc(ds.name) + ' · source: ' + esc(ds.source));
    tools.appendChild(tbl); fig.appendChild(tools); fig.appendChild(src);
    if (replace) host.replaceChild(fig, replace); else host.appendChild(fig);
    loadVega().then(function () {
      // "container" width is measured before the drawer has laid out on phones: give the measured width instead
      var spec = JSON.parse(JSON.stringify(ev.spec));
      if (spec.width === 'container') {
        var w = holder.getBoundingClientRect().width || fig.getBoundingClientRect().width || 320;
        if (w < 560) { spec.width = Math.max(160, Math.round(w - 110)); spec.autosize = { type: 'pad' }; }
        if (spec.title && typeof spec.title === 'object') spec.title.limit = Math.round(w - 50);
      }
      return window.vegaEmbed(holder, spec, { actions: { export: true, source: false, compiled: false, editor: false }, renderer: 'svg' });
    }).catch(function (e) { holder.innerHTML = '<p class="govuk-error-message">Could not draw the chart: ' + esc(e) + '</p>'; });
  }
  function table(ds) {
    var cols = ds.columns.filter(function (c) { return c !== 'cite'; });
    return '<div class="app-agent__table"><table class="govuk-table app-small"><thead><tr>' + cols.map(function (c) { return '<th class="govuk-table__header">' + esc(c) + '</th>'; }).join('') +
      '</tr></thead><tbody>' + ds.rows.slice(0, 200).map(function (r) {
        return '<tr>' + cols.map(function (c) { var v = r[c]; return '<td class="govuk-table__cell">' + esc(typeof v === 'number' ? v.toLocaleString('en-GB') : v) + '</td>'; }).join('') + '</tr>';
      }).join('') + '</tbody></table></div>';
  }
})();
