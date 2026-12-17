/**
 * layouts/layered — a top-down reading of the same tree.
 *
 * The root stands at the top; every child layer sits beneath its
 * parent; siblings spread horizontally in the order the Orderer
 * chose, and a parent centers over its direct children.  Unlike
 * the radial layouter there is no angular sector: subtrees pack
 * against each other with a measured contour merge, so a wide
 * label never overlaps its neighbour and a narrow one never
 * claims air it does not need.
 *
 * Everything here is geometry measured from the renderer's own
 * boxes (`sizes`) plus two clear-air gaps from the theme.  Layer
 * y is the previous layer's measured bottom plus the gap plus
 * this layer's measured top; x is a tidy-tree contour merge, so
 * the horizontal pitch is as wide as the labels actually are.
 * Attribute satellites (literature/video bundles, chip grids)
 * ride beside their owner instead of around a ring.
 *
 * Renderer-independent and deterministic.  The radial view stays
 * the default; this module is only called when the app's
 * layoutMode is "layered".
 */

const DEFAULTS = {
  layerGap: 120,     // clear air between measured layer bands
  siblingGap: 56,    // minimum clear air between neighbouring boxes
  chipGap: 4,        // attribute grid rows
  attrGap: 18,       // air between a node and its attribute column
  badgeRoom: 70,     // crown badges rise into the layer air
};

const finite = (x) => Number.isFinite(x);

export function layeredLayout(model, state, {
  visible, options, sizes,
} = {}) {
  const o = { ...DEFAULTS, ...((options && options.layered) || {}) };
  const satKinds = (options && options.satKinds) || [];
  const badgeKinds = new Set((options && options.badgeKinds) || []);
  const isAttr = (id) =>
    satKinds.includes((model.get(id) || {}).kind);
  const root = (state && state.viewRoot) || model.rootId();
  if (!root || !model.get(root)) return null;
  const order = state && state.order;
  const kids = (id) => ((order && order.get(id)) || model.children(id))
    .map(c => (typeof c === "string" ? c : c.id))
    .filter(c => !visible || visible.has(c));
  const sizeOf = (id) => (sizes && sizes.get(id)) || { w: 160, h: 40 };

  // ---- walk the visible world once, in the Orderer's order ----
  const records = new Map();
  const build = (id, depth, branch) => {
    const n = model.get(id);
    const size = sizeOf(id);
    const all = kids(id);
    const attrs = depth ? all.filter(isAttr) : [];   // the home keeps
    const children = all.filter(c => !isAttr(c));   // its hub title
    const badges = attrs.filter(a => badgeKinds.has((model.get(a) || {}).kind));
    const grid = attrs.filter(a => !badgeKinds.has((model.get(a) || {}).kind));
    const badgeStride = 19 * 2.15 + 1.5;
    const badgeX = size.w / 2 - 18;
    const badgeHalf = badges.length
      ? (badges.length - 1) / 2 * badgeStride + 20.425 : 0;
    const gridW = grid.length
      ? Math.max(...grid.map(a => sizeOf(a).w)) + o.attrGap : 0;
    const gridH = grid.length
      ? grid.reduce((t, a) => t + sizeOf(a).h, 0)
        + (grid.length - 1) * o.chipGap : 0;
    const crown = badges.length ? o.badgeRoom : 0;
    const rec = {
      id, n, depth, branch, size,
      children: [], attrs, badges, grid,
      // measured footprint: the box, its badge row to the right,
      // its chip column to the left
      leftHalf: size.w / 2 + gridW,
      rightHalf: Math.max(size.w / 2,
        badges.length ? badgeX + badgeHalf : size.w / 2),
      top: Math.max(size.h / 2 + crown, gridH / 2),
      bottom: Math.max(size.h / 2, gridH / 2),
      attrH: gridH,
      x: 0, y: 0, offset: 0,
      left: null, right: null,
    };
    records.set(id, rec);
    rec.children = children.map(c =>
      build(c, depth + 1, depth ? branch : c));
    return rec;
  };
  const tree = build(root, 0, -1);

  // ---- tidy-tree contour merge, bottom up --------------------
  // left[k]/right[k] are the subtree's extents on layer
  // depth+k, measured from the subtree root's x.  Packing the
  // next sibling to the right of everything already placed
  // means no two boxes at ANY shared layer can collide, not
  // just the sibling boxes on one row.
  const clear = (right, left, air) => {
    let shift = 0;
    const n = Math.max(right.length, left.length);
    for (let k = 0; k < n; k++) {
      const a = k < right.length ? right[k] : -Infinity;
      const b = k < left.length ? left[k] : Infinity;
      if (finite(a) && finite(b)) shift = Math.max(shift, a + air - b);
    }
    return shift;
  };
  const pack = (rec) => {
    const cs = rec.children;
    if (cs.length) {
      let acc = null;
      for (const c of cs) {
        pack(c);
        const shift = acc ? clear(acc.right, c.left, o.siblingGap) : 0;
        c.offset = shift;
        const l = c.left.map(v => v + shift);
        const r = c.right.map(v => v + shift);
        if (!acc) acc = { left: l, right: r };
        else {
          if (acc.left.length < l.length) {
            const grow = l.length - acc.left.length;
            acc.left = [...acc.left, ...new Array(grow).fill(Infinity)];
            acc.right = [...acc.right, ...new Array(grow).fill(-Infinity)];
          }
          for (let k = 0; k < l.length; k++) {
            acc.left[k] = Math.min(acc.left[k], l[k]);
            acc.right[k] = Math.max(acc.right[k], r[k]);
          }
        }
      }
      // the parent centers over its DIRECT children: the first
      // and last child's centers are the row's two ends
      const mid = (cs[0].offset + cs[cs.length - 1].offset) / 2;
      for (const c of cs) c.offset -= mid;
      const height = 1 + Math.max(...cs.map(c => c.left.length));
      const left = new Float64Array(height).fill(Infinity);
      const right = new Float64Array(height).fill(-Infinity);
      left[0] = -rec.leftHalf;
      right[0] = rec.rightHalf;
      for (const c of cs) for (let k = 0; k < c.left.length; k++) {
        left[k + 1] = Math.min(left[k + 1], c.left[k] + c.offset);
        right[k + 1] = Math.max(right[k + 1], c.right[k] + c.offset);
      }
      rec.left = left;
      rec.right = right;
    } else {
      rec.left = Float64Array.of(-rec.leftHalf);
      rec.right = Float64Array.of(rec.rightHalf);
    }
  };
  pack(tree);

  // ---- measured layer bands ----------------------------------
  const deepest = (function walk(rec) {
    let d = rec.depth;
    for (const c of rec.children) d = Math.max(d, walk(c));
    return d;
  })(tree);
  const top = new Float64Array(deepest + 1);
  const bottom = new Float64Array(deepest + 1);
  for (const rec of records.values()) {
    top[rec.depth] = Math.max(top[rec.depth], rec.top);
    bottom[rec.depth] = Math.max(bottom[rec.depth], rec.bottom);
  }
  const layerY = new Float64Array(deepest + 1);
  layerY[0] = 0;
  for (let d = 1; d <= deepest; d++)
    layerY[d] = layerY[d - 1] + bottom[d - 1] + o.layerGap + top[d];

  // ---- positions ---------------------------------------------
  const out = {};
  let minX = Infinity, maxX = -Infinity,
    minY = Infinity, maxY = -Infinity;
  const place = (rec) => {
    const x = rec.px, y = layerY[rec.depth];
    rec.x = x; rec.y = y;
    out[rec.id] = { id: rec.id, depth: rec.depth,
      leaf: !rec.children.length, branch: rec.branch,
      x, y, a: 0, r: 0, level: 0,
      grid: rec.grid.length ? { px: rec.grid.length, rows: 1,
        cols: rec.grid.length } : undefined };
    minX = Math.min(minX, x - rec.leftHalf);
    maxX = Math.max(maxX, x + rec.rightHalf);
    minY = Math.min(minY, y - rec.top);
    maxY = Math.max(maxY, y + Math.max(rec.bottom, rec.size.h / 2));
    for (let i = 0; i < rec.grid.length; i++) {
      const id = rec.grid[i];
      const sz = sizeOf(id);
      const above = rec.attrH / 2 - sz.h / 2 -
        rec.grid.slice(0, i).reduce((t, a) => t + sizeOf(a).h + o.chipGap, 0);
      const ax = x - rec.size.w / 2 - o.attrGap - sz.w / 2;
      const ay = y - above;
      out[id] = { id, depth: rec.depth + 1, leaf: true,
        sat: true, owner: rec.id, side: "left",
        x: ax, y: ay, a: 0, r: 0, level: 0 };
      minX = Math.min(minX, ax - sz.w / 2);
      maxX = Math.max(maxX, ax + sz.w / 2);
      minY = Math.min(minY, ay - sz.h / 2);
      maxY = Math.max(maxY, ay + sz.h / 2);
    }
    for (let i = 0; i < rec.badges.length; i++) {
      const id = rec.badges[i];
      const sz = sizeOf(id);
      const bx = x + rec.size.w / 2 - 18;
      const by = y - rec.size.h / 2 - 40;
      out[id] = { id, depth: rec.depth + 1, leaf: true,
        sat: true, owner: rec.id, side: "top",
        x: bx, y: by, a: 0, r: 0, level: 0,
        badge: true };
      minX = Math.min(minX, bx - sz.w / 2);
      maxX = Math.max(maxX, bx + sz.w / 2);
      minY = Math.min(minY, by - sz.h / 2);
      maxY = Math.max(maxY, by + sz.h / 2);
    }
    for (const c of rec.children) {
      c.px = x + c.offset;
      place(c);
    }
  };
  tree.px = 0;
  place(tree);

  // ---- diagnostics: proven clearance on every layer ----------
  const layers = [], rows = new Map();
  for (const rec of records.values()) {
    if (!rows.has(rec.depth)) rows.set(rec.depth, []);
    rows.get(rec.depth).push(rec);
  }
  let overlaps = 0, worst = null, offCenter = 0;
  for (let d = 0; d <= deepest; d++) {
    const row = rows.get(d) || [];
    row.sort((a, b) => a.x - b.x);
    for (let i = 1; i < row.length; i++) {
      const a = row[i - 1], b = row[i];
      const clearPx = (b.x - b.leftHalf) - (a.x + a.rightHalf);
      if (clearPx < -0.5) overlaps++;
      if (!worst || clearPx < worst.clear)
        worst = { a: a.id, b: b.id, depth: d, clear: +clearPx.toFixed(1) };
    }
    layers.push({ depth: d, count: row.length,
      y: Math.round(layerY[d]),
      band: +(bottom[d] + top[d]).toFixed(1),
      width: row.length
        ? +(Math.max(...row.map(r => r.x + r.rightHalf)) -
           Math.min(...row.map(r => r.x - r.leftHalf))).toFixed(1)
        : 0 });
  }
  for (const rec of records.values()) {
    if (!rec.children.length) continue;
    const cs = rec.children;
    const mid = (cs[0].x + cs[cs.length - 1].x) / 2;
    if (Math.abs(rec.x - mid) > 0.5) offCenter++;
  }

  const width = maxX - minX, height = maxY - minY;
  return {
    nodes: out,
    mode: "layered",
    radius: Math.max(width, height) / 2,
    extent: Math.max(Math.abs(minX), Math.abs(maxX),
      Math.abs(minY), Math.abs(maxY)) + 60,
    bounds: { minX, maxX, minY, maxY, width, height },
    overlaps,
    diag: { mode: "layered", layers, offCenter,
      gap: o.layerGap, siblingGap: o.siblingGap,
      worst: worst || undefined },
  };
}
