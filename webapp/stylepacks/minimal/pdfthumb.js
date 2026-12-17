/**
 * stylepacks/minimal — pdfThumb: the shelf's page preview.
 *
 * A GoodNotes-exported PDF's first page, rendered for its card and cached
 * per url (a shelf re-rendering after a tab round-trip costs
 * nothing). Rendered by pdf.js, the same reader the page opens
 * in, so the preview and the page can never disagree.
 */
const cache = new Map();   // url -> Promise<dataUrl>

export function pdfThumb(url, width = 420) {
  if (cache.has(url)) return cache.get(url);
  const p = (async () => {
    const lib = window.pdfjsLib;
    if (!lib) throw new Error("pdf.js is not loaded");
    lib.GlobalWorkerOptions.workerSrc = "vendor/pdf.worker.min.js";
    const doc = await lib.getDocument(url).promise;
    try {
      const pg = await doc.getPage(1);
      const v0 = pg.getViewport({ scale: 1 });
      const scale = Math.max(0.15, Math.min(2, width / v0.width));
      const vp = pg.getViewport({ scale });
      const cv = document.createElement("canvas");
      cv.width = Math.max(2, Math.round(vp.width));
      cv.height = Math.max(2, Math.round(vp.height));
      await pg.render({ canvasContext: cv.getContext("2d"),
                        viewport: vp }).promise;
      return cv.toDataURL("image/jpeg", 0.85);
    } finally {
      await doc.destroy();
    }
  })();
  cache.set(url, p);
  p.catch(() => cache.delete(url));
  return p;
}
