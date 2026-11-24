/**
 * stylepacks/classic — Widgets: search, type filter, legend,
 * goal charter, focus toggle. Each is an independent Widget
 * module implementing the kernel contract.
 */

export const SearchWidget = {
  meta: { name: "classic/search", kind: "Widget" },

  mount(el, ctx) {
    el.insertAdjacentHTML("beforeend",
      `<div class="panel">
        <input id="rv-search" type="search"
          placeholder='search — press "/"  (⏎ selects top hit)'
          autocomplete="off">
        <div id="rv-search-results"></div>
      </div>`);
    this.input = el.querySelector("#rv-search");
    this.results = el.querySelector("#rv-search-results");
    this.input.addEventListener("input", () => this._run(ctx));
    this.input.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter") {
        const first = this.results.querySelector(".hit");
        if (first) { ctx.select(first.dataset.id); this._run(ctx); }
      }
      if (ev.key === "Escape") { this.input.value = ""; this._run(ctx); }
    });
    this._off = ctx.bus.on("app:keydown", ({ key, target }) => {
      if (key === "/" && target !== this.input) {
        this.input.focus();
        this.input.select();
      }
    });
    this._off2 = ctx.bus.on("app:keydown", ({ key, target }) => {
      if (key === "Escape" && target === this.input) {
        this.input.value = ""; this._run(ctx); this.input.blur();
      }
    });
  },

  _run(ctx) {
    const q = this.input.value;
    const m = ctx.getState().model;
    if (!m) return;
    const hits = m.search(q, 12);
    this.results.innerHTML = hits.map(n => {
      const s = n.status ? ` — ${n.status}` : "";
      return `<div class="hit" data-id="${n.id}">
        <span class="hit-title">${n.title}</span>
        <span class="hit-sub">${n.type || ""}${s}</span></div>`;
    }).join("");
    this.results.querySelectorAll(".hit").forEach(h =>
      h.addEventListener("click", () => ctx.select(h.dataset.id)));
  },

  destroy() { this._off(); this._off2(); },
};

export const TypeFilterWidget = {
  meta: { name: "classic/type-filter", kind: "Widget" },

  mount(el, ctx) {
    this.ctx = ctx;
    this.off = new Set();
    el.insertAdjacentHTML("beforeend",
      `<div class="panel">
        <h3>node types</h3>
        <div id="rv-types"></div>
        <h3>edge types</h3>
        <div id="rv-edgetypes"></div>
      </div>`);
    this.typesEl = el.querySelector("#rv-types");
    this.edgesEl = el.querySelector("#rv-edgetypes");
  },

  update(state) {
    const m = state.model;
    if (!m || this._builtFor === m) { /* keep live toggles */ }
    if (!m || this._built) { this._buildOnce(m); return; }
  },

  _buildOnce(m) {
    if (!m || this._built) return;
    this._built = true;
    const tokens =
      this.ctx.app.registry.resolve("Theme").tokens();
    const nodeCnt = {}, edgeCnt = {};
    for (const n of m.nodes())
      if (n.type) nodeCnt[n.type] = (nodeCnt[n.type] || 0) + 1;
    for (const e of m.edges())
      if (e.type !== "contains")
        edgeCnt[e.type] = (edgeCnt[e.type] || 0) + 1;
    const mk = (container, entries, counts, kind) => {
      container.innerHTML = entries.map(([id, label, color]) =>
        `<label class="filter-chip ${kind}">
           <span class="dot" style="background:${color}"></span>
           <input type="checkbox" checked data-id="${id}">
           <span>${label}</span>
           <span class="count">${counts[id] || 0}</span>
         </label>`).join("");
      container.querySelectorAll("input").forEach(cb =>
        cb.addEventListener("change", () => {
          if (cb.checked) this.off.delete(cb.dataset.id);
          else this.off.add(cb.dataset.id);
          this._apply();
        }));
    };
    mk(this.typesEl,
      m.types.map(t => [t, t, tokens.node.typeColor(t)]),
      nodeCnt, "node");
    mk(this.edgesEl,
      m.edgeTypes.filter(t => t !== "contains")
        .map(t => [t, t, tokens.edge.typeColor(t)]),
      edgeCnt, "edge");
  },

  _apply() {
    const m = this.ctx.getState().model;
    const hidden = m.nodes().filter(n =>
      this.off.has(n.type)).map(n => n.id);
    this.ctx.setFilter(hidden, "type-filter");
  },

  destroy() {},
};

export const FocusWidget = {
  meta: { name: "classic/focus-toggle", kind: "Widget" },

  mount(el, ctx) {
    this.btn = document.createElement("button");
    this.btn.className = "focus-btn";
    this.btn.textContent = " ◎ local view";
    this.btn.title =
      "show only the selected node + its neighbors";
    this.btn.addEventListener("click", () =>
      ctx.toggleFocusMode());
    el.querySelector(".panel")?.after(this.btn);
    if (!el.contains(this.btn)) el.prepend(this.btn);
    ctx.bus.on("app:state", () => this._paint(ctx.getState()));
  },

  _paint(state) {
    this.btn.classList.toggle("active", state.focusMode);
    this.btn.textContent = state.focusMode
      ? " ◎ local view: ON" : " ◎ local view";
  },

  update(state) { this._paint(state); },
  destroy() { this.btn.remove(); },
};

export const GoalWidget = {
  meta: { name: "classic/goal-charter", kind: "Widget" },

  mount(el, ctx) {
    this.btn = document.createElement("button");
    this.btn.className = "goal-btn";
    this.btn.textContent = "★ the goal";
    this.btn.title = "show the project's overarching goal (GOAL.md)";
    el.prepend(this.btn);
    this.modal = document.createElement("div");
    this.modal.className = "goal-modal";
    this.modal.innerHTML =
      `<div class="goal-box">
         <button class="goal-close">✕</button>
         <h2>★ Goal</h2>
         <div class="goal-doc"></div>
       </div>`;
    document.body.appendChild(this.modal);
    this.modal.querySelector(".goal-close")
      .addEventListener("click", () => this._close());
    this.modal.addEventListener("click", (ev) => {
      if (ev.target === this.modal) this._close(); });
    this.btn.addEventListener("click", () => {
      const m = ctx.getState().model;
      this.modal.querySelector(".goal-doc").innerHTML =
        window.marked.parse(m.meta().goal || "_(no GOAL.md)_");
      this.modal.classList.add("open");
    });
  },
  _close() { this.modal.classList.remove("open"); },
  update() {},
  destroy() { this.modal.remove(); this.btn.remove(); },
};

export const LegendWidget = {
  meta: { name: "classic/legend", kind: "Widget" },

  mount(el, ctx) {
    const p = document.createElement("div");
    p.className = "panel legend-panel";
    p.innerHTML = `<h3>legend</h3>
      <div class="legend-row"><span class="dot"
        style="background:#f5c518"></span>the root = the goal</div>
      <div class="legend-row"><span class="dot"
        style="background:#8b949e"></span>folders are nodes;
        dotted = hierarchy</div>
      <div class="legend-row">node border = status stem<br>
        (green landed / red X-fired / amber in-flight /
        purple held)</div>
      <div class="legend-row">double-click a node →
        collapse / expand its subtree</div>`;
    el.appendChild(p);
  },
  update() {},
  destroy() {},
};
