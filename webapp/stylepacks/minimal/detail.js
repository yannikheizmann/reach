/**
 * stylepacks/minimal — DetailPanel: a reading surface showing a
 * node — title, abstract, rendered content doc, and connections
 * as clickable links. A literature PAPER opens as its own tab
 * inside the panel: the real title from the bib entry, the
 * abstract, the authors — the fixed view stays where it is.
 */
export const DetailPanel = {
  meta: { name: "minimal/sheet", kind: "DetailPanel" },

  mount(el, ctx) {
    this.el = el;
    this.ctx = ctx;
    el.innerHTML =
      `<div class="detail-inner">
         <button class="detail-close" title="close (Esc)">✕</button>
         <h2 class="detail-title"></h2>
         <p class="detail-summary"></p>
         <p class="detail-authors" hidden></p>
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
    this._sections = el.querySelector(".detail-sections");
    this._fold = el.querySelector(".detail-fold");
    this._foldDoc = this._fold.querySelector(".detail-doc");
    this._inner = el.querySelector(".detail-inner");
    // one delegated listener drives every fold — the summary one
    // mounted here and any rendered later (literature)
    el.addEventListener("click", (ev) => {
      const h = ev.target.closest(".detail-fold-head");
      if (!h) return;
      const open = h.closest(".detail-fold").classList.toggle("open");
      h.setAttribute("aria-expanded", String(open));
    });
  },

  show(node) {
    const { model } = this.ctx.getState();
    const kids = model.children(node.id);
    // a literature PAPER (a leaf — bundles have children) opens
    // as its own tab in the panel, not as the selected node
    if (node.kind === "literature" && !(kids && kids.length))
      return this._showPaper(node);
    const el = this.el;
    el.classList.add("open");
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
    this._bindLinks();
    this._inner.scrollTop = 0;
  },

  /** a paper's tab: the real title from the bib entry, the
   *  abstract underneath it, the authors and venue below — and
   *  never the note's prose. Back returns to the selection. */
  _showPaper(node) {
    const { model, selection } = this.ctx.getState();
    const el = this.el;
    el.classList.add("open");
    el.querySelector(".detail-title").textContent =
      node.paperTitle || node.title;
    const abs = el.querySelector(".detail-summary");
    abs.textContent = node.abstract || "";
    abs.hidden = !abs.textContent;
    const au = el.querySelector(".detail-authors");
    const who = [];
    if (node.authors && node.authors.length)
      who.push(node.authors.join(", "));
    const venue = [node.venue, node.year].filter(Boolean).join(", ");
    if (venue) who.push(venue);
    au.textContent = who.join(" — ");
    au.hidden = !who.length;
    this._fold.hidden = true;
    let html = "";
    if (selection && selection !== node.id) {
      const sel = model.get(selection);
      html += `<div class="detail-back" data-id="${selection}">` +
        `← back to ${sel ? sel.title : selection}</div>`;
    }
    html += this._connections(node, true);
    this._sections.innerHTML = html;
    const back = this._sections.querySelector(".detail-back");
    if (back)
      back.addEventListener("click", () =>
        this.show(this.ctx.getState().model.get(back.dataset.id)));
    this._bindLinks();
    this._inner.scrollTop = 0;
  },

  /** connections html: everything else stays open under
   *  connections; literature folds away into its own dropdown
   *  that opens the LIST of literature — a bundle never appears
   *  itself, its papers are the entries; a paper reached
   *  directly (cites) is its own entry */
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
    const row = ([e, dir]) => {
      const oid = dir === "out" ? e.to : e.from;
      const other = model.get(oid);
      return `<div class="edge-row">${dir === "out" ? "→" : "←"} ` +
        `<span class="edge-link" data-id="${oid}">` +
        `${other ? other.title : oid}</span>` +
        (e.note ? `<span class="edge-note">${e.note}</span>` : "") +
        `</div>`;
    };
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
    if (rest.length)
      html += `<h3>connections</h3><div class="edge-list">` +
        rest.map(row).join("") + `</div>`;
    if (entries.length)
      html += fold("literature", entries.map(litRow).join(""));
    return html;
  },

  /** links route by what they lead to: a paper opens the next
   *  tab right here in the panel; anything else is selected —
   *  the fixed view pans to it */
  _bindLinks() {
    const { model } = this.ctx.getState();
    this._sections.querySelectorAll(".edge-link").forEach(s =>
      s.addEventListener("click", () => {
        const id = s.dataset.id;
        const n = model.get(id);
        const kids = model.children(id);
        if (n && n.kind === "literature" && !(kids && kids.length))
          this._showPaper(n);
        else
          this.ctx.select(id);
      }));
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

  hide() { this.el.classList.remove("open"); },
};
