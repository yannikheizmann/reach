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
 * A dense layer can use several vertical sublevels, the same way
 * the radial view's local lanes split a ring: siblings alternate
 * lanes inside one depth, and boxes in different lanes may overlap
 * horizontally once their measured vertical footprints clear.  The
 * lane count is chosen per depth to keep the whole tree from
 * fanning out too wide without making it needlessly tall.
 *
 * Everything here is geometry measured from the renderer's own
 * boxes (`sizes`) plus clear-air gaps from the theme.  Layer y is
 * the previous layer's measured bottom plus the gap plus the next
 * layer's measured top; x is a tidy-tree contour merge, so the
 * horizontal pitch is as wide as the labels actually are.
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
  maxLevels: 6,      // most vertical sublevels one depth may use
};

const finite = (x) => Number.isFinite(x);

export function layeredLayout(model, state, {
  visible, options, sizes, gap,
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
  let deepest = 0;
  const build = (id, depth, branch, siblings, rank) => {
    const n = model.get(id);
    const size = sizeOf(id);
    const all = kids(id);
    const attrs = depth ? all.filter(isAttr) : [];   // the home keeps
    const children = all.filter(c => !isAttr(c));   // its hub title
    const badges = attrs.filter(a => badgeKinds.has((model.get(a) || {}).kind));
    const grid = attrs.filter(a => !badgeKinds.has((model.get(a) || {}).kind));
    const badgeStride = 19 * 2.15 + 1.5;
    const badgeHalf = badges.length
      ? (badges.length - 1) / 2 * badgeStride + 20.425 : 0;
    const gridW = grid.length
      ? Math.max(...grid.map(a => sizeOf(a).w)) + o.attrGap : 0;
    const gridH = grid.length
      ? grid.reduce((t, a) => t + sizeOf(a).h, 0)
        + (grid.length - 1) * o.chipGap : 0;
    const crown = badges.length ? o.badgeRoom : 0;
    const rec = {
      id, n, depth, branch, siblings, rank,
      size,
      children: [], attrs, badges, grid,
      // measured footprint: the box, its badge crown centered
      // above, its chip column to the left
      leftHalf: Math.max(size.w / 2 + gridW, badgeHalf),
      rightHalf: Math.max(size.w / 2, badgeHalf),
      top: Math.max(size.h / 2 + crown, gridH / 2),
      bottom: Math.max(size.h / 2, gridH / 2),
      attrH: gridH,
      x: 0, y: 0, offset: 0,
      level: 0, lanes: 1, fineLane: 0, key: 0,
      left: null, right: null, keys: [],
    };
    records.set(id, rec);
    deepest = Math.max(deepest, depth);
    rec.children = children.map((c, i) =>
      build(c, depth + 1, depth ? branch : c, children.length, i));
    return rec;
  };
  const tree = build(root, 0, -1, 1, 0);

  const rows = Array.from({ length: deepest + 1 }, () => []);
  for (const rec of records.values()) rows[rec.depth].push(rec);

  // Dense graphs keep their families side by side; instead of
  // spreading horizontal air, each family's depth layers go
  // deeper with more vertical sublevels, the layered counterpart
  // of the radial view's local lanes
  const wideMode = records.size > 350;
  if (wideMode) {
    for (let d = 1; d <= deepest; d++) {
      let branch = null, fan = 0;
      for (const rec of rows[d]) {
        if (rec.branch !== branch) { branch = rec.branch; fan = 0; }
        if (rec.rank === 0) fan++;
        rec._fanIndex = fan - 1;
      }
    }
  }

  const g = finite(gap) ? gap : 12;
  const maxTop = new Float64Array(deepest + 1);
  const maxBottom = new Float64Array(deepest + 1);
  const fan = new Float64Array(deepest + 1);
  for (const rec of records.values()) {
    const d = rec.depth;
    maxTop[d] = Math.max(maxTop[d], rec.top);
    maxBottom[d] = Math.max(maxBottom[d], rec.bottom);
    fan[d] = Math.max(fan[d], rec.siblings);
  }
  // vertical pitch between adjacent sublevels of one depth: a full
  // measured footprint plus the tight box gap; lane keys two apart
  // therefore clear vertically, while keys one apart still merge
  // by horizontal contour below
  const step = new Float64Array(deepest + 1);
  for (let d = 1; d <= deepest; d++)
    step[d] = maxTop[d] + maxBottom[d] + g;
  // horizontal slot of one box in a multi-level layer: consecutive
  // siblings still advance by a fraction of it so lanes read in
  // order instead of collapsing into one vertical stack
  const rowSpan = new Float64Array(deepest + 1);
  for (const rec of records.values()) {
    const d = rec.depth;
    rowSpan[d] = Math.max(rowSpan[d], rec.leftHalf + rec.rightHalf + g);
  }

  const maxLevels = wideMode ? 48
    : Math.max(1, Math.floor(o.maxLevels || 1));
  const stride = 2 * maxLevels + 1;
  const contourSize = (deepest + 1) * stride;

  const configure = (lanes) => {
    for (const rec of records.values()) {
      const d = rec.depth;
      if (wideMode) {
        // Dense families keep their own columns and use deeper
        // frames per depth: small sibling fans still alternate in
        // a reflecting pyramid, while larger fans take distinct
        // lanes; adjacent fans shift their lane bands so their
        // wider levels interleave horizontally.
        const L = d ? Math.max(1, lanes[d] || 1) : 1;
        rec.lanes = L;
        if (d && L > 1) {
          const m = rec.siblings;
          const small = m <= 5;
          const lf = small
            ? Math.max(1, Math.min(m, Math.floor(m / 2) + 1))
            : Math.max(1, Math.min(m, L));
          const period = 2 * (lf - 1);
          const st = period > 0 ? rec.rank % period : 0;
          let wave;
          if (small) {
            wave = period > 0 && st > lf - 1 ? period - st : st;
          } else if (lf < m) {
            wave = period > 0 && st > lf - 1 ? period - st : st;
          } else {
            // unique lanes arranged as a symmetric pyramid:
            // centre children deepest, outer pairs stepping up
            const half = m >> 1;
            if ((m & 1) && rec.rank === half) wave = lf - 1;
            else if (rec.rank < half) wave = 2 * rec.rank;
            else wave = 2 * (m - 1 - rec.rank) + 1;
          }
          const offset = (rec._fanIndex * lf) % L;
          rec.level = (offset + wave) % L;
        } else {
          rec.level = 0;
        }
        rec.fineLane = 2 * rec.level - (L - 1);
        rec.key = d * stride + maxLevels + rec.fineLane;
        continue;
      }
      // siblings alternate through the layer's sublevels in a
      // reflecting wave: top, bottom, top, bottom for two levels;
      // with more levels top, middle, bottom, middle, top
      const pairs = rec.siblings > 2 ? Math.ceil(rec.siblings / 2) : 1;
      const local = d
        ? Math.min(Math.max(1, lanes[d] || 1), pairs, maxLevels)
        : 1;
      rec.lanes = local;
      if (d && local > 1) {
        const period = 2 * (local - 1);
        const step = rec.rank % period;
        rec.level = step <= local - 1 ? step : period - step;
      } else {
        rec.level = 0;
      }
      rec.fineLane = 2 * rec.level - (local - 1);
      rec.key = d * stride + maxLevels + rec.fineLane;
    }
  };

  // ---- evaluate one lane plan: pack, measure bands, place -------
  const evaluate = (lanes) => {
    configure(lanes);
    // tidy-tree contour merge, bottom up.  Contours are keyed by
    // depth+sublevel; boxes whose keys are two or more apart are
    // vertically clear, while same or adjacent keys merge with the
    // horizontal sibling gap.  Packing the next sibling to the
    // right of every shared contour keeps every lane clear.
    const pack = (rec) => {
      const cs = rec.children;
      const L = new Float64Array(contourSize).fill(Infinity);
      const R = new Float64Array(contourSize).fill(-Infinity);
      const keys = new Set([rec.key]);
      const isHome = rec.depth === 0;
      if (cs.length) {
        let accR = null, accMaxX = -Infinity, prevOffset = 0;
        for (let j = 0; j < cs.length; j++) {
          const c = cs[j];
          pack(c);
          if (!accR) {
            c.offset = 0;
            prevOffset = 0;
            accMaxX = c.maxX;
            accR = new Float64Array(contourSize).fill(-Infinity);
            for (const k of c.keys) accR[k] = c.right[k];
          } else {
            let shift = 0;
            if (isHome) {
              // top-level families keep their own vertical columns:
              // no two families share horizontal air at any depth,
              // even when their internal sublevels differ
              shift = Math.max(0,
                accMaxX + o.siblingGap - c.minX);
            } else {
              for (const k of c.keys) {
                let right = -Infinity;
                if (k > 0 && accR[k - 1] > right) right = accR[k - 1];
                if (accR[k] > right) right = accR[k];
                if (k + 1 < contourSize && accR[k + 1] > right)
                  right = accR[k + 1];
                if (finite(right) && finite(c.left[k]))
                  shift = Math.max(shift,
                    right + o.siblingGap - c.left[k]);
              }
              if (c.lanes > 1)
                shift = Math.max(shift,
                  prevOffset + rowSpan[c.depth] / c.lanes);
            }
            c.offset = shift;
            prevOffset = shift;
            if (isHome) accMaxX = Math.max(accMaxX, c.maxX + shift);
            for (const k of c.keys) {
              const r = c.right[k] + shift;
              if (r > accR[k]) accR[k] = r;
            }
          }
        }
        // the parent centers over its DIRECT children: the first
        // and last child's centers are the row's two ends
        const mid = (cs[0].offset + cs[cs.length - 1].offset) / 2;
        for (const c of cs) c.offset -= mid;
        L[rec.key] = -rec.leftHalf;
        R[rec.key] = rec.rightHalf;
        for (const c of cs) for (const k of c.keys) {
          const l = c.left[k] + c.offset;
          const r = c.right[k] + c.offset;
          if (l < L[k]) L[k] = l;
          if (r > R[k]) R[k] = r;
          keys.add(k);
        }
      } else {
        L[rec.key] = -rec.leftHalf;
        R[rec.key] = rec.rightHalf;
      }
      rec.left = L;
      rec.right = R;
      rec.keys = [...keys];
      let minX = Infinity, maxX = -Infinity;
      for (const k of rec.keys) {
        if (L[k] < minX) minX = L[k];
        if (R[k] > maxX) maxX = R[k];
      }
      rec.minX = minX;
      rec.maxX = maxX;
    };
    pack(tree);

    // ---- measured layer bands, including sublevel offsets ------
    const bandTop = new Float64Array(deepest + 1);
    const bandBottom = new Float64Array(deepest + 1);
    for (const rec of records.values()) {
      const d = rec.depth;
      const off = d ? rec.fineLane * step[d] / 2 : 0;
      bandTop[d] = Math.max(bandTop[d], rec.top - off);
      bandBottom[d] = Math.max(bandBottom[d], rec.bottom + off);
    }
    const layerY = new Float64Array(deepest + 1);
    layerY[0] = 0;
    for (let d = 1; d <= deepest; d++)
      layerY[d] = layerY[d - 1] + bandBottom[d - 1] +
        o.layerGap + bandTop[d];

    // ---- positions ---------------------------------------------
    const out = {};
    let minX = Infinity, maxX = -Infinity,
      minY = Infinity, maxY = -Infinity;
    const place = (rec) => {
      const d = rec.depth;
      const primary = layerY[d];
      const off = d ? rec.fineLane * step[d] / 2 : 0;
      const x = rec.px, y = primary + off;
      rec.x = x; rec.y = y;
      out[rec.id] = { id: rec.id, depth: d,
        leaf: !rec.children.length, branch: rec.branch,
        x, y, a: 0, r: 0, level: rec.level, lanes: rec.lanes,
        layerY: primary,
        grid: rec.grid.length ? { px: rec.grid.length, rows: 1,
          cols: rec.grid.length } : undefined };
      minX = Math.min(minX, x - rec.leftHalf);
      maxX = Math.max(maxX, x + rec.rightHalf);
      minY = Math.min(minY, y - rec.top);
      maxY = Math.max(maxY, y + rec.bottom);
      for (let i = 0; i < rec.grid.length; i++) {
        const id = rec.grid[i];
        const sz = sizeOf(id);
        const above = rec.attrH / 2 - sz.h / 2 -
          rec.grid.slice(0, i).reduce((t, a) => t + sizeOf(a).h + o.chipGap, 0);
        const ax = x - rec.size.w / 2 - o.attrGap - sz.w / 2;
        const ay = y - above;
        out[id] = { id, depth: rec.depth + 1, leaf: true,
          sat: true, owner: rec.id, side: "left",
          x: ax, y: ay, a: 0, r: 0, level: 0,
          lanes: 1, layerY: primary };
        minX = Math.min(minX, ax - sz.w / 2);
        maxX = Math.max(maxX, ax + sz.w / 2);
        minY = Math.min(minY, ay - sz.h / 2);
        maxY = Math.max(maxY, ay + sz.h / 2);
      }
      for (let i = 0; i < rec.badges.length; i++) {
        const id = rec.badges[i];
        const sz = sizeOf(id);
        const bx = x;
        const by = y - rec.size.h / 2 - 40;
        out[id] = { id, depth: rec.depth + 1, leaf: true,
          sat: true, owner: rec.id, side: "top",
          x: bx, y: by, a: 0, r: 0, level: 0,
          lanes: 1, layerY: primary, badge: true };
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

    // ---- diagnostics: prove clearance in each depth layer ------
    const layers = [];
    let overlaps = 0, worst = null, offCenter = 0;
    for (let d = 0; d <= deepest; d++) {
      const row = rows[d].slice().sort((a, b) => a.x - b.x);
      for (let i = 0; i < row.length; i++) {
        const a = row[i];
        for (let j = i + 1; j < row.length; j++) {
          const b = row[j];
          // vertical intervals: different sublevels that clear
          // vertically are allowed to share horizontal air
          if (a.y + a.bottom <= b.y - b.top + 0.5 ||
              b.y + b.bottom <= a.y - a.top + 0.5) continue;
          const clearPx = (b.x - b.leftHalf) - (a.x + a.rightHalf);
          if (clearPx < -0.5) overlaps++;
          if (!worst || clearPx < worst.clear)
            worst = { a: a.id, b: b.id, depth: d,
              clear: +clearPx.toFixed(1) };
        }
      }
      const width = row.length
        ? Math.max(...row.map(r => r.x + r.rightHalf)) -
          Math.min(...row.map(r => r.x - r.leftHalf))
        : 0;
      layers.push({
        depth: d, count: row.length,
        y: Math.round(layerY[d]),
        band: +(bandBottom[d] + bandTop[d]).toFixed(1),
        width: +width.toFixed(1),
        lanes: Math.max(...row.map(r => r.lanes)),
        stagger: row.some(r => r.lanes > 1),
      });
    }
    for (const rec of records.values()) {
      if (!rec.children.length) continue;
      const cs = rec.children;
      const mid = (cs[0].x + cs[cs.length - 1].x) / 2;
      if (Math.abs(rec.x - mid) > 0.5) offCenter++;
    }

    const width = maxX - minX, height = maxY - minY;
    const result = {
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
    result.plan = lanes.slice();
    result.cost = Math.max(width, height);
    return result;
  };

  // ---- choose sublevels per depth ----------------------------
  // Fewer levels when one row already gives the smaller overall
  // frame; more only while they narrow the widest side without
  // making the other side take over.  Local lane caps follow each
  // sibling fan, so a parent with two children only spans two
  // levels even when the depth allows six.
  const caps = new Array(deepest + 1).fill(1);
  for (let d = 1; d <= deepest; d++)
    caps[d] = wideMode ? maxLevels : Math.min(maxLevels,
      Math.max(1, Math.ceil(fan[d] / 2)));
  const cache = new Map();
  const solve = (lanes) => {
    const key = lanes.join(",");
    if (cache.has(key)) return cache.get(key);
    const result = evaluate(lanes);
    cache.set(key, result);
    return result;
  };
  const laneSum = (plan) => plan.reduce((s, n) => s + n, 0);
  const better = (a, b) => a.cost < b.cost - 1e-5 ||
    (Math.abs(a.cost - b.cost) <= 1e-5 &&
      (laneSum(a.plan) < laneSum(b.plan) ||
        (laneSum(a.plan) === laneSum(b.plan) &&
          a.bounds.height < b.bounds.height - 1e-5)));

  let best = solve(new Array(deepest + 1).fill(1));
  const ceilings = wideMode
    ? [2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 30, 36, 42, 48]
    : Array.from({ length: maxLevels - 1 }, (_, i) => i + 2);
  for (const ceiling of ceilings) {
    if (ceiling > maxLevels) continue;
    const plan = Array.from({ length: deepest + 1 },
      (_, d) => d ? Math.min(caps[d], ceiling) : 1);
    const candidate = solve(plan);
    if (better(candidate, best)) best = candidate;
  }
  for (let pass = 0; pass < deepest * maxLevels; pass++) {
    let next = best;
    for (let d = 1; d <= deepest; d++) for (const delta of [-1, 1]) {
      const plan = best.plan.slice();
      plan[d] += delta;
      if (plan[d] < 1 || plan[d] > caps[d]) continue;
      const candidate = solve(plan);
      if (better(candidate, next)) next = candidate;
    }
    if (next === best) break;
    best = next;
  }
  best.diag.levels = best.plan.slice();
  return best;
}
