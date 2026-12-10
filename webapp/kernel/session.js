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
 *     reaches it — the reader's own click, spoken by the agent.
 *
 *   - the outbound state: what the reader is looking at right
 *     now (selection, world, camera), published whenever it
 *     changes — the answer to an agent's "what does THIS mean".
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
    return {
      selection: st.selection,
      world: st.viewRoot,
      graph: st.graph,
      focusMode: st.focusMode,
      focusRoot: st.focusRoot,
      follow: this.follow,
      paneScroll: this._paneScroll(),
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
    if (this._chip) { this._chip.remove(); this._chip = null; }
    delete window.__reachSession;
  }
}
