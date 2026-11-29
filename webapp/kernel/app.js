/**
 * research-visualization — kernel application.
 *
 * Owns: the module registry, the lifecycle (boot sequence), the
 * shared state, and the event bus. Contains no project knowledge,
 * no rendering, and no styling — those belong to modules.
 *
 * State shape (single source of truth, passed to modules):
 * {
 *   ready, model, selection (node id|null),
 *   hidden: Set<id>  (filtered-out node ids),
 *   collapsed: Set<id> (subtrees folded away),
 *   focusMode: bool, focusRoot: id|null,
 *   lastEvent
 * }
 */

import { kinds } from "../core/kinds.js";
import { md } from "./md.js";

export class EventBus {
  constructor() { this._subs = new Map(); }
  on(type, fn) {
    if (!this._subs.has(type)) this._subs.set(type, new Set());
    this._subs.get(type).add(fn);
    return () => this._subs.get(type).delete(fn);
  }
  emit(type, payload) {
    (this._subs.get(type) || []).forEach(fn => {
      try { fn(payload); } catch (e) { console.error(e); }
    });
  }
}

export class App {
  /** @param registry kernel/registry.js Registry, fully populated */
  constructor(registry) {
    this.registry = registry;
    this.kinds = kinds;          // node-kind presentation registry
    this.bus = new EventBus();
    this.state = {
      ready: false, model: null, selection: null,
      hidden: new Set(), collapsed: new Set(),
      focusMode: false, focusRoot: null, lastEvent: null,
    };
    this._els = {
      header: document.getElementById("app-header"),
      sidebar: document.getElementById("app-sidebar"),
      canvas: document.getElementById("app-canvas"),
      detail: document.getElementById("app-detail"),
    };
    this.ctx = {
      bus: this.bus, app: this,
      els: this._els, getState: () => this.state,
      select: (id, opts) => this.select(id, opts),
      focus: (id) => this.setFocus(id),
      toggleCollapse: (id) => this.toggleCollapse(id),
      toggleFocusMode: (rootId) => this.toggleFocusMode(rootId),
      setFilter: (ids, reason) => this.setFilter(ids, reason),
    };
  }

  async boot() {
    const reg = this.registry;
    // the whole boot lands without motion. The shell may have
    // painted already (the font await below yields to the
    // browser), so every class the boot flips — the rail's
    // fold, the pane's opening — must land as a settled frame,
    // never a transition the reader watches settle. Two frames
    // after the boot, the motion language returns (the rAF
    // pair at the end)
    document.body.classList.add("booting");
    document.title = "research-visualization";
    // 1. data
    const source = reg.resolve("DataSource");
    const data = await source.load();
    const { GraphModel } = await import("../core/model.js");
    this.state.model = new GraphModel(data);
    // folders the project asks to start folded (calmer first view)
    this.state.collapsed = new Set(
      this.state.model.meta().startCollapsed || []);
    document.title = this.state.model.meta().title || "research graph";
    // shell identity: the brand alone for now — the reach mark +
    // wordmark, leftmost. Project identity, views and run state
    // return later as real UI elements.
    const MARK = [
      "M0 0L49.93 3.25C63.79 4.16 85.55 7.65 100.69 14.87A16.48 16.48 0 0 0 107.78 16.48C114.12 16.48 118 10.22 118 0C118 -10.22 114.12 -16.48 107.78 -16.48A16.48 16.48 0 0 0 100.69 -14.87C85.55 -7.65 63.79 -4.16 49.93 -3.25Z",
      "M0 0L21.8 1.42C27.85 1.81 37.35 3.34 43.96 6.49A7.19 7.19 0 0 0 47.06 7.19C49.82 7.19 51.52 4.46 51.52 0C51.52 -4.46 49.82 -7.19 47.06 -7.19A7.19 7.19 0 0 0 43.96 -6.49C37.35 -3.34 27.85 -1.81 21.8 -1.42Z",
      "M0 0L34.69 2.26C44.33 2.89 59.45 5.32 69.97 10.34A11.45 11.45 0 0 0 74.9 11.45C79.3 11.45 82 7.1 82 0C82 -7.1 79.3 -11.45 74.9 -11.45A11.45 11.45 0 0 0 69.97 -10.34C59.45 -5.32 44.33 -2.89 34.69 -2.26Z",
    ];   // big, small, medium (website/assets/reach-mark.svg)
    let petals = "";
    for (let k = 0; k < 16; k++)
      petals += `<path d="${MARK[[0, 1, 2, 1][k % 4]]}"
        transform="rotate(${k * 22.5})"/>`;
    this._els.header.innerHTML =
      `<span class="hdr-brand">` +
      `<svg class="hdr-logo" viewBox="-118 -118 236 236">` +
      `${petals}</svg>` +
      `<span class="wordmark">reach</span></span>` +
      // the soft edge: strips below the bar that blur the canvas
      // right underneath it, each a little less and fading a little
      // later — strongest at the edge, melting away (as on resotec)
      `<span class="edge-blur" aria-hidden="true">` +
      `<i></i><i></i><i></i><i></i></span>`;
    // the brand is the brand — pure display. The root's own
    // story lives on the canvas hub, not in the top bar
    this._els.main = document.getElementById("app-main");
    // 2. theme
    const theme = reg.resolve("Theme");
    this._applyTheme(theme);
    // 2b. branch order (optional slot): which siblings sit together
    const orderer = reg._slots["Orderer"];
    this.state.order = orderer
      ? orderer.order(this.state.model, theme.tokens().order || {})
      : null;
    // 3. renderer — after every declared font face has loaded, so
    // text is measured with the real metrics (no-overflow rule)
    await Promise.all([...document.fonts].map(f => f.load()))
      .catch(() => {});
    this.renderer = reg.resolve("Renderer");
    this.renderer.mount(this._els.canvas, this.ctx);
    // 4. detail panel — ends in the same soft edge, on its left
    this.detail = reg.resolve("DetailPanel");
    this.detail.mount(this._els.detail, this.ctx);
    // the pane's empty state — its face when no tab is open:
    // the reach mark, dimmed, and where a pick lands. The
    // DetailPanel owns the pane-empty class that shows it; the
    // mark is the header's own petals, the same one
    this._els.detail.insertAdjacentHTML("beforeend",
      `<div class="detail-empty" aria-hidden="true">` +
      `<svg class="empty-mark" viewBox="-118 -118 236 236">` +
      `${petals}</svg>` +
      `<span class="empty-line">nothing open yet</span>` +
      `<span class="empty-hint">pick a node — its page opens ` +
      `here</span></div>`);
    this._els.detail.insertAdjacentHTML("beforeend",
      `<span class="edge-blur l" aria-hidden="true">` +
      `<i></i><i></i><i></i><i></i></span>`);
    // 5. widgets (search, filters, legend, goal view, ...)
    for (const w of reg.widgets()) w.mount(this._els.sidebar, this.ctx);
    // a pack with no widgets leaves a clean plane: no sidebar column
    if (!reg.widgets().length) {
      this._els.sidebar.style.display = "none";
      this._els.main.classList.add("no-sidebar");
    } else {
      // the sidebar ends in the same soft edge as the header, on
      // its right: no rule — a slight side shadow and a blur ramp
      // that dissolves the canvas content close under the panel
      this._els.sidebar.insertAdjacentHTML("beforeend",
        `<span class="edge-blur v" aria-hidden="true">` +
        `<i></i><i></i><i></i><i></i></span>`);
      // the rail starts as the reader left it — the URL keeps
      // the fold the very way #n= keeps the pane: #rail=1
      // restores an open rail across refreshes, no flag means
      // collapsed, the old default. The shell HTML ships the
      // class pre-set (no flash of an open rail before JS
      // runs), so this is a TOGGLE with force — it must be
      // able to take the shipped class AWAY, not only add it,
      // or the boot camera would frame a closed rail's
      // geometry and land settled on the wrong home
      const railOpen =
        /(?:^|&)rail=1(?:&|$)/.test(location.hash.slice(1));
      this._els.main.classList.toggle("rail-closed", !railOpen);
      // the fold speaks ONE language on both sides of the
      // canvas: a chevron at the canvas's edge OPENS its pane,
      // an ✕ inside CLOSES it. The chevrons hide once their
      // pane stands open; nothing on the canvas ever closes a
      // pane — only its own ✕ does
      const toggle = document.createElement("button");
      toggle.className = "rail-toggle";
      toggle.setAttribute("aria-expanded", String(railOpen));
      // the chevrons point INWARD, into the canvas — toward
      // the pane they will raise
      toggle.innerHTML = `<svg width="16" height="16" viewBox="0 0 8 8">` +
        `<path d="M2 1l4 3-4 3" fill="none" stroke="currentColor"` +
        ` stroke-width="1.4"/></svg>`;
      toggle.addEventListener("click", () => this.railFold(true));
      this._els.main.appendChild(toggle);
      // the rail's ✕ — the same close the right pane's chrome
      // carries, at the rail's own head
      const railX = document.createElement("button");
      railX.className = "rail-close";
      railX.setAttribute("aria-label", "close the rail");
      railX.innerHTML = "✕";
      railX.addEventListener("click", () => this.railFold(false));
      this._els.sidebar.appendChild(railX);
      // the right pane's own chevron: shown only while the pane
      // stands folded, it opens the pane on nothing at all —
      // the empty state — the same fold the pane's ✕ closes
      const paneT = document.createElement("button");
      paneT.className = "pane-toggle";
      paneT.setAttribute("aria-expanded", "false");
      paneT.innerHTML = `<svg width="16" height="16" viewBox="0 0 8 8">` +
        `<path d="M6 1L2 4l4 3" fill="none" stroke="currentColor"` +
        ` stroke-width="1.4"/></svg>`;
      paneT.addEventListener("click", () => this.paneFold(true));
      this._els.main.appendChild(paneT);
    }
    // 6. renderer without native layout -> Layouter positions
    const layouter = reg._slots["Layouter"];
    if (layouter && this.renderer.supportsLayout &&
        !this.renderer.supportsLayout())
      this.renderer.applyPositions(
        layouter.compute(this.state.model, this.state));
    // 7. interactions
    this.bus.on("node:selected", ({ id }) => this.select(id));
    this.bus.on("node:newtab",
      ({ id }) => this.detail.openTab(id));
    this.bus.on("node:open", ({ id }) => {
      this.select(id);
      this.state.focusMode && this.setFocus(id);
    });
    this.bus.on("node:toggle-collapse", ({ id }) =>
      this.toggleCollapse(id));
    this.bus.on("canvas:background-click", () => this.select(null));
    this.state.ready = true;
    this._update("boot");
    // the deep link: #n=<id> boots the view open on that node —
    // and a hash pasted later turns it too, like a Go button.
    // The boot opened SETTLED — booting was armed before any
    // class flipped — and two frames in, the motion language
    // returns
    this._applyHash(true);
    window.addEventListener("hashchange", () => this._applyHash());
    requestAnimationFrame(() => requestAnimationFrame(() =>
      document.body.classList.remove("booting")));
    const params = new URLSearchParams(location.search);
    if (params.get("selftest")) this._selftest();
    if (params.get("debug")) this._debug();
    if (params.get("layout")) this._layoutDump();
    if (params.get("colors")) this._colorsDebug();
    return this;
  }

  /** ?layout=1 — the position index: every node stored by layer,
   *  position in that layer (angular order), ring radius, stagger
   *  sublevel, angle, parent, and children — not pixels on screen,
   *  but the structural coordinates, so questions like "which rings
   *  do the children of X sit on" can be answered immediately.
   *  Also exposed as window.__reachLayout for live console queries */
  _layoutDump() {
    const m = this.state.model;
    const lay = this.renderer && this.renderer.layout;
    if (!lay) return;
    const isA = (id) => this.registry.resolve("Layouter")
      .isAttribute(m, id);
    const rows = [];
    for (const [id, n] of Object.entries(lay.nodes)) {
      if (n.sat || !n.depth) continue;
      const kids = m.children(id) || [];
      rows.push({
        id,
        title: ((m.get(id) || {}).title || "").slice(0, 80),
        layer: n.depth,
        ring: Math.round(n.r || 0),
        sublevel: n.level || 0,
        angle: +(((n.a || 0) * 180 / Math.PI).toFixed(1)),
        parent: m.parent(id),
        researchChildren: kids.filter(c => !isA(c)),
        attributeChildren: kids.filter(isA),
      });
    }
    const layers = {};
    for (const row of rows) (layers[row.layer] ||= []).push(row);
    for (const arr of Object.values(layers)) {
      arr.sort((x, y) => x.angle - y.angle);
      arr.forEach((x, i) => { x.pos = i; });
    }
    // child-ring spread per node: the distinct rings its research
    // children occupy (layout contract: at most 2 = one layer's two
    // stagger sublevels)
    const childRings = {};
    for (const row of rows) {
      const rings = [...new Set(row.researchChildren
        .map(c => lay.nodes[c])
        .filter(n => n && !n.sat)
        .map(n => Math.round(n.r)))]
        .sort((a, b) => a - b);
      if (rings.length) childRings[row.id] = rings;
    }
    const dump = {
      radius: Math.round(lay.radius),
      overlaps: lay.overlaps,
      layers,
      childRings,
    };
    window.__reachLayout = dump;
    const pre = document.createElement("pre");
    pre.id = "layout-dump";
    pre.textContent = JSON.stringify(dump);
    document.body.appendChild(pre);
  }

  /** ?colors=1 — the strand color debug page: the defined
   *  interval and every family's place on it, with hexes — so
   *  the range can be judged and tuned with eyes, not guesses */
  _colorsDebug() {
    const m = this.state.model;
    const t = this.registry.resolve("Theme").tokens();
    const root = m.rootId();
    const fams = (this.state.order && this.state.order.get(root))
      || m.children(root);
    const n = fams.length;
    const samples = 40, bars = [];
    for (let i = 0; i < samples; i++)
      bars.push(`<span style="flex:1;background:${t.familyColor(i / (samples - 1))}"></span>`);
    const rows = fams.map((fid, r) => {
      const th = (r + .5) / n;
      const fold = n >= 8;
      let u;
      if (fold) {
        const span = n > 2 ? n / (n - 2) : 1;
        u = Math.max(0, Math.min(1,
          .5 + ((1 - Math.abs(1 - 2 * th)) - .5) * span));
      } else {
        const mid = Math.floor(n / 2);
        u = r === 0 ? 0
          : r === mid ? 1
          : r < mid ? r / (mid + 1)
          : 1 - (n - r) / (mid + 1);
      }
      const hex = t.familyColor(u, fold ? th : undefined),
        tx = t.familyText(hex);
      return `<div style="display:flex;align-items:center;gap:12px;margin:6px 0">
        <span style="width:34px;height:22px;border-radius:4px;background:${hex};
          color:${tx};display:inline-flex;align-items:center;
          justify-content:center;font-weight:600">Aa</span>
        <code style="color:${hex}">${hex}</code>
        <code style="color:${tx}">${tx}</code>
        <span style="opacity:.55;width:210px">rank ${r} · theta ${th.toFixed(3)} · u ${u.toFixed(3)}${fold ? " (folded)" : " (diametric)"}</span>
        <span style="flex:1">${((m.get(fid) || {}).title || fid).slice(0, 60)}</span>
      </div>`;
    }).join("");
    const el = document.createElement("div");
    el.id = "colors-debug";
    el.style.cssText = "position:fixed;inset:0;z-index:99;overflow:auto;" +
      "background:#14101E;color:#FFF7E0;padding:32px;font-size:13px";
    el.innerHTML = `<h2 style="margin:0 0 4px">family interval (the defined ramp)</h2>
      <p style="opacity:.6;margin:0 0 12px">${t.profile.family.ramp.join(" · ")} —
      covered in full at any family count</p>
      <div style="display:flex;height:34px;border-radius:6px;overflow:hidden">${bars.join("")}</div>
      <h2 style="margin:24px 0 4px">families (n=${n}, orderer arrangement)</h2>
      <p style="opacity:.6;margin:0 0 12px">theta = (rank + 1/2)/n;
      ${n >= 8
        ? "the fold walks the ramp out and back (adjacent strands color-close, opposite strands paired by the lightness wave) — this many strands cover the whole interval, so the original system stands"
        : "the diametric walk — the end strands (rank 0 and its opposite) sit on the interval's two ends, each side fills the middle toward the end it sits heuristically nearer; every opposing pair lands on u and 1-u"}</p>
      ${rows}
      <p style="opacity:.55;margin-top:20px">piecewise RGB between the anchors${n >= 8
        ? "; the lightness wave (lift = " + t.profile.family.lift + ") keeps the fold's mirrored pairs unique"
        : "; no fold, no lightness wave — with four strands every family lands on a ramp anchor exactly"}</p>`;
    document.body.appendChild(el);
  }

  /** Headless smoke suite (?selftest=1): exercises the booted
   *  pipeline end-to-end and reports results into the DOM so a
   *  headless browser (or a human) can verify. Kernel-level only:
   *  no project knowledge, no renderer internals. */
  async _selftest() {
    const m = this.state.model;
    const t = (name, ok, extra) => ({ name, ok: !!ok,
      extra: extra === undefined ? "" : String(extra) });
    const checks = [];
    const vis0 = this.visibleIds();
    const isAttr = (id) =>
      this.registry.resolve("Layouter").isAttribute(m, id);
    checks.push(t("ready", this.state.ready));
    checks.push(t("model nodes > 0", m.nodes().length > 0,
      m.nodes().length));
    checks.push(t("model edges > 0 when >1 node",
      m.nodes().length === 1 || m.edges().length > 0,
      m.edges().length));
    checks.push(t("header shows brand",
      this._els.header.textContent.includes("reach")));
    // regression guard: the brand must be a row — a sized logo and
    // the wordmark to its right, all inside the bar. (A 425b4a3
    // patch once deleted these rules; nothing caught it.)
    checks.push(t("header brand in a row", (() => {
      const b = this._els.header.querySelector(".hdr-brand");
      const s = b?.querySelector("svg"), w = b?.querySelector(".wordmark");
      if (!b || !s || !w) return false;
      const sb = s.getBoundingClientRect(), wb = w.getBoundingClientRect();
      return getComputedStyle(b).display === "flex" &&
        Math.round(sb.height) <= 64 && wb.left > sb.right - 1;
    })()));
    // the brand is the brand — pure display: its click opens
    // nothing (the root's own story lives on the canvas hub)
    {
      const sel0 = this.state.selection;
      this._els.header.querySelector(".hdr-brand").click();
      checks.push(t("the brand is inert",
        this.state.selection === sel0 &&
          !this._els.main.classList.contains("detail-open"),
        this.state.selection));
    }
    checks.push(t("canvas mounted",
      !!(this._els.canvas.querySelector("svg, canvas"))));
    // the native grey tooltip is banned app-wide: the browser's
    // own hover box never speaks — where a hint helps, the app
    // tells it its own way (the node card, the badge lift)
    checks.push(t("no native tooltip anywhere",
      !document.querySelector("svg title") &&
        !document.querySelector("[title]"),
      document.querySelector("[title]") ?
        "a title attribute lives" : "clean"));
    // Safari's own grey box: it speaks the full text of
    // ellipsis-truncated elements on hover — every truncated
    // element must carry the empty block child that gags it
    // (Chrome never shows the box; Safari always would)
    checks.push(t("no safari truncation box",
      [...document.querySelectorAll("*")]
        .filter(e => getComputedStyle(e).textOverflow === "ellipsis")
        .every(e => {
          const a = getComputedStyle(e, "::after");
          return a.display === "block" && a.content !== "none";
        }),
      "an ellipsis element lacks the gag"));
    checks.push(t("startCollapsed applied",
      (m.meta().startCollapsed || [])
        .every(p => this.state.collapsed.has(p)),
      [...this.state.collapsed].join(",")));
    checks.push(t("collapsed subtrees hidden",
      [...this.state.collapsed].every(c =>
        m.subtree(c).every(id => vis0.has(id)
          ? (m.parent(id) === c && isAttr(id) && !isAttr(c))
          : true))));;
    const someId = m.nodes()[Math.floor(
      m.nodes().length / 2)].id;
    this.select(someId);
    const docEl = this._els.detail.querySelector(".detail-doc");
    const secsEl = this._els.detail.querySelector(".detail-sections");
    checks.push(t("select → detail open",
      this._els.detail.classList.contains("open")));
    checks.push(t("select → detail has content",
      ((docEl && docEl.textContent) ||
       (secsEl && secsEl.textContent) || "").trim().length > 0));
    checks.push(t("selection recorded",
      this.state.selection === someId, someId));
    // the URL mirrors the selection: #n= deep-links the node —
    // the link a new tab re-opens on — with the rail's own
    // word riding along when the reader keeps it open
    const someHash = "#n=" + encodeURIComponent(someId);
    checks.push(t("selection mirrored in the hash",
      location.hash === someHash ||
        location.hash === someHash + "&rail=1",
      location.hash));
    // the selection must PAN the fixed view off the hub center:
    // the selected node centered, not the hub (regression guard
    // for the focusNode pan)
    checks.push(t("select pans the view to the node", (() => {
      const c = this._els.canvas, v = this.renderer.view;
      return !!v && Math.abs(v.x - c.clientWidth / 2) +
        Math.abs(v.y - c.clientHeight / 2) > 1;
    })()));
    // browser-like panel navigation: back/forward return through
    // the visited history (regression guard for the tab system)
    {
      const dEl = this._els.detail;
      const firstId = this.state.selection;
      const firstTitle =
        dEl.querySelector(".detail-title").textContent;
      const secondId = [...this.visibleIds()].find(id =>
        id !== firstId && m.get(id).kind !== "literature");
      this.select(secondId);
      const secondTitle =
        dEl.querySelector(".detail-title").textContent;
      dEl.querySelector(".nav-back").click();
      const backTitle =
        dEl.querySelector(".detail-title").textContent;
      dEl.querySelector(".nav-fwd").click();
      const fwdTitle =
        dEl.querySelector(".detail-title").textContent;
      checks.push(t("tab back/forward navigate",
        backTitle === firstTitle && fwdTitle === secondTitle &&
        secondTitle !== firstTitle,
        backTitle + " | " + fwdTitle));
      // the canvas's node menu speaks the strip's language too:
      // "open in new tab" pushes a fresh IN-APP tab, and closing
      // it puts the strip back — never a browser tab
      {
        const strip = this._els.detail.querySelector(".tab-strip");
        const n0 = strip.querySelectorAll(".tab").length;
        const id3 = [...this.visibleIds()].find(id =>
          m.get(id).kind !== "literature" &&
          id !== this.state.selection &&
          this._els.canvas
            .querySelector(`g[data-id="${CSS.escape(id)}"]`));
        if (id3) {
          this.detail.openTab(id3);
          const tabs = strip.querySelectorAll(".tab");
          const want3 = m.get(id3).paperTitle || m.get(id3).title;
          checks.push(t("the menu opens an in-app tab",
            tabs.length === n0 + 1 &&
              this.state.selection === id3 &&
              (strip.querySelector(".tab.active .tab-title")
                || {}).textContent === want3,
            `${tabs.length} tabs (was ${n0})`));
          strip.querySelector(".tab.active .tab-x").click();
          checks.push(t("closing the tab restores the strip",
            strip.querySelectorAll(".tab").length === n0,
            strip.querySelectorAll(".tab").length + " tabs"));
        }
      }
    }
    // folds stand OPEN by default and remember a manual say:
    // close this one, navigate away and back — it must have
    // been open first and stayed closed after (regression guard)
    {
      let foldId = null;
      for (const id of [...this.visibleIds()].slice(0, 30)) {
        if (m.get(id).kind === "literature") continue;
        this.select(id);
        if (this._els.detail.querySelector(
            ".detail-sections .detail-fold")) { foldId = id; break; }
      }
      if (foldId) {
        const fold0 = this._els.detail.querySelector(
          ".detail-sections .detail-fold");
        const wasOpen = fold0.classList.contains("open");
        fold0.querySelector(".detail-fold-head").click();
        const otherId = [...this.visibleIds()].find(
          id => id !== foldId && m.get(id).kind !== "literature");
        this.select(otherId);
        this.select(foldId);
        const fold = this._els.detail.querySelector(
          ".detail-sections .detail-fold");
        checks.push(t("folds open by default and remember a close",
          wasOpen && !!fold && !fold.classList.contains("open"), foldId));
      }
    }
    // navigate into a collapsed subtree from outside
    if (this.state.collapsed.size) {
      const c = [...this.state.collapsed][0];
      const leaf = m.subtree(c)[0];
      if (leaf) {
        this.select(leaf);
        checks.push(t("nav into collapsed expands",
          this.visibleIds().has(leaf), leaf));
        this.toggleCollapse(c); // restore fold for tidiness
      }
    }
    const probe = m.nodes()[Math.min(5, m.nodes().length - 1)];
    const hits = m.search(probe.title.split(" ")[0], 3);
    checks.push(t("search works", hits.length > 0, hits.length));
    // selection greys everything off the lit spine: the chosen
    // node, its path to the root, its subtree to the leaves
    {
      const pick = [...this.visibleIds()].find(id =>
        id !== m.rootId() && (m.children(id) || []).length &&
        m.get(id).kind !== "literature");
      if (pick) {
        this.select(pick);
        const want = new Set([pick, m.rootId(),
          ...m.subtree(pick), ...m.ancestors(pick)]);
        const isAttr = this.registry.resolve("Layouter").isAttribute;
        for (const a of m.ancestors(pick))
          for (const c of m.children(a) || [])
            if (isAttr(m, c)) want.add(c);   // satellites ride lit owners
        // the selection's CROSS-REFERENCES stay lit with their
        // arcs: the nodes the chosen node references surface
        // instead of ghosting with the rest
        const crossOf = new Set();
        for (const e of m.edges())
          if (e.type !== "contains") {
            if (e.from === pick) { want.add(e.to); crossOf.add(e); }
            else if (e.to === pick) { want.add(e.from); crossOf.add(e); }
          }
        const gs = [...this._els.canvas.querySelectorAll("g[data-id]")];
        const litIds = gs.filter(g => !g.classList.contains("dim"))
          .map(g => g.getAttribute("data-id"));
        const dimIds = gs.filter(g => g.classList.contains("dim"))
          .map(g => g.getAttribute("data-id"));
        checks.push(t("selection greys the off-spine nodes",
          gs.length > 1 &&
          litIds.every(x => want.has(x)) &&
          dimIds.every(x => !want.has(x)) &&
          litIds.length + dimIds.length === gs.length, pick));
        // and the turn keeps every label readable: no text goes
        // past the vertical on screen (the hub counter-rotates
        // and stays upright by construction)
        if (this.renderer.rot) {
          const th = this.renderer.rot * 180 / Math.PI;
          const bad = gs
            .filter(g => g.getAttribute("data-id") !== m.rootId())
            .filter(g => g.getAttribute("transform"))   // badges ride owners
            .filter(g => {
              const r = parseFloat((g.getAttribute("transform")
                .match(/rotate\(([-\d.]+)\)/) || [0, 0])[1]);
              const a = r + th;
              return a > 90.01 || a <= -90.01;
            });
          checks.push(t("turn flips upside-down labels",
            bad.length === 0, bad.length));
        }
        // the dotted web SLEEPS at selection too: only the chosen
        // node's own arcs surface, and a reference lights the
        // NODE, never the tree edge into it. The pick may carry
        // no references of its own — walk to one that does
        // (after the turn check: the walk reselects, and the
        // turn must not be read mid-glide)
        {
          let pid = pick;
          if (!crossOf.size) {
            const xe = [...m.edges()].find(e =>
              e.type !== "contains" &&
              this._els.canvas
                .querySelector(`g[data-id="${CSS.escape(e.from)}"]`) &&
              this._els.canvas
                .querySelector(`g[data-id="${CSS.escape(e.to)}"]`));
            if (xe) { pid = xe.from; this.select(pid); }
          }
          const xp = [...this._els.canvas
            .querySelectorAll("path[data-a]")];
          const opOf = (p) => +getComputedStyle(p).opacity;
          const mine = xp.filter(p => p.dataset.a === pid ||
            p.dataset.b === pid);
          if (mine.length) {
            checks.push(t("selection surfaces its cross arcs",
              mine.every(p => opOf(p) > 0) &&
              xp.filter(p => opOf(p) > 0).length === mine.length,
              `${mine.filter(p => opOf(p) > 0).length} of ` +
                `${mine.length}, ${xp.length} arcs`));
            // the reference lights the NODE alone: its box stays
            // lit while the tree edge into it stays a ghost —
            // the arc states the reference, never a lineage
            const spine0 = new Set([pid, m.rootId(),
              ...m.subtree(pid), ...m.ancestors(pid)]);
            const xe2 = mine.find(p => {
              const far = p.dataset.a === pid
                ? p.dataset.b : p.dataset.a;
              return !spine0.has(far) && this._els.canvas
                .querySelector(`g[data-id="${CSS.escape(far)}"]`);
            });
            if (xe2) {
              const far = xe2.dataset.a === pid
                ? xe2.dataset.b : xe2.dataset.a;
              const pe = this._els.canvas
                .querySelector(`path[data-to="${CSS.escape(far)}"]`);
              const gb = this._els.canvas
                .querySelector(`g[data-id="${CSS.escape(far)}"]`);
              checks.push(t("a reference lights the node, not its edge",
                !!pe && !!gb && !gb.classList.contains("dim") &&
                  opOf(pe) < .2,
                `edge ${pe && opOf(pe)}, box ` +
                  `${gb && !gb.classList.contains("dim")}`));
            }
          }
        }
      }
    }
    // the fold speaks ONE language on both sides of the canvas:
    // the edge chevron OPENS, the pane's own ✕ CLOSES — and
    // the rail's fold rides the URL (#rail=1)
    {
      const main = this._els.main;
      const wasClosed = main.classList.contains("rail-closed");
      main.querySelector(".rail-toggle").click();
      const opened = !main.classList.contains("rail-closed");
      const railWord = /(?:^|&)rail=1(?:&|$)/
        .test(location.hash.slice(1));
      main.querySelector(".rail-close").click();
      checks.push(t("rail: chevron opens, ✕ closes",
        wasClosed && opened && railWord &&
        main.classList.contains("rail-closed"), location.hash));
    }
    // the pane's fold is the reader's own, exactly the rail's:
    // the ✕ closes it and the canvas's pick SURVIVES; the
    // chevron reopens it with the tab it stood on; a deselect
    // never touches it, and the last tab's close leaves the
    // empty state standing
    {
      const main = this._els.main, d = this._els.detail;
      this.select(someId);
      const sel0 = this.state.selection;
      d.querySelector(".detail-close").click();
      const folded = !main.classList.contains("detail-open") &&
        !d.classList.contains("open") &&
        this.state.selection === sel0;
      main.querySelector(".pane-toggle").click();
      const reopened = main.classList.contains("detail-open") &&
        d.classList.contains("open") &&
        !d.classList.contains("pane-empty");
      this.select(null);
      const kept = main.classList.contains("detail-open") &&
        d.classList.contains("open");
      checks.push(t("pane: ✕ folds (the pick survives), › reopens",
        folded && reopened && kept, ""));
      d.querySelector(".tab.active .tab-x").click();
      checks.push(t("the last tab's ✕ leaves the empty state",
        d.classList.contains("pane-empty") &&
        main.classList.contains("detail-open"), ""));
    }
    // the hover card: hovering a node tells its story — the
    // title in the family serif, the summary's start as a hint
    // below, parked in the canvas's bottom corner (the lit
    // view's paper card, same language); leaving lays it down
    {
      const g = this._els.canvas.querySelector(
        'svg g[data-id]:not(.badge):not([data-id="."])');
      if (g) {
        const id = g.getAttribute("data-id");
        const title = (m.get(id) || {}).title;
        g.dispatchEvent(new PointerEvent("pointerover",
          { bubbles: true }));
        const card = document.querySelector(".lit-card");
        checks.push(t("hovering a node shows its card",
          !!card && card.textContent.includes(title),
          card ? card.textContent.slice(0, 44) : "no card"));
        this._els.canvas.querySelector("svg")
          .dispatchEvent(new PointerEvent("pointerleave",
            { bubbles: true }));
        checks.push(t("leaving lays the card down",
          !document.querySelector(".lit-card"), "still up"));
      }
    }
    // the .md language speaks everywhere a reader meets text:
    // the module renders fat, italic, and math the VS Code way,
    // and a live hover card never shows a raw **
    {
      const h = md("**fat** and *lean*, $x^2$ inline", { inline: true });
      checks.push(t("md renders fat, italic, math",
        h.includes("<strong>fat</strong>") &&
          h.includes("<em>lean</em>") && h.includes("katex"),
        h.slice(0, 60)));
      const hb = md("$$E = m c^2$$");
      checks.push(t("md renders display math",
        hb.includes("katex-display"), hb.slice(0, 40)));
      // a regular node whose breath carries a real ** pair —
      // never a literature one (its group is a badge); a stray
      // unmatched ** is honest markup, not a rendering failure
      const breath = (n) => ((n.summaryDoc || n.docText ||
        n.abstract || "")
        .replace(/^(?:#[^\n]*\n+)+/, "").replace(/\s+/g, " "))
        .slice(0, 300);
      const mdN = m.nodes().find(n =>
        n.kind !== "literature" && /\*\*[^*]+\*\*/.test(breath(n)));
      if (mdN) {
        const g = this._els.canvas.querySelector(
          `svg g[data-id="${CSS.escape(mdN.id)}"]:not(.badge)`);
        if (g && g.getBoundingClientRect().width > 0) {
          g.dispatchEvent(new PointerEvent("pointerover",
            { bubbles: true }));
          const card = document.querySelector(".lit-card .lit-card-s");
          checks.push(t("the hover card renders its markdown",
            !!card && !!card.querySelector("strong") &&
              !/\*\*[^*]+\*\*/.test(card.textContent),
            card ? card.textContent.slice(0, 44) : "no card"));
          this._els.canvas.querySelector("svg")
            .dispatchEvent(new PointerEvent("pointerleave",
              { bubbles: true }));
        }
      }
    }
    // the tab's own card: a name the strip cut short is told
    // whole on hover — the app's card, never the platform's
    // grey box; an uncut name stays silent, leaving lays it
    // down
    {
      // a tab to speak for: none stands yet, so a pick raises
      // one — the pane opens with it
      if (!this._els.detail.querySelector(".tab"))
        this.select(someId);
      const tab = this._els.detail.querySelector(".tab");
      if (tab) {
        const span = tab.querySelector(".tab-title");
        const enter = () => tab.dispatchEvent(new PointerEvent(
          "pointerenter", { bubbles: true }));
        const cut = span.scrollWidth > span.clientWidth;
        enter();
        checks.push(t("the card speaks only for cut names",
          cut || !document.querySelector(".lit-card"),
          cut ? "already cut" : "silent"));
        if (!cut) span.style.width = "10px";
        // force the wrap case: the name must wrap inside the
        // card — and the card must stay only as wide as its
        // wrapped lines need
        const realName = span.textContent;
        span.textContent = "A deliberately long node title " +
          "that outgrows the card's cap and must wrap while " +
          "the card hugs it tightly around its lines";
        enter();
        // the breath: the card never speaks at once — a quick
        // pass over the tab stays silent, the native boxes'
        // own patience
        checks.push(t("the card waits its breath",
          !document.querySelector(".lit-card"),
          "spoke at once"));
        await new Promise(r => setTimeout(r, 950));
        const tc = document.querySelector(".lit-card");
        checks.push(t("hovering a cut tab shows its card",
          !!tc && tc.textContent.includes(span.textContent),
          tc ? tc.textContent.slice(0, 44) : "no card"));
        if (tc) {
          const ccs = getComputedStyle(tc);
          const tcd = tc.querySelector(".lit-card-t");
          const lcs = getComputedStyle(tcd);
          const lh = parseFloat(lcs.lineHeight) ||
            1.3 * parseFloat(lcs.fontSize);
          const nL = Math.round(
            tcd.getBoundingClientRect().height / lh);
          const cap = parseFloat(ccs.maxWidth) || 300;
          checks.push(t("the tab card hugs its centered name",
            ccs.textAlign === "center" && nL > 1 &&
              tc.getBoundingClientRect().width < cap + 1,
            `align ${ccs.textAlign}, ${nL} lines, cap ${cap}`));
        }
        tab.dispatchEvent(new PointerEvent("pointerleave",
          { bubbles: true }));
        checks.push(t("leaving the tab lays the card down",
          !document.querySelector(".lit-card"), "still up"));
        span.style.width = "";
        span.textContent = realName;
      }
    }
    // the pick survives any hover — the node ALONE, never its
    // chain: hovering another chain greys the world to that
    // chain, the picked node stays lit on its stage while its
    // own spine greys with the world; the pointer never erases
    // the pick
    {
      const sel = this.state.selection;
      const selG = sel && this._els.canvas.querySelector(
        `g[data-id="${CSS.escape(sel)}"]:not(.badge)`);
      const chain = sel ? [...m.ancestors(sel), ...m.subtree(sel)]
        .filter(x => x !== sel && x !== m.rootId()) : [];
      const chainIds = new Set(chain);
      const vis = (g) => g.getBoundingClientRect().width > 0;
      const anc = (id) => new Set(m.ancestors(id));
      // the hover target: a node from a DIFFERENT branch — its
      // chain shares no member with the pick's (the root aside),
      // so the pick's spine greys unless the hover's own
      // references light a member legitimately
      const other = selG && [...this._els.canvas.querySelectorAll(
          "g[data-id]:not(.badge):not(.dim)")]
        .find(g => {
          if (g === selG || g.closest("[data-hub]") || !vis(g))
            return false;
          const oid = g.getAttribute("data-id");
          return !chainIds.has(oid) &&
            ![...anc(oid)].some(a => chainIds.has(a));
        });
      if (selG && other) {
        // the pick's chain members the hover cannot light: not
        // on its spine (different branch), not its references'
        // far ends — these MUST grey; one that lights despite
        // both is the chain riding along
        const oid = other.getAttribute("data-id");
        const oSub = new Set(m.subtree(oid));
        const oXr = new Set();
        for (const e of m.edges())
          if (e.type !== "contains") {
            if (e.from === oid) oXr.add(e.to);
            else if (e.to === oid) oXr.add(e.from);
          }
        const witIds = chain.filter(x => !anc(oid).has(x) &&
          !oSub.has(x) && !oXr.has(x));
        const wits = witIds.map(x => this._els.canvas.querySelector(
            `g[data-id="${CSS.escape(x)}"]:not(.badge)`))
          .filter(g => g && vis(g));
        other.dispatchEvent(new PointerEvent("pointerover",
          { bubbles: true }));
        const ghosted = [...this._els.canvas.querySelectorAll(
            "g[data-id]:not(.badge)")]
          .some(g => vis(g) && g.style.opacity === g.dataset.ghost);
        const grey = wits.filter(g =>
          g.style.opacity === (g.dataset.ghost || ""));
        checks.push(t("the pick survives a hover — the node alone",
          selG.style.opacity === (selG.dataset.full || "") &&
            ghosted && (!wits.length || grey.length === wits.length),
          `sel ${selG.style.opacity}/${selG.dataset.full}, ` +
            `chain grey ${grey.length}/${wits.length}`));
        this._els.canvas.querySelector("svg")
          .dispatchEvent(new PointerEvent("pointerleave",
            { bubbles: true }));
        // the cleared pointer hands the stage back to the bake:
        // the selection's full chain lights again underneath
        checks.push(t("clearing the hover restores the chain",
          !wits.length ||
            wits.every(g => g.style.opacity === "" ||
              g.style.opacity === (g.dataset.full || "")),
          `restored ${wits.filter(g => g.style.opacity === "" ||
            g.style.opacity === (g.dataset.full || "")).length}` +
            `/${wits.length}`));
      }
    }
    const pre = document.createElement("pre");
    pre.id = "selftest-result";
    const failed = checks.filter(c => !c.ok);
    pre.textContent = JSON.stringify({
      passed: checks.length - failed.length,
      total: checks.length,
      checks,
    }, null, 1);
    document.body.appendChild(pre);
    console.log("[selftest]", failed.length ?
      "FAILURES: " + failed.map(f => f.name).join("; ")
      : "all " + checks.length + " checks passed");
  }

  /** ?debug=1 — renderer geometry report (optional renderer API:
   *  getGeometry()); for diagnosing layout/fit issues headlessly. */
  _debug() {
    const main = this._els.main;
    const info = { layout: {
      mainClass: main.className,
      computedColumns: getComputedStyle(main).gridTemplateColumns,
      sidebar: { display: getComputedStyle(this._els.sidebar).display,
                 w: this._els.sidebar.clientWidth },
      canvas: { w: this._els.canvas.clientWidth,
                h: this._els.canvas.clientHeight,
                col: getComputedStyle(this._els.canvas).gridColumn },
      detail: { display: getComputedStyle(this._els.detail).display,
                w: this._els.detail.clientWidth,
                col: getComputedStyle(this._els.detail).gridColumn },
    } };
    const g = this.renderer && this.renderer.getGeometry &&
      this.renderer.getGeometry();
    if (g) Object.assign(info, g);
    const pre = document.createElement("pre");
    pre.id = "debug-result";
    pre.textContent = JSON.stringify(info);
    document.body.appendChild(pre);
  }

  _applyTheme(theme) {
    const t = theme.tokens();
    for (const [k, v] of Object.entries(t.vars || {}))
      document.documentElement.style.setProperty(k, v);
  }

  select(id, { fromRenderer = false, snap = false } = {}) {
    this.state.selection = id;
    const node = id && this.state.model.get(id);
    if (node) {
      // navigating into a collapsed subtree (search hit, edge link)
      // expands the path to it — never center on a hidden node
      if (!this.visibleIds().has(id)) {
        for (const a of this.state.model.ancestors(id))
          this.state.collapsed.delete(a);
        this.state.collapsed.delete(id);
      }
      this.detail.show(node);
      // a pick OPENS the pane — and from there the fold is the
      // reader's own: the chevron and the ✕ own it, and nothing
      // on the canvas ever closes it
      this.paneFold(true);
    }
    // a deselect (the background's single click — the double
    // click is a home, not a deselect) is the CANVAS's language
    // alone: the pane keeps its own fold, its tabs, and the
    // page it stands on. Its face between tabs is the empty
    // state, never a disappearance
    // the URL mirrors the reader's two panes — the selected
    // node AND the rail's fold — through the one writer, so
    // the two words never clobber each other
    this._writeHash();
    // pan BEFORE the redraw: update() refits at its end, and that
    // fit must not recompute the hub zoom on the narrower canvas
    // before the focus owns the camera (it would clobber the
    // stored zoom the pan keeps)
    if (!fromRenderer) this.renderer.focusNode(id, { snap: !!snap });
    this._update("select");
  }

  /** the left rail's fold — the reader's: the canvas-edge
   *  chevron opens it, the ✕ at its head closes it, and the
   *  URL keeps the state across refreshes (#rail=1). The
   *  camera is never yanked: one resting at home tracks the
   *  geometry on its own (the resize observer); a moved one
   *  stays where it is — a double click re-fits */
  railFold(open) {
    this._els.main.classList.toggle("rail-closed", !open);
    const t = this._els.main.querySelector(".rail-toggle");
    if (t) t.setAttribute("aria-expanded", String(open));
    // the fold goes to the URL with everything else — the
    // reader's panes, both of them, survive a refresh
    this._writeHash();
  }

  /** the right pane's fold — the reader's, exactly the rail's:
   *  the canvas-edge chevron opens it (on nothing at all — the
   *  empty state), the ✕ in its chrome closes it, and a pick
   *  opens it too. The fold never unloads anything: the tabs
   *  keep their history, and the canvas's selection survives
   *  it untouched. Not the URL's business — tabs die with the
   *  page anyway, and #n= opens the pane whenever there is
   *  something to show */
  paneFold(open) {
    this._els.main.classList.toggle("detail-open", open);
    this.detail.fold(open);
    const t = this._els.main.querySelector(".pane-toggle");
    if (t) t.setAttribute("aria-expanded", String(open));
  }

  /** the URL mirrors the reader's two panes: #n=<id> the right
   *  one's node, #rail=1 the left rail's fold. One writer, so
   *  the words never clobber each other. replaceState, never
   *  push — walking the graph must not stack history — and the
   *  whole state re-applies at boot, so a refreshed page lands
   *  exactly where the reader left it. #n= alone remains the
   *  old deep link, rail closed. (file:// refuses replaceState;
   *  the app is served, but stay quiet anyway) */
  _writeHash() {
    const parts = [];
    if (this.state.selection)
      parts.push("n=" + encodeURIComponent(this.state.selection));
    if (this._els.main &&
        !this._els.main.classList.contains("rail-closed"))
      parts.push("rail=1");
    const h = parts.length ? "#" + parts.join("&") : "";
    try {
      history.replaceState(null, "",
        location.pathname + location.search + h);
    } catch (e) { /* not served — the hash stays stale */ }
  }

  /** #n=<id> — the deep link: turns the view open on that node,
   *  the same select a click performs. New tabs open this URL,
   *  and it runs at boot so a shared link lands selected. At
   *  boot it passes snap: the refreshed page lands SETTLED —
   *  camera, pane, grid all in place, nothing riding in; a
   *  hash pasted LATER (the hashchange, a Go button) keeps
   *  the ordinary glide */
  _applyHash(snap) {
    // the grammar grew a second word: the parts split on & —
    // ids ride encodeURIComponent, so a raw & never sits
    // inside one. The rail aligns first (at boot it was laid
    // before the first layout; here it serves the hashchange —
    // a pasted link sets both panes like a Go button), then
    // the node selects
    const parts = location.hash.slice(1).split("&");
    const rail = parts.includes("rail=1");
    if (this._els.main &&
        this._els.main.classList.contains("rail-closed") === rail) {
      this._els.main.classList.toggle("rail-closed", !rail);
      const t = this._els.main.querySelector(".rail-toggle");
      if (t) t.setAttribute("aria-expanded", String(rail));
    }
    const nPart = parts.find(s => s.startsWith("n="));
    if (!nPart) return;
    const id = decodeURIComponent(nPart.slice(2));
    if (this.state.model.get(id) && id !== this.state.selection)
      this.select(id, { snap: !!snap });
  }

  toggleCollapse(id) {
    const s = this.state;
    if (s.collapsed.has(id)) s.collapsed.delete(id);
    else s.collapsed.add(id);
    this._update("collapse");
  }

  setFocus(id) {
    if (id) this.renderer.focusNode(id, { zoom: this.state.focusMode });
    this._update("focus");
  }

  toggleFocusMode(rootId) {
    const s = this.state;
    s.focusMode = !s.focusMode;
    s.focusRoot = s.focusMode
      ? (rootId || s.selection || s.model.rootId()) : null;
    this._update("focusmode");
  }

  /** called by widgets: set of node ids to HIDE (e.g. type filters) */
  setFilter(hiddenIds, reason = "filter") {
    this.state.hidden = new Set(hiddenIds);
    this._update(reason);
  }

  /** ids currently visible under collapse + filters + focus */
  visibleIds() {
    const s = this.state, m = s.model;
    if (!m) return new Set();
    // ids hidden by collapsed ancestors — with one exception: the
    // ATTRIBUTES of a folded research node stay in view, sitting
    // beside it as satellites while its fan is folded. Attribute
    // nodes themselves keep their contents folded (their papers,
    // experiments… open on explicit unfold, not by attachment)
    const isAttr = (id) =>
      this.registry.resolve("Layouter").isAttribute(m, id);
    const dead = new Set();
    for (const c of s.collapsed) {
      const open = !isAttr(c);   // research nodes disclose attributes
      for (const id of m.subtree(c))
        if (!(open && m.parent(id) === c && isAttr(id))) dead.add(id);
    }
    let ids = m.nodes().map(n => n.id).filter(
      id => !dead.has(id) && !s.hidden.has(id));
    if (s.focusMode && s.focusRoot) {
      const keep = new Set([s.focusRoot,
        ...m.neighborhood(s.focusRoot, 1)]);
      ids = ids.filter(id => keep.has(id));
    }
    return new Set(ids);
  }

  _update(reason) {
    this.state.lastEvent = { reason, at: Date.now() };
    const visible = this.visibleIds();
    this.renderer.update(this.state, { visible });
    for (const w of this.registry.widgets())
      w.update && w.update(this.state, { visible, reason });
  }
}
