/**
 * stylepacks/minimal — Notebook: a note's pages, stacked.
 *
 * The unified note document (`<key>.reachnotes`): an ordered list
 * of pages, each an A3-shaped sheet with a background (a pdf
 * page, an image, or blank paper) and ink elements on top. The
 * pages render one canvas each, lazily, at the pane's width —
 * the sheet's own shape, the app's soft paper edge.
 *
 * The ink is the same vocabulary the scene canvas draws, so an
 * imported GoodNotes stroke and an agent's stroke are one kind
 * of thing. Backgrounds copied into the build carry the note's
 * prefix (see the crawler): data/notes/<note>--<name>.
 */
import { drawElement, faceOf, preloadImages } from "../../kernel/scene.js";

const A3 = { width: 1123, height: 1587 };

function pageOf(p) {
  const g = (p && p.page) || {};
  return {
    width: +g.width > 40 ? +g.width : A3.width,
    height: +g.height > 40 ? +g.height : A3.height,
  };
}

function fileOf(nid, name) {
  return "data/notes/" + nid.replace(/\//g, "--") + "--" + name;
}

function paintInk(ctx, page, els, scale) {
  ctx.save();
  ctx.beginPath();
  ctx.rect(0, 0, page.width * scale, page.height * scale);
  ctx.clip();
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  const face = faceOf(document.body);
  for (const e of els || []) drawElement(ctx, e, face);
  ctx.restore();
}

async function paintBackground(ctx, bg, page, w, h) {
  if (!bg) return;
  if (bg.type === "image") {
    const img = new Image();
    img.src = bg.src;
    await img.decode();
    ctx.drawImage(img, 0, 0, w, h);
  } else if (bg.type === "pdf") {
    const lib = window.pdfjsLib;
    if (!lib) return;
    lib.GlobalWorkerOptions.workerSrc = "vendor/pdf.worker.min.js";
    const doc = await lib.getDocument(bg.src).promise;
    const pg = await doc.getPage(Math.max(1, +bg.page || 1));
    const v1 = pg.getViewport({ scale: 1 });
    const vp = pg.getViewport({ scale: w / v1.width });
    await pg.render({ canvasContext: ctx, viewport: vp }).promise;
  }
}

/** render one page into a canvas of w x h css pixels */
async function paintPage(cv, page, pageDoc, nid, w, h) {
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  cv.width = Math.max(2, Math.round(w * dpr));
  cv.height = Math.max(2, Math.round(h * dpr));
  cv.style.width = w + "px";
  cv.style.height = h + "px";
  const ctx = cv.getContext("2d");
  const scale = cv.width / page.width;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, cv.width, cv.height);
  const bg = pageDoc.background
    ? { ...pageDoc.background, src: fileOf(nid, pageDoc.background.file) }
    : null;
  await preloadImages(pageDoc.elements || []);
  try {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    await paintBackground(ctx, bg, page, cv.width, cv.height);
  } catch (e) { /* a missing page stays blank paper */ }
  paintInk(ctx, page, pageDoc.elements, scale);
}

/** mount a notebook into `container`; returns {destroy} */
export function mountNotebook(container, nid, doc) {
  const pages = Array.isArray(doc.pages) ? doc.pages : [];
  const figures = [];
  const wrapped = pages.map((p, i) => {
    const page = pageOf(p);
    const fig = document.createElement("figure");
    fig.className = "nb-page";
    fig.style.aspectRatio = page.width + " / " + page.height;
    const cv = document.createElement("canvas");
    cv.className = "nb-canvas";
    cv.setAttribute("role", "img");
    cv.setAttribute("aria-label", "page " + (i + 1));
    fig.appendChild(cv);
    container.appendChild(fig);
    figures.push(fig);
    return { fig, cv, page, p };
  });
  let killed = false;
  const render = async (row) => {
    if (killed) return;
    const w = row.fig.getBoundingClientRect().width
      || container.clientWidth || 640;
    const h = w * row.page.height / row.page.width;
    try {
      await paintPage(row.cv, row.page, row.p, nid, w, h);
    } catch (e) { /* blank page */ }
  };
  let io = null;
  if ("IntersectionObserver" in window) {
    io = new IntersectionObserver((rows) => {
      for (const r of rows) {
        if (!r.isIntersecting) continue;
        io.unobserve(r.target);
        const row = wrapped.find(x => x.fig === r.target);
        if (row) render(row);
      }
    }, { root: null, rootMargin: "600px 0px" });
    figures.forEach(f => io.observe(f));
  } else {
    wrapped.forEach(render);
  }
  return {
    destroy() {
      killed = true;
      if (io) io.disconnect();
      container.innerHTML = "";
    },
  };
}

/** page 1 as a small preview (the shelf's card) */
export async function notebookThumb(nid, doc, width = 420) {
  const pages = Array.isArray(doc.pages) ? doc.pages : [];
  if (!pages.length) return null;
  const page = pageOf(pages[0]);
  const cv = document.createElement("canvas");
  const w = Math.max(120, Math.min(width, page.width));
  const h = Math.round(w * page.height / page.width);
  await paintPage(cv, page, pages[0], nid, w, h);
  return cv.toDataURL("image/jpeg", 0.85);
}
