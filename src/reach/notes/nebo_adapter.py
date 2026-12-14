"""Nebo / MyScript Notes `.nebo`: the BINK v5 ink container.

A `.nebo` file is a zip with ``rel.json`` (page ids), ``meta.json``
(application and document metadata), and a folder per page holding
``ink.bink``, ``page.bdom``, ``meta.json`` and ``style.css``. BINK v5
stores each stroke as a first point in millimetres, first-difference
`i16` arrays for X and Y (500 units per millimetre), and one force
byte per point. A tag table after the strokes names brushes, styling
CSS and recognition spans.

The reader maps BINK strokes to canonical `freedraw` elements: mm to
points, force to pressure, the brush tag to width, and `.STYLE` CSS to
colour, opacity and highlighter state. Page extent is millimetres.
Unmapped zip members are kept as opaque page objects so a writer can
put them back. Recognition tags are declared rather than guessed.

The writer emits BINK v5 strokes with a tag table and the container
JSON. Text, images, arbitrary metadata and foreign objects ride in the
sidecar; the visible BINK carries ink only, which is what the format
shows. `page.bdom`/`index.bdom` are minimal reach-authored shells, not
app-accepted documents; the app acceptance check is separate.

Format facts are adapted from the MIT-licensed inkterop Nebo reader
(`core/src/inkterop/formats/nebo/reader.py`), whose fixture is CC0.
"""
import base64
import json
import math
import os
import re
import struct
import time
import uuid
import zipfile

from . import model
from ._draw import outline
from .fidelity import Report
from .registry import Adapter, register

MM_TO_PT = 72.0 / 25.4
DELTA_UNITS_PER_MM = 500.0
APPLE_EPOCH = 978307200
F_PRESSURE = 1
TOOL_PEN = 1
TOOL_HIGHLIGHTER = 0
STYLE_PEN = 0
STYLE_HIGHLIGHTER = 1
FORMAT_ID = "nebo"

_BRUSH_RE = re.compile(r"^(?:pen|brush)-(\d{3,4})$")
_COLOR_RE = re.compile(r"color:\s*#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?")
_SENSITIVITY_RE = re.compile(
    r"-myscript-pen-pressure-sensitivity:\s*([\d.]+)")


class _Cursor:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def unpack(self, fmt):
        try:
            values = struct.unpack_from(fmt, self.data, self.pos)
        except struct.error as exc:
            raise ValueError("truncated BINK at 0x%x" % self.pos) from exc
        self.pos += struct.calcsize(fmt)
        return values

    def u8(self):
        return self.unpack("<B")[0]

    def u16(self):
        return self.unpack("<H")[0]

    def u32(self):
        return self.unpack("<I")[0]

    def u64(self):
        return self.unpack("<Q")[0]

    def f32(self):
        return self.unpack("<f")[0]

    def raw(self, size):
        if self.pos + size > len(self.data):
            raise ValueError("truncated BINK at 0x%x" % self.pos)
        value = self.data[self.pos:self.pos + size]
        self.pos += size
        return value

    def string(self, limit=4096):
        size = self.u32()
        if size > limit:
            raise ValueError("implausible string length")
        return self.raw(size).decode("utf-8", "replace")


def parse_bink(data):
    """Parse a BINK v5 blob into ``{"strokes": [...], "tags": [...]}``."""
    if data[:5] != b"BINK\x00":
        raise model.NoteError("not a BINK stream")
    cursor = _Cursor(data)
    cursor.pos = 5
    version = cursor.u32()
    if version != 5:
        raise model.NoteError("unsupported BINK version %d" % version)
    cursor.u8()
    cursor.u32()
    channels = []
    for _ in range(cursor.u32()):
        name = cursor.string(64)
        cursor.raw(4)
        unit = cursor.string(64) if cursor.u32() else None
        channels.append((name, unit))
    cursor.raw(cursor.u32())
    cursor.u32()
    cursor.u32()
    cursor.u32()
    cursor.u8()
    count = cursor.u32()
    strokes = []
    for record in range(count):
        flags = cursor.u32()
        if flags == 0xFFFFFFFF:
            continue
        if flags != 0x80000000:
            raise model.NoteError("unexpected BINK stroke flags 0x%08x"
                                  % flags)
        stamp = cursor.u64()
        x0, y0 = cursor.f32(), cursor.f32()
        cursor.u32()
        cursor.u16()
        points = cursor.u32()
        if not 0 < points < 1_000_000:
            raise model.NoteError("implausible BINK point count")
        dx = struct.unpack_from("<%dh" % points, cursor.raw(2 * points))
        dy = struct.unpack_from("<%dh" % points, cursor.raw(2 * points))
        force = list(cursor.raw(points))
        xs, ys, running_x, running_y = [], [], x0, y0
        for index in range(points):
            running_x += dx[index] / DELTA_UNITS_PER_MM
            running_y += dy[index] / DELTA_UNITS_PER_MM
            xs.append(running_x)
            ys.append(running_y)
        strokes.append({"record": record, "stamp": stamp, "x": xs,
                        "y": ys, "force": force})
    tags = []
    try:
        cursor.u32()
        tag_count = cursor.u32()
        cursor.u8()
        for index in range(tag_count):
            if index > 0:
                cursor.u32()
                cursor.u32()
                cursor.u32()
            name = cursor.string(256)
            groups = []
            for _ in range(cursor.u32()):
                cursor.u16()
                start = cursor.u16()
                first = cursor.u32()
                cursor.raw(2)
                end = cursor.u16()
                last = cursor.u32()
                groups.append((first, last, (start, end)))
            text = cursor.string(65536)
            for first, last, span in groups:
                tags.append({"name": name, "first": min(first, last),
                             "last": max(first, last), "span": span,
                             "text": text})
    except ValueError:
        pass
    return {"version": version, "channels": channels,
            "strokes": strokes, "tags": tags}


def _style_of(css):
    out = {}
    match = _COLOR_RE.search(css or "")
    if match:
        rgb = int(match.group(1), 16)
        out["color"] = "#%02x%02x%02x" % (
            (rgb >> 16) & 255, (rgb >> 8) & 255, rgb & 255)
        out["alpha"] = int(match.group(2), 16) / 255.0 \
            if match.group(2) else 1.0
    match = _SENSITIVITY_RE.search(css or "")
    if match:
        out["sensitivity"] = float(match.group(1))
    match = re.search(r"font-size:\s*([\d.]+)", css or "")
    if match:
        try:
            out["font_size"] = float(match.group(1))
        except ValueError:
            pass
    return out


def _diagram(tags):
    for tag in tags:
        if tag["name"] != "DIAGRAM" or not tag["text"]:
            continue
        try:
            value = json.loads(tag["text"])
        except (ValueError, TypeError):
            continue
        if isinstance(value, dict):
            return value
    return None


def _stroke_to_element(stroke, tags, number):
    names = [tag["name"] for tag in tags]
    style = {}
    for tag in tags:
        if tag["name"] == ".STYLE" and tag["text"]:
            style.update(_style_of(tag["text"].strip('"')))
    brush = next((name for name in names if _BRUSH_RE.match(name)), None)
    highlighter = "HIGHLIGHT_STROKES" in names
    width_mm = None
    if brush:
        match = _BRUSH_RE.match(brush)
        if match:
            width_mm = int(match.group(1)) / 100.0
    if width_mm is None:
        width_mm = 5.0 if highlighter else 0.25
    points = [[round(x * MM_TO_PT, 2), round(y * MM_TO_PT, 2)]
              for x, y in zip(stroke["x"], stroke["y"])]
    diagram = _diagram(tags)
    shape = str(diagram.get("DWShape") or "") if diagram else ""
    colour = style.get("color", "#000000")
    opacity = max(0, min(100, round(style.get("alpha", 1.0) * 100)))
    if shape == "text" and str(diagram.get("DWLabel") or "").strip():
        label = str(diagram.get("DWLabel")).strip()
        frame = diagram.get("DWFrame")
        if isinstance(frame, (list, tuple)) and len(frame) == 4:
            x, y, w, h = (float(value) for value in frame)
        else:
            xs = [point[0] for point in points]
            ys = [point[1] for point in points]
            x, y = min(xs), min(ys)
            w, h = max(xs) - x, max(ys) - y
        size = float(diagram.get("DWFontSize")
                     or style.get("font_size") or max(10.0, h * 0.7))
        return {
            "id": "nebo-text-%d" % number, "type": "text",
            "x": round(x, 2), "y": round(y, 2),
            "width": round(max(20.0, w), 2),
            "height": round(max(12.0, h), 2), "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "text": label, "fontSize": round(max(4.0, min(200.0, size)), 2),
            "opacity": opacity,
            "runs": [{"text": label, "size": round(
                max(4.0, min(200.0, size)), 2), "color": colour}],
            "vendor": {"name": FORMAT_ID, "recognized": True,
                       "tags": names, "t0_us": stroke["stamp"]}}
    if shape in ("rectangle", "ellipse", "diamond"):
        xs = [point[0] for point in points]
        ys = [point[1] for point in points]
        return {
            "id": "nebo-shape-%d" % number, "type": shape,
            "x": round(min(xs), 2), "y": round(min(ys), 2),
            "width": round(max(xs) - min(xs), 2),
            "height": round(max(ys) - min(ys), 2), "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "strokeWidth": max(0.2, round(width_mm * MM_TO_PT, 3)),
            "opacity": opacity,
            "vendor": {"name": FORMAT_ID, "shape": shape,
                       "tags": names, "t0_us": stroke["stamp"]}}
    if shape in ("line", "arrow"):
        return {
            "id": "nebo-shape-%d" % number, "type": shape,
            "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "strokeWidth": max(0.2, round(width_mm * MM_TO_PT, 3)),
            "opacity": opacity, "points": points,
            "vendor": {"name": FORMAT_ID, "shape": shape,
                       "tags": names, "t0_us": stroke["stamp"]}}
    element = {
        "id": "nebo-ink-%d" % number, "type": "freedraw",
        "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
        "strokeColor": colour,
        "backgroundColor": "transparent",
        "strokeWidth": max(0.2, round(width_mm * MM_TO_PT, 3)),
        "opacity": opacity,
        "points": points,
        "pressures": [round(value / 255.0, 3)
                      for value in stroke["force"]],
        "pen": {"kind": "highlighter" if highlighter else "pen",
                "highlighter": highlighter,
                "name": brush or ("brush-0500" if highlighter
                                  else "pen-025")},
        "vendor": {"name": FORMAT_ID, "brush": brush,
                   "tags": names,
                   "t0_us": stroke["stamp"],
                   "pressure_sensitivity": style.get("sensitivity")},
    }
    return element


def _page_from_zip(archive, page_id, number, report):
    try:
        meta = json.loads(archive.read("pages/%s/meta.json" % page_id))
    except KeyError:
        meta = {}
    extent = meta.get("pageExtent") or [0, 0, 210, 297]
    width = (float(extent[2]) - float(extent[0])) * MM_TO_PT
    height = (float(extent[3]) - float(extent[1])) * MM_TO_PT
    elements = []
    try:
        ink = parse_bink(archive.read("pages/%s/ink.bink" % page_id))
    except (KeyError, model.NoteError):
        ink = {"strokes": [], "tags": []}
        report.lost("ink", "page %d has an unreadable ink.bink" % number)
    by_stroke = {}
    for tag in ink["tags"]:
        for record in range(tag["first"], tag["last"] + 1):
            by_stroke.setdefault(record, []).append(tag)
    for index, stroke in enumerate(ink["strokes"]):
        tags = by_stroke.get(stroke.get("record", index), [])
        element = _stroke_to_element(stroke, tags, len(elements) + 1)
        if element:
            elements.append(element)
    page = {
        "page": {"width": round(width, 2), "height": round(height, 2)},
        "layout": "canvas", "elements": elements,
        "frontmatter": {"neboTitle": str(meta.get("pageTitle")
                                          or "Page %d" % number)}}
    return page


def _densify(stroke):
    """Insert points so every i16 first difference fits (65 mm max)."""
    xs, ys, force = stroke["xs"], stroke["ys"], stroke["force"]
    out_x, out_y, out_f = [xs[0]], [ys[0]], [force[0]]
    for index in range(1, len(xs)):
        dx = (xs[index] - xs[index - 1]) * DELTA_UNITS_PER_MM
        dy = (ys[index] - ys[index - 1]) * DELTA_UNITS_PER_MM
        steps = max(1, int(math.ceil(max(abs(dx), abs(dy)) / 30000.0)))
        for step in range(1, steps + 1):
            ratio = step / steps
            out_x.append(xs[index - 1] +
                         (xs[index] - xs[index - 1]) * ratio)
            out_y.append(ys[index - 1] +
                         (ys[index] - ys[index - 1]) * ratio)
            out_f.append(round(force[index - 1] +
                               (force[index] - force[index - 1]) * ratio))
    return dict(stroke, xs=out_x, ys=out_y, force=out_f)


def _write_bink(strokes):
    """BINK v5 with X/Y/F/T channels and a style tag per stroke."""
    strokes = [_densify(stroke) for stroke in strokes]

    def text(value):
        raw = value.encode("utf-8")
        return struct.pack("<I", len(raw)) + raw

    out = bytearray(b"BINK\x00")
    out += struct.pack("<IBI", 5, 0, 1)
    out += struct.pack("<I", 4)
    for name, tag, unit in (("X", b"\x20\x04\x01\x00", "mm"),
                            ("Y", b"\x20\x04\x01\x00", "mm"),
                            ("F", b"\x20\x04\x01\x00", None),
                            ("T", b"\x20\x02\x01\x00", "ms")):
        out += text(name) + tag + struct.pack("<I", 1 if unit else 0)
        if unit:
            out += text(unit)
    out += struct.pack("<I", 0x44)
    out += struct.pack("<I", 4)
    for start, offset, length, tag in (
            (0, 0, 8, b"\x20\x04\x01\x00"),
            (4, 0, 8, b"\x20\x04\x01\x00"),
            (0, 8, 4, b"\x20\x04\x01\x00"),
            (0, 12, 4, b"\x20\x02\x01\x00")):
        out += struct.pack("<III", start, offset, length) + tag
    out += struct.pack("<II", 1000, 1000)
    out += struct.pack("<IBI", 3, 0, len(strokes))
    now = int(time.time() * 1_000_000)
    for stroke in strokes:
        xs, ys, force = stroke["xs"], stroke["ys"], stroke["force"]
        n = len(xs)
        out += struct.pack("<IQffIHI", 0x80000000, now,
                           xs[0], ys[0], 0x0C4910B9, 0, n)
        dx = [0] + [round((xs[i] - xs[i - 1]) * DELTA_UNITS_PER_MM)
                    for i in range(1, n)]
        dy = [0] + [round((ys[i] - ys[i - 1]) * DELTA_UNITS_PER_MM)
                    for i in range(1, n)]
        out += struct.pack("<%dh" % n, *dx)
        out += struct.pack("<%dh" % n, *dy)
        out += bytes(force)
        now += 1
    # tag table: one .STYLE and one brush record per stroke
    tags = []
    for index, stroke in enumerate(strokes):
        css = "color:#%s%02x;" % (
            stroke["colour"].lstrip("#"), round(stroke["alpha"] * 255))
        tags.append((".STYLE", index, index, css))
        tags.append((stroke["brush"], index, index, ""))
        if stroke.get("diagram"):
            tags.append(("DIAGRAM", index, index, json.dumps(
                stroke["diagram"], ensure_ascii=False)))
    out += struct.pack("<IIB", 0, len(tags), 0)
    for index, (name, first, last, value) in enumerate(tags):
        if index > 0:
            out += struct.pack("<III", 0, index, 0)
        out += text(name)
        out += struct.pack("<I", 1)
        out += struct.pack("<HH", 3, 0)
        out += struct.pack("<I", first)
        out += b"\x05\xff"
        out += struct.pack("<H", len(strokes[first]["xs"]) - 1)
        out += struct.pack("<I", last)
        out += text(value)
    return bytes(out)


def _element_stroke(element):
    kind = element.get("type")
    diagram = None
    if kind == "text":
        text = element.get("text")
        if text is None:
            text = "".join(span.get("text") or ""
                           for span in element.get("spans") or [])
        text = (text or "").strip()
        if not text:
            return None
        x = float(element.get("x") or 0)
        y = float(element.get("y") or 0)
        points = [(x, y)]
        pressures = [1.0]
        diagram = {
            "DWShape": "text", "DWLabel": text,
            "DWFrame": [x, y, float(element.get("width") or 0),
                        float(element.get("height") or 0)],
            "DWFontSize": float(element.get("fontSize") or 16)}
    else:
        points = outline(element)
        if len(points) < 2:
            return None
        pressures = element.get("pressures") or []
        if len(pressures) != len(points):
            pressures = [1.0] * len(points)
        if kind in ("rectangle", "ellipse", "diamond", "line", "arrow"):
            diagram = {"DWShape": kind}
    xs = [float(x) / MM_TO_PT for x, _y in points]
    ys = [float(y) / MM_TO_PT for _x, y in points]
    force = [max(0, min(255, round(float(p) * 255)))
             for p in pressures]
    colour = element.get("strokeColor") or "#000000"
    try:
        red, green, blue = (int(colour.lstrip("#")[i:i + 2], 16)
                            for i in (0, 2, 4))
        colour = "#%02x%02x%02x" % (red, green, blue)
    except (ValueError, IndexError):
        colour = "#000000"
    pen = element.get("pen") or {}
    highlighter = bool(pen.get("highlighter"))
    width = float(element.get("strokeWidth") or 0) or 1.5
    width_mm = max(0.05, width / MM_TO_PT)
    brush = pen.get("name")
    if not brush or not _BRUSH_RE.match(brush):
        brush = "brush-%04d" % round(width_mm * 100) if highlighter \
            else "pen-%03d" % max(1, round(width_mm * 100))
    return {"xs": xs, "ys": ys, "force": force,
            "colour": colour,
            "alpha": max(0.0, min(1.0, float(
                element.get("opacity", 100)) / 100.0)),
            "brush": brush, "diagram": diagram}


def _minimal_bdom(title, page_id):
    return (b"BDOM\x00\x02" + struct.pack("<I", len(title.encode()))
            + title.encode() + struct.pack("<I", len(page_id.encode()))
            + page_id.encode())


class Nebo(Adapter):
    name = "nebo"
    extensions = (".nebo",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "line", "arrow", "rectangle",
             "ellipse", "diamond", "text")
    blocks = True
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        if not zipfile.is_zipfile(path):
            return False
        try:
            with zipfile.ZipFile(path) as archive:
                names = set(archive.namelist())
            return "rel.json" in names and any(
                name.endswith("ink.bink") for name in names)
        except (OSError, zipfile.BadZipFile):
            return False

    def read(self, path):
        report = Report(self.name)
        try:
            archive = zipfile.ZipFile(path)
        except (OSError, zipfile.BadZipFile) as exc:
            raise model.NoteError("%s is not a readable .nebo zip: %s"
                                  % (os.path.basename(path), exc))
        with archive:
            try:
                rel = json.loads(archive.read("rel.json"))
                page_ids = list(rel.get("pages") or {})
            except (KeyError, ValueError):
                page_ids = sorted({name.split("/")[1]
                                   for name in archive.namelist()
                                   if name.startswith("pages/")})
            try:
                meta = json.loads(archive.read("meta.json"))
            except (KeyError, ValueError):
                meta = {}
            pages = []
            skipped = []
            for number, page_id in enumerate(page_ids, 1):
                page = _page_from_zip(archive, page_id, number, report)
                pages.append(page)
            mapped = {"rel.json", "meta.json", "index.bdom"}
            for name in archive.namelist():
                if name in mapped or name.endswith("/"):
                    continue
                if any(name.startswith("pages/%s/" % page_id)
                       and name.rsplit("/", 1)[-1] in (
                           "ink.bink", "meta.json") for page_id in page_ids):
                    continue
                try:
                    payload = archive.read(name)
                except KeyError:
                    continue
                page = pages[0] if pages else None
                if page is None:
                    continue
                page.setdefault("opaque", []).append({
                    "vendor": FORMAT_ID, "kind": "member", "name": name,
                    "blob": base64.b64encode(payload).decode("ascii")})
                skipped.append(name)
        if not pages:
            raise model.NoteError("the .nebo container holds no pages")
        title = str(meta.get("pageTitle") or
                    os.path.splitext(os.path.basename(path))[0])
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title, "pages": pages}
        report.exact("pages", "%d page(s)" % len(pages))
        texts = sum(1 for page in pages for e in page.get("elements") or []
                    if e.get("type") == "text")
        inks = sum(1 for page in pages for e in page.get("elements") or []
                   if e.get("type") != "text")
        if inks:
            report.exact("ink", "%d stroke or shape element(s)" % inks)
        if texts:
            report.exact("text", "%d recognized text element(s)" % texts)
        if skipped:
            report.approx("container members", "%d unmapped zip member(s) "
                          "kept as opaque objects" % len(skipped))
        report.approx("recognition", "recognized text labels and shape tags "
                      "are mapped; other recognition metadata is declared")
        report.approx("page structure", "page.bdom and index.bdom are not "
                      "interpreted; BINK ink, text tags and page meta are")
        with open(path, "rb") as handle:
            source = handle.read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), source,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes"):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as handle:
                handle.write(data)
            report.exact("container", "the original Nebo bytes (%d bytes)"
                         % len(data))
            return report
        pages = doc["pages"]
        page_ids = []
        objects = {}
        for number, page in enumerate(pages, 1):
            page_id = uuid.uuid4().hex[:8]
            page_ids.append(page_id)
            width = float((page.get("page") or {}).get("width") or 210)
            height = float((page.get("page") or {}).get("height") or 297)
            strokes = []
            for element in page.get("elements") or []:
                if element.get("type") not in self.draws:
                    continue
                stroke = _element_stroke(element)
                if stroke:
                    strokes.append(stroke)
            objects["pages/%s/ink.bink" % page_id] = _write_bink(strokes)
            extent = [0, 0, round(width / MM_TO_PT, 4),
                      round(height / MM_TO_PT, 4)]
            objects["pages/%s/meta.json" % page_id] = json.dumps(
                {"pageExtent": extent,
                 "pageTitle": (page.get("frontmatter") or {}).get(
                     "neboTitle") or ("Page %d" % number)},
                ensure_ascii=False).encode("utf-8")
            objects["pages/%s/page.bdom" % page_id] = _minimal_bdom(
                doc.get("title") or "reach", page_id)
            objects["pages/%s/style.css" % page_id] = (
                ".smartpen { color:#000000ff; font-size:6.66666666; }\n"
                ".component-brush { -myscript-pen-brush:Highlighter; "
                "-myscript-pen-width:5.0; }\n").encode("utf-8")
        objects["rel.json"] = json.dumps(
            {"pages": {page_id: {"version": 5}
                       for page_id in page_ids}}, indent=1).encode("utf-8")
        objects["meta.json"] = json.dumps(
            {"Application_Version": "reach notes",
             "Document_Version": "2.0",
             "pageTitle": doc.get("title") or "reach",
             "pageHasContent": True, "pageValid": True},
            ensure_ascii=False).encode("utf-8")
        objects["index.bdom"] = _minimal_bdom(
            doc.get("title") or "reach", page_ids[0] if page_ids else "")
        # Put back opaque members a Nebo reader kept, unless reach wrote
        # a member of the same name.
        for page in pages:
            for opaque in page.get("opaque") or []:
                if opaque.get("vendor") != FORMAT_ID or \
                        opaque.get("kind") != "member":
                    continue
                name = opaque.get("name")
                if not name or name in objects:
                    continue
                try:
                    objects[name] = base64.b64decode(
                        opaque.get("blob") or "", validate=True)
                except (ValueError, TypeError):
                    continue
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, payload in objects.items():
                archive.writestr(name, payload)
        report.exact("container", "a BINK v5 zip with %d page(s)"
                     % len(pages))
        strokes = sum(1 for p in pages for e in p.get("elements") or []
                      if e.get("type") in self.draws)
        report.exact("ink", "%d stroke(s) as BINK ink" % strokes)
        report.needs_sidecar = True
        report.approx("sidecar", "text, images, blocks, page metadata "
                      "and foreign objects ride in the sidecar")
        return report


register(Nebo())
