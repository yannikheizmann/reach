"""tldraw: the open JSON snapshot (`.tldr`), read.

A `.tldr` is a JSON file: either a `StoreSnapshot` (`store`, a map
of records) or a `TldrawFile` (`records`, a list). Shapes are
records with a `type` (`geo`, `text`, `note`, `frame`, `arrow`,
`draw`, `image`, `embed`, `bookmark`) and page-space props.

reach reads the shapes it draws (rectangle, ellipse, diamond,
triangle and the other polygons as closed paths), text, sticky
notes, frames, arrows, freehand and images, extracts image assets,
and reports every approximation (palette colours are named, bends
are flattened, unsupported geo kinds become polygons). tldraw's
richer shapes are read-only on purpose: writing a faithful snapshot
means carrying its schema version and migrations, which the format
does not promise to keep stable.
"""
import base64
import json
import os
import re

from . import model
from .fidelity import Report
from .registry import Adapter, register

SIZE = {"s": 12, "m": 16, "l": 20, "xl": 28}
PALETTE = {"black": "#1d1d1d", "grey": "#9fa8b2", "light-violet":
           "#e3d0ff", "violet": "#ae5dfb", "blue": "#4b9fe8",
           "light-blue": "#cce6ff", "yellow": "#f5d90a",
           "orange": "#f27a12", "green": "#3fae5a", "light-green":
           "#c9f0c9", "red": "#e03131", "light-red": "#ffd6d6",
           "white": "#ffffff"}
GEO = {"rectangle": "rectangle", "ellipse": "ellipse",
       "diamond": "diamond"}
POLY = {"triangle": [[0.5, 0], [0, 1], [1, 1]],
        "rhombus": [[0.5, 0], [1, 0.5], [0.5, 1], [0, 0.5]],
        "hexagon": [[0.25, 0], [0.75, 0], [1, 0.5], [0.75, 1],
                    [0.25, 1], [0, 0.5]],
        "star": [[0.5, 0], [0.61, 0.35], [1, 0.35], [0.68, 0.57],
                 [0.79, 1], [0.5, 0.72], [0.21, 1], [0.32, 0.57],
                 [0, 0.35], [0.39, 0.35]],
        "x-box": [[0, 0], [1, 0], [1, 1], [0, 1]],
        "check-box": [[0, 0], [1, 0], [1, 1], [0, 1]],
        "cloud": [[0.2, 0.2], [0.8, 0.2], [1, 0.6], [0.6, 0.9],
                  [0.2, 0.8]],
        "pentagon": [[0.5, 0], [1, 0.4], [0.8, 1], [0.2, 1],
                     [0, 0.4]]}


def _colour(v, default):
    if not v:
        return default
    return PALETTE.get(v, v if str(v).startswith("#") else default)


def _records(doc):
    if isinstance(doc.get("records"), list):
        return doc["records"]
    store = doc.get("store") or {}
    return list(store.values()) if isinstance(store, dict) else []


class Tldraw(Adapter):
    name = "tldraw"
    extensions = (".tldr",)
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()

    @staticmethod
    def detect(head, path):
        text = head.decode("utf-8", "ignore")
        return "tldrawFileFormatVersion" in text or (
            '"records"' in text and '"typeName":"shape"' in text)

    def read(self, path):
        report = Report(self.name)
        with open(path, encoding="utf-8") as f:
            try:
                doc = json.load(f)
            except ValueError as e:
                raise model.NoteError("%s is not valid JSON: %s"
                                      % (os.path.basename(path), e))
        records = _records(doc)
        shapes = [r for r in records
                  if r.get("typeName") == "shape"
                  or (not r.get("typeName") and r.get("type")
                      and r.get("props")
                      and str(r.get("id", "")).startswith("shape"))]
        assets = {r.get("id"): r for r in records
                  if r.get("typeName") == "asset"
                  or r.get("type") == "image"}
        base = os.path.dirname(os.path.abspath(path))
        elements, unknown, approx = [], [], 0
        for r in shapes:
            t = r.get("type")
            props = r.get("props") or {}
            x = float(props.get("x", r.get("x") or 0))
            y = float(props.get("y", r.get("y") or 0))
            w = float(props.get("w", r.get("w") or 0))
            h = float(props.get("h", r.get("h") or 0))
            rid = str(r.get("id") or "shape-%d" % len(elements))
            text = (props.get("text") or "").strip()
            if t == "geo":
                geo = props.get("geo") or "rectangle"
                colour = _colour(props.get("color"), "#1d1d1d")
                fill = props.get("fill") or "none"
                if geo in GEO:
                    el = {"id": rid, "type": GEO[geo], "x": x, "y": y,
                          "width": w, "height": h,
                          "strokeColor": colour,
                          "backgroundColor": colour
                          if fill in ("solid", "semi", "pattern")
                          else "transparent",
                          "fillOpacity": 100 if fill == "solid" else 50,
                          "strokeWidth": 2, "opacity": 100}
                else:
                    pts = POLY.get(geo)
                    if not pts:
                        unknown.append(geo)
                        pts = [[0, 0], [1, 0], [1, 1], [0, 1]]
                    approx += 1
                    el = {"id": rid, "type": "path", "x": 0, "y": 0,
                          "width": 0, "height": 0,
                          "strokeColor": colour,
                          "backgroundColor": "transparent",
                          "strokeWidth": 2, "opacity": 100,
                          "closed": True, "shape": "polygon",
                          "points": [[x + px * w, y + py * h]
                                     for px, py in pts]}
                if text:
                    el["text"] = text
                    el["spans"] = [{"text": text}]
                elements.append(model.normalize_element(
                    el, "tldraw shape %s" % rid))
            elif t == "text":
                elements.append(model.normalize_element({
                    "id": rid, "type": "text", "x": x, "y": y,
                    "width": w or 240, "height": h or 40,
                    "text": text,
                    "fontSize": SIZE.get(props.get("size"), 16),
                    "spans": [{"text": text}],
                    "strokeColor": _colour(props.get("color"),
                                           "#1d1d1d")},
                    "tldraw shape %s" % rid))
            elif t == "note":
                elements.append(model.normalize_element({
                    "id": rid, "type": "note", "x": x, "y": y,
                    "width": w or 200, "height": h or 200,
                    "text": text, "spans": [{"text": text}],
                    "backgroundColor": _colour(props.get("color"),
                                               "#f5d90a")},
                    "tldraw shape %s" % rid))
            elif t == "frame":
                elements.append(model.normalize_element({
                    "id": rid, "type": "frame", "x": x, "y": y,
                    "width": w, "height": h,
                    "label": props.get("name") or ""},
                    "tldraw shape %s" % rid))
            elif t == "arrow":
                start = props.get("start") or {}
                end = props.get("end") or {}
                sx, sy = float(start.get("x") or 0), float(start.get(
                    "y") or 0)
                ex, ey = float(end.get("x") or 0), float(end.get("y")
                                                         or 0)
                if props.get("bend"):
                    approx += 1
                elements.append(model.normalize_element({
                    "id": rid, "type": "arrow", "x": 0, "y": 0,
                    "width": 0, "height": 0,
                    "strokeColor": _colour(props.get("color"),
                                           "#1d1d1d"),
                    "strokeWidth": 2, "opacity": 100,
                    "startArrow": props.get("arrowheadStart") not in
                    (None, "none"),
                    "endArrow": props.get("arrowheadEnd") not in
                    (None, "none"),
                    "points": [[sx, sy], [ex, ey]]},
                    "tldraw shape %s" % rid))
            elif t == "draw":
                segments = props.get("segments") or []
                if len(segments) > 1:
                    approx += 1
                pts = []
                for seg in segments[:1]:
                    for p in seg.get("points") or []:
                        pts.append([float(p.get("x") or 0),
                                    float(p.get("y") or 0)])
                if pts:
                    elements.append(model.normalize_element({
                        "id": rid, "type": "freedraw", "x": 0, "y": 0,
                        "width": 0, "height": 0,
                        "strokeColor": _colour(props.get("color"),
                                               "#1d1d1d"),
                        "backgroundColor": "transparent",
                        "strokeWidth": 2, "opacity": 100,
                        "points": pts}, "tldraw shape %s" % rid))
            elif t == "image":
                asset = assets.get(props.get("assetId")) or {}
                src = (asset.get("props") or {}).get("src") or ""
                name = None
                if src.startswith("data:"):
                    m = re.match(r"data:([^;]+);base64,(.*)$", src, re.S)
                    if m:
                        ext = (".png" if "png" in m.group(1)
                               else ".jpg" if "jpeg" in m.group(1)
                               else ".webp" if "webp" in m.group(1)
                               else ".bin")
                        name = "%s-img%d%s" % (
                            os.path.splitext(os.path.basename(path))[0],
                            len(elements) + 1, ext)
                        with open(os.path.join(base, name), "wb") as f:
                            f.write(base64.b64decode(m.group(2)))
                if name:
                    elements.append(model.normalize_element({
                        "id": rid, "type": "image", "x": x, "y": y,
                        "width": w, "height": h, "file": name,
                        "opacity": 100}, "tldraw shape %s" % rid))
                else:
                    unknown.append("image without data")
            elif t in ("embed", "bookmark"):
                elements.append(model.normalize_element({
                    "id": rid, "type": "text", "x": x, "y": y,
                    "width": w or 240, "height": h or 40,
                    "url": props.get("url"),
                    "text": props.get("url") or "",
                    "spans": [{"text": props.get("url") or "",
                               "link": props.get("url")}]},
                    "tldraw shape %s" % rid))
            else:
                unknown.append(t)
        if not elements:
            report.lost("shapes", "the snapshot holds no shape reach "
                        "reads; an empty page is returned so a chain "
                        "keeps its place")
            doc = {"type": model.KIND, "version": model.VERSION,
                   "title": os.path.splitext(
                       os.path.basename(path))[0],
                   "pages": [{"page": {"width": 1123,
                                       "height": 1587},
                              "layout": "canvas", "background": None,
                              "elements": []}]}
            return model.stamp(model.validate(doc), self.name,
                               os.path.basename(path),
                               open(path, "rb").read(),
                               report.as_list()), report
        xs = [e.get("x", 0) for e in elements]
        ys = [e.get("y", 0) for e in elements]
        ws = [e.get("width", 0) for e in elements]
        hs = [e.get("height", 0) for e in elements]
        width = max(1123, max([x + w for x, w in zip(xs, ws)] or [0])
                    + 80)
        height = max(1587, max([y + h for y, h in zip(ys, hs)] or [0])
                     + 80)
        doc_out = {"type": model.KIND, "version": model.VERSION,
                   "title": os.path.splitext(
                       os.path.basename(path))[0],
                   "pages": [{"page": {"width": width, "height": height},
                              "layout": "canvas", "background": None,
                              "elements": elements}]}
        report.exact("shapes", "%d shape(s) read" % len(elements))
        if approx:
            report.approx("shapes", "%d shape(s) approximated: polygon "
                          "or bent geometry flattened, palette colours "
                          "named" % approx)
        if unknown:
            report.lost("shapes", "%d shape(s) of kinds reach does not "
                        "draw: %s" % (len(unknown), ", ".join(
                            sorted(set(map(str, unknown))))))
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc_out), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


register(Tldraw())
