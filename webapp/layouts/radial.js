/**
 * layouts/radial — Layouter: root in the center, the tree fanned out
 * around it (the "codex" shape). Renderer-independent: returns polar
 * and cartesian coordinates per visible node.
 *
 * Options (all overridable via theme tokens().radial):
 *   leafAlign    "depth"— radius follows tree depth: a node's
 *                direct children always sit on the NEXT layer (its
 *                two stagger sublevels at most) — never further out
 *                "rim"  — every leaf sits on the outer ring (children
 *                can then skip rings; kept for compatibility)
 *   leafSpacing  px of arc per leaf on the outer ring
 *   innerRadius  radius of the first ring (room around the hub)
 *   ringGap      minimum px between two depth rings
 *   branchGap    extra leaf-slots of air between top-level branches
 *   startAngle   radians; 0 = 12 o'clock, clockwise
 *   stagger      when a ring lacks circumference, its nodes alternate
 *                between an inner and an outer level (separated by the
 *                longest measured box + gap), so each needs only half
 *                its width along the ring. "auto": only when the ring
 *                would otherwise force the graph to grow
 *   satKinds     node kinds that are attributes of a research node
 *                (literature, experiment, claim): folded, they sit
 *                orthogonal beside it; unfolded, they join the fan
 *   satGap       px placeholder along the ring (renderer measures)
 *   satDrop      px placeholder radial shift (renderer measures)
 */
export const DEFAULTS = {
  leafAlign: "rim", leafSpacing: 6, innerRadius: 280, ringGap: 110,
  ringRoom: 46, branchGap: 7.5,
  startAngle: 0, satGap: 70, satDrop: 0,
  satKinds: ["literature", "experiment", "claim", "code"],
  stagger: "auto",   // "auto" | true | false — see below
  chipRows: 4, chipGap: 4,   // attribute chip grid beside a node
};

export const Layouter = {
  meta: { name: "radial", kind: "Layouter" },

  /** -> { nodes: {id: {x, y, a, r, depth, leaf, leaves, branch,
   *      arc}}, radius }  (arc: px of ring this node may occupy) */
  /** is this node an ATTRIBUTE of its parent — a satellite that
   *  sits beside it on its ring — rather than a child research node?
   *  Attribute kinds are a config point (DEFAULTS.satKinds): kinds
   *  that document a node instead of continuing the research fan */
  isAttribute(model, id) {
    return DEFAULTS.satKinds.includes((model.get(id) || {}).kind);
  },

  compute(model, state, { visible, options, sizes, gap } = {}) {
    const o = Object.assign({}, DEFAULTS, options);
    const root = model.rootId();
    const order = state && state.order;   // from the Orderer slot
    // ---- shared children (cross-references, FORMAT.md): a node
    // with several parents is placed once per parent — an
    // obvious child in EVERY fan, not an arc reaching across.
    // The canonical instance (the node's own tree parent) keeps
    // the plain id as its key; each other parent gets its own
    // instance, keyed "<id>::<parentId>". Alias instances are
    // BARE: children and attributes stay with the canonical
    const sharedP = new Map();   // parent id -> [alias child ids]
    for (const e of model.edges()) {
      if (e.type !== "also-contains"
          || e.from === model.parent(e.to)) continue;
      (sharedP.get(e.from) || sharedP.set(e.from, []).get(e.from))
        .push(e.to);
    }
    const nidOf = (key) => {
      const j = key.indexOf("::");
      return j < 0 ? key : key.slice(0, j);
    };
    const kids = (key) => {
      if (key.includes("::")) return [];   // an alias instance is bare
      const base = ((order && order.get(key)) || model.children(key))
        .map(c => (typeof c === "string" ? c : c.id));
      return [...base, ...(sharedP.get(key) || [])
          .map(c => c + "::" + key)]
        .filter(c => !visible || visible.has(nidOf(c)));
    };

    // attributes (literature, experiment, claim…) never join the
    // research fan: a research node's DIRECT attributes become chips
    // beside it. An attribute BUNDLES its contents (the literature
    // node holds the papers) — they are not drawn as separate chips
    const isA = (id) => o.satKinds.includes((model.get(id) || {}).kind);
    const attrsOf = (id) => kids(id).filter(isA);

    // measured sizes (from the renderer): the ring budgets room for
    // each node's own box AND its chip grid
    const S = (id) => (sizes && sizes.get(id)) || null;
    const g = gap || 14;
    const gridPx = (L) => {             // ring length of a chip grid
      if (!L.length) return { px: 0, rows: 0, cols: 0 };
      const len = Math.max(...L.map(c => (S(c) ? S(c).w : 26)));
      const rows = Math.min(L.length, o.chipRows);
      const cols = Math.ceil(L.length / rows);
      return { px: g + cols * (len + o.chipGap), rows, cols };
    };

    // ============================================================
    // Radial fan, from the get go:
    //   1. root at the center, descendants fan out around it
    //   2. FIXED rings: depth d sits exactly one pitch (ringGap)
    //      beyond depth d-1; all leaves share the rim, one pitch
    //      beyond the deepest container ring
    //   3. sector per subtree = the MAX angular demand of its
    //      contents at any single ring (measured box + chips), so
    //      neighboring sectors are disjoint at EVERY ring — no
    //      overlap is possible by construction
    //   4. STAGGER: when the rim alone lacks circumference, it
    //      splits into two sublevels — alternating run nodes step
    //      one box length outward, and each needs only half the
    //      tangential angle (radial separation clears the rest)
    //   5. leftover angle is shared out equally (every sector
    //      scaled by 2π/used), so nodes spread around the whole
    //      circle instead of clumping in an arc
    // ============================================================
    let out = {}, maxDepth = 0;
    const iR = o.innerRadius, rG = o.ringGap;
    const isLeafN = (id) => !model.hasChildren(id);
    // tangential px a node's run occupies: [chips][box][air]
    const runPx = (key, depth) =>
      gridPx(depth ? attrsOf(key) : []).px +
      (S(nidOf(key)) ? S(nidOf(key)).h : 40) + g;

    // pre-walk (independent of radii): depths, per-ring run
    // inventories. A RUN node owns a tangential slot on its ring:
    // either a true leaf (no children at all -> the rim) or an
    // attribute-only container (chips + box on its own depth ring)
    const depthOf = {};
    (function walk(key, d) {
      depthOf[key] = d; maxDepth = Math.max(maxDepth, d);
      for (const c of kids(key)) if (!isA(nidOf(c))) walk(c, d + 1);
    })(root, 0);
    const runPxOf = (id) => runPx(id, depthOf[id]);
    const runsAt = new Map();            // depth -> run ids on that ring
    for (const [key, d] of Object.entries(depthOf)) {
      if (d === 0) continue;
      if (!kids(key).some(c => !isA(nidOf(c))))
        (runsAt.get(d) || runsAt.set(d, []).get(d)).push(key);
    }
    const cRunsAt = (d) => (runsAt.get(d) || []).filter(id => !isLeafN(id));
    const rimMode = o.leafAlign === "rim";
    // runs on ring d: in depth mode true leaves sit on their own
    // layer's ring and count like any other run
    const ringRunsAt = (d) => rimMode ? cRunsAt(d) : (runsAt.get(d) || []);
    const radialAll = new Map();         // depth -> longest box (px)
    for (const [key, d] of Object.entries(depthOf)) {
      if (d === 0) continue;
      const w = S(nidOf(key)) ? S(nidOf(key)).w : 160;
      radialAll.set(d, Math.max(radialAll.get(d) || 0, w));
    }
    const runMaxAt = (d) => { const rs = ringRunsAt(d);
      return rs.length ? Math.max(...rs.map(runPxOf)) : 0; };
    const radialMaxAt = (d) => { const rs = ringRunsAt(d);
      return rs.length ? Math.max(...rs.map(id => S(id) ? S(id).w : 160)) : 0; };
    const leaves = Object.keys(depthOf)
      .filter(key => depthOf[key] > 0 && isLeafN(nidOf(key)));
    const leafRun = new Map(leaves.map(id => [id, runPxOf(id)]));
    const runMax = leaves.length
      ? Math.max(...leaves.map(id => leafRun.get(id))) : 0;
    const leafSum = leaves.reduce((t, id) => t + leafRun.get(id), 0);
    const stagDr = leaves.length
      ? Math.max(...leaves.map(id => S(id) ? S(id).w : 160)) + g : 0;
    const wantStagger = o.stagger === true || o.stagger === "auto";

    // ring radii chain, decided ring by ring at scale 1: ring d+1
    // starts one pitch past ring d's band — plus a sublevel band
    // when ring d staggers (its outer sublevel). A ring staggers
    // when its runs alone overflow its own circumference
    const stagD = new Map();
    const radii = [0, iR];
    for (let d = 1; d <= maxDepth; d++) {
      const rs = ringRunsAt(d);
      const load = rs.reduce((t, id) => t + runPxOf(id), 0) / radii[d];
      if (wantStagger && rs.length > 3 && load > 2 * Math.PI * .98)
        stagD.set(d, true);
      // the next ring starts beyond this ring's boxes (and its
      // stagger sublevel): radial room is measured, never assumed
      radii[d + 1] = radii[d] + Math.max(rG, radialMaxAt(d) + g)
        + (stagD.get(d) ? radialMaxAt(d) + g : 0);
    }
    // the rim: one pitch past the deepest band; leaves stagger when
    // they alone overflow it
    const leafStag = wantStagger && rimMode && leaves.length > 3
      && leafSum / radii[maxDepth + 1] > 2 * Math.PI;
    // staggered runs each need half the ring's longest run (proven:
    // a same-level neighbor is two sectors away, so the pair needs
    // runMax and gets exactly 2 x runMax/2)
    const rimNeed = !rimMode ? 0
      : leafStag ? leaves.length * runMax / (4 * Math.PI)
      : leafSum / (2 * Math.PI);
    const chainOff = radii[maxDepth + 1] - iR;   // absolute part of rim
    // ring 1 is an ABSOLUTE clearance from the hub: the scale
    // fixpoint stretches the gaps BETWEEN rings so deep demand
    // never pushes the first layer away from the center. If a
    // project's first fan-out alone overflows the ring, it grows
    // just enough to fit (the scale cannot help it).
    const ring1Need = (ringRunsAt(1) || []).reduce(
      (t, id) => t + runPxOf(id), 0) / (2 * Math.PI * .98);
    const ringAt = (d, sc) => d === 0 ? 0
      : d === 1 ? Math.max(iR, ring1Need)
      : iR + (radii[d] - iR) * sc;
    const rimAt = (sc) => Math.max(ringAt(maxDepth + 1, sc), rimNeed);

    // bottom-up sector spans (radians) at the current scale
    let rimR = 0;
    const spansAt = (sc) => {
      out = {};
      const rim = rimAt(sc);
      const RR = (d, leaf) => (rimMode && leaf) ? rim : ringAt(d, sc);
      const bgPhi = (o.branchGap * o.leafSpacing) / RR(1, false);
      const spanOf = (key, d) => {
        const nid = nidOf(key);
        const n = out[key] = { id: nid, key, depth: d,
          alias: key.includes("::"), leaf: isLeafN(nid) };
        const cs = kids(key).filter(c => !isA(nidOf(c)));
        let own = d === 0 ? 0 : runPx(key, d) / Math.max(RR(d, n.leaf), 1);
        if (!cs.length && stagD.get(d) && (!rimMode || !n.leaf))
          own = (runMaxAt(d) / 2) / Math.max(RR(d, false), 1);
        if (!cs.length && rimMode && leafStag && n.leaf)
          own = (runMax / 2) / Math.max(rim, 1);
        if (!cs.length) return (n.span = own);
        let sum = 0;
        for (const c of cs) sum += spanOf(c, d + 1);
        if (d === 0) sum += cs.length * bgPhi;
        return (n.span = Math.max(own, sum));
      };
      spanOf(root, 0);
      return out[root].span;
    };

    // scale fixpoint: growing the hub shrinks every ring's angles
    // (pitch stays absolute). Stagger flags are frozen from the
    // scale-1 survey above, so this converges monotonically
    let scale = 1, total = 0;
    for (let it = 0; it < 24; it++) {
      total = spansAt(scale);
      rimR = rimAt(scale);
      if (total <= 2 * Math.PI * 1.0001) break;
      scale *= total / (2 * Math.PI) * 1.001;
    }

    // leftover angle is shared out equally: every sector and gap
    // grows by the same factor so the fan fills the full circle
    const f = total > 0 && total < 2 * Math.PI ? 2 * Math.PI / total : 1;
    const RR = (d, leaf) => (rimMode && leaf) ? rimR : ringAt(d, scale);
    const bgPhi = ((o.branchGap * o.leafSpacing) / RR(1, false)) * f;

    // top-down: place each sector, children centered in it.
    // A staggered layer splits in two: EVERY node on it alternates
    // sublevels (runs halve their sector, containers keep theirs;
    // same-level neighbors are two sectors apart and provably clear)
    let cursor = 0;
    const lvlCt = new Map();
    const place = (key, d, branch) => {
      const n = out[key];
      n.branch = branch;
      const L = d ? attrsOf(key) : [];
      for (const c of L)
        out[c] = { id: c, depth: d + 1, branch, sat: true,
          owner: nidOf(key), leaf: true };
      n.grid = gridPx(L);
      const cs = kids(key).filter(c => !isA(nidOf(c)));
      const rr = Math.max(RR(d, n.leaf), 1);
      const sector = n.span * f;
      const a0 = cursor;
      if (!cs.length) {                   // run: [chips][box][air]
        const h = S(nidOf(key)) ? S(nidOf(key)).h : 40;
        const run = runPx(key, d) / rr;   // radians it truly needs
        n.run = true;
        n.a = a0 + (sector - run) / 2 + (n.grid.px + h / 2) / rr;
      } else {
        let block = 0;
        for (const c of cs) block += out[c].span * f;
        if (d === 0) block += cs.length * bgPhi;
        cursor = a0 + Math.max(0, (sector - block) / 2);  // centered
        const at = [];
        for (const c of cs) {
          at.push(place(c, d + 1, d === 0 ? cs.indexOf(c) : branch));
          if (d === 0) cursor += bgPhi;    // place() advances to its
        }                                  // own sector end already
        // box centers on the children, CLAMPED inside its own sector
        const h = S(nidOf(key)) ? S(nidOf(key)).h : 40;
        const lo = a0 + (n.grid.px + h / 2) / rr;
        const hi = a0 + sector - (h / 2 + g) / rr;
        const mid = (at[0] + at[at.length - 1]) / 2;
        n.a = Math.min(Math.max(mid, lo), hi);
      }
      const stag = rimMode
        ? (n.leaf ? leafStag : stagD.get(d))
        : stagD.get(d);
      if (stag && d > 0) {                // the layer splits in two
        const k = (rimMode && n.leaf) ? "rim" : d;
        const ct = lvlCt.get(k) || 0;
        lvlCt.set(k, ct + 1);
        n.level = ct % 2;
        n.r = rr + n.level *
          ((rimMode && n.leaf) ? stagDr : radialAll.get(d) + g);
      } else n.level = 0;
      cursor = a0 + sector;
      return n.a;
    };
    place(root, 0, -1);

    // pass 2: radii (fixed pitch, sublevels where staggered),
    // absolute angles
    const radius = rimMode
      ? rimR + (leafStag ? stagDr : 0)
      : ringAt(maxDepth, scale)
        + (stagD.get(maxDepth) ? radialAll.get(maxDepth) + g : 0);
    for (const n of Object.values(out)) {
      if (n.sat) continue;
      if (n.r === undefined)
        n.r = n.depth === 0 ? 0
          : (o.leafAlign === "rim" && n.leaf) ? rimR
          : ringAt(n.depth, scale);
      n.a = o.startAngle + (n.a % (2 * Math.PI));
      n.x = n.r * Math.sin(n.a);
      n.y = -n.r * Math.cos(n.a);
    }
    // diagnostics: per-ring angular load vs capacity
    const diag = { scale, total: +(total * f).toFixed(2),
      rimStag: leafStag, rimR: Math.round(rimR),
      stagRings: [...stagD.keys()], rings: [] };
    {
      const load = new Map();
      for (const d of [...stagD.keys()].length ? stagD.keys() : []) {}
      for (let d = 1; d <= maxDepth; d++) {
        const rs = cRunsAt(d);
        if (!rs.length) continue;
        diag.rings.push({ d, stag: !!stagD.get(d),
          load: +(rs.reduce((t, id) => t + runPxOf(id), 0)
            / Math.max(ringAt(d, scale), 1)).toFixed(2),
          r: Math.round(ringAt(d, scale)) });
      }
    }
    // verification guard: adjacent boxes on the same ring (or the
    // same staggered sublevel) must clear — this PROVES it
    let overlaps = 0;
    {
      const byR = new Map();
      for (const n of Object.values(out))
        if (!n.sat && n.r > 0) {
          const k = Math.round(n.r);
          if (!byR.has(k)) byR.set(k, []);
          byR.get(k).push(n);
        }
      for (const ns of byR.values()) {
        if (ns.length < 2) continue;      // a lone node wraps to itself
        ns.sort((x, y) => x.a - y.a);
        for (let i = 0; i < ns.length; i++) {
          const x = ns[i], y = ns[(i + 1) % ns.length];
          let da = (y.a - x.a) % (2 * Math.PI);
          if (da < 0) da += 2 * Math.PI;
          const need = (n) => S(n.id) ? S(n.id).h : 40;
          const clear = da * x.r - (need(x) + need(y)) / 2;
          if (clear < -0.5) overlaps++;
          if (!diag.worst || clear < diag.worst.clear)
            diag.worst = { a: x.id, b: y.id, r: x.r,
              clear: +clear.toFixed(1) };
        }
      }
    }
    // pass 2b: chip placeholders at their owner (the renderer lays
    // out the grid from measured sizes)
    for (const n of Object.values(out)) {
      if (!n.sat) continue;
      const pa = out[n.owner];
      Object.assign(n, { a: pa.a, r: pa.r, x: pa.x, y: pa.y, arc: 0 });
    }
    return { nodes: out, radius, overlaps, diag };
  },
};
