// Regression locks for performance changes: exact deterministic order and
// geometry, not timing thresholds that depend on the machine running CI.
// Run: node --test tests/test_webapp_performance.mjs
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { test } from 'node:test';
import { GraphModel } from '../webapp/core/model.js';
import { computeOrder, Orderer } from '../webapp/layouts/order.js';
import { Layouter } from '../webapp/layouts/radial.js';
import { Renderer } from '../webapp/stylepacks/codex/renderer.js';
import { App } from '../webapp/kernel/app.js';
import { md } from '../webapp/kernel/md.js';
import { quadraticPoint, quadraticSlice, quadraticLength, quadraticViewport }
  from '../webapp/stylepacks/codex/curves.js';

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
  { name: 'dense depth', fan: 5, depth: 3, options: { leafAlign: 'depth', innerRadius: 90 } },
  { name: 'folded attributes', fan: 3, depth: 3, fold: true, options: { leafAlign: 'depth' } },
  { name: 'world', fan: 3, depth: 3, world: true, options: { leafAlign: 'depth', stagger: false } },
  { name: 'links only', fan: 3, depth: 2, order: { text: 0 }, options: { stagger: true } },
  { name: 'negative text slice', fan: 3, depth: 2, order: { textChars: -2 }, options: {} },
];

// Captured from the unoptimized implementations. Each pair covers the
// complete order map and the complete layout (positions + diagnostics).
const expected = {
  'sparse rim': ['2191080ac20bb43563567b7904337c917be32725f318866635d3d14dcbc7f7cb', '3a7442ffab143a229a1df3103da915e4a514888ee4ea3d2bdc743cd2f39c9f1c'],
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
