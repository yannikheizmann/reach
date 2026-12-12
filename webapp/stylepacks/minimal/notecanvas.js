import {
  normalize, elementSize, hit, faceOf, drawElement, preloadImages,
  clamp, dist, newId, pageOf, TOOLS, STROKES, FILLS, WIDTHS,
  MIN_ZOOM, MAX_ZOOM,
} from "../../kernel/scene.js";

/**
 * stylepacks/minimal — NoteCanvas: a reach scene.
 *
 * The drawing surface of a note, close to Excalidraw in its
 * model and its hand: an unbounded canvas, a pen with pressure,
 * basic shapes, text, an eraser, undo, pan and zoom. The
 * document is JSON in Excalidraw's element vocabulary, so a
 * scene can round-trip through that format, and an agent can
 * draw into it by adding elements through the MCP tools.
 *
 * Nothing here touches the graph: the canvas mounts inside the
 * pane, speaks the app's CSS tokens, and saves through the
 * serve's note route (a static build shows the page read-only).
 *
 *   const nc = createNoteCanvas(wrap, {
 *     scene, readOnly, onSave(scene) -> Promise, status(text)
 *   });
 *   nc.applyExternal(scene);   // a rebuild landed
 *   nc.destroy();
 */

/* ---------- scene model ---------- */

/* ---------- the surface ---------- */

export function createNoteCanvas(wrap, opts = {}) {
  let scene = normalize(opts.scene);
  let page = pageOf(scene);
  let readOnly = !!opts.readOnly;
  let tool = "select";
  let stroke = STROKES[0], fill = FILLS[0], width = WIDTHS[1];
  let selection = null;
  let dirty = false, stale = false;
  let undoStack = [], redoStack = [];
  let saveTimer = null;
  const view = { x: 40, y: 40, zoom: 1 };
  const pointers = new Map();
  const face = faceOf(wrap);

  const el = document.createElement("div");
  el.className = "nc-wrap";
  el.innerHTML =
    `<div class="nc-bar">` +
      TOOLS.map(([id, label, d]) =>
        `<button class="nc-btn nc-tool" data-tool="${id}"` +
        ` aria-pressed="${id === tool}" aria-label="${label}">` +
        `<svg viewBox="0 0 24 24" aria-hidden="true">` +
        `<path d="${d}"/></svg></button>`).join("") +
      `<span class="nc-sep"></span>` +
      STROKES.map(c =>
        `<button class="nc-sw" data-stroke="${c}"` +
        ` aria-label="stroke ${c}" style="--sw:${c}"` +
        ` aria-pressed="${c === stroke}"></button>`).join("") +
      `<button class="nc-sw nc-sw-fill" data-fill="none"` +
      ` aria-label="no fill" aria-pressed="true"><span></span></button>` +
      FILLS.slice(1).map(c =>
        `<button class="nc-sw nc-sw-fill" data-fill="${c}"` +
        ` aria-label="fill ${c}" style="--sw:${c}"` +
        ` aria-pressed="false"></button>`).join("") +
      `<span class="nc-sep"></span>` +
      WIDTHS.map(w =>
        `<button class="nc-btn nc-width" data-width="${w}"` +
        ` aria-label="width ${w}" aria-pressed="${w === width}">` +
        `<span style="height:${w}px"></span></button>`).join("") +
      `<span class="nc-sep"></span>` +
      `<button class="nc-btn nc-undo" aria-label="Undo">` +
      `<svg viewBox="0 0 24 24"><path d="M9 7L4 12l5 5"/>` +
      `<path d="M4 12h10a6 6 0 010 12h-3"/></svg></button>` +
      `<button class="nc-btn nc-redo" aria-label="Redo">` +
      `<svg viewBox="0 0 24 24"><path d="M15 7l5 5-5 5"/>` +
      `<path d="M20 12H10a6 6 0 000 12h3"/></svg></button>` +
      `<span class="nc-status" aria-live="polite"></span>` +
    `</div>` +
    `<div class="nc-stage"><canvas class="nc-canvas"></canvas>` +
    `<div class="nc-empty">draw here</div></div>`;
  wrap.appendChild(el);

  const bar = el.querySelector(".nc-bar");
  const stage = el.querySelector(".nc-stage");
  const cv = el.querySelector(".nc-canvas");
  const statusEl = el.querySelector(".nc-status");
  const emptyEl = el.querySelector(".nc-empty");
  const ctx = cv.getContext("2d");

  const status = (text) => {
    statusEl.textContent = text || "";
    if (opts.status) opts.status(text || "");
  };

  function setReadOnly(ro) {
    readOnly = !!ro;
    el.classList.toggle("nc-ro", readOnly);
    status(readOnly ? "read-only here — serve the project to edit" : "");
  }

  /* ---- history ---- */
  const snapshot = () => JSON.stringify(scene.elements);
  function pushHistory() {
    undoStack.push(snapshot());
    if (undoStack.length > 60) undoStack.shift();
    redoStack.length = 0;
  }
  function undo() {
    if (!undoStack.length) return;
    redoStack.push(snapshot());
    scene.elements = JSON.parse(undoStack.pop());
    selection = null; dirty = true; requestSave(); paint();
  }
  function redo() {
    if (!redoStack.length) return;
    undoStack.push(snapshot());
    scene.elements = JSON.parse(redoStack.pop());
    selection = null; dirty = true; requestSave(); paint();
  }

  /* ---- saving ---- */
  function requestSave() {
    dirty = true;
    if (readOnly || !opts.onSave) return;
    status("unsaved");
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        status("saving");
        await opts.onSave(scene);
        dirty = false; stale = false;
        status("saved");
        setTimeout(() => {
          if (statusEl.textContent === "saved") status("");
        }, 1600);
      } catch (e) {
        status("could not save");
      }
    }, 700);
  }

  /* ---- geometry ---- */
  let userMoved = false;

  function fit() {
    const r = stage.getBoundingClientRect();
    const m = 20;
    const z = Math.min((r.width - m * 2) / page.width,
                       (r.height - m * 2) / page.height);
    view.zoom = clamp(z, MIN_ZOOM, MAX_ZOOM);
    view.x = (r.width - page.width * view.zoom) / 2;
    view.y = (r.height - page.height * view.zoom) / 2;
  }

  function resize() {
    const dpr = window.devicePixelRatio || 1;
    // the stage takes the sheet's own aspect at the pane's
    // width: a page, not a window into an endless plane
    const w = stage.getBoundingClientRect().width || 600;
    stage.style.height = Math.round(w * page.height / page.width)
      + "px";
    const r = stage.getBoundingClientRect();
    cv.width = Math.max(2, Math.round(r.width * dpr));
    cv.height = Math.max(2, Math.round(r.height * dpr));
    cv.style.width = r.width + "px";
    cv.style.height = r.height + "px";
    if (!userMoved) fit();
    paint();
  }
  function toScene(e) {
    const r = cv.getBoundingClientRect();
    return { x: (e.clientX - r.left - view.x) / view.zoom,
             y: (e.clientY - r.top - view.y) / view.zoom };
  }

  /* ---- painting ---- */
  function paint() {
    const dpr = window.devicePixelRatio || 1;
    const W = cv.width / dpr, H = cv.height / dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    ctx.setTransform(dpr * view.zoom, 0, 0, dpr * view.zoom,
      dpr * view.x, dpr * view.y);
    // the sheet: one page, white, with the app's soft paper
    // edge — never a drawn border
    ctx.save();
    ctx.shadowColor = "rgba(42, 0, 0, .16)";
    ctx.shadowBlur = 22 / view.zoom;
    ctx.shadowOffsetY = 5 / view.zoom;
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, page.width, page.height);
    ctx.restore();
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, 0, page.width, page.height);
    ctx.clip();
    // the paper's faint dots, inside the page only
    const step = 28;
    if (view.zoom > 0.12) {
      ctx.fillStyle = "rgba(42, 0, 0, .07)";
      for (let x = step; x < page.width; x += step)
        for (let y = step; y < page.height; y += step)
          ctx.fillRect(x - 0.5, y - 0.5, 1, 1);
    }
    for (const e of scene.elements) drawElement(ctx, e, face);
    ctx.restore();
    if (selection) {
      const e = scene.elements.find(x => x.id === selection);
      if (e) {
        const b = elementSize(e);
        ctx.save();
        ctx.strokeStyle = "rgba(37,99,235,.85)";
        ctx.lineWidth = 1 / view.zoom;
        ctx.setLineDash([4 / view.zoom, 3 / view.zoom]);
        ctx.strokeRect(b.x0 - 6, b.y0 - 6,
          b.x1 - b.x0 + 12, b.y1 - b.y0 + 12);
        ctx.restore();
      }
    }
  }

  /* ---- pointer interaction ---- */
  let drag = null;          // {mode, ...}
  let strokePts = null, strokeP = null;
  let touchGesture = null;

  function topElement(p) {
    for (let i = scene.elements.length - 1; i >= 0; i--)
      if (hit(scene.elements[i], p.x, p.y, 2)) return scene.elements[i];
    return null;
  }

  function startShape(p) {
    const id = newId();
    const e = {
      id, type: tool === "pen" ? "freedraw" : tool,
      x: p.x, y: p.y, width: 0, height: 0, angle: 0,
      strokeColor: stroke,
      backgroundColor: tool === "text" ? "transparent" : fill,
      strokeWidth: width, opacity: 100, seed: Math.floor(Math.random() * 1e9),
    };
    if (e.type === "freedraw" || e.type === "line" || e.type === "arrow") {
      e.points = [[0, 0]];
      if (e.type === "freedraw") e.pressures = [0.5];
    }
    return e;
  }

  function growShape(e, p, pressure) {
    if (e.type === "freedraw") {
      const last = e.points[e.points.length - 1];
      if (dist(e.x + last[0], e.y + last[1], p.x, p.y) > 1.2 / view.zoom) {
        e.points.push([p.x - e.x, p.y - e.y]);
        e.pressures.push(pressure == null ? 0.5 : pressure);
        e.width = p.x - e.x; e.height = p.y - e.y;
      }
    } else if (e.type === "line" || e.type === "arrow") {
      e.points = [[0, 0], [p.x - e.x, p.y - e.y]];
      e.width = p.x - e.x; e.height = p.y - e.y;
    } else {
      e.width = p.x - e.x; e.height = p.y - e.y;
    }
  }

  function endShape(e) {
    let keep = true;
    if (e.type === "freedraw") {
      keep = e.points.length > 1;
      e.points = e.points.map(pt => [+pt[0].toFixed(2), +pt[1].toFixed(2)]);
      e.width = +e.width.toFixed(2); e.height = +e.height.toFixed(2);
    } else if (e.type === "rect" || e.type === "rectangle"
        || e.type === "diamond" || e.type === "ellipse") {
      if (e.type === "rect") e.type = "rectangle";
      e.x = Math.min(e.x, e.x + e.width);
      e.y = Math.min(e.y, e.y + e.height);
      e.width = Math.abs(e.width); e.height = Math.abs(e.height);
      keep = e.width > 2 && e.height > 2;
    } else if (e.type === "line" || e.type === "arrow") {
      keep = Math.abs(e.width) + Math.abs(e.height) > 2;
    }
    return keep;
  }

  function beginText(p, existing) {
    const host = stage.getBoundingClientRect();
    const inp = document.createElement("textarea");
    inp.className = "nc-text-input";
    inp.value = existing ? existing.text || "" : "";
    inp.style.left = (p.x * view.zoom + view.x) + "px";
    inp.style.top = (p.y * view.zoom + view.y) + "px";
    inp.style.fontSize = Math.max(12, 20 * view.zoom) + "px";
    inp.rows = 1;
    stage.appendChild(inp);
    inp.focus();
    const commit = () => {
      const text = inp.value.trim();
      inp.remove();
      if (!text) { if (existing) { pushHistory();
        scene.elements = scene.elements.filter(e => e !== existing);
        requestSave(); paint(); } return; }
      if (existing) {
        pushHistory();
        existing.text = text;
      } else {
        pushHistory();
        const e = { id: newId(), type: "text", x: p.x, y: p.y,
          width: Math.min(600, text.length * 10 + 10),
          height: 25, angle: 0, strokeColor: stroke,
          backgroundColor: "transparent", strokeWidth: 1,
          opacity: 100, text, fontSize: 20,
          seed: Math.floor(Math.random() * 1e9) };
        scene.elements.push(e);
      }
      requestSave(); paint();
    };
    inp.addEventListener("blur", commit);
    inp.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" && !ev.shiftKey) {
        ev.preventDefault(); commit();
      } else if (ev.key === "Escape") { inp.value = ""; commit(); }
    });
    const grow = () => {
      inp.style.height = "auto";
      inp.style.height = inp.scrollHeight + "px";
      inp.style.width = Math.max(90, inp.scrollWidth + 8) + "px";
    };
    inp.addEventListener("input", grow);
    grow();
  }

  function onDown(ev) {
    if (ev.button === 1 || ev.button === 2) { // middle / right: pan
      drag = { mode: "pan", sx: ev.clientX, sy: ev.clientY,
               vx: view.x, vy: view.y };
      cv.setPointerCapture(ev.pointerId);
      return;
    }
    const p = toScene(ev);
    pointers.set(ev.pointerId, { type: ev.pointerType });
    if (ev.pointerType === "touch" && pointers.size === 2) {
      const [a, b] = [...pointers.entries()];
      touchGesture = {
        mode: "pinch",
        ids: [a[0], b[0]],
        d: Math.hypot(a[1].x - b[1].x, a[1].y - b[1].y),
        mid: { x: (a[1].x + b[1].x) / 2, y: (a[1].y + b[1].y) / 2 },
        zoom: view.zoom, vx: view.x, vy: view.y,
      };
      drag = null; strokePts = null;
      return;
    }
    // palm: a wide touch contact never draws
    if (ev.pointerType === "touch" && ev.width > 26) return;
    if (tool === "hand" || ev.altKey) {
      drag = { mode: "pan", sx: ev.clientX, sy: ev.clientY,
               vx: view.x, vy: view.y };
      cv.setPointerCapture(ev.pointerId);
      return;
    }
    if (readOnly) {
      drag = { mode: "pan", sx: ev.clientX, sy: ev.clientY,
               vx: view.x, vy: view.y };
      cv.setPointerCapture(ev.pointerId);
      return;
    }
    if (tool === "select") {
      const t = topElement(p);
      if (t) {
        selection = t.id;
        drag = { mode: "move", e: t, ox: p.x - t.x, oy: p.y - t.y };
        pushHistory();
      } else { selection = null; }
      paint();
      return;
    }
    if (tool === "eraser") {
      const t = topElement(p);
      if (t) {
        pushHistory();
        scene.elements = scene.elements.filter(e => e !== t);
        requestSave(); paint();
      }
      drag = { mode: "erase" };
      return;
    }
    if (tool === "text") { beginText(p); return; }
    // drawing tools
    pushHistory();
    const e = startShape(p);
    scene.elements.push(e);
    strokePts = e; strokeP = ev.pressure || 0.5;
    drag = { mode: "draw" };
    cv.setPointerCapture(ev.pointerId);
  }

  function onMove(ev) {
    if (touchGesture && pointers.has(ev.pointerId)) {
      userMoved = true;
      pointers.set(ev.pointerId, { type: ev.pointerType, x: ev.clientX, y: ev.clientY });
      const [ia, ib] = touchGesture.ids;
      const a = pointers.get(ia), b = pointers.get(ib);
      if (!a || !b) return;
      const d = Math.hypot(a.x - b.x, a.y - b.y);
      const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      const r = cv.getBoundingClientRect();
      const z = clamp(touchGesture.zoom * (d / (touchGesture.d || d)),
        MIN_ZOOM, MAX_ZOOM);
      // keep the pinch's midpoint under the fingers
      const sx = touchGesture.mid.x - r.left, sy = touchGesture.mid.y - r.top;
      const k = z / touchGesture.zoom;
      view.x = (mid.x - r.left) - (sx - touchGesture.vx) * k;
      view.y = (mid.y - r.top) - (sy - touchGesture.vy) * k;
      view.zoom = z;
      paint();
      return;
    }
    if (drag && drag.mode === "pan") {
      userMoved = true;
      view.x = drag.vx + (ev.clientX - drag.sx);
      view.y = drag.vy + (ev.clientY - drag.sy);
      paint();
      return;
    }
    if (drag && drag.mode === "move") {
      const p = toScene(ev);
      drag.e.x = p.x - drag.ox;
      drag.e.y = p.y - drag.oy;
      paint();
      return;
    }
    if (drag && drag.mode === "erase") {
      const p = toScene(ev);
      const t = topElement(p);
      if (t) {
        pushHistory();
        scene.elements = scene.elements.filter(e => e !== t);
        requestSave(); paint();
      }
      return;
    }
    if (drag && drag.mode === "draw" && strokePts) {
      growShape(strokePts, toScene(ev),
        ev.pointerType === "pen" ? ev.pressure : 0.5);
      paint();
    }
  }

  function onUp(ev) {
    pointers.delete(ev.pointerId);
    if (touchGesture) {
      if (!pointers.size) touchGesture = null;
      return;
    }
    if (drag && drag.mode === "draw" && strokePts) {
      if (!endShape(strokePts))
        scene.elements = scene.elements.filter(e => e !== strokePts);
      requestSave();
      paint();
    } else if (drag && drag.mode === "move") {
      requestSave();
    }
    strokePts = null;
    drag = null;
  }

  cv.addEventListener("pointerdown", onDown);
  cv.addEventListener("pointermove", (ev) => {
    if (pointers.has(ev.pointerId))
      pointers.set(ev.pointerId, { type: ev.pointerType,
        x: ev.clientX, y: ev.clientY });
    onMove(ev);
  });
  cv.addEventListener("pointerup", onUp);
  cv.addEventListener("pointercancel", onUp);
  cv.addEventListener("contextmenu", e => e.preventDefault());
  cv.addEventListener("wheel", (ev) => {
    ev.preventDefault();
    userMoved = true;
    const r = cv.getBoundingClientRect();
    if (ev.ctrlKey || ev.metaKey || Math.abs(ev.deltaY) > 60) {
      const z = clamp(view.zoom * Math.exp(-ev.deltaY / 500),
        MIN_ZOOM, MAX_ZOOM);
      const mx = ev.clientX - r.left, my = ev.clientY - r.top;
      view.x = mx - (mx - view.x) * (z / view.zoom);
      view.y = my - (my - view.y) * (z / view.zoom);
      view.zoom = z;
    } else {
      view.x -= ev.deltaX; view.y -= ev.deltaY;
    }
    paint();
  }, { passive: false });

  /* ---- toolbar ---- */
  bar.addEventListener("click", (ev) => {
    const b = ev.target.closest("button");
    if (!b) return;
    if (b.dataset.tool) {
      tool = b.dataset.tool;
      bar.querySelectorAll(".nc-tool").forEach(x =>
        x.setAttribute("aria-pressed", String(x === b)));
      selection = null; paint();
    } else if (b.dataset.stroke) {
      stroke = b.dataset.stroke;
      bar.querySelectorAll("[data-stroke]").forEach(x =>
        x.setAttribute("aria-pressed", String(x === b)));
      applyStyle();
    } else if (b.dataset.fill) {
      fill = b.dataset.fill === "none" ? "transparent" : b.dataset.fill;
      bar.querySelectorAll("[data-fill]").forEach(x =>
        x.setAttribute("aria-pressed", String(x === b)));
      applyStyle();
    } else if (b.dataset.width) {
      width = +b.dataset.width;
      bar.querySelectorAll("[data-width]").forEach(x =>
        x.setAttribute("aria-pressed", String(x === b)));
      applyStyle();
    } else if (b.classList.contains("nc-undo")) undo();
    else if (b.classList.contains("nc-redo")) redo();
  });

  function applyStyle() {
    if (readOnly) return;
    if (!selection) return;
    const e = scene.elements.find(x => x.id === selection);
    if (!e) return;
    pushHistory();
    if (bar.querySelector(`[data-stroke="${stroke}"]`)
        .getAttribute("aria-pressed") === "true") e.strokeColor = stroke;
    if (e.type !== "freedraw" && e.type !== "line" && e.type !== "arrow")
      e.backgroundColor = fill;
    if (!e.points) e.strokeWidth = width;
    requestSave(); paint();
  }

  /* ---- keyboard ---- */
  function onKey(ev) {
    if (ev.target.closest && ev.target.closest("input,textarea")) return;
    if ((ev.metaKey || ev.ctrlKey) && ev.key.toLowerCase() === "z") {
      ev.preventDefault();
      if (ev.shiftKey) redo(); else undo();
    } else if ((ev.key === "Backspace" || ev.key === "Delete")
        && selection && !readOnly) {
      ev.preventDefault();
      pushHistory();
      scene.elements = scene.elements.filter(e => e.id !== selection);
      selection = null; requestSave(); paint();
    } else if (ev.key === "Escape") {
      selection = null; paint();
    }
  }
  window.addEventListener("keydown", onKey);

  // a page being read carries no authoring chrome at all: the
  // bar leaves the document (not merely hidden), so nothing of
  // an editor stands beside the sheet
  if (readOnly) bar.remove();

  const ro = new ResizeObserver(resize);
  ro.observe(stage);

  setReadOnly(readOnly);
  resize();
  preloadImages(scene.elements).then(() => paint());
  if (!scene.elements.length && !readOnly) status("draw here");
  emptyEl.hidden = readOnly || scene.elements.length > 0;

  return {
    el,
    setReadOnly,
    getScene: () => scene,
    applyExternal(raw) {
      const next = normalize(raw);
      if (dirty) { stale = true; status("a newer page is on disk — "
        + "reopen to load it"); return; }
      const changed = JSON.stringify(next.elements)
        !== JSON.stringify(scene.elements);
      if (changed) {
        scene = next;
        page = pageOf(next);
        preloadImages(next.elements).then(() => paint());
        undoStack.length = 0; redoStack.length = 0;
        selection = null;
        paint();
        emptyEl.hidden = scene.elements.length > 0;
      }
    },
    destroy() {
      clearTimeout(saveTimer);
      ro.disconnect();
      window.removeEventListener("keydown", onKey);
      el.remove();
    },
  };
}

