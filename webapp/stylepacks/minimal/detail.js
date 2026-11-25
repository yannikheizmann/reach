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

export const DetailPanel = {
  meta: { name: "minimal/sheet", kind: "DetailPanel" },

  mount(el, ctx) {
    this.el = el;
    this.ctx = ctx;
    this.tabs = [];        // [{ hist: [node ids], pos }]
    this.active = -1;      // index into tabs
    this._menuEl = null;
    this._shownId = null;      // the node currently rendered
    this._openFolds = new Map();  // node id -> Set(open fold labels)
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
    // mounted here and any rendered later (literature); rendered
    // folds remember their open state per node, so returning to
    // a node restores them as they were left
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
      if (!this._shownId || !this._sections.contains(fold)) return;
      const label = h.querySelector("span").textContent;
      let s = this._openFolds.get(this._shownId);
      if (!s) { s = new Set(); this._openFolds.set(this._shownId, s); }
      open ? s.add(label) : s.delete(label);
    });
    // right-click a link → its context menu; middle-click → new tab
    el.addEventListener("contextmenu", (ev) => {
      const link = ev.target.closest(".edge-link");
      if (!link) return;
      ev.preventDefault();
      this._menu(ev.clientX, ev.clientY, link.dataset.id);
    });
    el.addEventListener("auxclick", (ev) => {
      if (ev.button !== 1) return;
      const link = ev.target.closest(".edge-link");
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
    if (entries.length)
      html += fold("literature", entries.map(litRow).join(""));
    if (rest.length)
      html += fold("connections", this._connViz(rest));
    return html;
  },

  /** the connections overview as a top-down tree: a dot for
   *  the node we are on, a sigmoid connector (the graph's own
   *  strand style) running to each connection's node — a frame
   *  flush at the top, washed in the fill that node wears on
   *  the main graph, its wrapped name in centered vertical
   *  columns; names collapse to ONE cut line only when there
   *  are too many connections to sit next to each other */
  _connViz(rest) {
    const { model, famTint } = this.ctx.getState();
    const LH = 17, ADV = 7, PAD = 6;  // column pitch, per-char
    // descent, frame air
    const MAX = 30, NMAX = 40, MIN_GAP = 12;
    const cut = (s, n) => s.length > n ? s.slice(0, n - 1) + "…" : s;
    const wrap = (s, max) => {
      const out = [];
      let cur = "";
      for (const w of s.split(/\s+/)) {
        if (cur && (cur + " " + w).length > max) { out.push(cur); cur = w; }
        else cur = cur ? cur + " " + w : w;
      }
      if (cur) out.push(cur);
      return out;
    };
    // balanced wrap: decide the line count first — never more
    // than three — then find the narrowest width that fits it
    const linesFor = (s) => {
      const target = Math.min(3, Math.max(1, Math.ceil(s.length / 22)));
      if (target === 1) return [s];
      let lo = 12, hi = s.length;
      while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (wrap(s, mid).length <= target) hi = mid;
        else lo = mid + 1;
      }
      return wrap(s, lo);
    };
    const base = rest.map(([e, dir]) => {
      const oid = dir === "out" ? e.to : e.from;
      const o = model.get(oid);
      return { id: oid, full: (o && o.title) || oid,
        note: cut(e.note || "", NMAX) };
    });
    // wrapped by default; collapse to one cut line only when
    // the wrapped frames could not sit next to each other in
    // the column (80% of the 620 viewBox, frames with air)
    const tryWrap = base.map(r => ({ ...r, lines: linesFor(r.full) }));
    const need = tryWrap.reduce((s, r) =>
      s + r.lines.length * LH + 2 * PAD, 0) + (base.length - 1) * MIN_GAP;
    const oneLine = need > .8 * 620;
    const info = oneLine
      ? base.map(r => ({ ...r, lines: [cut(r.full, MAX)] }))
      : tryWrap;
    const n = info.length;
    const frameW = (r) => r.lines.length * LH + 2 * PAD;
    const content = info.reduce((s, r) => s + frameW(r), 0);
    // the frames — the unit of the spread — fill 80% of the
    // column; the viewBox widens first whenever they need more
    const W = Math.max(620, Math.ceil(content / 0.8) + 40);
    const gap = n > 1
      ? Math.max(0, (0.8 * W - content) / (n - 1)) : 0;
    const cx = W / 2, cy = 12, top = 120; // the names hang well
    // below the dot
    const colLen = (r, j) =>
      (j === r.lines.length - 1 && r.note
        ? r.lines[j].length * ADV + r.note.length * 5.4 + 6
        : r.lines[j].length * ADV);
    const maxLen = Math.max(...info.flatMap(r =>
      r.lines.map((_, j) => colLen(r, j))));
    const H = top + maxLen + 34;
    const midy = (cy + 6 + top - 24) / 2;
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
    let x = n === 1 ? (W - frameW(info[0])) / 2 : 0.1 * W;
    let inner = `<circle class="conn-root" cx="${cx}" cy="${cy}" r="4"/>`;
    for (const r of info) {
      const k = r.lines.length, fw = frameW(r);
      const blockCx = x + fw / 2;
      let g = `<path class="conn-strand"` +
        ` d="M ${cx},${cy + 6}` +
        ` C ${cx},${midy} ${blockCx},${midy} ${blockCx},${top - 24}"/>`;
      // each block wears its node: the same family fill it
      // carries on the main graph, drawn around it — fill only,
      // no border. The hub is a bare stack (a faint ink wash);
      // nodes off the family ramp (papers, chips) wear their
      // kind color as a light wash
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
      const lens = r.lines.map((_, j) => colLen(r, j));
      const bmax = Math.max(...lens);
      g += `<rect class="conn-frame"` +
        ` x="${x}" y="${top - 10}" width="${fw}"` +
        ` height="${bmax + 20}" rx="5" style="${frameStyle}"/>`;
      // every column centers on its cell both ways: on the
      // frame's middle vertically, on the cell's middle
      // horizontally — the anchor does the centering with real
      // font metrics, no offsets to guess
      const midY = top - 10 + (bmax + 20) / 2;
      r.lines.forEach((line, j) => {
        const ax = blockCx - k * LH / 2 + j * LH + LH / 2;
        g += `<text class="edge-link" data-id="${r.id}"` +
          ` x="${ax}" y="${midY}"` +
          ` text-anchor="middle" dominant-baseline="central"` +
          ` transform="rotate(270 ${ax} ${midY})">` +
          `<title>${esc(r.full)}${r.note ? " " + esc(r.note) : ""}</title>` +
          esc(line) +
          (j === k - 1 && r.note
            ? `<tspan class="conn-note" dx="4">${esc(r.note)}</tspan>`
            : "") +
          `</text>`;
      });
      inner += `<g class="conn-block" style="--hi:${hi}">${g}</g>`;
      x += fw + gap;
    }
    return `<svg class="conn-viz" viewBox="0 0 ${W} ${H}">${inner}</svg>`;
  },

  /** re-open the folds this node's view was left with — the
   *  dropdowns survive navigation instead of collapsing */
  _restoreFolds() {
    const s = this._openFolds.get(this._shownId);
    if (!s) return;
    this._sections.querySelectorAll(".detail-fold").forEach(f => {
      if (!s.has(f.querySelector(".detail-fold-head span").textContent))
        return;
      f.classList.add("open");
      f.querySelector(".detail-fold-head")
        .setAttribute("aria-expanded", "true");
    });
  },

  /** links route by what they lead to: a paper opens the next
   *  tab right here in the panel; anything else also selects */
  _bindLinks() {
    this._sections.querySelectorAll(".edge-link").forEach(s =>
      s.addEventListener("click", () => this._open(s.dataset.id, false)));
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
