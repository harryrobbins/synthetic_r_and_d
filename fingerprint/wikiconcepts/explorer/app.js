// Claim concept map: where each R&D claim sits among the Wikipedia concepts it names.
// three.js (WebGL) points and lines; data from data/graph.json and data/claims.json (explore.py build).
import * as THREE from "./vendor/three.js";

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const rgb = (hex) => { const n = parseInt(hex.replace("#", ""), 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
const money = (x) => (x === null || x === undefined ? "—" : "£" + Math.round(x).toLocaleString("en-GB"));
const pct = (x) => `${Math.round(x * 100)}%`;
const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } } };

// ------------------------------------------------------------------ data
const [G, K] = await Promise.all([fetch("data/graph.json").then((r) => r.json()), fetch("data/claims.json").then((r) => r.json())]);
const CI = Object.fromEntries(G.cols.map((c, i) => [c, i]));
const N = G.nodes.length;
const col = (k) => G.nodes.map((r) => r[CI[k]]);
const T = { title: col("title"), desc: col("desc"), gen: col("gen"), generic: col("generic"), area: col("area"), mc: col("mc"), lc: col("lc"), pr: col("pr"), df: col("df"), id: col("id") };
const POS = { meaning: new Float32Array(N * 3), links: new Float32Array(N * 3) };
G.nodes.forEach((r, i) => { POS.links.set([r[CI.lx], r[CI.ly], r[CI.lz]], i * 3); POS.meaning.set([r[CI.mx], r[CI.my], r[CI.mz]], i * 3); });
const AREAS = G.areas;
const OUTSIDE = AREAS.findIndex((a) => a.outside);
const EDGES = [];
const ADJ = Array.from({ length: N }, () => []);
for (let k = 0; k < G.edges.length; k += 3) {
  const a = G.edges[k], b = G.edges[k + 1];
  EDGES.push([a, b, G.edges[k + 2]]);
  ADJ[a].push(b); ADJ[b].push(a);
}
const CLAIMS = K.claims;
const NC = CLAIMS.length;
const CL = Object.fromEntries(CLAIMS.map((c, i) => [c.id, Object.assign(c, { i })]));
const SEC = K.sections;
const W = (key) => Object.entries(SEC[key]?.w ?? {}).map(([u, w]) => [+u, w]);   // [[node, weight]] best first
// which claims name each concept, with weight
const NAMED = Array.from({ length: N }, () => []);
for (const c of CLAIMS) for (const [u, w] of W(c.id)) NAMED[u].push([c.id, w]);
NAMED.forEach((l) => l.sort((a, b) => b[1] - a[1]));
const SPREADS = CLAIMS.map((c) => SEC[c.id].spread).filter((x) => x !== undefined).sort((a, b) => a - b);
const SECTORS = [...new Set(CLAIMS.map((c) => c.sector))].sort();
const FIELDS = K.fields;

// ------------------------------------------------------------------ state
const S = {
  layout: "meaning", gens: 2, colour: "area", edges: true, claims: true, labels: true, spin: false, areaOff: new Set(),
  sector: "all", sort: "id",
  claim: null, project: null, field: null, cmp: null, concept: null, tab: "overview",
  hover: null, hot: null,          // hovered node; nodes lit from the text (mention hover)
};
const secKey = () => (S.claim === null ? null : S.project === null ? S.claim : S.field === null ? `${S.claim}/${S.project}` : `${S.claim}/${S.project}/${S.field}`);
const projKey = () => (S.claim === null ? null : S.project === null ? S.claim : `${S.claim}/${S.project}`);

// ------------------------------------------------------------------ palette
let P = {};
function palette() {
  P = { cat: css("--cat").split(",").map((s) => s.trim()), outside: css("--outside"), faint: css("--node-faint"), bg: css("--bg"),
    edge: css("--edge"), seq: css("--seq").split(",").map((s) => s.trim()), accent: css("--accent"), a: css("--a"), b: css("--b"),
    both: css("--both"), text: css("--text"), text3: css("--text-3"), dark: document.documentElement.dataset.theme !== "light" };
}
palette();
const areaColour = (a) => (a === OUTSIDE || a < 0 ? P.outside : P.cat[a % P.cat.length]);
function baseColour(i) {
  if (S.colour === "area") return areaColour(T.area[i]);
  if (S.colour === "gen") return P.dark ? [P.seq[4], P.seq[2], P.seq[0]][T.gen[i]] : [P.seq[4], P.seq[2], P.seq[1]][T.gen[i]];
  const d = T.df[i];   // claims naming it
  const steps = P.dark ? P.seq : [...P.seq].reverse();
  return d === 0 ? P.faint : steps[d >= 20 ? 4 : d >= 8 ? 3 : d >= 3 ? 2 : d >= 2 ? 1 : 0];
}

// ------------------------------------------------------------------ three
const host = $("#graph");
const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
renderer.setPixelRatio(Math.min(2, devicePixelRatio));
host.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(48, 1, 0.5, 6000);
const controls = new THREE.OrbitControls(camera, renderer.domElement);
Object.assign(controls, { enableDamping: true, dampingFactor: 0.1, rotateSpeed: 0.55, zoomSpeed: 1.1, autoRotateSpeed: 0.5, minDistance: 3, maxDistance: 1200 });
const HOME = { target: new THREE.Vector3(0, 0, 0), pos: new THREE.Vector3(30, 20, 185) };
const homeDist = () => HOME.pos.length() * Math.max(1, 0.9 / (camera.aspect || 1));
camera.position.copy(HOME.pos);

const cur = new Float32Array(POS.meaning);
const geo = new THREE.BufferGeometry();
geo.setAttribute("position", new THREE.BufferAttribute(cur, 3));
const aCol = new THREE.BufferAttribute(new Float32Array(N * 3), 3);
const aSize = new THREE.BufferAttribute(new Float32Array(N), 1);
geo.setAttribute("color", aCol);
geo.setAttribute("size", aSize);
const U = { scale: { value: 1 }, bg: { value: new THREE.Vector3() }, fogNear: { value: 180 }, fogFar: { value: 560 }, time: { value: 0 } };
const vert = `
  attribute float size; attribute vec3 color; uniform float scale; varying vec3 vColor; varying float vDepth;
  void main() {
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    vColor = color; vDepth = -mv.z;
    gl_Position = projectionMatrix * mv;
    gl_PointSize = size <= 0.0 || mv.z > 0.0 ? 0.0 : clamp(size * scale * sqrt(240.0 / -mv.z), 1.2, 22.0 * scale);
  }`;
const fragDisc = `
  uniform vec3 bg; uniform float fogNear; uniform float fogFar; varying vec3 vColor; varying float vDepth;
  void main() {
    vec2 c = gl_PointCoord * 2.0 - 1.0; float r2 = dot(c, c);
    if (r2 > 1.0) discard;
    float shade = 0.8 + 0.2 * sqrt(1.0 - r2);
    float fog = smoothstep(fogNear, fogFar, vDepth) * 0.75;
    float edge = smoothstep(1.0, 0.75, r2);
    gl_FragColor = vec4(mix(vColor * shade, bg, fog), edge);
  }`;
const points = new THREE.Points(geo, new THREE.ShaderMaterial({ uniforms: U, vertexShader: vert, fragmentShader: fragDisc, transparent: true, depthWrite: true }));
scene.add(points);

// glow: soft halos behind the focus concepts
const glowGeo = new THREE.BufferGeometry();
const glowU = { ...U, strength: { value: 0.9 } };
const glow = new THREE.Points(glowGeo, new THREE.ShaderMaterial({
  uniforms: glowU, vertexShader: vert.replace("22.0 * scale", "60.0 * scale"), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  fragmentShader: `uniform float strength; varying vec3 vColor;
    void main() { vec2 c = gl_PointCoord * 2.0 - 1.0; float r2 = dot(c, c); if (r2 > 1.0) discard;
      float a = exp(-r2 * 4.5) * strength; gl_FragColor = vec4(vColor * a, a); }`,
}));
glow.renderOrder = 1;
scene.add(glow);

// claims: rings at each claim's concept centre; the last two slots are the current section and compare section markers
const NM = NC + 2;
const cPos = new Float32Array(NM * 3), cCol = new Float32Array(NM * 3), cSize = new Float32Array(NM), cAlpha = new Float32Array(NM);
const cGeo = new THREE.BufferGeometry();
cGeo.setAttribute("position", new THREE.BufferAttribute(cPos, 3));
cGeo.setAttribute("color", new THREE.BufferAttribute(cCol, 3));
cGeo.setAttribute("size", new THREE.BufferAttribute(cSize, 1));
cGeo.setAttribute("alpha", new THREE.BufferAttribute(cAlpha, 1));
const claimPts = new THREE.Points(cGeo, new THREE.ShaderMaterial({
  uniforms: U, transparent: true, depthWrite: false, depthTest: false,
  vertexShader: vert.replace("attribute float size;", "attribute float size; attribute float alpha; varying float vA;").replace("vColor = color;", "vColor = color; vA = alpha;").replace("clamp(size * scale * sqrt(240.0 / -mv.z), 1.2, 22.0 * scale)", "size * scale"),
  fragmentShader: `varying vec3 vColor; varying float vA; uniform float time;
    void main() { vec2 c = gl_PointCoord * 2.0 - 1.0; float r = length(c); if (r > 1.0) discard;
      float ring = smoothstep(0.62, 0.7, r) * smoothstep(1.0, 0.9, r);
      float dot_ = smoothstep(0.32, 0.22, r);
      float halo = exp(-r * r * 6.0) * 0.25;
      gl_FragColor = vec4(vColor, max(max(ring, dot_), halo) * vA); }`,
}));
claimPts.renderOrder = 4;
scene.add(claimPts);

// links: backbone (vertex-coloured by area), focus links, and spokes from the claim to its concepts
const lineMat = new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.14, depthWrite: false });
const lines = new THREE.LineSegments(new THREE.BufferGeometry(), lineMat);
const focusMat = new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.55, depthWrite: false });
const focusLines = new THREE.LineSegments(new THREE.BufferGeometry(), focusMat);
const spokeMat = new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.38, depthWrite: false, depthTest: false });
const spokes = new THREE.LineSegments(new THREE.BufferGeometry(), spokeMat);
spokes.renderOrder = 3;
scene.add(lines, focusLines, spokes);

function themeScene() {
  scene.background = new THREE.Color(P.bg);
  U.bg.value.set(...rgb(P.bg));
  glow.material.blending = P.dark ? THREE.AdditiveBlending : THREE.NormalBlending;
  glowU.strength.value = P.dark ? 0.85 : 0.35;
  lineMat.opacity = P.dark ? 0.13 : 0.22;
}

// ------------------------------------------------------------------ sizes, visibility
const SZ = new Float32Array(N);
for (let i = 0; i < N; i++) {
  const p = 1 / (1 + Math.exp(-1.6 * T.pr[i]));        // pagerank, relative to the median
  SZ[i] = (T.gen[i] === 0 ? 2.3 : T.gen[i] === 1 ? 1.4 : 1.1) + 2.6 * p * p;
}
const visible = (i) => T.gen[i] <= S.gens && !S.areaOff.has(T.area[i] === OUTSIDE ? OUTSIDE : T.area[i]);

// ------------------------------------------------------------------ focus
// role per node: a (only the current section), b (only the compare claim), both, rel (related, not named),
// nb (neighbour of the selected concept), sel (the selected concept)
let FOCUS = null;   // {role: Map, weight: Map, order: [nodes by weight], spokesFrom: [[markerSlot, nodes]]}
function computeFocus() {
  const role = new Map(), weight = new Map();
  if (S.claim !== null) {
    const key = secKey();
    for (const [u, w] of W(key)) { role.set(u, "a"); weight.set(u, w); }
    if (S.cmp) {
      for (const [u, w] of W(S.cmp)) {
        role.set(u, role.has(u) ? "both" : "b");
        weight.set(u, Math.max(weight.get(u) ?? 0, w));
      }
    } else {
      for (const u of SEC[projKey()]?.related ?? []) if (!role.has(u)) { role.set(u, "rel"); weight.set(u, 0); }
    }
  }
  if (S.concept !== null) {
    if (!role.has(S.concept)) role.set(S.concept, "sel");
    if (S.claim === null) for (const v of ADJ[S.concept]) if (!role.has(v)) role.set(v, "nb");
  }
  if (!role.size) return null;
  const order = [...role.keys()].sort((x, y) => (weight.get(y) ?? -1) - (weight.get(x) ?? -1));
  return { role, weight, order };
}
const roleColour = (u, r) => (S.cmp ? (r === "a" ? P.a : r === "b" ? P.b : r === "both" ? P.both : areaColour(T.area[u])) : baseColour(u));

function paint(light = false) {
  if (!light) FOCUS = computeFocus();
  const c = aCol.array, z = aSize.array, faint = rgb(P.faint);
  const hot = S.hot;
  for (let i = 0; i < N; i++) {
    const r = FOCUS?.role.get(i);
    if (!r && !visible(i)) { z[i] = 0; continue; }
    let k, s = SZ[i];
    if (FOCUS && !r) { k = faint; s = Math.min(s, 1.1); }
    else {
      k = rgb(roleColour(i, r));
      if (r === "a" || r === "b" || r === "both" || r === "sel") s = Math.max(s * 1.5, 3.6);
      else if (r === "rel") s = Math.max(s, 2.4);
      else if (r === "nb") s = Math.max(s, 2.2);
    }
    if (hot && hot.has(i)) s = Math.max(s, 6);
    c.set(k, i * 3); z[i] = s;
  }
  aCol.needsUpdate = aSize.needsUpdate = true;
  buildGlow();
  if (!light) { buildLines(); paintClaims(); }
  dirty = true;
}

function buildGlow() {
  const nodes = FOCUS ? FOCUS.order.filter((u) => FOCUS.role.get(u) !== "nb") : [];
  if (S.hot) for (const u of S.hot) if (!nodes.includes(u)) nodes.push(u);
  const n = nodes.length, pos = new Float32Array(n * 3), colr = new Float32Array(n * 3), size = new Float32Array(n);
  nodes.forEach((u, k) => {
    for (let d = 0; d < 3; d++) pos[k * 3 + d] = cur[u * 3 + d];
    const r = FOCUS?.role.get(u);
    colr.set(rgb(roleColour(u, r)), k * 3);
    const w = FOCUS?.weight.get(u) ?? 0;
    size[k] = (S.hot && S.hot.has(u)) ? 30 : r === "rel" ? 7 : r === "sel" ? 26 : 10 + Math.min(14, w * 2.2);
  });
  glowGeo.dispose();
  glowGeo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  glowGeo.setAttribute("color", new THREE.BufferAttribute(colr, 3));
  glowGeo.setAttribute("size", new THREE.BufferAttribute(size, 1));
  glow.userData.nodes = nodes;
}

function setLines(obj, pairs, colourOf) {
  const arr = new Float32Array(pairs.length * 6), cl = new Float32Array(pairs.length * 6);
  pairs.forEach(([a, b], k) => {
    for (let d = 0; d < 3; d++) { arr[k * 6 + d] = P3(a, d); arr[k * 6 + 3 + d] = P3(b, d); }
    const [ca, cb] = colourOf(a, b);
    cl.set(ca, k * 6); cl.set(cb, k * 6 + 3);
  });
  obj.geometry.dispose();
  obj.geometry = new THREE.BufferGeometry();
  obj.geometry.setAttribute("position", new THREE.BufferAttribute(arr, 3));
  obj.geometry.setAttribute("color", new THREE.BufferAttribute(cl, 3));
  obj.userData.pairs = pairs; obj.userData.colourOf = colourOf;
}
// position of a node (u < N) or claim marker (u >= N: slot u - N)
const P3 = (u, d) => (u < N ? cur[u * 3 + d] : cPos[(u - N) * 3 + d]);
// the overview draws only short links (mostly within a cluster): long ones cross the map and turn it to haze
const EDGE_MAX = {};
for (const lay of ["meaning", "links"]) {
  const Q = POS[lay], len = EDGES.map(([a, b]) => Math.hypot(Q[a * 3] - Q[b * 3], Q[a * 3 + 1] - Q[b * 3 + 1], Q[a * 3 + 2] - Q[b * 3 + 2]));
  const sorted = len.slice().sort((x, y) => x - y);
  EDGE_MAX[lay] = { cut: sorted[Math.floor(sorted.length * 0.5)], len };
}
let edgePairs = [];
function buildLines() {
  const col_ = (a, b) => [rgb(baseColour(a)), rgb(baseColour(b))];
  const E = EDGE_MAX[S.layout];
  edgePairs = S.edges ? EDGES.filter(([a, b], k) => E.len[k] <= E.cut && visible(a) && visible(b)) : [];
  setLines(lines, edgePairs, col_);
  lines.visible = S.edges;
  lineMat.opacity = FOCUS ? (P.dark ? 0.05 : 0.08) : (P.dark ? 0.16 : 0.22);
  // focus links: drawn links among the focus concepts (or from the selected concept)
  const fp = [];
  if (FOCUS) {
    const R = FOCUS.role;
    for (const [a, b] of EDGES) {
      const ra = R.get(a), rb = R.get(b);
      if (!ra || !rb) continue;
      if (S.concept !== null && S.claim === null) { if (a === S.concept || b === S.concept) fp.push([a, b]); }
      else if (ra !== "rel" || rb !== "rel") fp.push([a, b]);
    }
  }
  setLines(focusLines, fp, (a, b) => [rgb(roleColour(a, FOCUS?.role.get(a))), rgb(roleColour(b, FOCUS?.role.get(b)))]);
  // spokes: from the section marker (slot NC) to its concepts; from the compare marker (slot NC+1) to the other claim's
  const sp = [];
  if (FOCUS && S.claim !== null) {
    for (const [u, r] of FOCUS.role) {
      if (r === "a" || r === "both") sp.push([N + NC, u]);
      if (S.cmp && (r === "b" || r === "both")) sp.push([N + NC + 1, u]);
    }
  }
  setLines(spokes, sp, (m, u) => {
    const c = m === N + NC ? (S.cmp ? rgb(P.a) : rgb(P.accent)) : rgb(P.b);
    return [c, c.map((x) => x * 0.35)];
  });
}
function refreshLinePositions() {
  for (const obj of [lines, focusLines, spokes]) {
    const pairs = obj.userData.pairs || [], arr = obj.geometry.attributes.position?.array;
    if (!arr) continue;
    pairs.forEach(([a, b], k) => { for (let d = 0; d < 3; d++) { arr[k * 6 + d] = P3(a, d); arr[k * 6 + 3 + d] = P3(b, d); } });
    obj.geometry.attributes.position.needsUpdate = true;
  }
  const gp = glowGeo.attributes.position?.array;
  if (gp) (glow.userData.nodes || []).forEach((u, k) => { for (let d = 0; d < 3; d++) gp[k * 3 + d] = cur[u * 3 + d]; });
  if (gp) glowGeo.attributes.position.needsUpdate = true;
}

// claim markers
const LK = { meaning: "m", links: "l" };
function claimXYZ(key, layout = S.layout) { return SEC[key]?.[LK[layout]] ?? null; }
function placeClaims(layout = S.layout, into = cPos) {
  CLAIMS.forEach((c, k) => { const p = claimXYZ(c.id, layout); into.set(p ?? [0, 0, 0], k * 3); });
  into.set(claimXYZ(secKey() ?? "", layout) ?? claimXYZ(S.claim ?? "", layout) ?? [0, 0, 0], NC * 3);
  into.set(claimXYZ(S.cmp ?? "", layout) ?? [0, 0, 0], (NC + 1) * 3);
}
function paintClaims() {
  placeClaims();
  const acc = rgb(P.accent), dim = P.dark ? 0.55 : 0.5;
  CLAIMS.forEach((c, k) => {
    const sel = c.id === S.claim, cmp = c.id === S.cmp, sectorOk = S.sector === "all" || c.sector === S.sector;
    const has = !!claimXYZ(c.id);
    cCol.set(cmp ? rgb(P.b) : sel && S.cmp ? rgb(P.a) : acc, k * 3);
    cSize[k] = !has ? 0 : sel || cmp ? 26 : 9;
    cAlpha[k] = !has || (!S.claims && !sel && !cmp) ? 0 : sel || cmp ? 1 : (S.claim !== null ? 0.22 : sectorOk ? dim : 0.12);
  });
  // section marker (a project or field of the selected claim)
  const sub = S.claim !== null && S.project !== null && claimXYZ(secKey());
  cCol.set(S.cmp ? rgb(P.a) : acc, NC * 3); cSize[NC] = sub ? 18 : 0; cAlpha[NC] = sub ? 1 : 0;
  cSize[NC + 1] = 0; cAlpha[NC + 1] = 0;
  for (const k of ["position", "color", "size", "alpha"]) cGeo.attributes[k].needsUpdate = true;
  dirty = true;
}

// ------------------------------------------------------------------ projection, picking
let SX = new Float32Array(N + NM), SY = new Float32Array(N + NM), SD = new Float32Array(N + NM);
let VW = 1, VH = 1, dirty = true;
const M4 = new THREE.Matrix4();
function project() {
  M4.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
  const e = M4.elements, v = camera.matrixWorldInverse.elements;
  const one = (u, x, y, z) => {
    const w = e[3] * x + e[7] * y + e[11] * z + e[15];
    if (w <= 0) { SD[u] = -1; return; }
    SX[u] = ((e[0] * x + e[4] * y + e[8] * z + e[12]) / w * 0.5 + 0.5) * VW;
    SY[u] = (1 - ((e[1] * x + e[5] * y + e[9] * z + e[13]) / w * 0.5 + 0.5)) * VH;
    SD[u] = -(v[2] * x + v[6] * y + v[10] * z + v[14]);
  };
  const z = aSize.array;
  for (let i = 0; i < N; i++) { if (z[i] <= 0) { SD[i] = -1; continue; } one(i, cur[i * 3], cur[i * 3 + 1], cur[i * 3 + 2]); }
  for (let k = 0; k < NM; k++) { if (cAlpha[k] <= 0.05) { SD[N + k] = -1; continue; } one(N + k, cPos[k * 3], cPos[k * 3 + 1], cPos[k * 3 + 2]); }
}
function pick(x, y, slop = 0) {
  let best = null, bd = Infinity;
  for (let k = 0; k < NC; k++) {          // claims first: they are few and on top
    const u = N + k;
    if (SD[u] <= 0) continue;
    const d2 = (SX[u] - x) ** 2 + (SY[u] - y) ** 2, r = cSize[k] / 2 + 3 + slop;
    if (d2 < r * r && d2 < bd) { bd = d2; best = u; }
  }
  if (best !== null) return best;
  bd = Infinity;
  const z = aSize.array, pr = renderer.getPixelRatio();
  for (let i = 0; i < N; i++) {
    if (SD[i] <= 0) continue;
    const dx = SX[i] - x, dy = SY[i] - y, px = Math.min(22, Math.max(1.2, z[i] * Math.sqrt(240 / SD[i]))) / 1;
    const r = Math.max(5, px / 2 + 2) + slop, d2 = dx * dx + dy * dy;
    if (d2 > r * r) continue;
    const score = SD[i] * 0.02 + Math.sqrt(d2) - (FOCUS?.role.has(i) ? 6 : 0);
    if (score < bd) { bd = score; best = i; }
  }
  void pr;
  return best;
}

// ------------------------------------------------------------------ labels
const labelBox = $("#labels");
const pool = [];
let centres = {};
function computeCentres() {
  centres = {};
  for (const lay of ["meaning", "links"]) {
    const P_ = POS[lay], area = {}, mc = {};
    for (let i = 0; i < N; i++) {
      (area[T.area[i]] ??= []).push(i);
      (mc[T.mc[i]] ??= []).push(i);
    }
    const med = (ids) => [0, 1, 2].map((d) => { const v = ids.map((i) => P_[i * 3 + d]).sort((a, b) => a - b); return v[v.length >> 1]; });
    centres[lay] = {
      area: Object.entries(area).map(([a, ids]) => ({ a: +a, p: med(ids), n: ids.length })),
      mc: Object.entries(mc).filter(([, ids]) => ids.length >= 40).map(([c, ids]) => ({ c: +c, p: med(ids), n: ids.length })).sort((x, y) => y.n - x.n),
    };
  }
}
computeCentres();
function projectPoint(p) {
  const v = new THREE.Vector3(...p).project(camera);
  if (v.z > 1) return null;
  const d = camera.position.distanceTo(new THREE.Vector3(...p));
  return [(v.x * 0.5 + 0.5) * VW, (1 - (v.y * 0.5 + 0.5)) * VH, d];
}
function drawLabels() {
  const L = [];   // {x, y, text, cls, pri, style}
  const camD = camera.position.distanceTo(controls.target);
  if (S.labels && !FOCUS) {
    for (const a of centres[S.layout].area) {
      if (a.a < 0 || S.areaOff.has(a.a) || camD < 70) continue;
      const q = projectPoint(a.p); if (!q) continue;
      L.push({ x: q[0], y: q[1], text: AREAS[a.a].name, cls: "area", pri: 100, style: `--c:${areaColour(a.a)}` });
    }
    for (const c of centres[S.layout].mc.slice(0, 70)) {
      const q = projectPoint(c.p); if (!q || q[2] > 330) continue;
      L.push({ x: q[0], y: q[1], text: G.clusters.meaning[c.c]?.label ?? "", cls: "cluster", pri: 50 + c.n / 100 - q[2] / 20 });
    }
  }
  if (FOCUS) {
    let n = 0;
    for (const u of FOCUS.order) {
      const r = FOCUS.role.get(u);
      if (r === "nb" || SD[u] <= 0) continue;
      if (r === "rel" && n > 8) continue;
      L.push({ x: SX[u], y: SY[u], text: T.title[u], cls: "focus", pri: 80 - n * 0.5 - (r === "rel" ? 20 : 0), style: r === "rel" ? "opacity:.7" : "" });
      if (++n > 40) break;
    }
    if (S.concept !== null && SD[S.concept] > 0) L.push({ x: SX[S.concept], y: SY[S.concept], text: T.title[S.concept], cls: "focus", pri: 300 });
  }
  if (S.claim !== null) {
    const u = N + CL[S.claim].i;
    if (SD[u] > 0) L.push({ x: SX[u], y: SY[u], text: S.claim + (S.cmp ? "" : " · " + (CL[S.claim].company ?? "")), cls: "claim" + (S.cmp ? " a" : ""), pri: 1000 });
    if (S.project !== null && SD[N + NC] > 0 && cSize[NC] > 0) {
      const t = S.field === null ? CL[S.claim].projects[S.project].name : FIELDS[S.field];
      L.push({ x: SX[N + NC], y: SY[N + NC], text: t, cls: "claim", pri: 990 });
    }
  }
  if (S.cmp) { const u = N + CL[S.cmp].i; if (SD[u] > 0) L.push({ x: SX[u], y: SY[u], text: S.cmp, cls: "claim b", pri: 999 }); }
  if (S.hover !== null && S.hover < N && SD[S.hover] > 0 && !L.some((l) => l.text === T.title[S.hover])) {
    L.push({ x: SX[S.hover], y: SY[S.hover], text: T.title[S.hover], cls: "focus", pri: 2000 });
  }
  // greedy, collision-free placement, most important first
  L.sort((a, b) => b.pri - a.pri);
  const placed = [];
  let k = 0;
  for (const l of L) {
    if (l.x < -50 || l.y < -20 || l.x > VW + 50 || l.y > VH + 20) continue;
    const w = l.text.length * (l.cls === "area" ? 8.6 : 6.6) + 16, h = l.cls === "area" ? 18 : 15;
    const x0 = l.cls === "focus" ? l.x + 10 : l.x - w / 2, y0 = l.cls === "claim" ? l.y - 34 : l.y - h / 2;
    if (l.pri < 900 && placed.some((p) => x0 < p[0] + p[2] && x0 + w > p[0] && y0 < p[1] + p[3] && y0 + h > p[1])) continue;
    placed.push([x0, y0, w, h]);
    let el = pool[k];
    if (!el) { el = document.createElement("div"); labelBox.appendChild(el); pool.push(el); }
    el.className = "lbl " + l.cls; el.textContent = l.text; el.style.cssText = `left:${l.x}px;top:${l.y}px;${l.style ?? ""}`;
    el.hidden = false; k++;
  }
  for (; k < pool.length; k++) pool[k].hidden = true;
}

// ------------------------------------------------------------------ camera animation
let fly = null, morph = null;
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
function flyTo(target, distance) {
  const dir = camera.position.clone().sub(controls.target).normalize();
  fly = { t0: performance.now(), dur: 950, fromT: controls.target.clone(), fromP: camera.position.clone(),
    toT: target.clone(), toP: target.clone().add(dir.multiplyScalar(distance)) };
}
function frameNodes(nodes, extra = []) {
  const pts = nodes.map((u) => [cur[u * 3], cur[u * 3 + 1], cur[u * 3 + 2]]).concat(extra.filter(Boolean));
  if (!pts.length) return flyTo(HOME.target, homeDist());
  const c = [0, 1, 2].map((d) => pts.reduce((s, p) => s + p[d], 0) / pts.length);
  const ds = pts.map((p) => Math.hypot(p[0] - c[0], p[1] - c[1], p[2] - c[2])).sort((a, b) => a - b);
  const r = ds[Math.floor(ds.length * 0.85)] || 10;
  const fit = r / Math.tan((camera.fov * Math.PI) / 360) * (VW / VH < 1 ? 1.6 : 1.15);
  flyTo(new THREE.Vector3(...c), Math.max(24, fit + 12));
}
function frameFocus() {
  if (!FOCUS) return flyTo(HOME.target, homeDist());
  const nodes = FOCUS.order.filter((u) => ["a", "b", "both", "sel"].includes(FOCUS.role.get(u)));
  frameNodes(nodes.length ? nodes : FOCUS.order, [S.claim !== null ? claimXYZ(secKey()) : null]);
}
function setLayout(lay) {
  if (lay === S.layout) return;
  const fromC = new Float32Array(cPos), toC = new Float32Array(NM * 3);
  S.layout = lay;
  placeClaims(lay, toC);
  morph = { t0: performance.now(), dur: 1300, from: new Float32Array(cur), to: POS[lay], fromC, toC };
  $$("#layout button").forEach((b) => b.classList.toggle("on", b.dataset.v === lay));
  syncHash();
}

// ------------------------------------------------------------------ render loop
// shift the view's centre into the part of the screen the rail and panel leave uncovered (desktop only)
function viewOffset() {
  const wide = innerWidth > 900, open = document.body.classList.contains("panel-open");
  const left = wide ? 338 : 0, right = wide && open ? 434 : 0;
  camera.setViewOffset(VW, VH, -(left - right) / 2, !wide && open ? VH * 0.27 : 0, VW, VH);   // phone: above the sheet
  dirty = true;
}
function resize() {
  VW = host.clientWidth; VH = host.clientHeight;
  renderer.setSize(VW, VH, false);
  camera.aspect = VW / VH; camera.updateProjectionMatrix();
  viewOffset();
  U.scale.value = renderer.getPixelRatio() * Math.min(1.25, Math.max(0.75, Math.min(VW, VH) / 900));
  dirty = true;
}
addEventListener("resize", resize);
controls.addEventListener("change", () => (dirty = true));
let lastLabels = 0;
function frame(now) {
  requestAnimationFrame(frame);
  if (fly) {
    const t = Math.min(1, (now - fly.t0) / fly.dur), k = ease(t);
    controls.target.lerpVectors(fly.fromT, fly.toT, k);
    camera.position.lerpVectors(fly.fromP, fly.toP, k);
    if (t >= 1) fly = null;
    dirty = true;
  }
  if (morph) {
    const t = Math.min(1, (now - morph.t0) / morph.dur), k = ease(t);
    for (let j = 0; j < cur.length; j++) cur[j] = morph.from[j] + (morph.to[j] - morph.from[j]) * k;
    for (let j = 0; j < cPos.length; j++) cPos[j] = morph.fromC[j] + (morph.toC[j] - morph.fromC[j]) * k;
    geo.attributes.position.needsUpdate = true; cGeo.attributes.position.needsUpdate = true;
    refreshLinePositions();
    if (t >= 1) { morph = null; paint(); if (FOCUS) frameFocus(); }
    dirty = true;
  }
  controls.autoRotate = S.spin;
  controls.update();
  U.time.value = now / 1000;
  if (S.claim !== null) {   // a slow pulse on the selected claim's ring
    const k = CL[S.claim].i, s = 26 + 4 * Math.sin(now / 420);
    cSize[k] = s; cGeo.attributes.size.needsUpdate = true;
  }
  renderer.render(scene, camera);
  if (dirty || now - lastLabels > 250) {
    project(); drawLabels(); dirty = false; lastLabels = now;
  }
}

// ------------------------------------------------------------------ pointer
const tip = $("#tooltip");
let down = null, lastTap = 0;
const cv = renderer.domElement;
cv.addEventListener("pointerdown", (e) => { down = [e.clientX, e.clientY, e.pointerType]; });
cv.addEventListener("pointermove", (e) => {
  if (e.pointerType === "touch") return;
  const r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
  if (e.buttons) { hideTip(); return; }
  const u = pick(x, y);
  if (u !== S.hover) { S.hover = u; dirty = true; }
  cv.style.cursor = u === null ? "" : "pointer";
  if (u === null) return hideTip();
  showTip(u, e.clientX, e.clientY);
});
cv.addEventListener("pointerleave", () => { S.hover = null; hideTip(); dirty = true; });
cv.addEventListener("pointerup", (e) => {
  if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > (down[2] === "touch" ? 10 : 4)) { down = null; return; }
  const r = cv.getBoundingClientRect(), u = pick(e.clientX - r.left, e.clientY - r.top, down[2] === "touch" ? 12 : 0);
  const dbl = performance.now() - lastTap < 320; lastTap = performance.now();
  down = null;
  if (u === null) { if (!dbl && S.concept !== null) { S.concept = null; update(); } return; }
  if (u >= N) { const c = CLAIMS[u - N]; if (c) selectClaim(c.id, { fly: true }); return; }
  selectConcept(u, { fly: dbl });
});
function hideTip() { tip.hidden = true; }
function showTip(u, x, y) {
  let h;
  if (u >= N) {
    const c = CLAIMS[u - N]; if (!c) return hideTip();
    h = `<b>${esc(c.id)} · ${esc(c.company)}</b><div>${esc(c.projects.map((p) => p.name).join(" · "))}</div>` +
      `<div class="tt-meta">${esc(c.sector)} · ${Object.keys(SEC[c.id].w).length} concepts · click to open</div>`;
  } else {
    const n = NAMED[u].length;
    h = `<b>${esc(T.title[u])}</b>${T.desc[u] ? `<div>${esc(T.desc[u])}</div>` : ""}` +
      `<div class="tt-meta"><span style="color:${areaColour(T.area[u])}">●</span> ${esc(AREAS[T.area[u]]?.name ?? "")} · ${esc(G.clusters.meaning[T.mc[u]]?.label ?? "")}</div>` +
      `<div class="tt-meta">${n ? `Named in ${n} claim${n > 1 ? "s" : ""}${T.generic[u] ? " (generic)" : ""}` : T.gen[u] === 1 ? "Linked to concepts the claims name" : "Two links from concepts the claims name"}` +
      `${FOCUS?.weight.get(u) ? ` · weight here ${FOCUS.weight.get(u).toFixed(1)}` : ""}</div>`;
  }
  tip.innerHTML = h; tip.hidden = false;
  const w = tip.offsetWidth, ht = tip.offsetHeight;
  tip.style.left = Math.min(innerWidth - w - 8, x + 14) + "px"; tip.style.top = Math.min(innerHeight - ht - 8, y + 14) + "px";
}

// ------------------------------------------------------------------ selection
function selectClaim(id, { project = null, field = null, fly: f = true, keepCmp = false } = {}) {
  S.claim = id; S.project = project; S.field = field; S.concept = null;
  if (!keepCmp || S.cmp === id) S.cmp = null;
  if (S.tab === "compare" && !S.cmp) S.tab = "overview";
  update();
  if (f) frameFocus();
  const el = $(`.citem[data-id="${CSS.escape(id)}"]`);
  el?.scrollIntoView({ block: "nearest", behavior: "smooth" });
  document.body.classList.remove("rail-open");
}
function selectSection(project, field) {
  S.project = project; S.field = field; S.concept = null;
  update(); frameFocus();
}
function selectConcept(u, { fly: f = false } = {}) {
  S.concept = u;
  update();
  if (f || S.claim === null) {
    const nodes = [u, ...(S.claim === null ? ADJ[u] : [])];
    frameNodes(nodes.slice(0, 40));
  }
}
function startCompare(id) {
  if (!S.claim || id === S.claim) return;
  S.cmp = id; S.tab = "compare"; S.project = null; S.field = null; S.concept = null;
  update(); frameFocus();
}
function clearAll() {
  Object.assign(S, { claim: null, project: null, field: null, cmp: null, concept: null, tab: "overview", hot: null });
  update(); flyTo(HOME.target, homeDist());
}
function update() {
  paint(); renderPanel(); renderList(); renderLegend(); syncHash();
}

// ------------------------------------------------------------------ panel
const panel = $("#panel");
const dotC = (u) => `<span class="dot" style="background:${areaColour(T.area[u])}"></span>`;
const chip = (u, extra = "", cls = "") => `<button class="chip ${cls}" data-u="${u}" title="${esc(T.desc[u] || T.title[u])}">${dotC(u)}<span class="t">${esc(T.title[u])}</span>${extra}</button>`;
function mixBar(mix, big = false) {
  if (!mix) return `<div class="mix${big ? " big" : ""}"></div>`;
  const segs = mix.map((x, a) => [a, x]).filter(([, x]) => x > 0.004);
  return `<div class="mix${big ? " big" : ""}">` + segs.map(([a, x]) =>
    `<span style="flex:${x};background:${a < AREAS.length ? areaColour(a) : P.faint}" data-tip="${esc(a < AREAS.length ? AREAS[a].name : "No area")}: ${pct(x)}"></span>`).join("") + "</div>";
}
function mixLegend(mix) {
  return `<div class="legend">` + mix.map((x, a) => [a, x]).filter(([a, x]) => x >= 0.01 && a < AREAS.length).sort((p, q) => q[1] - p[1]).map(([a, x]) =>
    `<div class="row"><span><span class="sw" style="background:${areaColour(a)}"></span>${esc(AREAS[a].name)}</span><span class="v">${pct(x)}</span></div>`).join("") + "</div>";
}
function semPhrase(s) {
  const q = K.sem_pct;
  if (s >= q.p999) return "near-identical: top 0.1% of claim pairs";
  if (s >= q.p99) return "very close: top 1% of claim pairs";
  if (s >= q.p95) return "close: top 5% of claim pairs";
  if (s >= q.p90) return "related: top 10% of claim pairs";
  return "loosely related";
}
function header(c) {
  const crumbs = [`<button class="crumb${S.project === null ? " on" : ""}" data-sec="">Whole claim</button>`];
  if (S.project !== null) crumbs.push(`<button class="crumb${S.field === null ? " on" : ""}" data-sec="${S.project}">${esc(c.projects[S.project].name)}</button>`);
  if (S.field !== null) crumbs.push(`<button class="crumb on" data-sec="${S.project}/${S.field}">${esc(FIELDS[S.field])}</button>`);
  return `<div class="ph"><button class="ibtn close" data-act="close" title="Close" aria-label="Close">✕</button>
    <div class="eyebrow">Claim ${esc(c.id)} · ${esc(c.sector)}</div>
    <h2>${esc(c.company)}</h2>
    <div class="facts"><span><b>${esc((c.scheme ?? "").toUpperCase())}</b> scheme</span><span>${esc(c.period?.[0] ?? "")} to ${esc(c.period?.[1] ?? "")}</span>
      <span>QE <b>${money(c.qe)}</b></span><span>Benefit <b>${money(c.benefit)}</b></span>${c.employees ? `<span><b>${esc(c.employees)}</b> staff</span>` : ""}</div>
    <div class="crumbs">${crumbs.join("")}</div></div>`;
}
function renderPanel() {
  const open = S.claim !== null || S.concept !== null;
  if (open !== document.body.classList.contains("panel-open")) { document.body.classList.toggle("panel-open", open); viewOffset(); }
  if (S.claim === null && S.concept === null) { panel.hidden = true; return; }
  panel.hidden = false;
  if (S.claim === null || S.concept !== null) return renderConcept();
  const c = CL[S.claim];
  const tabs = [["overview", "Where it sits"], ["text", "Text"], ["similar", "Similar", c.similar.length]];
  if (S.cmp) tabs.push(["compare", "Compare"]);
  panel.innerHTML = header(c) +
    `<nav class="tabs">${tabs.map(([k, l, n]) => `<button data-tab="${k}" class="${S.tab === k ? "on" : ""}">${l}${n ? `<span class="n">${n}</span>` : ""}</button>`).join("")}</nav>` +
    `<div class="pbody">${{ overview: overviewTab, text: textTab, similar: similarTab, compare: compareTab }[S.tab](c)}</div>`;
  wirePanel();
}
function overviewTab(c) {
  const key = secKey(), sec = SEC[key] ?? {}, pk = projKey(), ps = SEC[pk] ?? {};
  const w = W(key);
  if (!w.length) return `<section><p class="muted">No linked concepts in this section. Its text may be short, or every term in it was too generic or ambiguous to link.</p></section>` + sectionsTree(c);
  const out = sec.mix ? sec.mix[OUTSIDE] : 0;
  const rank = SPREADS.filter((x) => x <= (sec.spread ?? 0)).length / SPREADS.length;
  const showN = 24;
  return `
  <section><h3>Technology areas <span class="muted">share of concept weight</span></h3>
    ${mixBar(sec.mix, true)}${mixLegend(sec.mix)}
    ${out >= 0.15 ? `<p class="explain" style="margin-top:8px">⚠ ${pct(out)} of the concept weight is business, law or society: outside science and technology.</p>` : ""}
  </section>
  <section><h3>Closest articles to its text <span class="muted">by meaning</span></h3>
    <p class="explain">What the text is about, compared with every article in the map; it need not name them.</p>
    <div class="chips">${(sec.about ?? ps.about ?? []).map((u) => chip(u)).join("")}</div></section>
  <section><h3>Concepts it names <span class="muted">${w.length} · by mentions × rarity</span></h3>
    <div class="chips" id="named">${w.slice(0, showN).map(([u, x]) => chip(u, `<span class="w">${x.toFixed(1)}</span>`, T.generic[u] ? "warn" : "")).join("")}</div>
    ${w.length > showN ? `<button class="btn" style="margin-top:8px" data-act="more">Show all ${w.length}</button>` : ""}</section>
  ${!S.cmp && ps.related?.length ? `<section><h3>Nearby concepts it doesn't name</h3><p class="explain">Reached by walking the links from its concepts, then kept if close in meaning. Useful context, or gaps in the narrative.</p>
    <div class="chips">${ps.related.map((u) => chip(u)).join("")}</div></section>` : ""}
  ${sec.spread !== undefined ? `<section><h3>Spread <span class="muted">how far its concepts sit from their centre</span></h3>
    <div class="spread"><span class="big">${sec.spread.toFixed(2)}</span><div style="flex:1"><div class="gauge"><span class="q" style="left:${pct(SPREADS[Math.floor(SPREADS.length * .25)] / SPREADS.at(-1))};right:${pct(1 - SPREADS[Math.floor(SPREADS.length * .75)] / SPREADS.at(-1))}"></span><i style="left:${pct(Math.min(1, sec.spread / SPREADS.at(-1)))}"></i></div>
    <div class="muted small" style="margin-top:6px">${key === S.claim ? `Wider than ${pct(rank)} of claims. The shaded band is the middle half.` : "Compared with whole claims; a section usually has fewer, tighter concepts."}</div></div></div>
    ${sec.far?.length ? `<p class="explain" style="margin:10px 0 6px">Furthest from the centre: a possible wrong link, or work unlike the rest.</p><div class="chips">${sec.far.map((u) => chip(u, "", "warn")).join("")}</div>` : ""}</section>` : ""}
  ${sectionsTree(c)}`;
}
function sectionsTree(c) {
  const rows = [`<div class="tnode${S.project === null ? " on" : ""}" data-sec=""><span class="nm">Whole claim</span><span class="c">${Object.keys(SEC[c.id].w).length} concepts</span>${mixBar(SEC[c.id].mix)}</div>`];
  c.projects.forEach((p, i) => {
    const pk = `${c.id}/${i}`;
    rows.push(`<div class="tnode${S.project === i && S.field === null ? " on" : ""}" data-sec="${i}"><span class="nm">${esc(p.name)}</span><span class="c">${Object.keys(SEC[pk].w).length}</span>${mixBar(SEC[pk].mix)}</div>`);
    if (S.project === i || c.projects.length === 1) FIELDS.forEach((f, k) => {
      const fk = `${pk}/${k}`;
      rows.push(`<div class="tnode fld${S.project === i && S.field === k ? " on" : ""}" data-sec="${i}/${k}"><span class="nm">${esc(f)}</span><span class="c">${Object.keys(SEC[fk].w).length}</span></div>`);
    });
  });
  return `<section><h3>Sections <span class="muted">pick one to see where it sits</span></h3><div class="tree">${rows.join("")}</div></section>`;
}
function textTab(c) {
  const projs = S.project === null ? c.projects.map((_, i) => i) : [S.project];
  return `<section class="ftext"><p class="explain">Linked concepts are marked in their area's colour (dotted: generic). Hover to light one on the map, click to open it.</p>` +
    projs.map((pi) => {
      const p = c.projects[pi];
      return (c.projects.length > 1 ? `<h3 style="margin-top:14px">${esc(p.name)}</h3>` : "") + p.fields.map((t, k) => {
        if (!t) return "";
        const ms = p.m.filter((m) => m[0] === k);
        let h = "", at = 0;
        for (const [, s, e, u, how] of ms) {
          if (s < at) continue;
          h += esc(t.slice(at, s)) + `<mark class="m${how === "g" ? " g" : ""}" data-u="${u}" style="--c:${areaColour(T.area[u])}">${esc(t.slice(s, e))}</mark>`;
          at = e;
        }
        h += esc(t.slice(at));
        const on = S.project === pi && S.field === k;
        return `<h4>${esc(FIELDS[k])} <button data-sec="${pi}/${k}">${on ? "shown on map" : "show on map"}</button></h4><p class="${on ? "cur" : ""}">${h.replace(/\n+/g, "<br>")}</p>`;
      }).join("");
    }).join("") + "</section>";
}
function simCard(s, isProj = false) {
  const id = isProj ? s.p.split("/")[0] : s.c, c = CL[id];
  const name = isProj ? c.projects[+s.p.split("/")[1]].name : c.projects.map((p) => p.name).join(" · ");
  return `<div class="sim${S.cmp === id ? " on" : ""}" data-open="${esc(isProj ? s.p : id)}">
    <div class="top"><span class="id">${esc(id)}</span><span class="co">${esc(c.company)}</span><span class="score">${s.sem.toFixed(2)}</span></div>
    <div class="bar"><i style="width:${pct(Math.max(0, s.sem))}"></i></div>
    <div class="meta"><span>${esc(semPhrase(s.sem))}</span>${isProj ? "" : `<span>${s.n} shared concepts · overlap ${s.con.toFixed(2)}</span>`}</div>
    <div class="muted small" style="margin-top:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(c.sector)} · ${esc(name)}</div>
    ${!isProj && s.shared.length ? `<div class="chips" style="margin-top:6px">${s.shared.slice(0, 5).map((u) => chip(u)).join("")}</div>` : ""}
    <div class="acts"><button class="btn primary" data-cmp="${esc(id)}">Compare on map</button><button class="btn" data-goto="${esc(id)}">Open</button></div></div>`;
}
function similarTab(c) {
  const pk = S.project !== null ? `${c.id}/${S.project}` : null;
  return `<section><h3>Claims with similar text <span class="muted">semantic score</span></h3>
    <p class="explain">Cosine similarity of the claims' text embeddings, with the corpus average and its main direction removed, so shared boilerplate counts for less. 1 is identical; half of all claim pairs score below ${K.sem_pct.p50.toFixed(2)}.</p>
    ${c.similar.slice(0, 10).map((s) => simCard(s)).join("")}</section>` +
    (pk ? `<section><h3>Projects like “${esc(c.projects[S.project].name)}” <span class="muted">in other claims</span></h3>${(SEC[pk].similar ?? []).map((s) => simCard(s, true)).join("")}</section>` : "");
}
function compareTab(c) {
  const A = new Map(W(c.id)), B = new Map(W(S.cmp)), b = CL[S.cmp];
  const both = [...A.keys()].filter((u) => B.has(u)).sort((x, y) => Math.min(B.get(y), A.get(y)) - Math.min(B.get(x), A.get(x)));
  const onlyA = [...A.keys()].filter((u) => !B.has(u)), onlyB = [...B.keys()].filter((u) => !A.has(u));
  const s = c.similar.find((x) => x.c === S.cmp)?.sem ?? (K.sem[c.i][b.i] / 100);
  return `<section><h3>${esc(c.id)} and ${esc(b.id)} <button class="btn" data-act="endcmp">End compare</button></h3>
    <div class="muted small">${esc(b.company)} · ${esc(b.sector)}</div>
    <div style="margin-top:10px"><span class="big">${s.toFixed(2)}</span> <span class="muted">semantic score: ${esc(semPhrase(s))}</span></div></section>
  <section><h3>Concepts</h3><div class="venn">
    <div><span class="big">${onlyA.length}</span><span class="k" style="--c:var(--a)">only ${esc(c.id)}</span></div>
    <div><span class="big">${both.length}</span><span class="k" style="--c:var(--both)">both</span></div>
    <div><span class="big">${onlyB.length}</span><span class="k" style="--c:var(--b)">only ${esc(b.id)}</span></div></div>
    <p class="explain" style="margin-top:6px">On the map: blue is only ${esc(c.id)}, orange only ${esc(b.id)}, green both. A reworded resubmission sits on top of its original; new work shows up as a separate island.</p></section>
  <section><h3>Technology areas</h3><div class="cmpmix"><span>${esc(c.id)}</span>${mixBar(SEC[c.id].mix, true)}<span>${esc(b.id)}</span>${mixBar(SEC[b.id].mix, true)}</div></section>
  <section><h3>Shared <span class="muted">${both.length}</span></h3><div class="chips">${both.slice(0, 30).map((u) => chip(u)).join("") || '<span class="muted">None</span>'}</div></section>
  <section><h3>Only in ${esc(c.id)} <span class="muted">${onlyA.length}</span></h3><div class="chips">${onlyA.slice(0, 30).map((u) => chip(u)).join("") || '<span class="muted">None</span>'}</div></section>
  <section><h3>Only in ${esc(b.id)} <span class="muted">${onlyB.length}</span></h3><div class="chips">${onlyB.slice(0, 30).map((u) => chip(u)).join("") || '<span class="muted">None</span>'}</div></section>
  <section><button class="btn" data-act="swap">Swap: open ${esc(b.id)} and compare with ${esc(c.id)}</button></section>`;
}
function renderConcept() {
  const u = S.concept;
  const named = NAMED[u];
  const nb = ADJ[u].slice().sort((a, b) => T.gen[a] - T.gen[b] || T.pr[b] - T.pr[a]);
  let mentions = "";
  if (S.claim !== null) {
    const c = CL[S.claim], snips = [];
    c.projects.forEach((p, pi) => p.m.forEach(([k, s, e, v]) => {
      if (v !== u) return;
      const t = p.fields[k];
      snips.push(`<p class="small" style="margin:0 0 8px;color:var(--text-2)"><span class="tag">${esc(c.projects.length > 1 ? p.name + " · " : "")}${esc(FIELDS[k])}</span><br>…${esc(t.slice(Math.max(0, s - 110), s))}<mark class="m" style="--c:${areaColour(T.area[u])}">${esc(t.slice(s, e))}</mark>${esc(t.slice(e, e + 110))}…</p>`);
    }));
    if (snips.length) mentions = `<section><h3>In ${esc(S.claim)} <span class="muted">${snips.length} mention${snips.length > 1 ? "s" : ""}</span></h3>${snips.slice(0, 8).join("")}</section>`;
  }
  const genTxt = named.length ? `Named in ${named.length} of ${NC} claims` : T.gen[u] === 1 ? "Not named by any claim: linked to concepts they name" : "Not named by any claim: two links out";
  panel.innerHTML = `<div class="ph"><button class="ibtn close" data-act="close-concept" title="Close" aria-label="Close">✕</button>
      ${S.claim !== null ? `<button class="btn" data-act="back" style="margin-bottom:8px">← Back to ${esc(S.claim)}</button>` : ""}
      <div class="eyebrow"><span style="color:${areaColour(T.area[u])}">●</span> ${esc(AREAS[T.area[u]]?.name ?? "")} · ${esc(G.clusters.meaning[T.mc[u]]?.label ?? "")}</div>
      <h2>${esc(T.title[u])}</h2><div class="facts"><span>${esc(T.desc[u] || "No short description")}</span></div>
      <div class="facts"><span>${esc(genTxt)}${T.generic[u] ? " · treated as generic vocabulary" : ""}</span>
      <a href="https://en.wikipedia.org/wiki/${encodeURIComponent(T.title[u].replace(/ /g, "_"))}" target="_blank" rel="noopener" style="color:var(--text)">Wikipedia ↗</a></div></div>
    <div class="pbody">${mentions}
      ${named.length ? `<section><h3>Claims that name it <span class="muted">by weight</span></h3><div class="tree">${named.slice(0, 40).map(([id, w]) =>
        `<div class="tnode" data-goto="${esc(id)}"><span class="nm">${esc(id)} · ${esc(CL[id].company)}</span><span class="c">${w.toFixed(1)}</span>${mixBar(SEC[id].mix)}</div>`).join("")}</div></section>` : ""}
      <section><h3>Linked articles <span class="muted">${nb.length} strongest links</span></h3><div class="chips">${nb.slice(0, 40).map((v) => chip(v)).join("")}</div></section>
    </div>`;
  wirePanel();
}
function wirePanel() {
  $$("[data-tab]", panel).forEach((b) => (b.onclick = () => { S.tab = b.dataset.tab; renderPanel(); }));
  $$("[data-sec]", panel).forEach((b) => (b.onclick = () => {
    const v = b.dataset.sec;
    if (v === "") selectSection(null, null);
    else { const [p, f] = v.split("/").map(Number); selectSection(p, Number.isNaN(f) || f === undefined ? null : f); }
  }));
  $$(".chip, mark.m", panel).forEach((b) => {
    if (!b.dataset.u) return;
    b.onclick = (e) => { e.stopPropagation(); S.hot = null; selectConcept(+b.dataset.u, { fly: true }); };
    b.onmouseenter = () => { S.hot = new Set([+b.dataset.u]); paint(true); };
    b.onmouseleave = () => { S.hot = null; paint(true); };
  });
  $$("[data-cmp]", panel).forEach((b) => (b.onclick = (e) => { e.stopPropagation(); startCompare(b.dataset.cmp); }));
  $$("[data-goto]", panel).forEach((b) => (b.onclick = (e) => { e.stopPropagation(); selectClaim(b.dataset.goto); }));
  $$("[data-open]", panel).forEach((b) => (b.onclick = () => {
    const [id, p] = b.dataset.open.split("/");
    if (p === undefined) startCompare(id); else selectClaim(id, { project: +p });
  }));
  $$("[data-tip]", panel).forEach((b) => {
    b.onmouseenter = (e) => { tip.innerHTML = esc(b.dataset.tip); tip.hidden = false; tip.style.left = e.clientX + 12 + "px"; tip.style.top = e.clientY + 12 + "px"; };
    b.onmouseleave = hideTip;
  });
  const act = (a, fn) => { const b = $(`[data-act="${a}"]`, panel); if (b) b.onclick = fn; };
  act("close", clearAll);
  act("close-concept", () => { S.concept = null; if (S.claim === null) clearAll(); else update(); });
  act("back", () => { S.concept = null; update(); });
  act("endcmp", () => { S.cmp = null; S.tab = "similar"; update(); frameFocus(); });
  act("swap", () => { const a = S.claim, b = S.cmp; selectClaim(b, { fly: false }); startCompare(a); });
  act("more", () => { const w = W(secKey()); $("#named", panel).innerHTML = w.map(([u, x]) => chip(u, `<span class="w">${x.toFixed(1)}</span>`, T.generic[u] ? "warn" : "")).join(""); wirePanel(); });
}

// ------------------------------------------------------------------ rail: claim list, search
function renderList() {
  const box = $("#claim-list");
  let cs = CLAIMS.filter((c) => S.sector === "all" || c.sector === S.sector);
  const key = { id: (c) => c.id, spread: (c) => -(SEC[c.id].spread ?? 0), outside: (c) => -(SEC[c.id].mix?.[OUTSIDE] ?? 0), concepts: (c) => -Object.keys(SEC[c.id].w).length }[S.sort];
  cs = cs.slice().sort((a, b) => { const x = key(a), y = key(b); return x < y ? -1 : x > y ? 1 : a.id.localeCompare(b.id); });
  const groups = S.sort === "id" && S.sector === "all" ? SECTORS.map((s) => [s, cs.filter((c) => c.sector === s)]) : [[null, cs]];
  box.innerHTML = groups.map(([s, list]) => (s ? `<div class="sector-h">${esc(s)} · ${list.length}</div>` : "") + list.map((c) => `
    <div class="citem${c.id === S.claim ? " on" : ""}${c.id === S.cmp ? " cmp" : ""}" data-id="${esc(c.id)}" role="listitem">
      <span class="id">${esc(c.id)}</span><span class="co">${esc(c.company)}</span>
      <span class="pj">${esc(c.projects.map((p) => p.name).join(" · "))}</span>${mixBar(SEC[c.id].mix)}</div>`).join("")).join("");
  $$(".citem", box).forEach((el) => {
    el.onclick = (e) => (e.altKey || e.shiftKey) && S.claim ? startCompare(el.dataset.id) : selectClaim(el.dataset.id);
    el.onmouseenter = () => { const k = CL[el.dataset.id].i; cSize[k] = Math.max(cSize[k], 20); cAlpha[k] = 1; cGeo.attributes.size.needsUpdate = cGeo.attributes.alpha.needsUpdate = true; };
    el.onmouseleave = () => paintClaims();
  });
}
$("#f-sector").innerHTML = `<option value="all">All sectors (${NC})</option>` + SECTORS.map((s) => `<option value="${esc(s)}">${esc(s)} (${CLAIMS.filter((c) => c.sector === s).length})</option>`).join("");
$("#f-sector").onchange = (e) => { S.sector = e.target.value; renderList(); paintClaims(); };
$("#f-sort").onchange = (e) => { S.sort = e.target.value; renderList(); };

const q = $("#q"), results = $("#results");
const lowerTitles = T.title.map((t) => t.toLowerCase());
let hits = [], hi = 0;
q.addEventListener("input", () => {
  const s = q.value.trim().toLowerCase();
  hits = [];
  if (s.length >= 2) {
    for (const c of CLAIMS) {
      const hay = `${c.id} ${c.company} ${c.projects.map((p) => p.name).join(" ")}`.toLowerCase();
      if (hay.includes(s)) hits.push({ kind: "claim", id: c.id, t: `${c.id} · ${c.company}`, d: c.projects.map((p) => p.name).join(" · "), r: c.id.toLowerCase() === s ? 0 : 1 });
    }
    const cs = [];
    for (let i = 0; i < N; i++) { const t = lowerTitles[i]; if (t.includes(s)) cs.push([i, (t.startsWith(s) ? 0 : 2) + (T.gen[i] ? 1 : 0) - T.pr[i] * 0.01]); }
    cs.sort((a, b) => a[1] - b[1]);
    hits = hits.sort((a, b) => a.r - b.r).slice(0, 8).concat(cs.slice(0, 12).map(([i]) => ({ kind: "concept", u: i, t: T.title[i], d: T.desc[i] })));
  }
  hi = 0; drawHits();
});
function drawHits() {
  results.innerHTML = hits.map((h, k) => `<li class="${k === hi ? "on" : ""}" data-k="${k}"><span class="k">${h.kind}</span><span style="min-width:0"><div>${esc(h.t)}</div><div class="d">${esc(h.d ?? "")}</div></span></li>`).join("");
  $$("li", results).forEach((li) => (li.onmousedown = (e) => { e.preventDefault(); choose(+li.dataset.k); }));
}
function choose(k) {
  const h = hits[k]; if (!h) return;
  q.value = ""; hits = []; drawHits(); q.blur();
  if (h.kind === "claim") selectClaim(h.id); else selectConcept(h.u, { fly: true });
}
q.addEventListener("keydown", (e) => {
  if (e.key === "ArrowDown") { hi = Math.min(hits.length - 1, hi + 1); drawHits(); e.preventDefault(); }
  else if (e.key === "ArrowUp") { hi = Math.max(0, hi - 1); drawHits(); e.preventDefault(); }
  else if (e.key === "Enter") choose(hi);
  else if (e.key === "Escape") { q.value = ""; hits = []; drawHits(); }
});
q.addEventListener("blur", () => setTimeout(() => { results.innerHTML = ""; }, 150));

// ------------------------------------------------------------------ legend
function renderLegend() {
  const lg = $("#legend");
  let body = "";
  if (S.cmp) {
    body = `<div class="item"><span class="sw" style="background:${P.a}"></span>Only ${esc(S.claim)}</div><div class="item"><span class="sw" style="background:${P.b}"></span>Only ${esc(S.cmp)}</div><div class="item"><span class="sw" style="background:${P.both}"></span>Both</div>`;
  } else if (S.colour === "area") {
    const n = AREAS.map((_, a) => 0); for (let i = 0; i < N; i++) if (T.gen[i] <= S.gens && T.area[i] >= 0) n[T.area[i]]++;
    body = AREAS.map((a, k) => `<div class="item${S.areaOff.has(k) ? " off" : ""}" data-area="${k}" title="${esc(a.about)}. Click to hide or show."><span class="sw" style="background:${areaColour(k)}"></span>${esc(a.name)}<span class="n">${n[k].toLocaleString()}</span></div>`).join("");
  } else if (S.colour === "gen") {
    const c = [0, 1, 2].map((g) => baseColour(T.gen.indexOf(g)));
    body = ["Named in a claim", "1 link out", "2 links out"].map((t, g) => `<div class="item"><span class="sw" style="background:${c[g]}"></span>${t}</div>`).join("");
  } else {
    const steps = P.dark ? P.seq : [...P.seq].reverse();
    body = [["1 claim", 0], ["2", 1], ["3 to 7", 2], ["8 to 19", 3], ["20 or more", 4]].map(([t, k]) => `<div class="item"><span class="sw" style="background:${steps[k]}"></span>${t}</div>`).join("") +
      `<div class="item"><span class="sw" style="background:${P.faint}"></span>Named by none (context)</div>`;
  }
  body += `<div class="item"><span class="sw ring"></span>A claim, at the centre of its concepts</div>`;
  const title = S.cmp ? "Compare" : { area: "Technology area", gen: "Steps from a claim", df: "Claims naming it" }[S.colour];
  lg.innerHTML = `<div class="lt"><span>${title}</span><button class="ibtn mob" style="width:20px;height:20px" data-act="lg">▾</button></div><div class="body">${body}</div>`;
  $$("[data-area]", lg).forEach((el) => (el.onclick = () => { const a = +el.dataset.area; S.areaOff.has(a) ? S.areaOff.delete(a) : S.areaOff.add(a); paint(); renderLegend(); }));
  const t = $('[data-act="lg"]', lg); if (t) t.onclick = () => lg.classList.toggle("open");
}

// ------------------------------------------------------------------ toolbar
$$("#layout button").forEach((b) => (b.onclick = () => setLayout(b.dataset.v)));
$$("#gens button").forEach((b) => (b.onclick = () => { S.gens = +b.dataset.v; $$("#gens button").forEach((x) => x.classList.toggle("on", x === b)); paint(); renderLegend(); }));
$("#colour").onchange = (e) => { S.colour = e.target.value; paint(); renderLegend(); };
const toggle = (id, key, after) => { const b = $(id); b.onclick = () => { S[key] = !S[key]; b.setAttribute("aria-pressed", S[key]); after?.(); dirty = true; }; };
toggle("#t-edges", "edges", paint);
toggle("#t-claims", "claims", paintClaims);
toggle("#t-labels", "labels");
toggle("#t-spin", "spin");
$("#t-theme").onclick = () => {
  const next = document.documentElement.dataset.theme === "light" ? "dark" : "light";
  document.documentElement.dataset.theme = next; store.set("ccm-theme", next);
  palette(); themeScene(); paint(); renderPanel(); renderList(); renderLegend();
};
$("#t-help").onclick = () => ($("#intro").hidden = false);
$("#intro-ok").onclick = () => { $("#intro").hidden = true; store.set("ccm-intro", "1"); };
$("#menu-btn").onclick = () => document.body.classList.toggle("rail-open");
$("#z-in").onclick = () => zoom(0.7);
$("#z-out").onclick = () => zoom(1.45);
$("#z-fit").onclick = () => (FOCUS ? frameFocus() : flyTo(HOME.target, homeDist()));
function zoom(f) {
  const d = camera.position.clone().sub(controls.target);
  flyTo(controls.target.clone(), Math.min(controls.maxDistance, Math.max(controls.minDistance, d.length() * f)));
}
addEventListener("keydown", (e) => {
  if (e.target.matches("input, select, textarea")) return;
  if (e.key === "Escape") { if (S.concept !== null && S.claim !== null) { S.concept = null; update(); } else if (S.cmp) { S.cmp = null; S.tab = "overview"; update(); } else clearAll(); }
  else if (e.key === "/") { e.preventDefault(); q.focus(); }
  else if (e.key === "l") setLayout(S.layout === "meaning" ? "links" : "meaning");
  else if (e.key === "f") $("#z-fit").click();
});

// ------------------------------------------------------------------ URL state (shareable links)
function syncHash() {
  const p = new URLSearchParams();
  if (S.claim) p.set("c", S.claim);
  if (S.project !== null) p.set("p", S.project);
  if (S.field !== null) p.set("f", S.field);
  if (S.cmp) p.set("cmp", S.cmp);
  if (S.concept !== null) p.set("a", T.id[S.concept]);
  if (S.layout !== "meaning") p.set("layout", S.layout);
  const h = p.toString();
  history.replaceState(null, "", h ? "#" + h : location.pathname);
}
function readHash() {
  const p = new URLSearchParams(location.hash.slice(1));
  if (p.get("layout") === "links") { S.layout = "links"; cur.set(POS.links); $$("#layout button").forEach((b) => b.classList.toggle("on", b.dataset.v === "links")); }
  const c = p.get("c");
  if (c && CL[c]) {
    S.claim = c;
    if (p.has("p")) S.project = +p.get("p");
    if (p.has("f")) S.field = +p.get("f");
    if (p.get("cmp") && CL[p.get("cmp")]) { S.cmp = p.get("cmp"); S.tab = "compare"; }
  }
  if (p.has("a")) { const i = T.id.indexOf(+p.get("a")); if (i >= 0) S.concept = i; }
}

// ------------------------------------------------------------------ start
$("#stats").textContent = `${N.toLocaleString()} articles · ${T.gen.filter((g) => g === 0).length.toLocaleString()} named in ${NC} claims · ${G.n_links.toLocaleString()} links`;
readHash();
resize(); camera.position.copy(HOME.pos).setLength(homeDist()); themeScene(); update();
if (FOCUS) frameFocus();
if (!store.get("ccm-intro") && S.claim === null) $("#intro").hidden = false;
requestAnimationFrame(frame);
$("#loading").classList.add("done");
