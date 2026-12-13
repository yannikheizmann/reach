"""InkML and SVG: the W3C ink interchange and the drawing format
every browser reads.

InkML carries pen traces with optional pressure and tilt channels;
reach reads its traces into freehand strokes and writes them back
as traces, so handwriting can leave and re-enter reach without a
vendor format. SVG is a print target: elements become paths,
shapes, text and images, and reach reports that reading a rendered
SVG back is not the same as reading the note (paths, not objects).
"""
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

from . import model, policy
from .fidelity import Report
from .registry import Adapter, register

INK = "{http://www.w3.org/2003/InkML}"


def _tag(el):
    return el.tag.replace(INK, "")


def _channels(root):
    fmt = None
    for el in root.iter():
        if _tag(el) == "traceFormat":
            fmt = el
            break
    names = []
    if fmt is not None:
        for ch in fmt:
            if _tag(ch) == "channel":
                names.append((ch.get("name") or "?").upper())
    return names or ["X", "Y"]


class Inkml(Adapter):
    name = "inkml"
    extensions = (".inkml",)
    capabilities = ("read", "write")
    draws = ("freedraw",)
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return b"InkML" in head or b"<ink" in head[:200]

    def read(self, path):
        report = Report(self.name)
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as e:
            raise model.NoteError("%s is not InkML XML: %s"
                                  % (os.path.basename(path), e))
        names = _channels(root)
        idx = {n: i for i, n in enumerate(names)}
        need = max(idx.get("X", 0), idx.get("Y", 1)) + 1
        elements, traces = [], 0
        approx = 0
        for tr in [el for el in root.iter() if _tag(el) == "trace"]:
            nums = []
            for tok in (tr.text or "").split():
                try:
                    nums.append(float(tok))
                except ValueError:
                    pass
            pts, widths = [], []
            for i in range(0, len(nums) - need + 1, len(names)):
                x = nums[i + idx.get("X", 0)]
                y = nums[i + idx.get("Y", 1)]
                pts.append([x, y])
                pressure = None
                for key in ("P", "PRESSURE", "F"):
                    if key in idx and i + idx[key] < len(nums):
                        pressure = nums[i + idx[key]]
                        break
                if pressure is not None:
                    widths.append(1.0 + 3.0 * max(0.0, min(1.0,
                                                           pressure)))
            if not pts:
                continue
            traces += 1
            if widths and len(widths) != len(pts):
                widths = []
                approx += 1
            el = {"id": "trace%d" % traces, "type": "freedraw",
                  "x": 0, "y": 0, "width": 0, "height": 0,
                  "strokeColor": "#1e1e1e",
                  "backgroundColor": "transparent",
                  "strokeWidth": 2, "opacity": 100, "points": pts}
            if widths:
                el["widths"] = widths
            elements.append(model.normalize_element(
                el, "inkml trace %d" % traces))
        if not elements:
            report.lost("traces", "the file holds no trace reach could "
                        "read; an empty page is returned so a chain "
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
        xs = [p[0] for e in elements for p in e["points"]]
        ys = [p[1] for e in elements for p in e["points"]]
        page = {"page": {"width": max(100.0, max(xs) + 20),
                         "height": max(100.0, max(ys) + 20)},
                "layout": "canvas", "background": None,
                "elements": elements}
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": [page]}
        report.exact("traces", "%d trace(s) as freehand strokes"
                     % traces)
        report.approx("channels", "x, y, pressure and time read; "
                      "other channels and the ink semantics are not")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        parts = ['<?xml version="1.0" encoding="UTF-8"?>',
                 '<ink xmlns="http://www.w3.org/2003/InkML">',
                 '<traceFormat><channel name="X" type="decimal"/>'
                 '<channel name="Y" type="decimal"/>'
                 '<channel name="T" type="decimal"/></traceFormat>']
        n = 0
        for page in doc["pages"]:
            for e in page["elements"]:
                n += 1
                pts = []
                for i, (x, y) in enumerate(e["points"]):
                    pts.append("%.3f %.3f %d" % (x, y, i * 10))
                parts.append('<trace id="%s">%s</trace>' % (
                    escape(str(e["id"])), " ".join(pts)))
        parts.append("</ink>")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(parts) + "\n")
        report.exact("traces", "%d stroke(s) as traces" % n)
        if len(doc["pages"]) > 1:
            report.lost("pages", "%d page(s) beyond the first: InkML "
                        "is one continuous canvas" % (len(doc["pages"])
                                                      - 1))
        return report


class Svg(Adapter):
    name = "svg"
    extensions = (".svg",)
    capabilities = ("write",)
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text", "image", "note", "frame")
    blocks = False
    page_meta = ()
    backgrounds = ()

    def write(self, doc, path):
        report = Report(self.name)
        doc = flow_svg(doc, report)
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        page = pages[0] if pages else {"page": {"width": 1123,
                                                "height": 1587},
                                       "elements": []}
        w = page["page"]["width"]
        h = page["page"]["height"]
        out = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<svg xmlns="http://www.w3.org/2000/svg" '
               'xmlns:xlink="http://www.w3.org/1999/xlink" '
               'width="%g" height="%g" viewBox="0 0 %g %g">'
               % (w, h, w, h),
               '<rect width="100%" height="100%" fill="#ffffff"/>']
        bg = page.get("background")
        if bg and bg.get("type") == "image":
            out.append('<image x="0" y="0" width="%g" height="%g" '
                       'xlink:href="%s"/>' % (w, h, escape(bg["file"])))
        for e in page["elements"]:
            out.extend(_svg_element(e, report))
        out.append("</svg>")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        report.exact("page", "one SVG page")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: one SVG "
                        "is one drawing" % (len(pages) - 1))
        return report


def flow_svg(doc, report):
    from . import flow
    return flow.textualize(doc, report, notes_as="text")


def _svg_element(e, report):
    t = e["type"]
    stroke = e.get("strokeColor") or "#1e1e1e"
    fill = e.get("backgroundColor")
    fill = "none" if fill in (None, "transparent") else fill
    width = e.get("strokeWidth") or 1.5
    if t in ("freedraw", "path", "line") or t == "arrow":
        ox, oy = e.get("x") or 0, e.get("y") or 0
        pts = [[ox + p[0], oy + p[1]] for p in e["points"]]
        d = "M %.2f %.2f" % (pts[0][0], pts[0][1]) + "".join(
            " L %.2f %.2f" % (p[0], p[1]) for p in pts[1:])
        if e.get("closed") or (t == "path" and e.get("closed")):
            d += " Z"
        out = ['<path d="%s" fill="%s" stroke="%s" stroke-width="%g" '
               'stroke-linecap="round" stroke-linejoin="round"/>'
               % (d, fill, stroke, width)]
        if t == "arrow" and e.get("endArrow", True) and len(pts) >= 2:
            (x1, y1), (x2, y2) = pts[-2], pts[-1]
            import math
            ang = math.atan2(y2 - y1, x2 - x1)
            size = 12
            for da in (0.45, -0.45):
                out.append(
                    '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" '
                    'stroke="%s" stroke-width="%g" stroke-linecap='
                    '"round"/>' % (x2, y2,
                                   x2 - size * math.cos(ang + da),
                                   y2 - size * math.sin(ang + da),
                                   stroke, width))
        return out
    if t == "rectangle":
        return ['<rect x="%g" y="%g" width="%g" height="%g" fill="%s" '
                'stroke="%s" stroke-width="%g"/>'
                % (e["x"], e["y"], e["width"], e["height"], fill,
                   stroke, width)]
    if t == "note":
        out = ['<rect x="%g" y="%g" width="%g" height="%g" fill="%s" '
               'stroke="%s" stroke-width="%g"/>'
               % (e["x"], e["y"], e["width"], e["height"],
                  e.get("backgroundColor") or "#fff3bf", stroke,
                  width)]
        if e.get("text"):
            out.append('<text x="%g" y="%g" font-size="14" '
                       'font-family="Georgia,serif" fill="#1e1e1e">%s'
                       '</text>' % (e["x"] + 8, e["y"] + 24,
                                    escape(e["text"])))
        return out
    if t == "frame":
        return ['<rect x="%g" y="%g" width="%g" height="%g" fill="none" '
                'stroke="#9aa0a6" stroke-dasharray="6 4"/>'
                % (e["x"], e["y"], e["width"], e["height"])] + (
            ['<text x="%g" y="%g" font-size="12" fill="#6f5252">%s'
             '</text>' % (e["x"] + 6, e["y"] + 16, escape(
                 e.get("label") or ""))] if e.get("label") else [])
    if t == "ellipse":
        return ['<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" '
                'stroke="%s" stroke-width="%g"/>'
                % (e["x"] + e["width"] / 2, e["y"] + e["height"] / 2,
                   e["width"] / 2, e["height"] / 2, fill, stroke,
                   width)]
    if t == "diamond":
        cx, cy = e["x"] + e["width"] / 2, e["y"] + e["height"] / 2
        return ['<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="%s" '
                'stroke="%s" stroke-width="%g"/>'
                % (cx, e["y"], e["x"] + e["width"], cy, cx,
                   e["y"] + e["height"], e["x"], cy, fill, stroke,
                   width)]
    if t == "text":
        lines = (e.get("text") or "").split("\n")
        size = e.get("fontSize") or 16
        out = []
        for i, line in enumerate(lines):
            out.append('<text x="%g" y="%g" font-size="%g" '
                       'font-family="Georgia,serif" fill="%s">%s</text>'
                       % (e["x"], e["y"] + size * (i + 1), size,
                          stroke, escape(line)))
        return out
    if t == "image":
        return ['<image x="%g" y="%g" width="%g" height="%g" '
                'xlink:href="%s"/>' % (e["x"], e["y"], e["width"],
                                       e["height"],
                                       escape(e["file"]))]
    if t in ("audio", "video", "file"):
        report.lost("media", "a %s element has no SVG form" % t)
        return []
    report.lost("elements", "a %s element has no SVG form" % t)
    return []


register(Inkml())
register(Svg())
