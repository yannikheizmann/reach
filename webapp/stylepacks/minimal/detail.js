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
         <div class="detail-sections"></div>
       </div>`;
    el.querySelector(".detail-close")
      .addEventListener("click", () => ctx.select(null));
    this._sections = el.querySelector(".detail-sections");
  },

  show(node) {
    const { model } = this.ctx.getState();
    const el = this.el;
    el.classList.add("open");
    el.querySelector(".detail-title").textContent = node.title;
    el.querySelector(".detail-summary").textContent =
      node.summary || "";
    let html = "";
    if (node.goalDoc) {
      html += `<h3>goal — frozen formulation</h3>` +
        `<div class="detail-doc">${window.marked.parse(node.goalDoc)}</div>`;
    }
    if (node.contextDoc) {
      html += `<h3>context — what is known going in</h3>` +
        `<div class="detail-doc">${window.marked.parse(node.contextDoc)}</div>`;
    }
    if (node.docText) {
      html += `<h3>result statement${node.doc ? " — .meta" : ""}</h3>` +
        `<div class="detail-doc">${window.marked.parse(node.docText)}</div>`;
    }
    if (node.logDoc) {
      html += `<h3>log — tests, results, adjudication</h3>` +
        `<div class="detail-doc">${window.marked.parse(node.logDoc)}</div>`;
    }
    if (node.summaryDoc) {
      if (node.kind === "experiment") {
        html += `<h3>summary — results & interpretation</h3>` +
          `<div class="detail-doc">${window.marked.parse(node.summaryDoc)}</div>`;
      } else {
        html += `<h3>field overview — .summary</h3>` +
          `<div class="detail-doc">${window.marked.parse(node.summaryDoc)}</div>`;
      }
    }
    const outs = model.incident(node.id).filter(e => e.from === node.id);
    const ins = model.incident(node.id).filter(e => e.to === node.id);
    if (outs.length || ins.length) {
      const link = (e, dir) => {
        const other = model.get(dir === "out" ? e.to : e.from);
        return `<span class="edge-link" data-id="${dir === "out" ? e.to : e.from}">${other ? other.title : (dir === "out" ? e.to : e.from)}</span>` +
          `<span class="edge-type">${e.type}</span>`;
      };
      html += `<h3>connections</h3><div class="edge-list">` +
        outs.map(e => `<div class="edge-row">→ ${link(e, "out")}` +
          `${e.note ? `<span class="edge-note">${e.note}</span>` : ""}</div>`).join("") +
        ins.map(e => `<div class="edge-row">← ${link(e, "in")}` +
          `${e.note ? `<span class="edge-note">${e.note}</span>` : ""}</div>`).join("") +
        `</div>`;
    }
    if (node.files && node.files.length) {
      html += `<h3>files (${node.files.length})</h3><div class="file-list">` +
        node.files.map(f => `<span class="file-chip">${f}</span>`)
          .join("") + `</div>`;
    }
    this._sections.innerHTML = html;
    this._sections.querySelectorAll(".edge-link").forEach(s =>
      s.addEventListener("click", () => this.ctx.select(s.dataset.id)));
    this._sections.scrollTop = 0;
  },

  hide() { this.el.classList.remove("open"); },
};
