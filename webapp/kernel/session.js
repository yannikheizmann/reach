/**
 * kernel/session.js — the live session channel.
 *
 * The bridge a `reach --serve --watch` process answers at
 * /~session/*: the viewer's half of the agent/reader pair. The
 * app stays a static site first — mount() probes once, and a
 * plain 404 (GitHub Pages, any static hosting) leaves the whole
 * module asleep: no button, no stream, no posts.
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
 *   - the follow button: the crown's third door, under the
 *     locus. Grey while no explanation runs; the first steering
 *     event lights it rose and it breathes while it steers.
 *     The reader's first touch (pointer, wheel, key) decouples
 *     — the camera stays theirs — while a ghost keeps walking
 *     the explanation's path; one tap on the button (or ⇧F)
 *     rejoins mid-flight, gliding to where they would be had
 *     they kept following. The explanation ends by the agent's
 *     closing word — or five silent minutes — and the button
 *     sleeps grey until the next story. The reader always wins;
 *     the published state says which way it stands.
 */
import { sceneSnapshot, drawElement, preloadImages } from "./scene.js";

export class Session {
  /** @param ctx the kernel ctx {bus, app, els, ...} */
  constructor(ctx) {
    this.ctx = ctx;
    this.connected = false;
    this.follow = true;          // agent steering on until the reader acts
    this._live = false;          // an explanation has begun steering
    this._lastSteer = 0;         // when the last steering event arrived
    this._idleMs = 5 * 60 * 1000;  // the backstop: five silent minutes
    this._es = null;
    this._btn = null;            // the crown's follow button
    this._ghost = null;          // where the explanation went while decoupled
    this._decSel = null;         // the page open when the reader decoupled
    this._keyBound = null;       // the Shift-F toggle
    this._pinBound = null;       // the p key: pin what I mean
    this._askBound = null;       // the a key: ring for the agent
    this._pulse = null;         // the publish interval
    this._lastSent = "";        // the last published snapshot (JSON)
    this._reloadTimer = null;
    this._markHl = null;        // the page pen: a Highlight of ranges
    this._markSel = null;       // the page the marks were made on
    this._dot = null;           // the finger's DOM dot
    this._pointer = null;       // what the dot rests on {kind, t, move}
    this._ptFrame = null;       // the dot's rAF loop handle
    this._dotFrameBound = (t) => this._dotFrame(t);
    this._mouseBuf = [];        // the reader's hand: {x, y, t} samples
    this._mouseLast = null;     // the last sample, kept for a resting hand
    this._mouseBound = (ev) => this._mouseMove(ev);
    this._mouseGoneBound = () => this._mouseGone();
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
    // Shift-F toggles the follow. Registered BEFORE the pause
    // law below, and this one key is swallowed whole — it is a
    // toggle, never the reader taking the wheel; any other key
    // still pauses, as any touch does. A typed F inside an
    // editable field belongs to the field, never to us
    this._keyBound = (ev) => {
      if (ev.key !== "F" || !ev.shiftKey ||
          ev.metaKey || ev.ctrlKey || ev.altKey) return;
      const t = ev.target;
      if (t && t.closest &&
          t.closest("input, textarea, select, [contenteditable]"))
        return;
      if (!this._live) return;   // no explanation, no toggle
      ev.preventDefault();
      ev.stopImmediatePropagation();
      // the stop above also hushes the app's key listeners, so
      // the follow button's own hover card dies by our hand
      if (this.ctx.app._hintKill) this.ctx.app._hintKill();
      this._setFollow(!this.follow);
    };
    document.addEventListener("keydown", this._keyBound,
                               {capture: true});
    // the reader's pin: `p` freezes what they mean right now —
    // the underline they hold and where their hand rests — onto
    // the bridge's queue (the last ten), for the agent's
    // reach_viewer_pins. Registered BEFORE the pause law and
    // swallowed whole when it pins: asking a question is not
    // taking the wheel, and a pin must never decouple the
    // follow. It is the reader's alone — no explanation needed
    this._pinBound = (ev) => {
      if (ev.key !== "p" || ev.shiftKey || ev.metaKey ||
          ev.ctrlKey || ev.altKey || ev.repeat) return;
      const t = ev.target;
      if (t && t.closest &&
          t.closest("input, textarea, select, [contenteditable]"))
        return;
      if (!this._pin()) return;   // nothing to pin: p stays a p
      ev.preventDefault();
      ev.stopImmediatePropagation();
      if (this.ctx.app._hintKill) this.ctx.app._hintKill();
    };
    document.addEventListener("keydown", this._pinBound,
                              {capture: true});
    // the reader's bell: `a` rings for the agent — the pins
    // queue silently, and only this key says when to look.
    // Registered BEFORE the pause law and swallowed whole,
    // like p: ringing is not taking the wheel, and the ring
    // must never decouple the follow. It is the reader's
    // alone — no explanation needed
    this._askBound = (ev) => {
      if (ev.key !== "a" || ev.shiftKey || ev.metaKey ||
          ev.ctrlKey || ev.altKey || ev.repeat) return;
      const t = ev.target;
      if (t && t.closest &&
          t.closest("input, textarea, select, [contenteditable]"))
        return;
      this._ask();
      ev.preventDefault();
      ev.stopImmediatePropagation();
      if (this.ctx.app._hintKill) this.ctx.app._hintKill();
    };
    document.addEventListener("keydown", this._askBound,
                              {capture: true});
    // the reader's own hand pauses steering — the agent's camera
    // commands are programmatic and never raise these. The one
    // exception is the follow button itself: its press is the
    // control, never the wheel. Without this, the canvas's
    // pointerdown (capture) decouples on the press, and the
    // click that follows toggles straight back on — the button
    // could never be switched off by its own tap
    const pause = (ev) => {
      if (this._btn && this._btn.contains(ev.target)) return;
      this._setFollow(false);
    };
    for (const [tgt, ev, opts] of [
      [this.ctx.els.canvas, "pointerdown", {capture: true}],
      [this.ctx.els.canvas, "wheel", {capture: true, passive: true}],
      [document, "keydown", {capture: true}],
    ]) tgt.addEventListener(ev, pause, opts);
    // the reader's answers, two inbound channels the agent can
    // ask about but never steer through: the text they
    // underline with their own hand, and where their hand
    // rests or roams. Both ride the published view; a
    // selection is re-read live at publish time, and the
    // hand keeps a short window of samples so the summary can
    // tell a held target from a circling sweep
    document.addEventListener("pointermove", this._mouseBound,
      {passive: true});
    document.addEventListener("pointerleave", this._mouseGoneBound);
    document.addEventListener("selectionchange",
      () => this._publishSoon());
    this._pulse = setInterval(() => this._publish(), 1500);
    this._buildButton();
    this._publish();
  }

  /** One bridge event. data-updated: one debounced reload per
   *  rebuild burst (the watcher already debounces; this keeps a
   *  slow SSE gap from stacking). The four steering events each
   *  begin the explanation (the button wakes); focus-node and
   *  page-scroll are also the ghost's bread while the reader is
   *  decoupled — the would-be position rejoining returns to.
   *  page-mark and page-point are ephemeral and never ghosted.
   *  explanation-end is the agent's closing word: the button
   *  sleeps grey until a new story begins. */
  _event(e) {
    if (!e || !e.type) return;
    if (e.type === "data-updated") {
      if (this._reloadTimer) return;
      this._reloadTimer = setTimeout(() => location.reload(), 400);
    } else if (e.type === "focus-node") {
      this._goLive();
      if (!this.follow) {
        // decoupled: remember where the explanation went, never
        // move the reader. Rejoining glides here — to where they
        // would be had they kept following
        this._ghost = {focus: {id: e.id, select: e.select !== false}};
        return;
      }
      this._focus(e.id, e.select !== false, true);
    } else if (e.type === "page-scroll") {
      this._goLive();
      if (!this.follow) {
        // the scroll walks the page the explanation is on: the
        // last focused page, or — while no focus intervened —
        // the page the reader was reading when they decoupled
        if (this._ghost) this._ghost.scroll = e;
        else this._ghost = {sel: this._decSel, scroll: e};
        return;
      }
      this._scroll(e);
    } else if (e.type === "page-mark") {
      this._goLive();
      this._mark(e);
    } else if (e.type === "page-point") {
      this._goLive();
      this._point(e);
    } else if (e.type === "note-shot") {
      // a read, never a story: the agent asks for a page's
      // pixels (a note's page, for an image-capable model) and
      // the tab renders and answers; the follow button never
      // wakes for it
      this._noteShot(e);
    } else if (e.type === "explanation-end") {
      this._goIdle();
    }
  }

  /** Render one page of a note and answer the agent with its
   *  pixels: an image, a pdf page, or a scene drawn by the same
   *  renderer the canvas uses. The answer rides the bridge, so
   *  an image-capable model can read the reader's own hand. */
  async _noteShot(e) {
    const app = this.ctx.app;
    const n = app && app.state && app.state.model
      && app.state.model.get(e.id);
    if (!n || !n.noteFile) return;
    const page = Math.max(1, +e.page || 1);
    let dataUrl = null;
    try {
      if (n.noteType === "pdf") {
        const lib = window.pdfjsLib;
        if (!lib) return;
        lib.GlobalWorkerOptions.workerSrc = "vendor/pdf.worker.min.js";
        const doc = await lib.getDocument(n.noteFile).promise;
        const pg = await doc.getPage(Math.min(page, doc.numPages));
        const v = pg.getViewport({ scale: 1 });
        const scale = Math.max(0.6, Math.min(2.2, 1200 / v.width));
        const vp = pg.getViewport({ scale });
        const cv = document.createElement("canvas");
        cv.width = Math.round(vp.width);
        cv.height = Math.round(vp.height);
        await pg.render({ canvasContext: cv.getContext("2d"),
                          viewport: vp }).promise;
        dataUrl = cv.toDataURL("image/jpeg", 0.85);
      } else if (n.noteType === "notebook") {
        const r = await fetch(n.noteFile, { cache: "no-store" });
        const doc = await r.json();
        const pages = Array.isArray(doc.pages) ? doc.pages : [];
        if (!pages.length) return;
        const pg0 = pages[Math.min(page, pages.length) - 1] || {};
        const pw = +((pg0.page || {}).width) || 1123;
        const ph = +((pg0.page || {}).height) || 1587;
        const w = Math.min(1400, pw);
        const scale = w / pw;
        const cv = document.createElement("canvas");
        cv.width = w;
        cv.height = Math.round(ph * scale);
        const ctx = cv.getContext("2d");
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, cv.width, cv.height);
        const bg = pg0.background;
        const fileOf = (f) => "data/notes/"
          + n.id.replace(/\//g, "--") + "--" + f;
        try {
          if (bg && bg.type === "pdf") {
            const lib = window.pdfjsLib;
            lib.GlobalWorkerOptions.workerSrc =
              "vendor/pdf.worker.min.js";
            const d = await lib.getDocument(fileOf(bg.file)).promise;
            const pg = await d.getPage(Math.max(1, +bg.page || 1));
            const v1 = pg.getViewport({ scale: 1 });
            const vp = pg.getViewport({ scale: cv.width / v1.width });
            await pg.render({ canvasContext: ctx,
                              viewport: vp }).promise;
          } else if (bg && bg.type === "image") {
            const img = new Image();
            img.src = fileOf(bg.file);
            await img.decode();
            ctx.drawImage(img, 0, 0, cv.width, cv.height);
          }
        } catch (err) { /* blank paper */ }
        await preloadImages(pg0.elements || []);
        ctx.save();
        ctx.setTransform(scale, 0, 0, scale, 0, 0);
        ctx.beginPath();
        ctx.rect(0, 0, pw, ph);
        ctx.clip();
        const face = getComputedStyle(document.documentElement)
          .getPropertyValue("--node-face").trim() || "Georgia, serif";
        for (const e of pg0.elements || [])
          drawElement(ctx, e, face);
        ctx.restore();
        dataUrl = cv.toDataURL("image/jpeg", 0.85);
      } else if (n.noteType === "scene") {
        const r = await fetch(n.noteFile, { cache: "no-store" });
        dataUrl = sceneSnapshot(await r.json(), 1400);
      } else {
        const img = new Image();
        img.src = n.noteFile;
        await img.decode();
        const w = Math.min(1400, img.naturalWidth || 800);
        const h = Math.round(w * (img.naturalHeight || 600)
          / (img.naturalWidth || 800));
        const cv = document.createElement("canvas");
        cv.width = w; cv.height = h;
        cv.getContext("2d").drawImage(img, 0, 0, w, h);
        dataUrl = cv.toDataURL("image/jpeg", 0.85);
      }
    } catch (err) { return; }
    if (!dataUrl) return;
    try {
      await fetch("/~session/note-shot", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: e.id, page: page,
                               dataUrl: dataUrl }),
      });
    } catch (err) { /* the agent polls; a miss is just a miss */ }
  }

  /** The explanation has begun: the button wakes from grey to
   *  rose, and following arms itself — the reader never has to
   *  arm anything to be told a story. Once live, forever live:
   *  a story pauses and resumes but never un-begins — until it
   *  ends, by the agent's closing word or the idle backstop. */
  _goLive() {
    this._lastSteer = Date.now();
    if (this._live) return;
    this._live = true;
    this.follow = true;
    this._paintButton();
    this._publish();
  }

  /** The explanation is over — the agent's own closing word, or
   *  the idle backstop when it falls silent for five minutes.
   *  The button sleeps grey until a new story begins, the ghost
   *  is spent, and the finger leaves with the agent (its marks
   *  stay: they are annotations, not presence). */
  _goIdle() {
    if (!this._live) return;
    this._live = false;
    this._ghost = null;
    if (this._pointer) {
      this._pointer = null;
      if (this._dot) {
        this._dot.style.display = "none";
        this._dot.classList.remove("ripple");
      }
    }
    this._paintButton();
    this._publish();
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
   *  page, lift one specific mark, or clear every mark. Marks
   *  are ranges in the CSS Highlight API — the page's DOM is
   *  never touched — and they belong to the session: turning the
   *  page clears them. The browser's highlight set matches
   *  ranges by IDENTITY, so the pen keeps the exact range
   *  objects it painted, per quote: lifting a mark deletes those
   *  stored objects, never a freshly-found lookalike. The mark
   *  count publishes with the pane position, so the sender can
   *  tell a landed quote from a missed one. */
  _mark(e) {
    if (!this.follow || !e) return false;
    if (e.action === "clear") {
      this._clearMarks();
      this._publishSoon();
      return true;
    }
    if (e.action === "remove") {
      const list = this._markMap && this._markMap.get(e.quote || "");
      if (list) {
        for (const r of list) this._markHl.delete(r);
        this._markMap.delete(e.quote);
        if (!this._markHl.size) this._clearMarks();
      }
      this._publishSoon();
      return true;
    }
    if (typeof Highlight === "undefined" ||
        typeof CSS === "undefined" || !CSS.highlights)
      return false;               // this browser cannot highlight
    const r = this._findQuote(e.quote || "");
    if (!r) return false;        // the quote is not on this page
    if (!this._markHl) this._markHl = new Highlight();
    if (!this._markMap) this._markMap = new Map();
    this._markHl.add(r);
    // the painted range, kept by identity: only this exact
    // object can be lifted again
    if (!this._markMap.has(e.quote)) this._markMap.set(e.quote, []);
    this._markMap.get(e.quote).push(r);
    CSS.highlights.set("reach-mark", this._markHl);
    this._markSel = this.ctx.app.state.selection;
    this._publishSoon();
    return true;
  }

  _clearMarks() {
    this._markHl = null;
    this._markMap = null;
    this._markSel = null;
    if (typeof CSS !== "undefined" && CSS.highlights)
      CSS.highlights.delete("reach-mark");
  }

  /** The agent's finger: rest a dot on a node, an edge's
   *  midpoint, or a quote of the open page, with circle and
   *  blink gestures. The target is semantic — the viewer
   *  resolves it to live screen coordinates, so the dot rides
   *  the reader's camera and pane without knowing their math.
   *  Requires follow; a target that vanishes (a culled node, a
   *  turned page) ends the point honestly, and the published
   *  pointer says what the dot sits on. */
  _point(e) {
    if (!this.follow || !e) return false;
    if (e.action === "hide") {
      this._pointer = null;
      if (this._dot) {
        this._dot.style.display = "none";
        this._dot.classList.remove("ripple");
      }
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
    this._dot.classList.remove("ripple");   // the finger replaces any echo
    if (e.action === "blink") this._blinkDot();
    this._showDot();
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

  _blinkDot() {
    const d = this._dot;
    d.classList.remove("blink");
    void d.offsetWidth;           // restart the animation
    d.classList.add("blink");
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
      this._dot.classList.remove("ripple");
      this._publishSoon();
      return;
    }
    if (p.move === "ripple" && now - p.t0 > 950) {
      // the click's echo: vibrated, rode the glide, and now it
      // is gone — never a presence, published as nothing
      this._pointer = null;
      this._dot.style.display = "none";
      this._dot.classList.remove("ripple");
      return;
    }
    this._placeDot(now, pos);
    this._ptFrame = requestAnimationFrame(this._dotFrameBound);
  }

  /** The dot's one door to visibility. The transform is written
   *  BEFORE display flips: a re-shown dot must never paint a
   *  frame at its previous life's stale position — the node it
   *  left may have since glided across the canvas, and one such
   *  frame reads as a wild cursor leaping between two places.
   *  A freshly built dot has no transform at all, and would
   *  flash at the CSS origin before the frame loop placed it. */
  _showDot() {
    this._placeDot(performance.now());
    this._dot.style.display = "";
    if (!this._ptFrame)
      this._ptFrame = requestAnimationFrame(this._dotFrameBound);
  }

  /** Write the dot's transform from its pointer's live anchor —
   *  the single placement law, shared by the show and the frame
   *  loop so the two can never disagree. Returns false when the
   *  target has no anchor (a vanished node, a turned page). */
  _placeDot(now, pos) {
    const p = this._pointer;
    pos = pos || this._pointerXY();
    if (!pos) return false;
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
    // `translate`, the individual property — NOT `transform`. The
    // ripple's pulse animates the individual `scale` property,
    // and the composition order (translate, then rotate, then
    // scale, then transform) puts an animated scale OUTSIDE a
    // transform- translate: the pulse scaled the dot's position
    // around the viewport corner, so a dot placed at (309, 526)
    // flung to (532, 901) at the pulse's 1.7 beat — a wild
    // cursor leaping away from its node. Placed via `translate`,
    // the position composes outside the pulse and the dot grows
    // in place, wherever it rests
    this._dot.style.translate =
      (x - 7).toFixed(1) + "px " + (y - 7).toFixed(1) + "px";
    return true;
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
   *  camera — the pane and its page stay untouched.
   *
   *  A relayed click (echo=true, the bridge's word) announces
   *  itself first: a vibrating dot lands on the clicked node
   *  a beat BEFORE anything moves, so the reader sees what was
   *  clicked, not just where they arrive. The echo is chrome,
   *  never a presence: it fades within a second, publishes
   *  nothing, and never clobbers the agent's explicit finger. */
  _focus(id, select, echo) {
    const app = this.ctx.app, st = app.state;
    if (!this.follow || !st.ready || !st.model) return false;
    if (!id || !st.model.get(id)) return false;
    const seen = echo && this._ripple(id);
    const go = () => {
      if (!this.follow) return;   // the reader took the wheel mid-hold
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
      // a click the reader could not see land (another world, a
      // folded path) still gets its echo — at the destination
      if (echo && !seen) this._ripple(id);
      this._publish();
    };
    seen ? setTimeout(go, 200) : go();
    return true;
  }

  /** The click's echo: the dot vibrates on the node the agent
   *  clicked — painted before the camera moves, riding it, then
   *  gone. Returns whether the echo landed; a node that is not
   *  on screen right now echoes after the move instead, and an
   *  explicit finger already on the page is never disturbed. */
  _ripple(id) {
    if (this._pointer) return false;
    const st = this.ctx.app.state;
    if (!st.model || !st.model.get(id) || !this._nodeRect(id))
      return false;
    this._pointer = {kind: "node", t: {node: id},
                     move: "ripple", t0: performance.now()};
    if (!this._dot) this._buildDot();
    this._dot.classList.remove("blink");
    this._dot.classList.add("ripple");
    this._showDot();
    return true;
  }

  /** What the reader has underlined with their own hand, read
   *  live at publish time (a selection made and kept is the
   *  reader holding their answer up): the text itself, the
   *  page it lives on. Only the reading pane counts — a drag
   *  through the find field or the graph's labels is not an
   *  answer about the page. */
  _readReading() {
    const s = document.getSelection();
    if (!s || s.isCollapsed || s.rangeCount !== 1) return null;
    const n = s.anchorNode;
    if (!n) return null;
    const el = n.nodeType === 1 ? n : n.parentNode;
    const pane = this.ctx.els.detail;
    if (!el || !pane || !pane.contains(el)) return null;
    const text = s.toString().replace(/\s+/g, " ").trim();
    if (!text) return null;
    return {
      text: text.length > 800 ? text.slice(0, 797) + "..." : text,
      node: this.ctx.app.state.selection,
    };
  }

  /** Where the reader's own hand rests or roams, read live at
   *  publish time: the mean and the spread of the last few
   *  seconds of movement — a few pixels of spread says one
   *  specific target, a wide spread says a sweep or a circling
   *  — plus the region under it and any nodes the path
   *  touched. A hand that left the window is nothing, and a
   *  hand still for half a minute has earned silence too. */
  _readHand() {
    const now = Date.now();
    const win = this._mouseBuf.filter((q) => q.t >= now - 4000);
    let x, y, spread, age;
    if (win.length) {
      const n = win.length;
      let sx = 0, sy = 0;
      for (const q of win) { sx += q.x; sy += q.y; }
      x = sx / n; y = sy / n;
      let vx = 0, vy = 0;
      for (const q of win) {
        vx += (q.x - x) ** 2; vy += (q.y - y) ** 2;
      }
      spread = Math.sqrt(Math.max(vx, vy) / n);
      age = 0;
    } else {
      const l = this._mouseLast;
      if (!l || now - l.t > 30000) return null;
      x = l.x; y = l.y; spread = 0;
      // coarse 2s buckets: an honest age without a post every
      // pulse while the hand just rests
      age = 2000 * Math.ceil((now - l.t) / 2000);
      win.push(l);
    }
    // the hovered nodes: hit-test a strided sample of the path,
    // resolved at publish time — never per move event
    const targets = [];
    const step = Math.max(1, Math.floor(win.length / 24));
    for (let i = 0; i < win.length && targets.length < 8; i += step) {
      const id = this._handTarget(win[i].x, win[i].y);
      if (id && !targets.includes(id)) targets.push(id);
    }
    return {
      x: Math.round(x), y: Math.round(y),
      spread: Math.round(spread * 10) / 10,
      region: this._handRegion(x, y),
      over: this._handOver(x, y),
      targets, age,
    };
  }

  /** What the hand rests ON, beyond the region, named for a
   *  reader: a canvas node, the page's own lit-graph node, or
   *  the pane's buttons, links, and headings — so "on the
   *  pane" can become "on the pane's Connectors fold". One
   *  hit-test at the mean position, read at publish time. */
  _handOver(x, y) {
    const el = document.elementFromPoint(x, y);
    if (!el) return null;
    const g = el.closest ? el.closest("svg g[data-id]") : null;
    if (g) {
      const id = g.getAttribute("data-id");
      if (this.ctx.els.canvas.contains(g)) {
        const m = this.ctx.app.state.model;
        if (m && m.get(id)) return "node `" + id + "`";
      } else if (this.ctx.els.detail &&
                 this.ctx.els.detail.contains(g)) {
        return "the page's lit-graph node `" + id + "`";
      }
    }
    const pane = this.ctx.els.detail;
    if (pane && pane.contains(el)) {
      const lab = el.closest(
        "button, a, summary, h1, h2, h3, h4, h5, h6");
      if (lab) {
        const text = (lab.textContent || "")
          .replace(/\s+/g, " ").trim();
        return "the pane's " + lab.tagName.toLowerCase() +
          (text ? " \"" + text.slice(0, 40) + "\"" : "");
      }
      return "the pane's text";
    }
    return null;
  }

  /** The node under a point of the reader's hand, if any:
   *  only the main canvas's groups count — a pane's own lit
   *  graph is the page's business, not the canvas's. The root
   *  node's group carries the id ".", which is a real node,
   *  not a placeholder: every id the model knows counts,
   *  including it — excluding it made a hand resting on the
   *  reach mark at the canvas's center read as "no node". */
  _handTarget(x, y) {
    const el = document.elementFromPoint(x, y);
    if (!el || !el.closest) return null;
    const g = el.closest("svg g[data-id]:not(.badge)");
    if (!g || !this.ctx.els.canvas.contains(g)) return null;
    const id = g.getAttribute("data-id");
    const m = this.ctx.app.state.model;
    if (!m || !m.get(id)) return null;
    return id;
  }

  /** Which part of the reader's world a point sits over: the
   *  open page's pane, the canvas, or the chrome around
   *  them. */
  _handRegion(x, y) {
    const pane = this.ctx.els.detail;
    if (pane && pane.classList.contains("open")) {
      const r = pane.getBoundingClientRect();
      if (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom)
        return "pane";
    }
    const r = this.ctx.els.canvas.getBoundingClientRect();
    return x >= r.left && x <= r.right && y >= r.top && y <= r.bottom
      ? "canvas" : "chrome";
  }

  _mouseMove(ev) {
    const s = {x: ev.clientX, y: ev.clientY, t: Date.now()};
    this._mouseLast = s;
    this._mouseBuf.push(s);
    const cut = s.t - 5000;
    while (this._mouseBuf.length && this._mouseBuf[0].t < cut)
      this._mouseBuf.shift();
  }

  /** The hand left the window: its position is no longer the
   *  reader's answer about anything. */
  _mouseGone() {
    this._mouseBuf.length = 0;
    this._mouseLast = null;
    this._publishSoon();
  }

  /** The reader's pin: freeze what they mean right now — the
   *  underline they hold and where their hand rests — onto the
   *  bridge's queue (the last ten), where reach_viewer_pins
   *  picks the moments up. Returns false when there is nothing
   *  to pin: no underline, no hand. */
  _pin() {
    const reading = this._readReading();
    const hand = this._readHand();
    if (!reading && !hand) return false;
    fetch("/~session/pin", {method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({pin: {
        page: this.ctx.app.state.selection,
        reading, hand,
      }}), keepalive: true}).catch(() => {});
    this._pinPulse(reading, hand);
    return true;
  }

  /** The pin's receipt: one rose ring where the reader stood
   *  when they pressed the key, painted once and gone. */
  _pinPulse(reading, hand) {
    let x, y;
    if (hand) {
      x = hand.x; y = hand.y;
    } else {
      const s = document.getSelection();
      const r = s && s.rangeCount
        ? s.getRangeAt(0).getBoundingClientRect() : null;
      if (!r || (!r.width && !r.height)) return;
      x = r.left + r.width / 2;
      y = r.top + r.height / 2;
    }
    const el = document.createElement("div");
    el.className = "reach-pin";
    // the individual translate property, so the pulse's scale
    // animation grows the ring around its own center — the
    // lesson of the wild cursor
    el.style.translate = (x - 11).toFixed(1) + "px " +
      (y - 11).toFixed(1) + "px";
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 900);
  }

  /** The reader's bell: `a` rings for the agent — the pins
   *  queue silently, and this key says when to look. The bridge
   *  stamps the ring so a watcher can tell a fresh one from an
   *  old; ringing again simply re-stamps it. */
  _ask() {
    fetch("/~session/pin", {method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ask: true}),
      keepalive: true}).catch(() => {});
    this._askPulse();
  }

  /** The bell's receipt: one gold ring — the agent's own pen
   *  color — where the reader stands when they ring; the view's
   *  heart when no hand rests anywhere. */
  _askPulse() {
    const h = this._readHand();
    const x = h ? h.x : innerWidth / 2;
    const y = h ? h.y : innerHeight / 2;
    const el = document.createElement("div");
    el.className = "reach-ask";
    // the individual translate property, as the pin's ring: the
    // scale animation must grow the ring around its own center
    el.style.translate = (x - 14).toFixed(1) + "px " +
      (y - 14).toFixed(1) + "px";
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 900);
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
      live: this._live,
      follow: this.follow,
      paneScroll: this._paneScroll(),
      marks: this._markHl ? this._markHl.size : 0,
      reading: this._readReading(),
      hand: this._readHand(),
      pointer: this._pointer && this._pointer.move !== "ripple"
        ? {kind: this._pointer.kind, ref: this._pointerRef()} : null,
      camera: v ? {k: +v.k.toFixed(4), x: Math.round(v.x),
                   y: Math.round(v.y)} : null,
      at: Date.now(),
    };
  }

  _publish() {
    // the idle backstop: five silent minutes end the
    // explanation. The agent's closing word usually comes
    // first; this catches the agent that forgets or dies
    // mid-sentence, so the button never breathes to an
    // empty room forever
    if (this._live && this._lastSteer &&
        Date.now() - this._lastSteer > this._idleMs)
      this._goIdle();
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
    // canvas (its marks stay — they are annotations, not
    // steering), the ghost starts fresh, and the page the
    // reader leaves open is remembered — the explanation may
    // still be walking it
    if (!on) {
      this._decSel = this.ctx.app.state.selection;
      this._ghost = null;
      if (this._pointer) {
        this._pointer = null;
        if (this._dot) {
          this._dot.style.display = "none";
          this._dot.classList.remove("ripple");
        }
      }
    } else if (this._ghost) {
      // rejoin: glide to where the explanation is NOW — where
      // the reader would be had they never left. The ghost is
      // spent doing it; a fresh decoupling starts a fresh ghost
      const g = this._ghost;
      this._ghost = null;
      if (g.focus) this._focus(g.focus.id, g.focus.select);
      else if (g.sel && this.ctx.app.state.model &&
               this.ctx.app.state.model.get(g.sel))
        this.ctx.app.select(g.sel);
      if (g.scroll) this._scroll(g.scroll);
    }
    this._paintButton();
    this._publish();
  }

  /** The follow button: the crown's third door, under the
   *  locus. One icon — a dot held in a ring, the explanation
   *  holding the reader's place. Grey while no explanation
   *  runs; live and rose it breathes while steering; the
   *  reader's own touch stills it, and one tap (or Shift-F)
   *  rejoins mid-flight. The hover card is the app's own,
   *  never the platform's grey tooltip. */
  _buildButton() {
    const b = document.createElement("button");
    b.className = "session-follow";
    b.innerHTML = `<svg width="18" height="18" viewBox="0 0 18 18" ` +
      `aria-hidden="true"><circle cx="9" cy="9" r="2.4" ` +
      `fill="currentColor"/><circle cx="9" cy="9" r="6.3" ` +
      `fill="none" stroke="currentColor" stroke-width="1.3"/></svg>`;
    b.addEventListener("click", (e) => {
      e.stopPropagation();
      if (this._live) this._setFollow(!this.follow);
    });
    this.ctx.els.canvas.appendChild(b);
    this._btn = b;
    this.ctx.app._hintBind(b, () => !this._live
      ? "no explanation running"
      : this.follow
        ? "following the explanation"
        : "decoupled — rejoin where it is now",
      "your touch decouples; this button or Shift-F rejoins");
    this._paintButton();
  }

  _paintButton() {
    if (!this._btn) return;
    this._btn.classList.toggle("live", this._live);
    this._btn.classList.toggle("following", this._live && this.follow);
    this._btn.setAttribute("aria-pressed", String(this.follow));
    this._btn.setAttribute("aria-label", !this._live
      ? "no explanation running"
      : this.follow
        ? "following the agent's explanation — your touch decouples"
        : "decoupled from the explanation — rejoin where it is now");
    // the hover card speaks the state it is in NOW: a click or a
    // Shift-F under the pointer rewords it in place
    if (this.ctx.app._hintRefresh) this.ctx.app._hintRefresh();
  }

  /** The bridge went away: everything folds back to the static
   *  app. No reconnect loop — the next full page load re-probes
   *  (a restarted serve is a new build anyway). */
  _teardown() {
    this.connected = false;
    if (this._es) { this._es.close(); this._es = null; }
    if (this._keyBound) {
      document.removeEventListener("keydown", this._keyBound, true);
      this._keyBound = null;
    }
    if (this._pinBound) {
      document.removeEventListener("keydown", this._pinBound, true);
      this._pinBound = null;
    }
    if (this._askBound) {
      document.removeEventListener("keydown", this._askBound, true);
      this._askBound = null;
    }
    if (this._pulse) { clearInterval(this._pulse); this._pulse = null; }
    if (this._soonTimer) {
      clearTimeout(this._soonTimer); this._soonTimer = null; }
    if (this._ptFrame) {
      cancelAnimationFrame(this._ptFrame); this._ptFrame = null; }
    if (this._dot) { this._dot.remove(); this._dot = null; }
    this._clearMarks();
    if (this._btn) { this._btn.remove(); this._btn = null; }
    delete window.__reachSession;
  }
}
