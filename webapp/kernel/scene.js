/**
 * kernel/scene — the reach scene: a note canvas document.
 *
 * The model and the renderer of a scene, in Excalidraw's
 * element vocabulary (rectangle, diamond, ellipse, line,
 * arrow, freedraw, text), so a scene can round-trip through
 * that format and an agent can draw into one by adding
 * elements. Pure: the style pack's canvas and the viewer's
 * snapshot relay both draw with it.
 */
export const newId = () => "e" + Math.random().toString(36).slice(2, 10);

export const TOOLS = [
  ["hand", "Pan", "M6 9l6-5 6 5M6 9v7a2 2 0 002 2h8a2 2 0 002-2V9"],
  ["select", "Select", "M5 3l14 7-6 2-2 6z"],
  ["pen", "Pen", "M4 20l4-1 11-11-3-3L5 16z"],
  ["eraser", "Eraser", "M7 17l10-10 5 5-10 10H7z M3 21h18"],
  ["rect", "Rectangle", "M4 5h16v14H4z"],
  ["diamond", "Diamond", "M12 3l9 9-9 9-9-9z"],
  ["ellipse", "Ellipse", "M12 5c5 0 9 3 9 7s-4 7-9 7-9-3-9-7 4-7 9-7z"],
  ["arrow", "Arrow", "M4 20L20 4M20 4h-7M20 4v7"],
  ["line", "Line", "M4 20L20 4"],
  ["text", "Text", "M4 6h16M12 6v14"],
];

export const STROKES = ["#1e1e1e", "#c0392b", "#2563eb", "#2E6B46", "#7B2E33"];
export const FILLS = ["transparent", "#fff6d5", "#dbeafe", "#dcfce7",
               "#fee2e2"];
export const WIDTHS = [1, 2, 4];

export const MIN_ZOOM = 0.15, MAX_ZOOM = 6;

export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const dist = (ax, ay, bx, by) => Math.hypot(bx - ax, by - ay);

/** A3 at 96 dpi, portrait: the sheet a note is drawn on for
 *  now (297 by 420 mm). A scene may carry its own page; this is
 *  what an unlabelled one becomes. */
export const A3 = Object.freeze({ size: "A3", width: 1123,
                                  height: 1587 });

//: src -> loaded image, filled by preloadImages()
const readyImages = new Map();

/** Load every image an element list names, once; resolves when
 *  they are decoded (a missing file resolves as null and draws
 *  nothing). */
export function preloadImages(els) {
  const srcs = [...new Set((els || [])
    .filter(e => e.type === "image" && e.file)
    .map(e => e.file))];
  return Promise.all(srcs.map(src => {
    if (readyImages.has(src)) return readyImages.get(src);
    const img = new Image();
    const p = new Promise(res => {
      img.onload = () => res(img);
      img.onerror = () => res(null);
    }).then(i => { if (i) readyImages.set(src, i); return i; });
    img.src = src;
    return p;
  }));
}

export function pageOf(scene) {
  const p = scene && scene.page;
  if (p && +p.width > 40 && +p.height > 40)
    return { size: p.size || "custom", width: +p.width,
             height: +p.height };
  return { ...A3 };
}

export function emptyScene() {
  return { type: "excalidraw", version: 2, source: "reach",
           page: { ...A3 }, elements: [],
           appState: { viewBackgroundColor: "#ffffff" } };
}

/** normalize a loaded scene: tolerate Excalidraw's own files,
 *  keep every field the elements carry (agents and Excalidraw
 *  add more than we draw) */
export function normalize(raw) {
  const s = (raw && typeof raw === "object") ? raw : {};
  const els = Array.isArray(s.elements) ? s.elements : [];
  return {
    ...s,
    page: pageOf(s),
    type: s.type || "excalidraw",
    version: s.version || 2,
    source: s.source || "reach",
    appState: s.appState || {},
    elements: els.filter(e => e && typeof e === "object"
      && typeof e.type === "string").map(e => ({
        id: e.id || newId(),
        type: e.type,
        x: +e.x || 0, y: +e.y || 0,
        width: +e.width || 0, height: +e.height || 0,
        angle: +e.angle || 0,
        strokeColor: e.strokeColor || "#1e1e1e",
        backgroundColor: e.backgroundColor || "transparent",
        strokeWidth: +e.strokeWidth || 2,
        opacity: e.opacity == null ? 100 : +e.opacity,
        points: Array.isArray(e.points) ? e.points.map(p => [+p[0],
          +p[1]]) : undefined,
        pressures: Array.isArray(e.pressures) ? e.pressures : undefined,
        widths: Array.isArray(e.widths) ? e.widths : undefined,
        closed: !!e.closed,
        text: typeof e.text === "string" ? e.text : undefined,
        fontSize: +e.fontSize || 20,
        seed: e.seed || Math.floor(Math.random() * 1e9),
      })),
  };
}

export function elementSize(e) {
  const x0 = Math.min(e.x, e.x + e.width);
  const y0 = Math.min(e.y, e.y + e.height);
  return { x0, y0, x1: x0 + Math.abs(e.width),
           y1: y0 + Math.abs(e.height) };
}

export function hit(e, x, y, pad) {
  if (e.type === "ellipse") {
    const b = elementSize(e), cx = (b.x0 + b.x1) / 2,
      cy = (b.y0 + b.y1) / 2,
      rx = Math.max(1, (b.x1 - b.x0) / 2), ry = Math.max(1, (b.y1 - b.y0) / 2);
    const dx = (x - cx) / rx, dy = (y - cy) / ry;
    return dx * dx + dy * dy <= 1.15;
  }
  if (e.type === "freedraw" || e.type === "line" || e.type === "arrow"
      || e.type === "path") {
    const pts = e.points && e.points.length ? e.points : [[0, 0]];
    const w = Math.max(0.5, e.strokeWidth * 1.5) + (pad || 0);
    for (let i = 1; i < pts.length; i++) {
      const ax = e.x + pts[i - 1][0], ay = e.y + pts[i - 1][1];
      const bx = e.x + pts[i][0], by = e.y + pts[i][1];
      const L = dist(ax, ay, bx, by) || 1;
      const t = clamp(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / (L * L), 0, 1);
      if (dist(x, y, ax + t * (bx - ax), ay + t * (by - ay)) <= w) return true;
    }
    if (pts.length === 1)
      return dist(x, y, e.x, e.y) <= w;
    return false;
  }
  const b = elementSize(e);
  const m = Math.max(3, e.strokeWidth) + (pad || 0);
  return x >= b.x0 - m && x <= b.x1 + m && y >= b.y0 - m
    && y <= b.y1 + m;
}

/** the browser's canvas font for a scene text: the app's face */
export function faceOf(host) {
  const cs = getComputedStyle(host);
  return cs.getPropertyValue("--node-face").trim()
    || getComputedStyle(document.documentElement)
      .getPropertyValue("--node-face").trim()
    || "'Latin Modern Roman', Georgia, serif";
}

/** draw one element on a 2d context already in scene space */
export function drawElement(ctx, e, face) {
  const alpha = (e.opacity == null ? 100 : e.opacity) / 100;
  if (alpha <= 0) return;
  ctx.save();
  ctx.globalAlpha = alpha;
  ctx.strokeStyle = e.strokeColor;
  ctx.fillStyle = e.backgroundColor;
  ctx.lineWidth = e.strokeWidth;
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  if (e.type === "freedraw" && e.points && e.points.length) {
    // the hand's ink: every sample is drawn THROUGH (a vertex
    // is a point the pen touched, corners included), each
    // segment at its own pressure's width. Dense pen data
    // reads smooth; a sparse corner stays a corner
    const pts = e.points;
    const press = e.pressures || [];
    if (pts.length === 1) {
      ctx.beginPath();
      ctx.arc(e.x + pts[0][0], e.y + pts[0][1],
        Math.max(0.4, e.strokeWidth * 0.5), 0, Math.PI * 2);
      ctx.fillStyle = e.strokeColor;
      ctx.fill();
      ctx.restore();
      return;
    }
    const wid = Array.isArray(e.widths) ? e.widths : null;
    for (let i = 1; i < pts.length; i++) {
      const p0 = pts[i - 1], p1 = pts[i];
      const pr = (press[i] != null ? press[i] : 0.5)
        + (press[i - 1] != null ? press[i - 1] : 0.5);
      ctx.beginPath();
      if (wid) {
        // a real pen width, point by point
        ctx.lineWidth = Math.max(0.3,
          ((+wid[i] || 0) + (+wid[i - 1] || 0)) / 2);
      } else {
        ctx.lineWidth = Math.max(0.4,
          e.strokeWidth * (0.55 + 1.35 * clamp(pr / 2, 0, 1)));
      }
      ctx.moveTo(e.x + p0[0], e.y + p0[1]);
      ctx.lineTo(e.x + p1[0], e.y + p1[1]);
      ctx.stroke();
    }
  } else if (e.type === "path") {
    // a closed outline with a fill — the shape tools' box, and
    // what GoodNotes calls a filled stroke: the interior at its
    // own alpha, the outline at the pen's colour
    const pts = e.points || [];
    if (pts.length > 1) {
      ctx.beginPath();
      ctx.moveTo(e.x + pts[0][0], e.y + pts[0][1]);
      for (const p of pts.slice(1))
        ctx.lineTo(e.x + p[0], e.y + p[1]);
      if (e.closed) ctx.closePath();
      if (Array.isArray(e.widths) && e.widths.length) {
        const w = e.widths.reduce((a2, b2) => a2 + (+b2 || 0), 0)
          / e.widths.length;
        ctx.lineWidth = Math.max(0.3, w);
      }
      if (e.backgroundColor && e.backgroundColor !== "transparent") {
        const fa = (e.fillOpacity == null ? 100 : e.fillOpacity) / 100;
        ctx.save();
        ctx.globalAlpha = alpha * fa;
        ctx.fillStyle = e.backgroundColor;
        ctx.fill();
        ctx.restore();
      }
      ctx.stroke();
    }
  } else if (e.type === "line" || e.type === "arrow") {
    const pts = e.points && e.points.length > 1
      ? e.points : [[0, 0], [e.width, e.height]];
    ctx.beginPath();
    ctx.moveTo(e.x + pts[0][0], e.y + pts[0][1]);
    for (const p of pts.slice(1)) ctx.lineTo(e.x + p[0], e.y + p[1]);
    ctx.stroke();
    if (e.type === "arrow") {
      const a = pts[pts.length - 2], b = pts[pts.length - 1];
      const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
      const L = Math.max(9, e.strokeWidth * 4.5);
      ctx.beginPath();
      ctx.moveTo(e.x + b[0], e.y + b[1]);
      ctx.lineTo(e.x + b[0] - L * Math.cos(ang - 0.42),
        e.y + b[1] - L * Math.sin(ang - 0.42));
      ctx.moveTo(e.x + b[0], e.y + b[1]);
      ctx.lineTo(e.x + b[0] - L * Math.cos(ang + 0.42),
        e.y + b[1] - L * Math.sin(ang + 0.42));
      ctx.stroke();
    }
  } else if (e.type === "rectangle") {
    if (e.backgroundColor !== "transparent"
        && e.backgroundColor !== "none") {
      ctx.fillRect(e.x, e.y, e.width, e.height);
    }
    ctx.strokeRect(e.x, e.y, e.width, e.height);
  } else if (e.type === "diamond") {
    const x0 = Math.min(e.x, e.x + e.width), y0 = Math.min(e.y, e.y + e.height);
    const w = Math.abs(e.width), h = Math.abs(e.height);
    ctx.beginPath();
    ctx.moveTo(x0 + w / 2, y0);
    ctx.lineTo(x0 + w, y0 + h / 2);
    ctx.lineTo(x0 + w / 2, y0 + h);
    ctx.lineTo(x0, y0 + h / 2);
    ctx.closePath();
    if (e.backgroundColor !== "transparent"
        && e.backgroundColor !== "none") ctx.fill();
    ctx.stroke();
  } else if (e.type === "ellipse") {
    const x0 = Math.min(e.x, e.x + e.width), y0 = Math.min(e.y, e.y + e.height);
    const w = Math.abs(e.width), h = Math.abs(e.height);
    ctx.beginPath();
    ctx.ellipse(x0 + w / 2, y0 + h / 2, Math.max(0.5, w / 2),
      Math.max(0.5, h / 2), 0, 0, Math.PI * 2);
    if (e.backgroundColor !== "transparent"
        && e.backgroundColor !== "none") ctx.fill();
    ctx.stroke();
  } else if (e.type === "image") {
    const img = readyImages.get(e.file);
    if (img) {
      ctx.save();
      ctx.translate(e.x, e.y);
      if (e.angle) {
        ctx.translate(e.width / 2, e.height / 2);
        ctx.rotate(e.angle);
        ctx.translate(-e.width / 2, -e.height / 2);
      }
      ctx.drawImage(img, 0, 0, e.width, e.height);
      ctx.restore();
    }
  } else if (e.type === "text") {
    ctx.textBaseline = "top";
    const runs = Array.isArray(e.runs) && e.runs.length ? e.runs : null;
    if (!runs) {
      ctx.fillStyle = e.strokeColor;
      ctx.font = `${e.fontSize}px ${face}`;
      const lines = String(e.text || "").split("\n");
      lines.forEach((line, i) =>
        ctx.fillText(line, e.x, e.y + i * e.fontSize * 1.25));
    } else {
      // native rich text: each run keeps its weight, slant and colour,
      // and a list paragraph gets the marker a plain reader would see
      const base = Number(e.fontSize) || 20;
      let x = e.x, y = e.y, atStart = true, number = 0;
      for (const run of runs) {
        const size = Number(run.size) || base;
        const family = run.font
          ? `"${String(run.font).replace(/[";]/g, "")}", ${face}`
          : face;
        ctx.font = `${run.italic ? "italic " : ""}`
          + `${run.bold ? "bold " : ""}${size}px ${family}`;
        ctx.fillStyle = run.color || e.strokeColor;
        const pieces = String(run.text || "").split("\n");
        pieces.forEach((piece, i) => {
          if (i) { x = e.x; y += base * 1.25; atStart = true; }
          if (!piece) return;
          let text = piece;
          if (atStart) {
            number = run.list === "numbered" ? number + 1 : 0;
            if (run.list === "numbered") text = `${number}. ${text}`;
            else if (run.list === "bullet") text = `\u2022 ${text}`;
            atStart = false;
          }
          ctx.fillText(text, x, y);
          x += ctx.measureText(text).width;
        });
      }
    }
  }
  ctx.restore();
}

/** render a scene to a data URL, for the reader's tab to hand
 *  an image-capable model a page (the snapshot relay) */
export function sceneSnapshot(raw, width = 1400) {
  const s = normalize(raw);
  const page = pageOf(s);
  const outW = Math.max(160, Math.min(width, page.width));
  const scale = outW / page.width;
  const cv = document.createElement("canvas");
  cv.width = Math.round(page.width * scale);
  cv.height = Math.round(page.height * scale);
  const ctx = cv.getContext("2d");
  // the sheet, cropped to the page: what the reader's canvas
  // shows, and exactly what the agent receives
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, cv.width, cv.height);
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  ctx.beginPath();
  ctx.rect(0, 0, page.width, page.height);
  ctx.clip();
  const face = getComputedStyle(document.documentElement)
    .getPropertyValue("--node-face").trim()
    || "Georgia, serif";
  for (const e of s.elements) drawElement(ctx, e, face);
  return cv.toDataURL("image/jpeg", 0.86);
}

