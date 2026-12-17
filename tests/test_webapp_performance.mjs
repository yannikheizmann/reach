// Regression locks for performance changes: exact deterministic order and
// geometry, not timing thresholds that depend on the machine running CI.
// Run: node --test tests/test_webapp_performance.mjs
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { test } from 'node:test';
import { GraphModel } from '../webapp/core/model.js';
import { computeOrder, Orderer } from '../webapp/layouts/order.js';
import { Layouter } from '../webapp/layouts/radial.js';
import { Renderer } from '../webapp/ui/renderer.js';
import { App } from '../webapp/kernel/app.js';
import { md } from '../webapp/kernel/md.js';
import { Theme } from '../webapp/ui/theme.js';
import { quadraticPoint, quadraticSlice, quadraticLength, quadraticViewport }
  from '../webapp/ui/curves.js';

const require = createRequire(import.meta.url);

function colorTokens() {
  const oldDocument = globalThis.document, oldComputed = globalThis.getComputedStyle;
  globalThis.document = { documentElement: {} };
  globalThis.getComputedStyle = () => ({ getPropertyValue: () => '' });
  try { return Theme.tokens(); }
  finally {
    if (oldDocument === undefined) delete globalThis.document;
    else globalThis.document = oldDocument;
    if (oldComputed === undefined) delete globalThis.getComputedStyle;
    else globalThis.getComputedStyle = oldComputed;
  }
}

test('strand colors stay unique for small graphs and folded palettes', () => {
  const t = colorTokens();
  for (let n = 1; n <= 128; n++) {
    const colors = t.familySamples(n).map(s => s.fill);
    assert.equal(new Set(colors).size, n, `${n} families repeat a color`);
  }
  const samples = t.familySamples(7);
  const lightness = hex => {
    const c = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
    return (Math.max(...c) + Math.min(...c)) / 2;
  };
  for (const [a, b] of [[1, 4], [2, 5]]) {
    const base = t.familyColor(samples[a].u);
    assert.equal(base, t.familyColor(samples[b].u));
    assert.ok(lightness(samples[a].fill) > lightness(base));
    assert.ok(lightness(samples[b].fill) < lightness(base));
  }
});

test('color fix keeps unique small-set anchors and the existing large-graph colors', () => {
  const t = colorTokens();
  assert.deepEqual(t.familySamples(4).map(s => s.fill),
    [0, 1 / 3, 1, 2 / 3].map(u => t.familyColor(u)));
  for (const n of [8, 13, 32]) {
    const expected = Array.from({ length: n }, (_, r) => {
      const th = (r + .5) / n, span = n / (n - 2);
      return t.familyColor(Math.max(0, Math.min(1,
        .5 + ((1 - Math.abs(1 - 2 * th)) - .5) * span)), th);
    });
    assert.deepEqual(t.familySamples(n).map(s => s.fill), expected);
  }
});

function fixture(fan, depth) {
  const nodes = [], edges = [], research = [];
  const words = ['attention', 'trees', 'probability', 'learning', 'geometry'];
  function add(id, parent, d, kind, title) {
    const n = { id, parent, depth: d, kind, title,
      docText: `${words[nodes.length % words.length]} and ${words[(nodes.length * 3) % words.length]} **models**` };
    nodes.push(n);
    if (parent) edges.push({ from: parent, to: id, type: 'contains' });
    return n;
  }
  function branch(id, parent, d) {
    add(id, parent, d, d ? 'direction' : 'root', `Topic ${id}`);
    research.push(id);
    if (d) {
      add(`${id}/_literature`, id, d + 1, 'literature', 'Literature');
      for (let i = 0; i < 3; i++)
        add(`${id}/_literature/${i}`, `${id}/_literature`, d + 2, 'literature', `Paper ${i}`);
    }
    if (d < depth) for (let i = 0; i < fan; i++) branch(`${id}/${i}`, id, d + 1);
  }
  branch('.', null, 0);
  for (let i = 1; i < research.length; i++) {
    const to = research[(i * 17 + 3) % research.length];
    if (to !== research[i]) edges.push({ from: research[i], to, type: i % 2 ? 'informs' : 'reuses' });
  }
  return new GraphModel({ meta: { title: 'Test corpus', root: '.' }, nodes, edges });
}

const hash = value => createHash('sha256').update(JSON.stringify(value)).digest('hex');
const scenarios = [
  { name: 'sparse rim', fan: 2, depth: 2, options: { leafAlign: 'rim' } },
  { name: 'sparse rim, fans uncapped', fan: 2, depth: 2, options: { leafAlign: 'rim', fanMax: 0 } },
  { name: 'dense depth', fan: 5, depth: 3, options: { leafAlign: 'depth', innerRadius: 90 } },
  { name: 'folded attributes', fan: 3, depth: 3, fold: true, options: { leafAlign: 'depth' } },
  { name: 'world', fan: 3, depth: 3, world: true, options: { leafAlign: 'depth', stagger: false } },
  { name: 'links only', fan: 3, depth: 2, order: { text: 0 }, options: { stagger: true } },
  { name: 'negative text slice', fan: 3, depth: 2, order: { textChars: -2 }, options: {} },
];

// Captured from the unoptimized implementations. Each pair covers the
// complete order map and the complete layout (positions + diagnostics).
const expected = {
  // fanMax closes the deep fans of a sparse graph; fanMax 0 is the
  // layout as it was before the cap, hash for hash.
  'sparse rim': ['2191080ac20bb43563567b7904337c917be32725f318866635d3d14dcbc7f7cb', '6742bb17e3eb4303c88c139104ff35fc670c103b2bbbce56e215ee45d99473d9'],
  'sparse rim, fans uncapped': ['2191080ac20bb43563567b7904337c917be32725f318866635d3d14dcbc7f7cb', '3a7442ffab143a229a1df3103da915e4a514888ee4ea3d2bdc743cd2f39c9f1c'],
  'dense depth': ['ba16d0cac8b5011ed96f87d37aeab1591e71b392d0614d654f1c6618fa99b96d', '1d51cc3fcc90210d256d24ad3e5ce1c19b35232a577c9d7fe0f930d67fc53cb5'],
  'folded attributes': ['528dda81ecf02808e0a671d597584c30d7aeae8be5efa1687e564decd32deb9d', 'cf84da174edb155379aaff795c43ddf15d53d0d74b29732f25eb4706faae38d6'],
  'world': ['528dda81ecf02808e0a671d597584c30d7aeae8be5efa1687e564decd32deb9d', 'ec949e65aedeffc5dba53118a36d554d1d402d9cddb94ffe70aa3f7b5aa82026'],
  'links only': ['c8a4f70c573859b93f53eba970951300722949018155b90ac9d8c6a15c3ff42b', '62350e9e1aa027270f4ea7b1c3f30e55f32763f1f716fb83929edb42f66e3d23'],
  'negative text slice': ['db7387bd72d9898b8a4c9150859412783b3614529a43126fa39fe76bf570023a', 'fc07e416a2af8f23ab69c72c832afabf4b242afb4b3b0cb7e5f9c42df6e3594d'],
};

for (const scenario of scenarios) test(scenario.name, () => {
  const model = fixture(scenario.fan, scenario.depth);
  const order = computeOrder(model, scenario.order);
  const visible = new Set(model.nodes().map(n => n.id));
  if (scenario.fold) for (const id of model.subtree('./0'))
    if (model.parent(id) !== './0' || model.get(id).kind !== 'literature') visible.delete(id);
  const state = { order, viewRoot: scenario.world ? './0' : null };
  if (state.viewRoot) {
    const world = new Set([state.viewRoot, ...model.subtree(state.viewRoot)]);
    for (const id of visible) if (!world.has(id)) visible.delete(id);
  }
  const sizes = new Map(model.nodes().map((n, i) => [n.id, { w: 80 + i % 100, h: 28 + i % 17 }]));
  const layout = Layouter.compute(model, state, { visible, sizes, options: scenario.options, gap: 12 });
  const actual = [hash([...order]), hash(layout)];
  if (process.env.REACH_PRINT_GOLDENS) console.log(scenario.name, JSON.stringify(actual));
  else assert.deepEqual(actual, expected[scenario.name]);
});

test('a small graph closes its deep fans around their parent', () => {
  // two strands; one runs root > a > a/x > two leaves, the other root > b > b/y
  const ids = ['.', './a', './a/x', './a/x/1', './a/x/2', './b', './b/y'];
  const nodes = ids.map(id => ({ id, kind: id === '.' ? 'root' : 'direction', title: id,
    parent: id === '.' ? null : id.slice(0, id.lastIndexOf('/')), depth: id.split('/').length - 1, docText: '' }));
  const model = new GraphModel({ meta: { title: 'Small', root: '.' }, nodes,
    edges: nodes.filter(n => n.parent).map(n => ({ from: n.parent, to: n.id, type: 'contains' })) });
  const sizes = new Map(ids.map(id => [id, { w: 160, h: 40 }]));
  const radial = colorTokens().radial;
  const layout = fanMax => Layouter.compute(model, { order: computeOrder(model) },
    { sizes, gap: 12, options: { ...radial, fanMax } }).nodes;
  const arc = P => { const a = P['./a/x/1'], b = P['./a/x/2']; return Math.abs(a.a - b.a) * a.r; };
  const open = layout(0), closed = layout(500);
  assert.ok(arc(open) > 1500, `uncapped leaves sit ${Math.round(arc(open))}px apart`);
  assert.ok(Math.abs(arc(closed) - 500) < 1, `capped leaves sit ${Math.round(arc(closed))}px apart`);
  for (const id of ['./a', './b']) assert.equal(closed[id].a, open[id].a, `${id} keeps its place on the first ring`);
  const mid = (closed['./a/x/1'].a + closed['./a/x/2'].a) / 2;
  assert.ok(Math.abs(closed['./a/x'].a - mid) < 1e-9, 'the parent stays centered on its fan');
});

test('layered view stacks depths, centers parents and clears measured boxes', () => {
  const model = fixture(3, 3), order = computeOrder(model);
  const visible = new Set(model.nodes().map(n => n.id));
  const sizes = new Map(model.nodes().map((n, i) => [n.id, { w: 80 + i % 100, h: 28 + i % 17 }]));
  const args = { visible, sizes, gap: 12,
    options: { leafAlign: 'depth', innerRadius: 580, ringGap: 260,
      layered: { layerGap: 120, siblingGap: 56 } } };
  const state = { order, layoutMode: 'layered' };
  const layout = Layouter.compute(model, state, args);
  assert.equal(layout.mode, 'layered');
  assert.equal(layout.overlaps, 0);
  assert.deepEqual(layout, Layouter.compute(model, state, args));
  const research = Object.entries(layout.nodes).filter(([, n]) => !n.sat);
  const byDepth = new Map();
  for (const [id, n] of research) {
    if (!byDepth.has(n.depth)) byDepth.set(n.depth, []);
    byDepth.get(n.depth).push([id, n]);
  }
  const depths = [...byDepth.keys()].sort((a, b) => a - b);
  for (let i = 1; i < depths.length; i++) {
    const below = Math.min(...byDepth.get(depths[i]).map(([, n]) => n.y));
    const above = Math.max(...byDepth.get(depths[i - 1]).map(([, n]) => n.y));
    assert.ok(below > above, `layer ${depths[i]} is not below layer ${depths[i - 1]}`);
  }
  for (const [id, n] of research) {
    const kids = model.children(id)
      .map(c => layout.nodes[c]).filter(q => q && !q.sat);
    if (!kids.length) continue;
    const xs = kids.map(q => q.x).sort((a, b) => a - b);
    assert.ok(Math.abs(n.x - (xs[0] + xs.at(-1)) / 2) < 1e-9,
      id + ' is not centered over its children');
    const ordered = kids.slice().sort((a, b) => a.x - b.x);
    const local = ordered[0].lanes;
    const period = 2 * (local - 1);
    for (let i = 0; i < ordered.length; i++) {
      const step = local > 1 ? i % period : 0;
      const want = local > 1 && step > local - 1 ? period - step : step;
      assert.equal(ordered[i].level, want,
        id + ' children do not alternate through sublevels');
    }
  }
  assert.ok(layout.diag.layers.some(layer => layer.lanes > 1),
    'dense layers do not use sublevels');
  assert.ok(research.some(([, n]) => n.level > 0),
    'no node sits on a deeper sublevel');
  assert.equal(layout.overlaps, 0);
  const boxes = research.map(([id, n]) => ({ id, n, size: sizes.get(id) }));
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    const xOverlap = Math.min(a.n.x + a.size.w / 2, b.n.x + b.size.w / 2) -
      Math.max(a.n.x - a.size.w / 2, b.n.x - b.size.w / 2);
    const yOverlap = Math.min(a.n.y + a.size.h / 2, b.n.y + b.size.h / 2) -
      Math.max(a.n.y - a.size.h / 2, b.n.y - b.size.h / 2);
    assert.ok(xOverlap <= 0.5 || yOverlap <= 0.5,
      `${a.id} overlaps ${b.id}`);
  }
  // top-level families keep disjoint vertical columns
  const family = (id) => id.split('/').slice(0, 2).join('/');
  const columns = new Map();
  for (const [id, n] of research) {
    if (id === '.') continue;
    const top = family(id);
    const box = columns.get(top) || { left: Infinity, right: -Infinity };
    const w = sizes.get(id).w / 2;
    box.left = Math.min(box.left, n.x - w);
    box.right = Math.max(box.right, n.x + w);
    columns.set(top, box);
  }
  const spans = [...columns.entries()].sort((a, b) => a[1].left - b[1].left);
  for (let i = 1; i < spans.length; i++)
    assert.ok(spans[i][1].left > spans[i - 1][1].right,
      `${spans[i - 1][0]} and ${spans[i][0]} overlap columnwise`);
  const flat = Layouter.compute(model, state, {
    ...args, options: { ...args.options,
      layered: { ...args.options.layered, maxLevels: 1 } } });
  assert.ok(flat.diag.layers.every(layer => layer.lanes === 1));
  assert.ok(layout.bounds.width < flat.bounds.width - 1,
    'sublevels do not narrow the widest fan');
  for (const n of Object.values(layout.nodes)) {
    assert.ok(Number.isFinite(n.x) && Number.isFinite(n.y));
    if (n.sat) assert.equal(n.a, 0);
  }
});

test('text metrics reuse only identical text and font tuples', () => {
  const renderer = Object.create(Renderer);
  let calls = 0;
  renderer.font = 'serif';
  renderer._mctx = { font: '', measureText(text) { calls++; return { width: text.length * 5 }; } };
  assert.equal(renderer.mw('hello', 12), 25);
  assert.equal(renderer.mw('hello', 12), 25);
  assert.equal(calls, 1);
  renderer.mw('hello', 14);
  renderer.mw('hello', 12, 700);
  renderer.mw('hello', 12, '', 'sans-serif');
  assert.equal(calls, 4);
  renderer.runLayout();
  renderer.mw('hello', 12);
  assert.equal(calls, 5);
});

test('async ordering falls back to the exact solver without browser workers', async () => {
  const model = fixture(3, 2);
  assert.deepEqual(await Orderer.orderAsync(model, { textChars: -2 }), computeOrder(model, { textChars: -2 }));
});

test('worker payload retains exact ordering for every text-slice mode', async () => {
  const oldWorker = globalThis.Worker, oldLocation = globalThis.location;
  let terminated = 0;
  globalThis.location = { protocol: 'http:' };
  globalThis.Worker = class {
    postMessage(data) {
      const order = computeOrder(new GraphModel(data.graph), data.options);
      queueMicrotask(() => this.onmessage({ data: { order } }));
    }
    terminate() { terminated++; }
  };
  try {
    const model = fixture(3, 2);
    for (const node of model.nodes()) node.docText = node.docText.repeat(200);
    for (const options of [{}, { textChars: -2 }, { textChars: 0 }, { textChars: undefined }])
      assert.deepEqual(await Orderer.orderAsync(model, options), computeOrder(model, options));
    assert.equal(terminated, 4);
  } finally {
    if (oldWorker === undefined) delete globalThis.Worker;
    else globalThis.Worker = oldWorker;
    if (oldLocation === undefined) delete globalThis.location;
    else globalThis.location = oldLocation;
  }
});

test('search text caches are source-, field-, node- and vendor-sensitive', () => {
  const previousWindow = globalThis.window, previousDocument = globalThis.document;
  let renders = 0;
  globalThis.window = { marked: { parseInline(s) { renders++; return s; } } };
  globalThis.document = { createElement() {
    return { set innerHTML(s) { this.textContent = s; } };
  } };
  try {
    const app = Object.create(App.prototype), n = {};
    assert.equal(app._searchText(n, 'title', 'some  text'), 'some text');
    assert.equal(app._searchText(n, 'title', 'some  text'), 'some text');
    assert.equal(renders, 1);
    assert.equal(app._searchText(n, 'title', 'changed'), 'changed');
    app._searchText(n, 'summary', 'changed');
    app._searchText({}, 'title', 'changed');
    assert.equal(renders, 4);
    window.marked = { parseInline(s) { renders++; return s; } };
    app._searchText(n, 'title', 'changed');
    assert.equal(renders, 5);
  } finally {
    if (previousWindow === undefined) delete globalThis.window;
    else globalThis.window = previousWindow;
    if (previousDocument === undefined) delete globalThis.document;
    else globalThis.document = previousDocument;
  }
});

test('equation caching preserves exact HTML and separates display modes', () => {
  const previousWindow = globalThis.window;
  let calls = 0;
  globalThis.window = {
    marked: { parse: s => s, parseInline: s => s },
    katex: { renderToString(tex, options) {
      calls++;
      return `<math display="${options.displayMode}">${tex}</math>`;
    } },
  };
  try {
    const expected = '<math display="false">x</math>';
    assert.equal(md('$x$'), expected);
    assert.equal(md('$x$'), expected);
    assert.equal(calls, 1);
    assert.equal(md('$$x$$'), '<math display="true">x</math>');
    assert.equal(md('$$x$$', { inline: true }), expected);
    assert.equal(calls, 2);
    window.katex = { renderToString() { calls++; return 'new renderer'; } };
    assert.equal(md('$x$'), 'new renderer');
    assert.equal(calls, 3);
  } finally {
    if (previousWindow === undefined) delete globalThis.window;
    else globalThis.window = previousWindow;
  }
});

test('approximation tildes do not strike out scientific prose; explicit strike still works', () => {
  const previousWindow = globalThis.window;
  globalThis.window = { marked: require('../webapp/vendor/marked.min.js') };
  try {
    const text = '**R-CNN**: get ~2000 candidate regions per image, warp each to 224×224, classify each with a fine-tuned AlexNet, then refine boxes with class-specific linear regressors. It was slow (~50 s/image).';
    for (const options of [undefined, { inline: true }]) {
      const html = md(text, options);
      assert.ok(!html.includes('<del>'));
      assert.ok(html.includes('~2000 candidate regions'));
      assert.ok(html.includes('~50 s/image'));
      assert.ok(html.includes('<strong>R-CNN</strong>'));
      assert.ok(md('~~obsolete~~ but ~20 and ~50 are approximate', options).includes('<del>obsolete</del>'));
    }
  } finally {
    if (previousWindow === undefined) delete globalThis.window;
    else globalThis.window = previousWindow;
  }
});

test('tilde fix preserves URLs, code, math and GFM tables', () => {
  const previousWindow = globalThis.window;
  globalThis.window = {
    marked: require('../webapp/vendor/marked.min.js'),
    katex: { renderToString(tex) { return `<math>${tex}</math>`; } },
  };
  try {
    const html = md('https://example.com/~user/path\n\n`~2000 ~50 $cost$` and $a~b$.');
    assert.ok(html.includes('href="https://example.com/~user/path"'));
    assert.ok(html.includes('<code>~2000 ~50 $cost$</code>'));
    assert.ok(html.includes('<math>a~b</math>'));
    assert.ok(md('| A | B |\n| --- | --- |\n| ~20 | ~50 |').includes('<table>'));
  } finally {
    if (previousWindow === undefined) delete globalThis.window;
    else globalThis.window = previousWindow;
  }
});

test('viewport clipping retains both tips of an offscreen quadratic loop', () => {
  const curve = [100, 100, -20000, -15000, 200, 120];
  const intervals = quadraticViewport(curve, { x: 0, y: 0, k: 1 }, 400, 300, 8);
  assert.equal(intervals.length, 2);
  assert.equal(intervals[0][0], 0);
  assert.equal(intervals[1][1], 1);
  assert.ok(intervals[0][1] < .1 && intervals[1][0] > .9);
  for (const [lo, hi] of intervals) {
    const piece = quadraticSlice(curve, lo, hi);
    for (const u of [0, .25, .5, .75, 1]) {
      const original = quadraticPoint(curve, lo + (hi - lo) * u);
      const sliced = quadraticPoint(piece, u);
      assert.ok(Math.hypot(original[0] - sliced[0], original[1] - sliced[1]) < 1e-8);
    }
  }
});

test('quadratic arc lengths retain dash phase, including straight and turning curves', () => {
  for (const curve of [[0, 0, 50, 0, 100, 0], [0, 0, 100, 0, 0, 0],
    [100, 100, -20000, -15000, 200, 120], [0, 0, 50000, 0, 100000.000001, .000001]]) {
    let length = 0, previous = quadraticPoint(curve, 0);
    const end = .91, steps = 30000;
    for (let i = 1; i <= steps; i++) {
      const point = quadraticPoint(curve, end * i / steps);
      length += Math.hypot(point[0] - previous[0], point[1] - previous[1]);
      previous = point;
    }
    assert.ok(Math.abs(quadraticLength(curve, end) - length) < .0001);
  }
});

test('camera-space quadratic clipping never omits a visible sample', () => {
  for (let i = 0; i < 40; i++) {
    const curve = [i * 71 - 1000, i * 113 - 1500, -i * 233, i * 89,
      i * 97 - 1500, i * 131 - 2000];
    const view = { x: 200, y: 150, k: .3, r: i / 7 };
    const intervals = quadraticViewport(curve, view, 400, 300, 8);
    for (let n = 0; n <= 500; n++) {
      const t = n / 500, [x, y] = quadraticPoint(curve, t);
      const sx = view.x + view.k * (Math.cos(view.r) * x - Math.sin(view.r) * y);
      const sy = view.y + view.k * (Math.sin(view.r) * x + Math.cos(view.r) * y);
      if (sx >= 0 && sx <= 400 && sy >= 0 && sy <= 300)
        assert.ok(intervals.some(([lo, hi]) => t >= lo - 1e-10 && t <= hi + 1e-10));
    }
  }
});

test('placement and drawing share the actual truncated label, including ellipsis width', () => {
  const renderer = Object.create(Renderer);
  renderer.font = 'serif';
  renderer.t = { box: { maxLines: 2 } };
  renderer._mctx = { font: '', measureText(text) { return { width: text.length * 5 }; } };
  const lines = renderer._labelLines('aaaaa bbbbb ccccc ddddd', 50, 12, 400, 'serif');
  assert.deepEqual(lines, ['aaaaa', 'bbbbb…']);
  assert.equal(Math.max(...lines.map(l => renderer.mw(l, 12, 400, 'serif'))), 30);
});

test('compact dense depth bands retain the first radius and clear all measured boxes', () => {
  const model = fixture(5, 4), order = computeOrder(model);
  const visible = new Set(model.nodes().map(n => n.id));
  const sizes = new Map(model.nodes().map(n => [n.id, { w: 180, h: 60 }]));
  const args = { visible, sizes, gap: 12,
    options: { leafAlign: 'depth', innerRadius: 580, ringGap: 260, stagger: 'auto' } };
  const old = Layouter.compute(model, { order }, args);
  const next = Layouter.compute(model, { order }, { ...args, options: { ...args.options, compact: true } });
  assert.ok(next.diag.compact);
  assert.ok(next.radius < old.radius);
  assert.equal(next.overlaps, 0);
  assert.equal(Object.keys(next.nodes).length, Object.keys(old.nodes).length);
  for (const [id, n] of Object.entries(next.nodes)) {
    if (n.depth === 1 && !n.sat) assert.equal(n.r, old.nodes[id].r);
    assert.ok(Number.isFinite(n.x) && Number.isFinite(n.y));
  }
  for (const band of next.diag.compact.bands) {
    if (band.depth === 1) continue;
    const radii = new Set(Object.values(next.nodes).filter(n => !n.sat && n.depth === band.depth).map(n => n.r));
    for (const radius of radii) {
      const ns = Object.values(next.nodes).filter(n => !n.sat && n.depth === band.depth && n.r === radius)
        .sort((a, b) => a.a - b.a);
      if (ns.length < 2) continue;
      for (let i = 0; i < ns.length; i++) {
        const a = ns[i], b = ns[(i + 1) % ns.length];
        const delta = (b.a - a.a + 2 * Math.PI) % (2 * Math.PI);
        const need = Math.atan((30 + 6) / (a.r - 90)) +
          Math.atan((30 + (b.grid?.px || 0) + 6) / (b.r - 90));
        assert.ok(delta >= need - 1e-8);
      }
    }
  }
  const bands = next.diag.compact.bands;
  for (let i = 1; i < bands.length; i++)
    assert.ok(Math.abs(bands[i].r - bands[i - 1].r - next.diag.compact.pitch) < 1e-8);
  assert.ok(bands.some(b => b.lanes > 2));
  assert.ok(bands.at(-1).lanes >= 2);
  const signed = a => ((a + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
  for (const [id, n] of Object.entries(next.nodes)) {
    if (n.sat || !n.depth) continue;
    const cs = order.get(id).filter(c => next.nodes[c] && !next.nodes[c].sat);
    if (!cs.length) continue;
    const left = signed(next.nodes[cs[0]].a - n.a);
    const right = signed(next.nodes[cs.at(-1)].a - n.a);
    assert.ok(Math.abs(left + right) < 1e-8, id + ' is not centered on its fan');
  }
});
