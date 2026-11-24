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
    document.title = "research-visualization";
    // 1. data
    const source = reg.resolve("DataSource");
    const data = await source.load();
    const { GraphModel } = await import("../core/model.js");
    this.state.model = new GraphModel(data);
    document.title = this.state.model.meta().title || "research graph";
    // shell identity (title bar content comes from the data, not code)
    const meta = this.state.model.meta();
    this._els.header.innerHTML =
      `<h1>${meta.title || "research graph"}</h1>` +
      (meta.subtitle
        ? `<span class="subtitle">${meta.subtitle}</span>` : "");
    this._els.main = document.getElementById("app-main");
    // 2. theme
    const theme = reg.resolve("Theme");
    this._applyTheme(theme);
    // 3. renderer
    this.renderer = reg.resolve("Renderer");
    this.renderer.mount(this._els.canvas, this.ctx);
    // 4. detail panel
    this.detail = reg.resolve("DetailPanel");
    this.detail.mount(this._els.detail, this.ctx);
    // 5. widgets (search, filters, legend, goal view, ...)
    for (const w of reg.widgets()) w.mount(this._els.sidebar, this.ctx);
    // 6. renderer without native layout -> Layouter positions
    const layouter = reg._slots["Layouter"];
    if (layouter && this.renderer.supportsLayout &&
        !this.renderer.supportsLayout())
      this.renderer.applyPositions(
        layouter.compute(this.state.model, this.state));
    // 7. interactions
    this.bus.on("node:selected", ({ id }) => this.select(id));
    this.bus.on("node:open", ({ id }) => {
      this.select(id);
      this.state.focusMode && this.setFocus(id);
    });
    this.bus.on("node:toggle-collapse", ({ id }) =>
      this.toggleCollapse(id));
    this.bus.on("canvas:background-click", () => this.select(null));
    this.state.ready = true;
    this._update("boot");
    return this;
  }

  _applyTheme(theme) {
    const t = theme.tokens();
    for (const [k, v] of Object.entries(t.vars || {}))
      document.documentElement.style.setProperty(k, v);
  }

  select(id, { fromRenderer = false } = {}) {
    this.state.selection = id;
    const node = id && this.state.model.get(id);
    if (node) this.detail.show(node);
    else this.detail.hide();
    this._els.main.classList.toggle("detail-open", !!node);
    if (!fromRenderer) this.renderer.focusNode(id);
    this._update("select");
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
    const dead = new Set(); // ids hidden by collapsed ancestors
    for (const c of s.collapsed)
      for (const id of m.subtree(c)) dead.add(id);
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
