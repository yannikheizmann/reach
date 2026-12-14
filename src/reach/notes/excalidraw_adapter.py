"""The Excalidraw adapter: the open canvas JSON, read and written.

A `.excalidraw` file is one canvas: elements in a shared
vocabulary (rectangle, ellipse, diamond, line, arrow, freedraw,
text) with `points` relative to each element's `x`/`y`, optional
`pressures` for freedraw, and colours as `strokeColor` /
`backgroundColor` plus an `opacity` percentage. reach's scene
model is a superset, so a scene maps almost one-to-one.

The format has no pages: a document with several pages is written
as several files beside the target (`name.svg`-style suffixes),
and a read produces one page sized to the drawing.
"""
import json
import math
import os
import re

from . import model
from . import flow, policy
from .policy import INK
from .fidelity import Report
from .registry import Adapter, register

_KINDS = {"rectangle", "ellipse", "diamond", "line", "arrow",
          "freedraw", "text"}


class Excalidraw(Adapter):
    name = "excalidraw"
    extensions = (".excalidraw",)
    capabilities = ("read", "write")
    draws = INK
    blocks = False
    page_meta = ()
    backgrounds = ()
    keeps_opaque = True

    @staticmethod
    def detect(head, path):
        text = head.decode("utf-8", "ignore")
        return '"excalidraw"' in text and '"elements"' in text

    def read(self, path):
        report = Report(self.name)
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        if not isinstance(doc, dict) or doc.get("type") != "excalidraw":
            raise model.NoteError("not an Excalidraw scene")
        els, opaque = [], []
        lost = 0
        styled = 0
        files = doc.get("files") or {}
        saved = 0
        base = os.path.splitext(os.path.abspath(path))[0]
        for i, e in enumerate(doc.get("elements") or []):
            t = e.get("type")
            if any(e.get(k) not in (None, default) for k, default in (
                    ("roughness", 1), ("strokeStyle", "solid"),
                    ("fillStyle", "hachure"), ("fontFamily", 1),
                    ("textAlign", "left"), ("verticalAlign", "top"))):
                styled += 1
            if t == "image":
                fid = e.get("fileId")
                entry = files.get(fid) or {}
                url = entry.get("dataURL") or ""
                m = re.match(r"data:([^;]+);base64,(.*)$", url, re.S)
                if not fid or not m:
                    lost += 1
                    continue
                mime = m.group(1)
                ext = (".jpg" if "jpeg" in mime or "jpg" in mime
                       else ".png" if "png" in mime
                       else ".webp" if "webp" in mime else ".bin")
                import base64
                fname = os.path.basename(base) + "-img%d%s" % (
                    saved + 1, ext)
                saved += 1
                with open(os.path.join(
                        os.path.dirname(os.path.abspath(path)),
                        fname), "wb") as f:
                    f.write(base64.b64decode(m.group(2)))
                els.append(model.normalize_element({
                    "id": str(e.get("id") or "img%d" % i),
                    "type": "image", "x": float(e.get("x") or 0),
                    "y": float(e.get("y") or 0),
                    "width": float(e.get("width") or 0),
                    "height": float(e.get("height") or 0),
                    "angle": float(e.get("angle") or 0),
                    "opacity": float(e.get("opacity") or 100),
                    "file": fname,
                }, "excalidraw image %d" % i))
                continue
            if t not in _KINDS:
                lost += 1
                import base64
                opaque.append({
                    "vendor": "excalidraw",
                    "json": base64.b64encode(json.dumps(
                        e).encode()).decode()})
                continue
            out = {
                "id": str(e.get("id") or "x%d" % i),
                "type": t,
                "x": float(e.get("x") or 0),
                "y": float(e.get("y") or 0),
                "width": float(e.get("width") or 0),
                "height": float(e.get("height") or 0),
                "angle": float(e.get("angle") or 0),
                "strokeColor": e.get("strokeColor") or "#1e1e1e",
                "backgroundColor": e.get("backgroundColor")
                if e.get("backgroundColor") not in (None, "transparent")
                else "transparent",
                "strokeWidth": float(e.get("strokeWidth") or 1),
                "opacity": float(e.get("opacity") or 100),
            }
            if t in ("freedraw", "line", "arrow"):
                pts = e.get("points") or []
                out["points"] = [[float(p[0]), float(p[1])]
                                 for p in pts]
                if e.get("pressures"):
                    out["pressures"] = list(e["pressures"])
                if t == "arrow":
                    # every waypoint is the arrow's shape; only the
                    # head is drawn at the last one
                    out["points"] = [[float(p[0]), float(p[1])]
                                     for p in pts]
            if t == "text":
                out["text"] = str(e.get("text") or "")
                out["fontSize"] = float(e.get("fontSize") or 20)
            els.append(model.normalize_element(
                out, "excalidraw element %d" % i))
        W, H = self._size(doc, els)
        report.exact("elements", "the shared vocabulary, one to one")
        if styled:
            report.approx("styling", "%d element(s) use a stroke style, "
                          "roughness, fill style, font or alignment the "
                          "model has no field for; the plain style is "
                          "written" % styled)
        report.approx("ids", "kept when present, minted otherwise")
        report.approx("page", "the canvas is sized to the drawing")
        if lost:
            report.lost("elements", "%d unsupported element(s)" % lost)
        with open(path, "rb") as f:
            raw = f.read()
        return model.stamp({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": W, "height": H},
                       "background": None, "elements": els,
                       "opaque": opaque}]},
            self.name, os.path.basename(path), raw,
            report.as_list()), report

    @staticmethod
    def _size(doc, els):
        boxes = []
        for e in els:
            if e["type"] in ("freedraw", "path", "line", "arrow"):
                for x, y in e["points"]:
                    boxes.append((e["x"] + x, e["y"] + y))
            elif e["type"] == "text":
                boxes.append((e["x"], e["y"]))
                boxes.append((e["x"] + (e.get("width") or 0),
                              e["y"] + (e.get("height") or 0)))
            else:
                boxes.append((e["x"], e["y"]))
                boxes.append((e["x"] + e["width"],
                              e["y"] + e["height"]))
        if not boxes:
            return 1123, 1587
        xs = [b[0] for b in boxes]
        ys = [b[1] for b in boxes]
        return (max(1123, max(xs) + 80), max(1587, max(ys) + 80))

    def write(self, doc, path):
        report = Report(self.name)
        doc = flow.textualize(doc, report, notes_as="text")
        doc = policy.prune(doc, self, report)
        base, ext = os.path.splitext(path)
        written = []
        for pno, page in enumerate(doc["pages"], 1):
            els = []
            files_out = {}
            for e in page["elements"]:
                if e["type"] == "image":
                    src = os.path.join(os.path.dirname(
                        os.path.abspath(path)), e.get("file") or "")
                    if not os.path.isfile(src):
                        continue
                    with open(src, "rb") as f:
                        data = f.read()
                    mime = ("image/jpeg" if data[:2] == b"\xff\xd8"
                            else "image/png" if data[:8].startswith(
                                b"\x89PNG") else "application/octet-stream")
                    import base64
                    fid = e["id"]
                    files_out[fid] = {
                        "id": fid, "mimeType": mime,
                        "dataURL": "data:%s;base64,%s"
                        % (mime, base64.b64encode(data).decode()),
                        "created": 0}
                    els.append({"type": "image", "id": fid,
                                "fileId": fid,
                                "x": e["x"], "y": e["y"],
                                "width": e["width"],
                                "height": e["height"],
                                "angle": e.get("angle", 0),
                                "opacity": e.get("opacity", 100),
                                "status": "saved", "scale": [1, 1]})
                    continue
                if e["type"] == "path" and e.get("shape") in (
                        "rectangle", "ellipse", "diamond"):
                    from ._draw import bounds_of
                    bx, by, bw, bh = bounds_of(e.get("points"))
                    els.append({
                        "type": e["shape"], "id": e["id"],
                        "x": bx, "y": by, "width": bw, "height": bh,
                        "angle": e.get("angle", 0),
                        "strokeColor": e.get("strokeColor") or "#1e1e1e",
                        "backgroundColor": e.get(
                            "backgroundColor", "transparent"),
                        "strokeWidth": e.get("strokeWidth", 1),
                        "opacity": e.get("opacity", 100),
                        "fillStyle": "solid"})
                    continue
                if e["type"] in ("path",):
                    out = {"type": "freedraw", "id": e["id"],
                           "x": e["x"], "y": e["y"],
                           "width": e.get("width", 0),
                           "height": e.get("height", 0),
                           "angle": e.get("angle", 0),
                           "strokeColor": e.get("strokeColor") or "#1e1e1e",
                           "backgroundColor": e.get("backgroundColor",
                                                    "transparent"),
                           "strokeWidth": e.get("strokeWidth", 1),
                           "opacity": e.get("opacity", 100),
                           "points": e["points"],
                           "pressures": e.get("pressures") or []}
                elif e["type"] == "text":
                    out = {"type": "text", "id": e["id"],
                           "x": e["x"], "y": e["y"],
                           "width": e.get("width", 0),
                           "height": e.get("height", 0),
                           "angle": e.get("angle", 0),
                           "strokeColor": e.get("strokeColor") or "#1e1e1e",
                           "backgroundColor": "transparent",
                           "strokeWidth": 1,
                           "opacity": e.get("opacity", 100),
                           "text": e.get("text", ""),
                           "fontSize": e.get("fontSize", 20)}
                else:
                    out = {"type": e["type"], "id": e["id"],
                           "x": e["x"], "y": e["y"],
                           "width": e.get("width", 0),
                           "height": e.get("height", 0),
                           "angle": e.get("angle", 0),
                           "strokeColor": e.get("strokeColor") or "#1e1e1e",
                           "backgroundColor": e.get("backgroundColor",
                                                    "transparent"),
                           "strokeWidth": e.get("strokeWidth", 1),
                           "opacity": e.get("opacity", 100)}
                if out["type"] in ("freedraw", "line", "arrow"):
                    out["points"] = [[p[0], p[1]] for p in
                                     e.get("points") or []]
                els.append(out)
            import base64
            for o in page.get("opaque") or []:
                if o.get("vendor") != "excalidraw":
                    continue
                try:
                    els.append(json.loads(
                        base64.b64decode(o["json"])))
                except (KeyError, ValueError):
                    continue
            scene = {"type": "excalidraw", "version": 2,
                     "source": "reach", "elements": els,
                     "files": files_out,
                     "appState": {"viewBackgroundColor": "#ffffff"}}
            name = path if pno == 1 else "%s-p%d%s" % (base, pno, ext)
            with open(name, "w", encoding="utf-8") as f:
                json.dump(scene, f)
            written.append(name)
        styled_text = sum(1 for p in doc["pages"]
                          for e in p["elements"]
                          if e["type"] == "text" and e.get("runs"))
        if styled_text:
            report.approx("text style", "%d text element(s) with "
                          "bold, italic or per-run styling are written "
                          "in one style" % styled_text)
        report.exact("elements", "the shared vocabulary")
        report.approx("fills", "a filled path becomes a freedraw: the "
                      "interior colour rides in backgroundColor, and "
                      "the canvas draws only the outline")
        foreign = sum(1 for p in doc["pages"]
                      for o in p.get("opaque") or []
                      if o.get("vendor") != "excalidraw")
        if foreign:
            report.lost("opaque objects", "%d object(s) from another "
                        "vendor have no mapping here" % foreign)
        kept = sum(1 for p in doc["pages"]
                   for o in p.get("opaque") or []
                   if o.get("vendor") == "excalidraw")
        if kept:
            report.exact("opaque objects", "%d excalidraw element(s) "
                         "re-emitted verbatim" % kept)
        report.approx("backgrounds", "excalidraw has no page "
                      "background; the canvas is the drawing only")
        report.approx("page", "one canvas per page; page %d written "
                      "as %d file(s)" % (len(doc["pages"]),
                                         len(written)))
        if len(written) > 1:
            report.approx("pages", "multi-page documents write one "
                          "file per page")
        return report


register(Excalidraw())
