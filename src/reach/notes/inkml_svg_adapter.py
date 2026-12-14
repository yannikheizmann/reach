"""InkML and SVG: the W3C ink interchange and the drawing format
every browser reads.

InkML carries pen traces with optional pressure and tilt channels;
reach reads its traces into freehand strokes and writes them back
as traces, so handwriting can leave and re-enter reach without a
vendor format. SVG is a print target: elements become paths,
shapes, text and images. reach's own SVG also carries a round-trip
payload, so it restores exactly; foreign SVG is read from visible
geometry, with curves flattened and CSS declared unread.
"""
import math
import os
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

from . import model, policy, roundtrip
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
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text", "image", "note", "frame")
    blocks = False
    page_meta = ()
    backgrounds = ()

    def read(self, path):
        return read_svg(path)

    def write(self, doc, path):
        report = Report(self.name)
        doc = flow_svg(doc, report)
        doc = policy.prune(doc, self, report)
        roundtrip.drop_opaque(doc, report, self.name)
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
               % (w, h, w, h)]
        payload = roundtrip.payload_text(1, report.dropped)
        if payload:
            out.append('<metadata id="reach-roundtrip">%s</metadata>'
                       % payload)
            report.exact(
                "round-trip metadata",
                "%d dropped item(s) kept in the SVG metadata for reach"
                % len([d for d in report.dropped if d.get("page") == 1]))
        out.append('<rect width="100%" height="100%" fill="#ffffff"/>')
        bg = page.get("background")
        if bg and bg.get("type") == "image":
            out.append('<image x="0" y="0" width="%g" height="%g" '
                       'data-reach-background="1" xlink:href="%s"/>'
                       % (w, h, escape(bg["file"])))
        for e in page["elements"]:
            body = _svg_element(e, report)
            if not body:
                continue
            out.append('<g data-reach="%s">'
                       % roundtrip.encode({"element": e}))
            out.extend(body)
            out.append("</g>")
        out.append("</svg>")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        report.exact("page", "one SVG page")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: one SVG "
                        "is one drawing" % (len(pages) - 1))
        return report



_SVG_NUM = re.compile(
    r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")
_SVG_TOKEN = re.compile(
    r"[MmLlHhVvCcQqZz]|" + _SVG_NUM.pattern)
_SVG_NAMES = {
    "black": "#000000", "white": "#ffffff", "red": "#ff0000",
    "green": "#008000", "blue": "#0000ff", "gray": "#808080",
    "grey": "#808080", "yellow": "#ffff00", "orange": "#ffa500",
    "purple": "#800080", "none": None, "transparent": None,
}


def _svg_local(tag):
    return str(tag).rsplit("}", 1)[-1]


def _svg_num(value, default=0.0):
    if value is None:
        return default
    got = _SVG_NUM.match(str(value).strip())
    return float(got.group(0)) if got else default


def _svg_style(el):
    out = {}
    for part in (el.get("style") or "").split(";"):
        if ":" in part:
            key, value = part.split(":", 1)
            out[key.strip()] = value.strip()
    return out


def _svg_prop(el, name, default=None):
    return _svg_style(el).get(name, el.get(name, default))


def _svg_colour(value, report):
    if value is None:
        return None
    got = str(value).strip().lower()
    if got in _SVG_NAMES:
        return _SVG_NAMES[got]
    if got.startswith("url("):
        report.approx("paint server", "an SVG gradient or pattern "
                      "was read as its fallback colour")
        return "#000000"
    if got.startswith("#"):
        if len(got) == 4:
            return "#" + "".join(c * 2 for c in got[1:])
        return got[:7]
    if got.startswith("rgb(") and got.endswith(")"):
        try:
            parts = [int(x.strip()) for x in got[4:-1].split(",")[:3]]
            return "#%02x%02x%02x" % tuple(parts)
        except (ValueError, TypeError):
            pass
    report.approx("colour", "unrecognised SVG colour %r read as "
                  "black" % value)
    return "#000000"


def _svg_opacity(el, report):
    value = _svg_prop(el, "opacity")
    if value is None:
        return 100
    try:
        n = float(value)
    except (TypeError, ValueError):
        return 100
    if n <= 1.0:
        return max(0, min(100, int(round(n * 100))))
    return max(0, min(100, int(round(n))))


def _mat_mul(a, b):
    return [
        a[0] * b[0] + a[2] * b[1],
        a[1] * b[0] + a[3] * b[1],
        a[0] * b[2] + a[2] * b[3],
        a[1] * b[2] + a[3] * b[3],
        a[0] * b[4] + a[2] * b[5] + a[4],
        a[1] * b[4] + a[3] * b[5] + a[5],
    ]


def _mat_apply(m, x, y):
    return [m[0] * x + m[2] * y + m[4],
            m[1] * x + m[3] * y + m[5]]


def _svg_transform(text, report):
    m = [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
    for name, args in re.findall(r"([A-Za-z]+)\s*\(([^)]*)\)",
                                 text or ""):
        try:
            vals = [float(v) for v in re.split(r"[,\s]+", args.strip())
                    if v]
        except ValueError:
            report.approx("transform", "an SVG transform was not "
                          "understood and was ignored")
            continue
        if name == "translate" and vals:
            step = [1, 0, 0, 1, vals[0],
                    vals[1] if len(vals) > 1 else 0]
        elif name == "scale" and vals:
            sx = vals[0]
            sy = vals[1] if len(vals) > 1 else sx
            step = [sx, 0, 0, sy, 0, 0]
        elif name == "matrix" and len(vals) >= 6:
            step = vals[:6]
        elif name == "rotate" and vals:
            a = math.radians(vals[0])
            c, s = math.cos(a), math.sin(a)
            step = [c, s, -s, c, 0, 0]
            if len(vals) >= 3:
                cx, cy = vals[1], vals[2]
                step = _mat_mul([1, 0, 0, 1, cx, cy],
                                _mat_mul(step, [1, 0, 0, 1, -cx, -cy]))
        else:
            report.approx("transform", "SVG transform %r was ignored"
                          % name)
            continue
        m = _mat_mul(step, m)
    return m


def _svg_path(d, report):
    """(points, closed, subpaths) of an SVG path, curves flattened."""
    toks = _SVG_TOKEN.findall(d or "")
    i = 0
    cmd = None
    cur = [0.0, 0.0]
    start = [0.0, 0.0]
    pts, moves = [], 0
    closed = False

    def cmd_at(k):
        return k < len(toks) and len(toks[k]) == 1 and \
            toks[k] in "MmLlHhVvCcQqZz"

    def take(n):
        nonlocal i
        if i + n > len(toks):
            return None
        got = [float(toks[i + k]) for k in range(n)]
        i += n
        return got

    while i < len(toks):
        if cmd_at(i):
            cmd = toks[i]
            i += 1
            if cmd in "Zz":
                closed = True
                cur = list(start)
                cmd = None
                continue
            if cmd in "Mm":
                got = take(2)
                if got is None:
                    break
                x, y = got
                if cmd == "m":
                    x += cur[0]
                    y += cur[1]
                cur = [x, y]
                start = list(cur)
                pts.append(list(cur))
                moves += 1
                cmd = "L" if cmd == "M" else "l"
                continue
        if cmd is None:
            i += 1
            continue
        if cmd in "Ll":
            got = take(2)
            if got is None:
                break
            x, y = got
            if cmd == "l":
                x += cur[0]
                y += cur[1]
            cur = [x, y]
            pts.append(list(cur))
        elif cmd in "Hh":
            got = take(1)
            if got is None:
                break
            x = got[0] + (cur[0] if cmd == "h" else 0)
            cur = [x, cur[1]]
            pts.append(list(cur))
        elif cmd in "Vv":
            got = take(1)
            if got is None:
                break
            y = got[0] + (cur[1] if cmd == "v" else 0)
            cur = [cur[0], y]
            pts.append(list(cur))
        elif cmd in "Cc":
            got = take(6)
            if got is None:
                break
            x1, y1, x2, y2, x, y = got
            if cmd == "c":
                x1 += cur[0]
                y1 += cur[1]
                x2 += cur[0]
                y2 += cur[1]
                x += cur[0]
                y += cur[1]
            for k in range(1, 9):
                t = k / 8.0
                u = 1 - t
                bx = (u ** 3 * cur[0] + 3 * u * u * t * x1
                      + 3 * u * t * t * x2 + t ** 3 * x)
                by = (u ** 3 * cur[1] + 3 * u * u * t * y1
                      + 3 * u * t * t * y2 + t ** 3 * y)
                pts.append([bx, by])
            cur = [x, y]
        elif cmd in "Qq":
            got = take(4)
            if got is None:
                break
            x1, y1, x, y = got
            if cmd == "q":
                x1 += cur[0]
                y1 += cur[1]
                x += cur[0]
                y += cur[1]
            for k in range(1, 9):
                t = k / 8.0
                u = 1 - t
                bx = u * u * cur[0] + 2 * u * t * x1 + t * t * x
                by = u * u * cur[1] + 2 * u * t * y1 + t * t * y
                pts.append([bx, by])
            cur = [x, y]
        else:
            i += 1
    if moves > 1:
        report.approx("subpaths", "%d SVG subpath(s) were joined into "
                      "one element" % moves)
    return pts, closed, moves


def _svg_rect(el, matrix, report):
    x = _svg_num(el.get("x"))
    y = _svg_num(el.get("y"))
    w = _svg_num(el.get("width"))
    h = _svg_num(el.get("height"))
    if w <= 0 or h <= 0:
        return None
    tl = _mat_apply(matrix, x, y)
    br = _mat_apply(matrix, x + w, y + h)
    stroke = _svg_colour(_svg_prop(el, "stroke", "#1e1e1e"), report)
    fill = _svg_colour(_svg_prop(el, "fill", "none"), report)
    return {
        "id": "svg-rect-%d" % id(el), "type": "rectangle",
        "x": min(tl[0], br[0]), "y": min(tl[1], br[1]),
        "width": abs(br[0] - tl[0]), "height": abs(br[1] - tl[1]),
        "angle": 0, "strokeColor": stroke or "transparent",
        "backgroundColor": fill or "transparent",
        "strokeWidth": _svg_num(_svg_prop(el, "stroke-width", "1.5"),
                               1.5),
        "opacity": _svg_opacity(el, report),
    }


def _svg_ellipse(el, matrix, report):
    if _svg_local(el.tag) == "circle":
        cx = _svg_num(el.get("cx"))
        cy = _svg_num(el.get("cy"))
        rx = ry = _svg_num(el.get("r"))
    else:
        cx = _svg_num(el.get("cx"))
        cy = _svg_num(el.get("cy"))
        rx = _svg_num(el.get("rx"))
        ry = _svg_num(el.get("ry"))
    if rx <= 0 or ry <= 0:
        return None
    tl = _mat_apply(matrix, cx - rx, cy - ry)
    br = _mat_apply(matrix, cx + rx, cy + ry)
    stroke = _svg_colour(_svg_prop(el, "stroke", "#1e1e1e"), report)
    fill = _svg_colour(_svg_prop(el, "fill", "none"), report)
    return {
        "id": "svg-ellipse-%d" % id(el), "type": "ellipse",
        "x": min(tl[0], br[0]), "y": min(tl[1], br[1]),
        "width": abs(br[0] - tl[0]), "height": abs(br[1] - tl[1]),
        "angle": 0, "strokeColor": stroke or "transparent",
        "backgroundColor": fill or "transparent",
        "strokeWidth": _svg_num(_svg_prop(el, "stroke-width", "1.5"),
                               1.5),
        "opacity": _svg_opacity(el, report),
    }


def _svg_text(el, matrix, report):
    text = "".join(el.itertext()).strip()
    if not text:
        return None
    x = _svg_num(el.get("x"))
    y = _svg_num(el.get("y"))
    size = _svg_num(el.get("font-size"), 16.0)
    pos = _mat_apply(matrix, x, y - size)
    fill = _svg_colour(_svg_prop(el, "fill", "#1e1e1e"), report)
    report.approx("text metrics", "SVG text is placed from its "
                  "baseline and measured with reach's own width")
    return {
        "id": "svg-text-%d" % id(el), "type": "text",
        "x": pos[0], "y": pos[1],
        "width": max(size, len(text) * size * 0.6),
        "height": size * 1.3, "angle": 0,
        "strokeColor": fill or "#1e1e1e",
        "backgroundColor": "transparent", "strokeWidth": 1,
        "opacity": _svg_opacity(el, report), "text": text,
        "fontSize": size,
    }


def _svg_image(el, matrix, report):
    href = el.get("{http://www.w3.org/1999/xlink}href") or \
        el.get("href")
    if not href:
        return None
    x = _svg_num(el.get("x"))
    y = _svg_num(el.get("y"))
    w = _svg_num(el.get("width"))
    h = _svg_num(el.get("height"))
    if w <= 0 or h <= 0:
        return None
    pos = _mat_apply(matrix, x, y)
    return {
        "id": "svg-image-%d" % id(el), "type": "image",
        "x": pos[0], "y": pos[1], "width": w, "height": h,
        "angle": 0, "opacity": _svg_opacity(el, report),
        "file": href,
    }


def _svg_walk(el, page, report, matrix, counts):
    tag = _svg_local(el.tag)
    if tag in ("metadata", "defs", "style", "title", "desc",
               "namedview"):
        if tag == "style":
            counts["style"] = counts.get("style", 0) + 1
        return
    if tag == "g":
        payload = el.get("data-reach")
        if payload:
            got = roundtrip.decode(payload)
            value = got.get("element") if isinstance(got, dict) else None
            if isinstance(value, dict):
                page["elements"].append(model.normalize_element(
                    value, "SVG round-trip element"))
                counts["metadata"] += 1
                return
        inner = _mat_mul(_svg_transform(el.get("transform"), report),
                         matrix)
        for child in list(el):
            _svg_walk(child, page, report, inner, counts)
        return
    if tag == "rect":
        if el.get("data-reach-background"):
            return
        w = el.get("width") or ""
        h = el.get("height") or ""
        if str(w).strip() == "100%" and str(h).strip() == "100%":
            return
        got = _svg_rect(el, matrix, report)
        if got:
            page["elements"].append(model.normalize_element(
                got, "SVG rectangle"))
            counts["approx"] += 1
        return
    if tag in ("ellipse", "circle"):
        got = _svg_ellipse(el, matrix, report)
        if got:
            page["elements"].append(model.normalize_element(
                got, "SVG ellipse"))
            counts["approx"] += 1
        return
    if tag == "polygon" or tag == "polyline":
        pts = [_svg_num(v) for v in
               re.split(r"[,\s]+", (el.get("points") or "").strip())
               if v]
        pairs = [[pts[k], pts[k + 1]] for k in range(0, len(pts) - 1, 2)]
        if not pairs:
            return
        pairs = [_mat_apply(matrix, p[0], p[1]) for p in pairs]
        closed = tag == "polygon"
        stroke = _svg_colour(_svg_prop(el, "stroke", "#1e1e1e"), report)
        fill = _svg_colour(_svg_prop(el, "fill", "none"), report)
        page["elements"].append(model.normalize_element({
            "id": "svg-poly-%d" % id(el), "type": "path",
            "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
            "strokeColor": stroke or "transparent",
            "backgroundColor": fill or "transparent",
            "strokeWidth": _svg_num(_svg_prop(el, "stroke-width", "1.5"),
                                   1.5),
            "opacity": _svg_opacity(el, report), "points": pairs,
            "closed": closed,
        }, "SVG polygon"))
        counts["approx"] += 1
        return
    if tag in ("path", "line"):
        if tag == "line":
            d = "M %s %s L %s %s" % (
                el.get("x1", "0"), el.get("y1", "0"),
                el.get("x2", "0"), el.get("y2", "0"))
        else:
            d = el.get("d") or ""
        pts, closed, moves = _svg_path(d, report)
        if not pts:
            return
        pts = [_mat_apply(matrix, p[0], p[1]) for p in pts]
        fill = _svg_colour(_svg_prop(el, "fill", "none"), report)
        stroke = _svg_colour(_svg_prop(el, "stroke", "#1e1e1e"), report)
        kind = "path" if (closed or fill) else "freedraw"
        page["elements"].append(model.normalize_element({
            "id": "svg-path-%d" % id(el), "type": kind,
            "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
            "strokeColor": stroke or "transparent",
            "backgroundColor": fill or "transparent",
            "strokeWidth": _svg_num(_svg_prop(el, "stroke-width", "1.5"),
                                   1.5),
            "opacity": _svg_opacity(el, report), "points": pts,
        }, "SVG path"))
        if kind == "path":
            page["elements"][-1]["closed"] = bool(closed or fill)
        counts["approx"] += 1
        return
    if tag == "text":
        got = _svg_text(el, matrix, report)
        if got:
            page["elements"].append(model.normalize_element(
                got, "SVG text"))
            counts["approx"] += 1
        return
    if tag == "image":
        href = el.get("{http://www.w3.org/1999/xlink}href") or \
            el.get("href")
        if el.get("data-reach-background"):
            if href:
                page["background"] = {"type": "image", "file": href}
            return
        got = _svg_image(el, matrix, report)
        if got:
            page["elements"].append(model.normalize_element(
                got, "SVG image"))
            counts["approx"] += 1
        return
    counts["unknown"][tag] = counts["unknown"].get(tag, 0) + 1


def _svg_page_size(root):
    w = _svg_num(root.get("width"), 0.0)
    h = _svg_num(root.get("height"), 0.0)
    box = root.get("viewBox")
    if box:
        vals = [_svg_num(v) for v in re.split(r"[,\s]+", box.strip())
                if v]
        if len(vals) == 4:
            if w <= 0:
                w = vals[2]
            if h <= 0:
                h = vals[3]
    if w <= 0 or h <= 0:
        return 1123.0, 1587.0
    return float(w), float(h)


def read_svg(path):
    report = Report("svg")
    try:
        with open(path, "rb") as f:
            raw = f.read()
        root = ET.fromstring(raw)
    except (OSError, ET.ParseError) as exc:
        raise model.NoteError("%s is not readable SVG: %s"
                              % (os.path.basename(path), exc))
    if _svg_local(root.tag) != "svg":
        raise model.NoteError("%s has no <svg> root"
                              % os.path.basename(path))
    width, height = _svg_page_size(root)
    page = {"page": {"width": width, "height": height},
            "layout": "canvas", "background": None, "elements": []}
    payload = None
    for el in root.iter():
        if _svg_local(el.tag) == "metadata" and \
                el.get("id") == "reach-roundtrip":
            payload = roundtrip.decode(el.text or "")
            break
    counts = {"metadata": 0, "approx": 0, "unknown": {}, "style": 0}
    for child in list(root):
        _svg_walk(child, page, report, [1, 0, 0, 1, 0, 0], counts)
    if payload:
        roundtrip.restore_page(page, payload, report)
    if not page["elements"] and not page.get("background"):
        raise model.NoteError("%s holds no drawable element"
                              % os.path.basename(path))
    if counts["metadata"]:
        report.exact("round-trip elements",
                     "%d element(s) restored exactly from their "
                     "embedded reach payload" % counts["metadata"])
    if counts["approx"]:
        report.approx("svg geometry",
                      "%d element(s) read from visible SVG geometry; "
                      "curves are flattened, transforms are applied as "
                      "a bounding box and CSS is not evaluated"
                      % counts["approx"])
    if counts["style"]:
        report.lost("css", "an SVG stylesheet was not evaluated")
    if counts["unknown"]:
        report.lost("elements", "SVG element(s) with no mapping: %s"
                    % ", ".join(sorted(counts["unknown"])))
    doc = {"type": model.KIND, "version": model.VERSION,
           "title": os.path.splitext(os.path.basename(path))[0],
           "pages": [page]}
    report.exact("page", "%d SVG element(s) read" % len(page["elements"]))
    return model.stamp(model.validate(doc), "svg",
                       os.path.basename(path), raw,
                       report.as_list()), report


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
