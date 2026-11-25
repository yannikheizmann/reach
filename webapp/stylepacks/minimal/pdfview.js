/**
 * stylepacks/minimal — PdfView: the in-app paper reader. The
 * pdf renders page by page to canvases (PDF.js), the bar carries
 * zoom in/out and a text search that highlights every
 * occurrence and walks hit to hit. Documents are shared per
 * url, so re-opening a paper is instant.
 */
export function createPdfView(el) {
  const lib = window.pdfjsLib;
  lib.GlobalWorkerOptions.workerSrc = "/vendor/pdf.worker.min.js";

  el.classList.add("pdfview");
  el.innerHTML =
    `<div class="pdfview-bar">` +
    `<div class="pdfview-zoom">` +
    `<button class="pdf-btn pz-out" title="zoom out">−</button>` +
    `<span class="pz-val">100%</span>` +
    `<button class="pdf-btn pz-in" title="zoom in">+</button>` +
    `</div>` +
    `<div class="pdfview-find">` +
    `<input class="pf-q" placeholder="search in paper"` +
    ` spellcheck="false" />` +
    `<button class="pdf-btn pf-prev" title="previous match">‹</button>` +
    `<span class="pf-count"></span>` +
    `<button class="pdf-btn pf-next" title="next match">›</button>` +
    `</div>` +
    `</div>` +
    `<div class="pdfview-pages"></div>`;

  const cont = el.querySelector(".pdfview-pages");
  const val = el.querySelector(".pz-val");
  const count = el.querySelector(".pf-count");
  const input = el.querySelector(".pf-q");

  let doc = null, url = null, token = 0;
  let scale = 1;
  let pages = [];          // { i, div, canvas, hl, dirty }
  let textIndex = null;    // per page: { text, items, baseH }
  let matches = [], mi = -1;
  let io = null;

  // ---- documents are shared per url: re-opening a paper is
  // instant and the worker does the parsing once
  const docs = createPdfView._docs || (createPdfView._docs = new Map());
  const getDoc = (u) => {
    if (!docs.has(u)) docs.set(u, lib.getDocument(u).promise);
    return docs.get(u);
  };

  async function load(u) {
    const t = ++token;
    url = u;
    cont.innerHTML = "";
    pages = []; textIndex = null; matches = []; mi = -1;
    count.textContent = ""; input.value = "";
    doc = await getDoc(u);
    if (t !== token) return;
    for (let i = 1; i <= doc.numPages; i++) {
      const page = await doc.getPage(i);
      if (t !== token) return;
      const vp = page.getViewport({ scale: 1 });
      const div = document.createElement("div");
      div.className = "pdfview-pg";
      div.dataset.i = i;
      div.innerHTML = `<canvas></canvas><div class="pdfview-hl"></div>`;
      div.style.width = vp.width * scale + "px";
      div.style.height = vp.height * scale + "px";
      cont.appendChild(div);
      pages.push({ i, div, canvas: div.querySelector("canvas"),
                   hl: div.querySelector(".pdfview-hl"),
                   baseW: vp.width, baseH: vp.height, dirty: true });
    }
    if (io) io.disconnect();
    io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) renderPage(+e.target.dataset.i);
    }), { root: cont, rootMargin: "600px" });
    pages.forEach(p => io.observe(p.div));
    renderVisible();
  }

  function renderPage(i) {
    const p = pages[i - 1];
    if (!p || !p.dirty) return;
    p.dirty = false;
    const t = token;
    doc.getPage(i).then(page => {
      if (t !== token) return;     // a new load superseded
      const vp = page.getViewport({ scale });
      const dpr = window.devicePixelRatio || 1;
      p.canvas.width = vp.width * dpr;
      p.canvas.height = vp.height * dpr;
      p.canvas.style.width = vp.width + "px";
      p.canvas.style.height = vp.height + "px";
      const ctx = p.canvas.getContext("2d");
      ctx.scale(dpr, dpr);
      page.render({ canvasContext: ctx, viewport: vp }).promise
        .then(() => drawHl(i))
        .catch(() => {});
    }).catch(() => {});
  }

  function renderVisible() {
    const cr = cont.getBoundingClientRect();
    pages.forEach(p => {
      const r = p.div.getBoundingClientRect();
      if (r.bottom > cr.top - 600 && r.top < cr.bottom + 600)
        renderPage(p.i);
    });
  }

  // ---- zoom ----------------------------------------------------
  function setScale(s) {
    s = Math.max(0.4, Math.min(4, s));
    const frac = cont.scrollHeight > 0
      ? cont.scrollTop / cont.scrollHeight : 0;
    scale = s;
    val.textContent = Math.round(s * 100) + "%";
    pages.forEach(p => {
      p.dirty = true;
      p.div.style.width = p.baseW * scale + "px";
      p.div.style.height = p.baseH * scale + "px";
      p.canvas.width = 0;         // cleared until re-rendered
      p.hl.innerHTML = "";
    });
    renderVisible();
    cont.scrollTop = frac * cont.scrollHeight;
    drawAllHl();
  }
  el.querySelector(".pz-out").addEventListener("click", () =>
    setScale(scale / 1.25));
  el.querySelector(".pz-in").addEventListener("click", () =>
    setScale(scale * 1.25));

  // ---- search -------------------------------------------------
  async function ensureIndex() {
    if (textIndex) return;
    textIndex = [];
    for (const p of pages) {
      const page = await doc.getPage(p.i);
      const tc = await page.getTextContent();
      let text = "", items = [];
      for (const it of tc.items) {
        if (!it.str) continue;
        items.push({ str: it.str, start: text.length,
                     x: it.transform[4], y: it.transform[5],
                     w: it.width, h: it.height });
        text += it.str + " ";
      }
      textIndex.push({ text, items });
    }
  }

  // approximate rects for a match: per-char advance is taken to
  // be the item width spread over its characters — precise
  // enough to sit on the found words
  function rectsFor(pi, start, end) {
    const pg = textIndex[pi], out = [];
    for (const it of pg.items) {
      const s = Math.max(start, it.start);
      const e = Math.min(end, it.start + it.str.length);
      if (e <= s) continue;
      const cw = it.w / it.str.length;
      const dx = cw * (s - it.start);
      out.push({ x: (it.x + dx) * scale,
                 y: (pages[pi].baseH - it.y - it.h) * scale,
                 w: cw * (e - s) * scale, h: it.h * scale });
    }
    return out;
  }

  // baseH per page lives on the page records; textIndex aligns
  // with pages by index
  function drawHl(pi) {
    const p = pages[pi];
    if (!p) return;
    const mine = matches.map((m, k) => [m, k])
      .filter(([m]) => m.page === pi);
    p.hl.innerHTML = mine.map(([m, k]) => rectsFor(pi, m.start, m.end)
      .map(r => `<span${k === mi ? ' class="cur"' : ""}` +
        ` style="left:${r.x}px;top:${r.y}px;width:${r.w}px;` +
        `height:${r.h}px"></span>`).join("")).join("");
  }

  function drawAllHl() {
    pages.forEach((_, pi) => drawHl(pi));
  }

  function gotoMatch() {
    if (mi < 0 || mi >= matches.length) return;
    const m = matches[mi];
    const p = pages[m.page];
    p.div.scrollIntoView({ block: "center" });
    drawAllHl();
    const cur = p.hl.querySelector(".cur");
    if (cur) {
      cur.classList.add("pulse");
      setTimeout(() => cur.classList.remove("pulse"), 900);
    }
  }

  let searchTimer = null;
  function doSearch() {
    const q = input.value.trim();
    clearTimeout(searchTimer);
    if (!q) {
      matches = []; mi = -1; count.textContent = "";
      drawAllHl(); return;
    }
    searchTimer = setTimeout(async () => {
      await ensureIndex();
      const needle = q.toLowerCase();
      matches = [];
      textIndex.forEach((pg, pi) => {
        const hay = pg.text.toLowerCase();
        let at = hay.indexOf(needle);
        while (at >= 0) {
          matches.push({ page: pi, start: at, end: at + needle.length });
          at = hay.indexOf(needle, at + 1);
        }
      });
      mi = matches.length ? 0 : -1;
      count.textContent = matches.length
        ? (mi + 1) + "/" + matches.length : "0";
      drawAllHl();
      if (mi >= 0) gotoMatch();
    }, 250);
  }

  input.addEventListener("input", doSearch);
  input.addEventListener("keydown", (ev) => {
    if (ev.key !== "Enter" || !matches.length) return;
    ev.preventDefault();
    mi = ev.shiftKey
      ? (mi - 1 + matches.length) % matches.length
      : (mi + 1) % matches.length;
    count.textContent = (mi + 1) + "/" + matches.length;
    gotoMatch();
  });
  el.querySelector(".pf-prev").addEventListener("click", () => {
    input.dispatchEvent(new KeyboardEvent("keydown",
      { key: "Enter", shiftKey: true }));
  });
  el.querySelector(".pf-next").addEventListener("click", () => {
    input.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
  });

  return {
    load,
    destroy() {
      token++;
      if (io) io.disconnect();
    },
  };
}
