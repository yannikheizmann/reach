/**
 * kernel/session.js — the live session channel.
 *
 * The bridge a `reach --serve --watch` process answers at
 * /~session/*: the viewer's half of the agent/reader pair. The
 * app stays a static site first — mount() probes once, and a
 * plain 404 (GitHub Pages, any static hosting) leaves the whole
 * module asleep: no chip, no stream, no posts.
 *
 * When a bridge answers, three things come alive:
 *
 *   - the inbound stream (SSE): "data-updated" reloads the app
 *     (the URL hash already mirrors the reader's place —
 *     #n=/#g=/rail= — and the boot's _applyHash(true) lands the
 *     refresh exactly where the reader stood); "focus-node"
 *     glides the camera to a topic as the agent's explanation
 *     reaches it — the reader's own click, spoken by the agent;
 *     "page-scroll" walks the open page; "page-mark" highlights
 *     a quote of it; "page-point" rests a dot on a node, an
 *     edge, or its text. Every steering command obeys one law:
 *     the reader's follow.
 *
 *   - the outbound state: what the reader is looking at right
 *     now (selection, world, camera, page position, marks,
 *     pointer), published whenever it changes — the answer to
 *     an agent's "what does THIS mean", and the only honest
 *     way for the agent to verify what its commands did.
 *
 *   - the follow chip: agent steering is ON until the reader
 *     touches the graph (pointer, wheel, key) — then it pauses,
 *     visibly, one tap from resuming. The reader always wins;
 *     the published state says which way it stands.
 */
export class Session {
  /** @param ctx the kernel ctx {bus, app, els, ...} */
  constructor(ctx) {
    this.ctx = ctx;
    this.connected = false;
    this.follow = true;          // agent steering on until the reader acts
    this._es = null;
    this._chip = null;
    this._pulse = null;         // the publish interval
    this._lastSent = "";        // the last published snapshot (JSON)
    this._reloadTimer = null;
    this._markHl = null;        // the page pen: a Highlight of ranges
    this._markSel = null;       // the page the marks were made on
    this._dot = null;           // the finger's DOM dot
    this._pointer = null;       // what the dot rests on {kind, t, move}
    this._ptFrame = null;       // the dot's rAF loop handle
    this._dotFrameBound = (t) => this._dotFrame(t);
  }

  /** Probe once; connect only when a bridge answers. Never
   *  throws and never blocks the boot: a static host's 404 is
   *  the expected, silent path. */
  async mount() {
    try {
      const r = await fetch("/~session/ping", {cache: "no-store"});
      const j = r.ok ? await r.json() : null;
      if (!j || j.ok !== true) return;
    } catch (e) { return; }     // no bridge: stay dormant
    this.connected = true;
    window.__reachSession = this;   // the selftest/console handle
    this._es = new EventSource("/~session/events");
    this._es.onmessage = (m) => {
      try { this._event(JSON.parse(m.data)); } catch (e) { /* ignore */ }
    };
    this._es.onerror = () => this._teardown();   // server gone: dormant
    this._buildChip();
    // the reader's own hand pauses steering — the agent's camera
    // commands are programmatic and never raise these
    const pause = () => this._setFollow(false);
    for (const [tgt, ev, opts] of [
      [this.ctx.els.canvas, "pointerdown", {capture: true}],
      [this.ctx.els.canvas, "wheel", {capture: true, passive: true}],
      [document, "keydown", {capture: true}],
    ]) tgt.addEventListener(ev, pause, opts);
    this._pulse = setInterval(() => this._publish(), 1500);
    this._publish();
  }

  /** One bridge event. data-updated: one debounced reload per
   *  rebuild burst (the watcher already debounces; this keeps a
   *  slow SSE gap from stacking). focus-node: the glide.
   *  page-scroll: the agent's hand on the open page. */
  _event(e) {
    if (!e || !e.type) return;
    if (e.type === "data-updated") {
      if (this._reloadTimer) return;
      this._reloadTimer = setTimeout(() => location.reload(), 400);
    } else if (e.type === "focus-node") {
      this._focus(e.id, e.select !== false);
    } else if (e.type === "page-scroll") {
      this._scroll(e);
    } else if (e.type === "page-mark") {
      this._mark(e);
    } else if (e.type === "page-point") {
      this._point(e);
    }
  }

  /** The agent's page hand, with the same law as focus: only
   *  while the reader's follow is on. e.top is a fraction of
   *  the pane's scrollable height (0 the page's head, 1 its
   *  foot); e.heading glides to the first heading whose text
   *  contains it. smooth=false snaps — the selftest's exactness
   *  needs the landed frame, not the glide. */
  _scroll(e) {
    if (!this.follow || !e) return false;
    const sc = this._pageScroller();
    if (!sc) return false;
    if (typeof e.heading === "string" && e.heading) {
      const want = e.heading.toLowerCase();
      for (const h of sc.querySelectorAll("h1,h2,h3")) {
        const text = (h.textContent || "").toLowerCase();
        if (text.includes(want)) {
          const y = h.getBoundingClientRect().top -
            sc.getBoundingClientRect().top + sc.scrollTop - 24;
          sc.scrollTo({top: Math.max(0, y),
                       behavior: e.smooth === false ? "auto" : "smooth"});
          this._publishSoon();
          return true;
        }
      }
      return false;                 // no such heading on this page
    }
    if (typeof e.top !== "number") return false;
    const range = sc.scrollHeight - sc.clientHeight;
    sc.scrollTo({top: range * Math.min(1, Math.max(0, e.top)),
                 behavior: e.smooth === false ? "auto" : "smooth"});
    this._publishSoon();
    return true;
  }

  /** The pane's scroll container. The stylepacks disagree
   *  about WHICH child scrolls (minimal scrolls
   *  .detail-inner, classic its sections), so the scroller is
   *  found by its own marks: overflowY says it scrolls, its
   *  content outgrows it, and among all such children it is
   *  the TALLEST — the pane's body. Geometry alone is a lie
   *  (a clipped heading reports overflow it can never scroll;
   *  a wide KaTeX formula reports overflow-y auto for its
   *  three clipped pixels). Null when no page is open. */
  _pageScroller() {
    const pane = this.ctx.els.detail;
    if (!pane || !pane.classList.contains("open")) return null;
    let best = null;
    for (const el of pane.querySelectorAll("*")) {
      if (el.clientHeight < 120) continue;   // formula boxes never
      const oy = getComputedStyle(el).overflowY;
      if ((oy === "auto" || oy === "scroll") &&
          el.scrollHeight > el.clientHeight + 1 &&
          (!best || el.clientHeight > best.clientHeight))
        best = el;
    }
    return best;
  }

  /** Where the reader stands in the open page: the fraction
   *  read and the nearest heading — the agent's map while
   *  narrating a long page. */
  _paneScroll() {
    const sc = this._pageScroller();
    if (!sc) return null;
    const range = sc.scrollHeight - sc.clientHeight;
    const top = sc.getBoundingClientRect().top;
    let heading = null;
    for (const h of sc.querySelectorAll("h1,h2,h3")) {
      if (h.getBoundingClientRect().top - top < 60)
        heading = (h.textContent || "").trim();
    }
    return {
      top: range > 0 ? +(sc.scrollTop / range).toFixed(3) : 0,
      heading,
    };
  }

  /** A publish a beat after a glide, so the agent's next state
   *  read sees where the pane landed, not where it left. */
  _publishSoon() {
    clearTimeout(this._soonTimer);
    this._soonTimer = setTimeout(() => this._publish(), 450);
  }

  /** The first occurrence of a quote in the open page's
   *  rendered text, as a live Range — shared by the pen (a
   *  highlight) and the finger (a quote target). The whole pane
   *  is the haystack, not just its scroller: a page whose body
   *  fits the viewport has no scroller but is still quotable,
   *  and screen-reader mirror text (KaTeX's hidden mathml) is
   *  skipped so a mark never lands on text the reader cannot
   *  see. The quote must appear as the page renders it;
   *  per-text-node search keeps that honest (a quote spanning
   *  styled spans is not found, and the sender learns it
   *  through the published mark count). */
  _findQuote(quote) {
    const pane = this.ctx.els.detail;
    if (!pane || !pane.classList.contains("open")) return null;
    if (!quote) return null;
    const want = quote.toLowerCase();
    const w = document.createTreeWalker(
      pane, NodeFilter.SHOW_TEXT, {acceptNode: (n) =>
        n.nodeValue.trim() && n.parentElement &&
        !n.parentElement.closest('[aria-hidden="true"]')
          ? NodeFilter.FILTER_ACCEPT
          : NodeFilter.FILTER_SKIP});
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const i = n.nodeValue.toLowerCase().indexOf(want);
      if (i >= 0) {
        const r = document.createRange();
        r.setStart(n, i);
        r.setEnd(n, i + quote.length);
        return r;
      }
    }
    return null;
  }

  /** The agent's pen: highlight a quote of the reader's open
   *  page, or clear every mark. Marks are ranges in the CSS
   *  Highlight API — the page's DOM is never touched — and they
   *  belong to the session: turning the page clears them. The
   *  mark count publishes with the pane position, so the
   *  sender can tell a landed quote from a missed one. */
  _mark(e) {
    if (!this.follow || !e) return false;
    if (e.action === "clear") {
      this._clearMarks();
      this._publishSoon();
      return true;
    }
    if (typeof Highlight === "undefined" ||
        typeof CSS === "undefined" || !CSS.highlights)
      return false;               // this browser cannot highlight
    const r = this._findQuote(e.quote || "");
    if (!r) return false;        // the quote is not on this page
    if (!this._markHl) this._markHl = new Highlight();
    this._markHl.add(r);
    CSS.highlights.set("reach-mark", this._markHl);
    this._markSel = this.ctx.app.state.selection;
    this._publishSoon();
    return true;
  }

  _clearMarks() {
    this._markHl = null;
    this._markSel = null;
    if (typeof CSS !== "undefined" && CSS.highlights)
      CSS.highlights.delete("reach-mark");
  }

  /** The agent's finger: rest a dot on a node, an edge's
   *  midpoint, or a quote of the open page, with circle and
   *  pulse gestures. The target is semantic — the viewer
   *  resolves it to live screen coordinates, so the dot rides
   *  the reader's camera and pane without knowing their math.
   *  Requires follow; a target that vanishes (a culled node, a
   *  turned page) ends the point honestly, and the published
   *  pointer says what the dot sits on. */
  _point(e) {
    if (!this.follow || !e) return false;
    if (e.action === "hide") {
      this._pointer = null;
      if (this._dot) this._dot.style.display = "none";
      this._publishSoon();
      return true;
    }
    const st = this.ctx.app.state;
    let kind = null, t = null;
    if (e.node) {
      if (!st.model || !st.model.get(e.node)) return false;
      kind = "node"; t = {node: e.node};
    } else if (Array.isArray(e.edge) && e.edge.length === 2) {
      if (!st.model || !st.model.get(e.edge[0]) ||
          !st.model.get(e.edge[1])) return false;
      kind = "edge"; t = {edge: e.edge};
    } else if (e.quote) {
      const r = this._findQuote(e.quote);
      if (!r) return false;
      kind = "quote"; t = {quote: e.quote, range: r};
    }
    if (!kind) return false;
    this._pointer = {kind, t, move: e.action === "circle"
      ? "circle" : "rest", t0: performance.now()};
    if (!this._dot) this._buildDot();
    this._dot.style.display = "";
    if (e.action === "pulse") this._pulseDot();
    if (!this._ptFrame)
      this._ptFrame = requestAnimationFrame(this._dotFrameBound);
    this._publishSoon();
    return true;
  }

  _buildDot() {
    const d = document.createElement("div");
    d.className = "reach-pointer";
    d.style.display = "none";
    document.body.appendChild(d);
    this._dot = d;
  }

  _pulseDot() {
    const d = this._dot;
    d.classList.remove("pulse");
    void d.offsetWidth;           // restart the animation
    d.classList.add("pulse");
  }

  /** The dot's heartbeat: while a target is pointed at, every
   *  frame re-resolves it from the live DOM — a camera glide, a
   *  pane scroll, a window resize all move the target, and the
   *  dot must follow. Stops itself when the pointer goes away. */
  _dotFrame(now) {
    this._ptFrame = null;
    if (!this._pointer) {
      if (this._dot) this._dot.style.display = "none";
      return;
    }
    const p = this._pointer, pos = this._pointerXY();
    if (!pos) {                  // the target vanished (culled,
      this._pointer = null;       // page turned): honest exit
      this._dot.style.display = "none";
      this._publishSoon();
      return;
    }
    let x = pos.x, y = pos.y;
    if (p.move === "circle") {
      const t = (now - p.t0) / 1000;
      const a = t * Math.PI * 2 * 1.4;   // ~1.4 loops a second
      x += Math.cos(a) * (pos.r + 14);
      y += Math.sin(a) * (pos.r + 14);
      this._dot.classList.add("orbit");
      if (t > 1.5) p.move = "rest";     // two loops, then rest
    } else {
      this._dot.classList.remove("orbit");
    }
    this._dot.style.transform =
      "translate(" + (x - 7).toFixed(1) + "px," +
      (y - 7).toFixed(1) + "px)";
    this._ptFrame = requestAnimationFrame(this._dotFrameBound);
  }

  /** The target's live screen anchor {x, y, r} in viewport
   *  coordinates, re-read from the DOM every frame — the truth,
   *  whatever the camera is doing. */
  _pointerXY() {
    const p = this._pointer;
    if (p.kind === "node") {
      const b = this._nodeRect(p.t.node);
      return b ? {x: b.left + b.width / 2, y: b.top + b.height / 2,
                  r: Math.max(b.width, b.height) / 2} : null;
    }
    if (p.kind === "edge") {
      const a = this._nodeRect(p.t.edge[0]);
      const b = this._nodeRect(p.t.edge[1]);
      return a && b ? {
        x: (a.left + a.width / 2 + b.left + b.width / 2) / 2,
        y: (a.top + a.height / 2 + b.top + b.height / 2) / 2,
        r: 12} : null;
    }
    // quote: the range's box; a page that remounted since the
    // range was made re-finds the quote (and honestly dies if
    // the text went with it)
    let b = p.t.range.getBoundingClientRect();
    if (!b.width && !b.height) {
      const r = this._findQuote(p.t.quote);
      if (!r) return null;
      p.t.range = r;
      b = r.getBoundingClientRect();
    }
    return {x: b.left + b.width / 2, y: b.top + b.height / 2,
            r: Math.max(b.height / 2, 14)};
  }

  _nodeRect(id) {
    const sel = 'g[data-id="' + CSS.escape(id) + '"]';
    for (const el of this.ctx.els.canvas.querySelectorAll(sel)) {
      const b = el.getBoundingClientRect();
      if (b.width || b.height) return b;
    }
    return null;        // culled, off-canvas, or another world
  }

  /** What the dot sits on, in the reader's published view:
   *  a node id, an "a->b" edge, or the quote's head. */
  _pointerRef() {
    const p = this._pointer;
    if (!p) return null;
    if (p.kind === "node") return p.t.node;
    if (p.kind === "edge") return p.t.edge.join("->");
    return p.t.quote.slice(0, 60);
  }

  /** The agent's camera move — the reader's own click, spoken
   *  by someone else. Requires follow; a node the model does
   *  not know (a stale build, a typo) is ignored, and a node in
   *  another world opens that world first, the same door a
   *  reader walks through. select() is the whole reader's click
   *  (page, pane, hash, glide); select=false moves only the
   *  camera — the pane and its page stay untouched. */
  _focus(id, select) {
    const app = this.ctx.app, st = app.state;
    if (!this.follow || !st.ready || !st.model) return false;
    if (!id || !st.model.get(id)) return false;
    if (!app.inWorld(id)) {
      if (app.graphable(id)) app.graphOpen(id);
      else app.graphSwitch(0);       // the home world
    }
    if (select !== false) {
      app.select(id);
    } else {
      // camera only — but never to a node the reader cannot
      // see: a path folded away opens first, the same
      // disclosure select() performs
      if (!app.visibleIds().has(id))
        for (const a of st.model.ancestors(id))
          st.collapsed.delete(a);
      app.setFocus(id);
      app._update("session");
    }
    this._publish();
    return true;
  }

  /** The reader's view, published whenever it moves. Small,
   *  rounded numbers: this is a signal, not a teleporter. */
  _snapshot() {
    const st = this.ctx.app.state;
    const v = this.ctx.app.renderer && this.ctx.app.renderer.view;
    // marks belong to their page: turning it clears them
    if (this._markHl && this._markSel !== st.selection)
      this._clearMarks();
    return {
      selection: st.selection,
      world: st.viewRoot,
      graph: st.graph,
      focusMode: st.focusMode,
      focusRoot: st.focusRoot,
      follow: this.follow,
      paneScroll: this._paneScroll(),
      marks: this._markHl ? this._markHl.size : 0,
      pointer: this._pointer
        ? {kind: this._pointer.kind, ref: this._pointerRef()} : null,
      camera: v ? {k: +v.k.toFixed(4), x: Math.round(v.x),
                   y: Math.round(v.y)} : null,
      at: Date.now(),
    };
  }

  _publish() {
    if (!this.connected) return;
    const snap = this._snapshot();
    const j = JSON.stringify(snap);
    if (j === this._lastSent) return;
    this._lastSent = j;
    fetch("/~session/view", {method: "POST",
      headers: {"Content-Type": "application/json"},
      body: j, keepalive: true}).catch(() => {});
  }

  _setFollow(on) {
    if (this.follow === on) return;
    this.follow = on;
    // the reader took the wheel: the agent's finger leaves the
    // canvas (its marks stay — they are annotations, not steering)
    if (!on && this._pointer) {
      this._pointer = null;
      if (this._dot) this._dot.style.display = "none";
    }
    if (this._chip) this._paintChip();
    this._publish();
  }

  /** The chip: the session's one visible word. ON says the
   *  agent may steer; the reader's first touch turns it OFF,
   *  and one tap turns it back on. */
  _buildChip() {
    const b = document.createElement("button");
    b.className = "session-chip";
    b.setAttribute("aria-pressed", "true");
    b.addEventListener("click", (e) => {
      e.stopPropagation();
      this._setFollow(!this.follow);
    });
    this.ctx.els.main.appendChild(b);
    this._chip = b;
    this._paintChip();
  }

  _paintChip() {
    if (!this._chip) return;
    this._chip.classList.toggle("off", !this.follow);
    this._chip.setAttribute("aria-pressed", String(this.follow));
    this._chip.innerHTML = this.follow
      ? `<i></i>following`
      : `<i></i>paused`;
    // aria-label, never a title attribute: the app bans native
    // tooltips everywhere (?selftest=1 enforces it)
    this._chip.setAttribute("aria-label", this.follow
      ? "the agent may steer this view — your touch pauses it"
      : "agent steering paused — tap to let it steer again");
  }

  /** The bridge went away: everything folds back to the static
   *  app. No reconnect loop — the next full page load re-probes
   *  (a restarted serve is a new build anyway). */
  _teardown() {
    this.connected = false;
    if (this._es) { this._es.close(); this._es = null; }
    if (this._pulse) { clearInterval(this._pulse); this._pulse = null; }
    if (this._soonTimer) {
      clearTimeout(this._soonTimer); this._soonTimer = null; }
    if (this._ptFrame) {
      cancelAnimationFrame(this._ptFrame); this._ptFrame = null; }
    if (this._dot) { this._dot.remove(); this._dot = null; }
    this._clearMarks();
    if (this._chip) { this._chip.remove(); this._chip = null; }
    delete window.__reachSession;
  }
}
