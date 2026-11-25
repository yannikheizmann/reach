/**
 * stylepacks/minimal — DetailPanel: a plain white sheet showing
 * the selected node — title, summary, rendered content doc,
 * files, and connections as clickable links.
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
    const el = this.el;
    el.classList.add("open");
    el.querySelector(".detail-title").textContent = node.title;
    el.querySelector(".detail-summary").textContent =
      this._abstract(node);
    // the .summary text sits in one collapsible section — the
    // open/closed state persists while browsing from node to node
    if (node.summaryDoc) {
      this._fold.hidden = false;
      this._foldDoc.innerHTML = window.marked.parse(node.summaryDoc);
    } else {
      this._fold.hidden = true;
    }
    // connections split by what they lead to: literature (the
    // _literature bundles and the papers) folds away into its own
    // dropdown, everything else stays open under connections
    const outs = model.incident(node.id).filter(e => e.from === node.id);
    const ins = model.incident(node.id).filter(e => e.to === node.id);
    const lit = [], rest = [];
    for (const [e, dir] of [...outs.map(e => [e, "out"]),
                            ...ins.map(e => [e, "in"])]) {
      const other = model.get(dir === "out" ? e.to : e.from);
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
    if (lit.length)
      html += fold("literature", lit.map(row).join(""));
    this._sections.innerHTML = html;
    this._sections.querySelectorAll(".edge-link").forEach(s =>
      s.addEventListener("click", () => this.ctx.select(s.dataset.id)));
    this._inner.scrollTop = 0;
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
