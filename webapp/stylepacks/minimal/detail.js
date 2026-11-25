/**
 * stylepacks/minimal — DetailPanel: a reading surface with
 * browser-like navigation. A chrome bar at the top carries the
 * back/forward arrows and the open tabs, each with its own
 * history. Clicking a link (or a canvas node) navigates the
 * active tab; right-clicking a link — or middle-clicking it —
 * opens it in a new tab. Papers open as tabs without moving
 * the fixed view; everything else also selects on the canvas.
 */
import { createPdfView } from "./pdfview.js";

const esc = (s) => s.replace(/&/g, "&amp;")
  .replace(/</g, "&lt;").replace(/>/g, "&gt;");

// the folds that stand OPEN on a fresh node: the summary, both
// connection lists, and the paper's pdf reader
const OPEN_BY_DEFAULT = new Set(["summary", "literature", "connections", "pdf"]);

export const DetailPanel = {
  meta: { name: "minimal/sheet", kind: "DetailPanel" },

  mount(el, ctx) {
    this.el = el;
    this.ctx = ctx;
    this.tabs = [];        // [{ hist: [node ids], pos }]
    this.active = -1;      // index into tabs
    this._menuEl = null;
    this._shownId = null;      // the node currently rendered
    // node id -> Map(fold label -> the visitor's last say, open
    // or closed). Labels without a say stand open
    this._foldState = new Map();
    el.innerHTML =
      `<div class="detail-chrome">
         <button class="nav-btn nav-back" title="back">‹</button>
         <button class="nav-btn nav-fwd" title="forward">›</button>
         <div class="tab-strip"></div>
         <button class="detail-close" title="close (Esc)">✕</button>
       </div>
       <div class="detail-inner">
         <h2 class="detail-title"></h2>
         <p class="detail-authors" hidden></p>
         <div class="detail-summary"></div>
         <div class="detail-fold" hidden>
           <button class="detail-fold-head" aria-expanded="false">
             <svg class="detail-fold-chv" width="9" height="9"
               viewBox="0 0 8 8"><path d="M2 1l4 3-4 3" fill="none"
               stroke="currentColor" stroke-width="1.4"/></svg>
             <span>summary</span>
           </button>
           <div class="detail-fold-body"><div class="detail-doc"></div></div>
         </div>
         <div class="detail-sections"></div>
       </div>`;
    el.querySelector(".detail-close")
      .addEventListener("click", () => ctx.select(null));
    this._backBtn = el.querySelector(".nav-back");
    this._fwdBtn = el.querySelector(".nav-fwd");
    this._strip = el.querySelector(".tab-strip");
    this._backBtn.addEventListener("click", () => this._back());
    this._fwdBtn.addEventListener("click", () => this._fwd());
    this._sections = el.querySelector(".detail-sections");
    this._fold = el.querySelector(".detail-fold");
    this._foldDoc = this._fold.querySelector(".detail-doc");
    this._inner = el.querySelector(".detail-inner");
    // one delegated listener drives every fold — the summary one
    // mounted here and any rendered later (literature,
    // connections, the pdf); every fold remembers the visitor's
    // last say per node, so returning to a node restores it
    el.addEventListener("click", (ev) => {
      if (ev.target.closest(".pdf-act")) return;   // wired apart
      const h = ev.target.closest(".detail-fold-head");
      if (!h) return;
      const fold = h.closest(".detail-fold");
      const open = fold.classList.toggle("open");
      h.setAttribute("aria-expanded", String(open));
      // the reader inside a pdf fold renders only while shown
      if (this._foldView && fold.contains(this._foldView.el))
        this._foldView.show(open);
      if (!this._shownId ||
          (!this._sections.contains(fold) && fold !== this._fold)) return;
      const label = h.querySelector("span").textContent;
      let s = this._foldState.get(this._shownId);
      if (!s) { s = new Map(); this._foldState.set(this._shownId, s); }
      s.set(label, open);
    });
    // right-click a link → its context menu; middle-click → new tab
    el.addEventListener("contextmenu", (ev) => {
      const link = ev.target.closest(".edge-link, .conn-block");
      if (!link) return;
      ev.preventDefault();
      this._menu(ev.clientX, ev.clientY, link.dataset.id);
    });
    el.addEventListener("auxclick", (ev) => {
      if (ev.button !== 1) return;
      const link = ev.target.closest(".edge-link, .conn-block");
      if (!link) return;
      ev.preventDefault();
      this._open(link.dataset.id, true);
    });
    // the context menu closes on any click or Escape anywhere
    document.addEventListener("click", (ev) => {
      if (this._menuEl && !this._menuEl.contains(ev.target))
        this._menuClose();
    }, true);
    document.addEventListener("keydown", (ev) => {
      if (this._menuEl && ev.key === "Escape") {
        this._menuClose();
        ev.stopPropagation();
      }
    }, true);
  },

  /** the kernel's entry: a canvas selection navigates the active
   *  tab — a re-show of the node it is already on (back/forward,
   *  tab switch, canvas re-click) only repaints */
  show(node) {
    this.el.classList.add("open");
    this._nav(node.id, false);
    this._render(node);
  },

  hide() { this.el.classList.remove("open"); },

  /* ---------------- tab + history model ---------------- */

  /** record a visit: the active tab navigates (its forward
   *  history dies, like in a browser); newTab pushes a fresh tab */
  _nav(id, newTab) {
    if (newTab || !this.tabs.length) {
      this.tabs.push({ hist: [id], pos: 0 });
      this.active = this.tabs.length - 1;
    } else {
      const tb = this.tabs[this.active];
      if (tb.hist[tb.pos] !== id) {
        tb.hist = tb.hist.slice(0, tb.pos + 1);
        tb.hist.push(id);
        tb.pos = tb.hist.length - 1;
      }
    }
    this._renderTabs();
  },

  _open(id, newTab) {
    const { model } = this.ctx.getState();
    const n = model.get(id);
    if (!n) return;
    const kids = model.children(id);
    const paper = n.kind === "literature" && !(kids && kids.length);
    // tab bookkeeping first: the select below re-shows the node,
    // and that re-show must land on the tab that already holds it
    this._nav(id, newTab);
    if (paper)
      this._render(n);          // papers never move the fixed view
    else
      this.ctx.select(id);      // select re-shows → no double push
  },

  _goto(id) {
    const { model } = this.ctx.getState();
    this._renderTabs();
    const n = model.get(id);
    if (!n) return;
    const kids = model.children(id);
    const paper = n.kind === "literature" && !(kids && kids.length);
    this._renderTabs();
    if (paper)
      this._render(n);
    else
      this.ctx.select(id);      // pan: the canvas follows history
  },

  _back() {
    const tb = this.tabs[this.active];
    if (tb && tb.pos > 0) {
      tb.pos--;
      this._goto(tb.hist[tb.pos]);
    }
  },

  _fwd() {
    const tb = this.tabs[this.active];
    if (tb && tb.pos < tb.hist.length - 1) {
      tb.pos++;
      this._goto(tb.hist[tb.pos]);
    }
  },

  _switchTab(i) {
    if (i === this.active || !this.tabs[i]) return;
    this.active = i;
    const tb = this.tabs[i];
    this._goto(tb.hist[tb.pos]);
  },

  _closeTab(i) {
    if (!this.tabs[i]) return;
    this.tabs.splice(i, 1);
    if (!this.tabs.length) {
      this.active = -1;
      this._renderTabs();        // leave a clean strip behind
      this.ctx.select(null);    // closing the last tab closes the panel
      return;
    }
    if (this.active >= this.tabs.length)
      this.active = this.tabs.length - 1;
    else if (i < this.active)
      this.active--;            // keep the same tab focused
    const tb = this.tabs[this.active];
    this._goto(tb.hist[tb.pos]);
  },

  _renderTabs() {
    const { model } = this.ctx.getState();
    const tb = this.tabs[this.active];
    this._backBtn.disabled = !tb || tb.pos === 0;
    this._fwdBtn.disabled = !tb || tb.pos >= tb.hist.length - 1;
    this._strip.innerHTML = this.tabs.map((t, i) => {
      const n = model.get(t.hist[t.pos]);
      const title = n ? (n.paperTitle || n.title) : "·";
      return `<div class="tab${i === this.active ? " active" : ""}"` +
        ` data-i="${i}"><span class="tab-title">${title}</span>` +
        `<button class="tab-x" data-i="${i}"` +
        ` title="close tab">✕</button></div>`;
    }).join("");
    this._strip.querySelectorAll(".tab").forEach(t =>
      t.addEventListener("click", (ev) => {
        if (ev.target.closest(".tab-x")) return;
        this._switchTab(+t.dataset.i);
      }));
    this._strip.querySelectorAll(".tab-x").forEach(x =>
      x.addEventListener("click", (ev) => {
        ev.stopPropagation();
        this._closeTab(+x.dataset.i);
      }));
  },

  /* ---------------- the context menu ---------------- */

  _menu(x, y, id) {
    this._menuClose();
    const menu = document.createElement("div");
    menu.className = "ctx-menu";
    const item = document.createElement("button");
    item.textContent = "open in new tab";
    item.addEventListener("click", () => {
      this._menuClose();
      this._open(id, true);
    });
    menu.appendChild(item);
    document.body.appendChild(menu);
    const r = menu.getBoundingClientRect();
    menu.style.left =
      Math.max(8, Math.min(x, window.innerWidth - r.width - 8)) + "px";
    menu.style.top =
      Math.max(8, Math.min(y, window.innerHeight - r.height - 8)) + "px";
    this._menuEl = menu;
  },

  _menuClose() {
    if (this._menuEl) { this._menuEl.remove(); this._menuEl = null; }
  },

  /* ---------------- rendering ---------------- */

  _render(node) {
    this._killPdfViews();
    const { model } = this.ctx.getState();
    const kids = model.children(node.id);
    // a literature PAPER (a leaf — bundles have children) opens
    // as its own tab in the panel, not as the selected node
    if (node.kind === "literature" && !(kids && kids.length))
      return this._renderPaper(node);
    this._shownId = node.id;
    const el = this.el;
    el.querySelector(".detail-title").textContent = node.title;
    const abs = el.querySelector(".detail-summary");
    abs.textContent = this._abstract(node);
    abs.hidden = !abs.textContent;
    el.querySelector(".detail-authors").hidden = true;
    // the .summary text sits in one collapsible section — the
    // open/closed state persists while browsing from node to node
    if (node.summaryDoc) {
      this._fold.hidden = false;
      this._foldDoc.innerHTML = window.marked.parse(node.summaryDoc);
    } else {
      this._fold.hidden = true;
    }
    this._sections.innerHTML = this._connections(node, false);
    this._restoreFolds();
    this._bindLinks();
    this._inner.scrollTop = 0;
  },

  /** a paper's tab: the real title from the bib entry, the
   *  authors underneath it, and below that the summary — the
   *  note's text when one exists, else the fetched abstract */
  _renderPaper(node) {
    this._shownId = node.id;
    const el = this.el;
    el.querySelector(".detail-title").textContent =
      node.paperTitle || node.title;
    const au = el.querySelector(".detail-authors");
    const who = [];
    if (node.authors && node.authors.length)
      who.push(node.authors.join(", "));
    const venue = [node.venue, node.year].filter(Boolean).join(", ");
    if (venue) who.push(venue);
    au.textContent = who.join(" — ");
    au.hidden = !who.length;
    const abs = el.querySelector(".detail-summary");
    const paras = (node.abstract || "").split(/\n\s*\n/)
      .map(p => p.trim()).filter(Boolean);
    abs.innerHTML = paras.map(p => `<p>${esc(p)}</p>`).join("");
    abs.hidden = !paras.length;
    this._fold.hidden = true;
    let html = this._pdfFold(node);    // every paper page carries it
    html += this._connections(node, true);
    this._sections.innerHTML = html;
    this._restoreFolds();
    this._bindLinks();
    if (node.pdf)
      this._probePdf(node);            // a claimed source: ask
    else
      this._pdfUnavailable(node);      // none claimed at all
    this._inner.scrollTop = 0;
  },

  /** the pdf dropdown under the abstract: mounted greyed while
   *  the server is asked whether the paper is servable — a real
   *  viewer (and the way out to the browser) only appears on a
   *  200; a 404 greys it out with 'no pdf available', never a
   *  broken viewer */
  _pdfFold(node) {
    return `<div class="detail-fold pdf-wait">` +
      `<button class="detail-fold-head" aria-expanded="false">` +
      `<svg class="detail-fold-chv" width="9" height="9"` +
      ` viewBox="0 0 8 8"><path d="M2 1l4 3-4 3" fill="none"` +
      ` stroke="currentColor" stroke-width="1.4"/></svg>` +
      `<span>pdf</span></button>` +
      `<div class="detail-fold-body"><div class="pdf-slot"></div>` +
      `</div></div>`;
  },

  _probePdf(node) {
    const url = "/pdf/" + encodeURIComponent(node.id);
    fetch(url, { method: "HEAD" })
      .then(r => {
        const fold = this._sections.querySelector(".pdf-wait");
        if (!fold || this._shownId !== node.id) return;
        if (!r.ok)
          return this._pdfUnavailable(node);
        fold.classList.remove("pdf-wait");
        const head = fold.querySelector(".detail-fold-head");
        const acts = document.createElement("span");
        acts.className = "pdf-actions";
        acts.innerHTML =
          `<span class="pdf-act" data-act="browser">browser ↗</span>`;
        head.appendChild(acts);
        acts.querySelector(".pdf-act").addEventListener("click", () =>
          window.open(url, "_blank"));
        // the in-app reader: zoom + text search, no iframe
        const slot = fold.querySelector(".pdf-slot");
        slot.innerHTML = `<div class="pdf-frame"></div>`;
        this._foldView = createPdfView(slot.firstChild);
        this._foldView.load(url);
        // it may still be hidden inside a closed fold — the
        // fold toggle tells it when it is on screen
        this._foldView.show(fold.classList.contains("open"));
      })
      .catch(() => this._pdfUnavailable(node));
  },

  /** grey the dropdown out with its reason — a paper with no
   *  claimed source lands here directly, a failed probe here
   *  after the ask */
  _pdfUnavailable(node) {
    const fold = this._sections.querySelector(".pdf-wait");
    if (!fold || this._shownId !== node.id) return;
    fold.classList.remove("pdf-wait");
    fold.classList.add("pdf-none");
    const note = document.createElement("span");
    note.className = "pdf-none-note";
    note.textContent = "— no pdf available";
    fold.querySelector(".detail-fold-head").appendChild(note);
  },

  /** the previous render's reader is gone with its dom —
   *  tell it to stop observing before it's wiped */
  _killPdfViews() {
    if (this._foldView) { this._foldView.destroy(); this._foldView = null; }
  },

  /** connections html: literature folds away into its own
   *  dropdown directly under the summary, connections run
   *  beneath it — a bundle never appears itself, its papers
   *  are the entries; a paper reached directly (cites) is its
   *  own entry */
  _connections(node, excludeParent) {
    const { model } = this.ctx.getState();
    const outs = model.incident(node.id).filter(e => e.from === node.id);
    const ins = model.incident(node.id).filter(e => e.to === node.id);
    const lit = [], rest = [];
    for (const [e, dir] of [...outs.map(e => [e, "out"]),
                            ...ins.map(e => [e, "in"])]) {
      const oid = dir === "out" ? e.to : e.from;
      // a paper's own bundle is its shelf, not a connection
      if (excludeParent && oid === node.parent) continue;
      const other = model.get(oid);
      (other && other.kind === "literature" ? lit : rest).push([e, dir]);
    }
    const seen = new Set(), entries = [];
    for (const [e, dir] of lit) {
      const oid = dir === "out" ? e.to : e.from;
      const kids = model.children(oid);
      for (const id of (kids && kids.length) ? kids : [oid])
        if (!seen.has(id)) { seen.add(id); entries.push(id); }
    }
    const litRow = (id) => {
      const n = model.get(id);
      return `<div class="edge-row lit-row">` +
        `<span class="lit-dot">•</span>` +
        `<span class="edge-link" data-id="${id}">` +
        `${n ? (n.paperTitle || n.title) : id}</span></div>`;
    };
    const fold = (label, rows) =>
      `<div class="detail-fold"><button class="detail-fold-head"` +
      ` aria-expanded="false"><svg class="detail-fold-chv" width="9"` +
      ` height="9" viewBox="0 0 8 8"><path d="M2 1l4 3-4 3"` +
      ` fill="none" stroke="currentColor" stroke-width="1.4"/></svg>` +
      `<span>${label}</span></button>` +
      `<div class="detail-fold-body"><div>${rows}</div></div></div>`;

    let html = "";
    if (entries.length) {
      // a bundle shows its papers as a graph, not a list; a
      // paper (also kind literature) keeps its cited-papers rows
      const rows = entries.map(litRow).join("");
      html += fold("literature", node.kind === "literature"
        ? (this._litGraph(node) || rows)
        : rows);
    }
    if (rest.length)
      html += fold("connections", this._connViz(rest));
    return html;
  },

  /** a literature bundle's papers as a SUBGRAPH, structured by
   *  cross-citation exactly as the research tree identifies its
   *  roots: papers others cite sit at the core — the "general"
   *  research, most-cited first — their citers ring outward by
   *  citation depth, papers with no recorded citations drift at
   *  the periphery in year order. The whole graph orbits the
   *  research node the bundle belongs to; citations run dashed
   *  (statements, the canvas grammar) and every dot opens its
   *  paper. All widths measured with the real fonts. */
  _litGraph(node) {
    const { model } = this.ctx.getState();
    const papers = model.children(node.id) || [];
    if (!papers.length) return "";
    const inside = new Set(papers);
    const push = (M, k, v) =>
      (M.has(k) ? M.get(k).push(v) : M.set(k, [v]));
    const citers = new Map();      // cited <- its citers
    const citesWhat = new Map();   // citer -> what it cites
    const seenE = new Set();       // incident yields each edge at
    for (const p of papers)        // both endpoints — keep one
      for (const e of model.incident(p)) {
        if (e.type !== "cites" || !inside.has(e.from) ||
            !inside.has(e.to) || e.from === e.to) continue;
        const k = e.from + ">" + e.to;
        if (seenE.has(k)) continue;
        seenE.add(k);
        push(citers, e.to, e.from);
        push(citesWhat, e.from, e.to);
      }
    // real-font measurement for true fits
    const css = getComputedStyle(document.documentElement);
    const mctx = document.createElement("canvas").getContext("2d");
    const ui = css.getPropertyValue("--ui") || "sans-serif";
    mctx.font = `400 10px ${ui}`;
    const yearOf = (p) => {
      const y = model.get(p).year;
      if (y) return +y;
      const m = p.split("/").pop().match(/[12]\d{3}/);
      return m ? +m[0] : 9999;
    };
    // the label: who + when, from the id's author-year shape
    // (the id's own last segment — never the whole path)
    const labelOf = (p) => {
      const m = p.split("/").pop().match(/^(.*?)-([12]\d{3})(?:-|$)/);
      if (m) return `${m[1]} ${m[2]}`;
      return (model.get(p).title || p).split(/\s+/)[0];
    };
    const LW = new Map();          // measured label width per paper
    for (const p of papers)
      LW.set(p, Math.max(26, mctx.measureText(labelOf(p)).width + 4));
    // the forest: cited papers are the roots (most-cited first);
    // a citer hangs off the most general paper it cites
    const roots = papers.filter(p => citers.has(p))
      .sort((a, b) => citers.get(b).length - citers.get(a).length ||
        yearOf(a) - yearOf(b));
    const parentOf = new Map(), kidsOf = new Map();
    for (const p of papers) {
      const ts = (citesWhat.get(p) || []).filter(t => citers.has(t));
      if (!ts.length) continue;
      const par = ts.reduce((a, b) =>
        roots.indexOf(a) <= roots.indexOf(b) ? a : b);
      parentOf.set(p, par);
      push(kidsOf, par, p);
    }
    const depth = new Map(roots.map(r => [r, 0]));
    const q = [...roots];
    while (q.length) { const t = q.shift();
      for (const c of kidsOf.get(t) || [])
        if (!depth.has(c)) { depth.set(c, depth.get(t) + 1); q.push(c); } }
    const loose = papers.filter(p => !depth.has(p))
      .sort((a, b) => yearOf(a) - yearOf(b));
    const maxD = Math.max(-1, ...[...depth.values()]);
    // rings: root ring radius and the radial step; sectors sized
    // by each root's subtree mass at its widest ring, scaled up
    // when the circle cannot hold them
    const GAP = 12, MARG = .07;
    let R0 = 92, DR = 66;
    const secOf = (root) => {          // the widest RING decides:
      const ringW = new Map();         // each ring's label mass at
      const walk = (p, d) => {         // its own radius
        ringW.set(d, (ringW.get(d) || 0) + LW.get(p) + GAP);
        for (const c of kidsOf.get(p) || []) walk(c, d + 1);
      };
      walk(root, 0);
      let s = 0;
      for (const [d, w] of ringW)
        s = Math.max(s, w / (R0 + d * DR));
      return s + MARG;
    };
    let secs = roots.map(secOf);
    const tot = () => secs.reduce((a, b) => a + b, 0);
    if (tot() > 2 * Math.PI - .2) {
      const f = tot() / (2 * Math.PI - .2);
      R0 *= f; DR *= f; secs = roots.map(secOf);
    }
    const ang = new Map(), rad = new Map();
    const place = (p, a0, a1, d) => {
      ang.set(p, (a0 + a1) / 2); rad.set(p, R0 + d * DR);
      const kids = kidsOf.get(p) || [];
      if (!kids.length) return;
      const wts = kids.map(k => { let c = 1; const st = [k];
        while (st.length) { const t = st.pop();
          for (const cc of kidsOf.get(t) || []) { c++; st.push(cc); } }
        return c; });
      const T = wts.reduce((a, b) => a + b, 0);
      let acc = a0;
      kids.forEach((k, i) => { const w = (a1 - a0) * wts[i] / T;
        place(k, acc, acc + w, d + 1); acc += w; });
    };
    let acc = -Math.PI / 2;
    roots.forEach((r, i) => { place(r, acc, acc + secs[i], 0);
      acc += secs[i]; });
    // the periphery: no recorded citations — packed into year-
    // ordered rings (oldest innermost), as many rings as the
    // labels need, so the graph stays compact and legible
    const rL0 = R0 + (maxD + 1.45) * DR + 8;
    let rMax = R0 + Math.max(maxD, 0) * DR;
    if (loose.length) {
      const CAP = 2 * Math.PI - .12;
      const ringsL = [];
      let cur = [], rr = rL0, used = 0;
      for (const p of loose) {
        if (cur.length && used + (LW.get(p) + GAP) / rr > CAP) {
          ringsL.push({ ps: cur, r: rr });
          cur = []; rr += DR; used = 0;
        }
        cur.push(p);
        used += (LW.get(p) + GAP) / rr;
      }
      if (cur.length) ringsL.push({ ps: cur, r: rr });
      for (const ring of ringsL) {
        const ps = ring.ps, rq = ring.r;
        rMax = Math.max(rMax, rq);
        const wsum = ps.reduce((a, p) => a + (LW.get(p) + GAP) / rq, 0);
        const spread = (2 * Math.PI) / wsum;  // even, full circle
        let la = -Math.PI / 2;
        for (const p of ps) {
          const w = (LW.get(p) + GAP) / rq * spread;
          ang.set(p, la + w / 2); rad.set(p, rq); la += w;
        }
      }
    }
    const pol = (a, r) => [r * Math.sin(a), -r * Math.cos(a)];
    const pos = (p) => pol(ang.get(p), rad.get(p));
    // citation strands: dashed, sagging toward the core
    const strands = [];
    for (const [cited, cs] of citers)
      for (const c of cs) {
        const [x0, y0] = pos(c), [x1, y1] = pos(cited);
        strands.push(`<path class="lit-cite" data-a="${esc(c)}"` +
          ` data-b="${esc(cited)}"` +
          ` d="M${x0.toFixed(1)},${y0.toFixed(1)}` +
          `Q${(x0 + x1) / 2 * .6},${(y0 + y1) / 2 * .6}` +
          ` ${x1.toFixed(1)},${y1.toFixed(1)}"/>`);
      }
    const dots = papers.map(p => {
      const [x, y] = pos(p), n = model.get(p), a = ang.get(p);
      // the label rides the ring tangent, turning with the
      // circle like the canvas ring does: its extent is purely
      // tangential (the packing budgets exactly that), its
      // radial sliver sits just outside the dot — so it can
      // never reach the core, its own dot, or the next ring.
      // The bottom half reads upright (flipped tangent), its
      // glyphs riding just inside the offset instead.
      const bottom = Math.cos(a) < 0;
      const deg = ((bottom ? a - Math.PI : a) * 180 / Math.PI)
        .toFixed(1);
      const off = bottom ? 26 : 19;
      const ox = Math.sin(a) * off, oy = -Math.cos(a) * off;
      return `<g class="lit-g edge-link" data-id="${esc(p)}"` +
        ` transform="translate(${x.toFixed(1)},${y.toFixed(1)})">` +
        `<title>${esc(n.paperTitle || n.title)}</title>` +
        `<circle r="5"/><text` +
        ` transform="translate(${ox.toFixed(1)},${oy.toFixed(1)})` +
        ` rotate(${deg})" text-anchor="middle">` +
        `${esc(labelOf(p))}</text></g>`;
    }).join("");
    // the core: the research node this bundle belongs to
    let core = "";
    const owner = model.parent(node.id);
    if (owner && model.get(owner)) {
      mctx.font = `600 12px ${ui}`;
      let t = model.get(owner).title;
      const maxW = 2 * R0 - 56;
      while (mctx.measureText(t + "…") > maxW && t.length > 1)
        t = t.slice(0, -1);
      core = `<text class="lit-core edge-link" data-id="${esc(owner)}"` +
        ` text-anchor="middle" y="4">${esc(t + (mctx.measureText(t) > maxW ? "…" : ""))}</text>`;
    }
    const E = Math.ceil(rMax + 34);
    return `<svg class="lit-graph" viewBox="${-E} ${-E} ${2 * E} ${2 * E}">` +
      `${strands.join("")}${dots}${core}</svg>`;
  },

  /** the connections overview: a dot for the node we are on in
   *  the MIDDLE — what it leads to on the right, what leads to
   *  it (parents, other nodes' edges pointing here) on the
   *  left — a sigmoid strand (the graph's own style) running
   *  to each connection's node: a rounded rectangle in the
   *  fill that node wears on the main graph, near edges aligned
   *  to face the dot. Every width is MEASURED with the real
   *  label font, so nothing ever overflows: a name wraps to a
   *  second line, and only when two lines still can't hold it
   *  does it cut off with an ellipsis; nodes stay inside the
   *  page on both sides, text stays inside its node. The
   *  viewBox is pinned at 620 so the type never shrinks. The
   *  whole node is one button — hover it, click it, anywhere
   *  on it; hover darkens the node's own color, nothing else */
  _connViz(rest) {
    const { model, famTint } = this.ctx.getState();
    const PADX = 12, GAP = 12;      // side air, row gap
    const RH1 = 30, RH2 = 44, PITCH = 16;   // node heights, line pitch
    const W = 620, SIDE = 48, EDGE = 16;     // viewBox, strand run, margin
    const ROOM = W / 2 - SIDE - EDGE;       // a side's whole row budget
    const LINEW = ROOM - 2 * PADX;         // ... minus the node's air
    // measure with the real fonts, so the fits are true
    const css = getComputedStyle(document.documentElement);
    const mctx = document.createElement("canvas").getContext("2d");
    const fontOf = (v, size) =>
      `400 ${size}px ${css.getPropertyValue(v) || "Georgia, serif"}`;
    const tw = (s) => (mctx.font = fontOf("--fat", 13),
      mctx.measureText(s).width);
    const twNote = (s) => (mctx.font = fontOf("--ui", 9.5),
      mctx.measureText(s).width);
    // wrap to one line, or two balanced lines; only when two
    // lines can't hold it, cut off with an ellipsis
    const greedyPx = (words, maxw) => {
      const out = [];
      let cur = "";
      for (const w of words) {
        const t = cur ? cur + " " + w : w;
        if (cur && tw(t) > maxw) { out.push(cur); cur = w; }
        else cur = t;
      }
      if (cur) out.push(cur);
      return out;
    };
    const wrap2 = (s) => {
      if (tw(s) <= LINEW) return [s];
      const words = s.split(/\s+/);
      let lo = tw(s) / 2, hi = LINEW;
      while (lo < hi) {
        const mid = (lo + hi) / 2;
        if (greedyPx(words, mid).length <= 2) hi = mid;
        else lo = mid + .5;
      }
      const two = greedyPx(words, lo);
      if (two.length <= 2) return two;
      // too long for two lines: fill the first, cut the second
      const l1 = greedyPx(words, LINEW)[0];
      let rest = s.slice(l1.length).trim();
      while (tw(rest + "…") > LINEW && rest.length > 1)
        rest = rest.slice(0, -1);
      return [l1, rest + "…"];
    };
    // the hover twin: the node's own pastel, DARKENED — same
    // hue, same saturation, less light. Nothing else changes
    // on hover: no outline, the name keeps its ink
    const darker = (hex) => {
      const [r, g, b] = [1, 3, 5].map(i =>
        parseInt(hex.slice(i, i + 2), 16) / 255);
      const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
      let h = 0, s = 0, l = (mx + mn) / 2;
      if (d) {
        s = d / (1 - Math.abs(2 * l - 1));
        h = mx === r ? (g - b) / d + (g < b ? 6 : 0)
          : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
        h /= 6;
      }
      l = Math.max(.5, l - .18);
      const a = s * Math.min(l, 1 - l);
      const ch = (nn) => {
        const k = (nn + h * 12) % 12;
        return Math.round(255 * (l - a
          * Math.max(-1, Math.min(k - 3, 9 - k, 1))));
      };
      return "#" + [ch(0), ch(8), ch(4)]
        .map(v => v.toString(16).padStart(2, "0")).join("");
    };
    // nodes that ride no family ramp (papers and other chips)
    // carry their kind color on the graph — take it from there
    const kindColor = this.ctx.app.registry.resolve("Theme")
      .tokens().kindColor;
    // what we lead to goes right; what leads to us goes left
    const mk = ([e, dir]) => {
      const oid = dir === "out" ? e.to : e.from;
      const o = model.get(oid);
      const full = (o && o.title) || oid;
      const lines = wrap2(full);
      // an edge note rides inline only when the name took one
      // line by itself and the note truly fits beside it
      const note = e.note || "";
      const room = LINEW - tw(full) - 6;
      const inline = lines.length === 1 && note &&
        twNote(note) <= room;
      return { id: oid, dir, full, lines,
        note: inline ? note : "" };
    };
    const right = rest.filter(([, d]) => d === "out").map(mk);
    const left = rest.filter(([, d]) => d === "in").map(mk);
    const wOf = (r) => Math.max(...r.lines.map(tw)) +
      (r.note ? twNote(r.note) + 6 : 0) + 2 * PADX;
    const hOf = (r) => r.lines.length === 1 ? RH1 : RH2;
    const cx = W / 2;
    const stackH = (items) => items.reduce((s, r) => s + hOf(r), 0) +
      Math.max(0, items.length - 1) * GAP;
    const H = Math.max(stackH(left), stackH(right)) + 24;
    const cy = H / 2;
    // each side stacks its rows, centered on the dot's height
    const stack = (items) => {
      let y = cy - stackH(items) / 2;
      return items.map(r => { const ry = y + hOf(r) / 2;
        y += hOf(r) + GAP; return ry; });
    };
    const rysL = stack(left), rysR = stack(right);
    let inner = `<circle class="conn-root" cx="${cx}" cy="${cy}" r="4"/>`;
    // side "r": rows sit right of the dot and face left;
    // side "l": rows sit left of it and face right
    const emit = (r, ry, side) => {
      const w = wOf(r);
      const x = side === "r" ? cx + SIDE : cx - SIDE - w;
      const mx = side === "r" ? (cx + x) / 2 : (cx + x + w) / 2;
      const fam = famTint && famTint.get(r.id);
      const isRoot = model.rootId() === r.id;
      const kc = !fam && !isRoot &&
        kindColor((model.get(r.id) || {}).kind);
      // the hub's color is a faint ink wash — its darker self is
      // the same wash, stronger
      const hi = fam ? darker(fam.fill)
        : isRoot
          ? "color-mix(in srgb, var(--fg) 16%, transparent)"
          : darker(kc.fill);
      const frameStyle = fam
        ? `--frame:${fam.fill}`
        : isRoot
          ? `--frame:color-mix(in srgb, var(--fg) 6%, transparent)`
          : `--frame:color-mix(in srgb, ${kc.fill} 15%, transparent)`;
      const strand = side === "r"
        ? `M ${cx + 6},${cy} C ${mx},${cy} ${mx},${ry} ${x - 6},${ry}`
        : `M ${cx - 6},${cy} C ${mx},${cy} ${mx},${ry} ${x + w + 6},${ry}`;
      let g = `<path class="conn-strand" d="${strand}"/>`;
      g += `<rect class="conn-frame"` +
        ` x="${x}" y="${ry - hOf(r) / 2}" width="${w}"` +
        ` height="${hOf(r)}" rx="5" style="${frameStyle}"/>`;
      // every line centers in the node, both ways
      const dy = r.lines.length === 1 ? [0] : [-PITCH / 2, PITCH / 2];
      r.lines.forEach((line, j) => {
        g += `<text class="edge-link" data-id="${r.id}"` +
          ` x="${x + w / 2}" y="${ry + dy[j]}"` +
          ` text-anchor="middle" dominant-baseline="central">` +
          esc(line) +
          (j === 0 && r.note
            ? `<tspan class="conn-note" dx="6">${esc(r.note)}</tspan>`
            : "") +
          `</text>`;
      });
      inner += `<g class="conn-block" data-id="${r.id}"` +
        ` style="--hi:${hi}">` +
        `<title>${esc(r.full)}${r.note ? " " + esc(r.note) : ""}</title>` +
        `${g}</g>`;
    };
    left.forEach((r, i) => emit(r, rysL[i], "l"));
    right.forEach((r, i) => emit(r, rysR[i], "r"));
    return `<svg class="conn-viz" viewBox="0 0 ${W} ${H}">${inner}</svg>`;
  },

  /** re-open the folds this node's view was left with — the
   *  dropdowns survive navigation instead of collapsing */
  _restoreFolds() {
    const s = this._foldState.get(this._shownId);
    // every fold of the shown node: the visitor's last say when
    // there is one, else the default — they all stand open
    const folds = [...this._sections.querySelectorAll(".detail-fold")];
    if (this._fold && !this._fold.hidden) folds.push(this._fold);
    folds.forEach(f => {
      const label = f.querySelector(".detail-fold-head span").textContent;
      const open = s && s.has(label) ? s.get(label)
        : OPEN_BY_DEFAULT.has(label);
      f.classList.toggle("open", open);
      f.querySelector(".detail-fold-head")
        .setAttribute("aria-expanded", String(open));
    });
  },

  /** links route by what they lead to: a paper opens the next
   *  tab right here in the panel; anything else also selects */
  _bindLinks() {
    this._sections.querySelectorAll(".edge-link").forEach(s => {
      // a connection node is one button already — its text
      // doesn't need a binding of its own
      if (s.closest(".conn-viz")) return;
      s.addEventListener("click", () => this._open(s.dataset.id, false));
    });
    // the whole connection node navigates: rect, name, strand
    this._sections.querySelectorAll(".conn-block").forEach(b =>
      b.addEventListener("click", () => this._open(b.dataset.id, false)));
  },

  /** the node's abstract: the opening text of its .meta body —
   *  the leading heading (it duplicates the title) and anything
   *  from the first section heading on are stripped away */
  _abstract(node) {
    const body = (node.docText || "")
      .replace(/^#[^\n]*\n+/, "");
    const cut = body.search(/^#{2,}/m);
    return (cut > 0 ? body.slice(0, cut) : body).trim();
  },
};
