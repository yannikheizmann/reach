"""Notability `.ntb` (the modern Mac/iPad export), read.

A `.ntb` is a stored zip whose `noteBundle` member is a FlatBuffers
op log: a root table with a vector of operation tables, one of
which (type 15) adds a stroke. A stroke table names its tool, colour
and base width and carries a point blob of fitted cubic Bézier
chains, coordinates relative to a first anchor, either as f16 or as
f32 (`coord_fmt`), each segment with a width multiplier.

reach reads the strokes (flattening each cubic at four samples and
carrying the width multipliers), the title and page size when the
document-metadata op is present, and keeps the colour and opacity.
Text, images, PDF backgrounds and audio are not mapped, nor is the
partial-erase mask PencilKit-style edits would need; those are
declared. The op-log semantics beyond create + add-stroke are
untested by any public corpus, so an op type this reader does not
know is counted and reported.
"""
import os
import struct
import zipfile

from . import flatbuf, model, policy
from ._draw import arrow_head_strokes, outline
from .fidelity import Report
from .registry import Adapter, register

TOOLS = {1: "pencil", 2: "highlighter"}


def half(raw):
    """Decode an IEEE 754 half float."""
    v = struct.unpack("<H", raw)[0]
    sign = -1.0 if v & 0x8000 else 1.0
    exp = (v >> 10) & 0x1F
    frac = v & 0x3FF
    if exp == 0:
        return sign * frac / 1024.0 * 2.0 ** -14
    if exp == 31:
        return float("inf") if frac else float("nan")
    return sign * (1 + frac / 1024.0) * 2.0 ** (exp - 15)


def _point_pair(buf, pos, fmt):
    if fmt == 0:
        return (half(buf[pos:pos + 2]), half(buf[pos + 2:pos + 4]))
    return struct.unpack_from("<ff", buf, pos)


def stroke_points(blob):
    """[(x, y, width multiplier)] of one point blob, plus the final
    tail multiplier. Flattens each cubic at four samples."""
    if len(blob) < 8:
        return []
    fmt = blob[0]
    count = struct.unpack_from("<H", blob, 1)[0]
    # u8 fmt, u16 count, u8 3, u32 0, (fmt 1: u32 0)
    i = 12 if fmt == 1 else 8
    coord = 4 if fmt == 1 else 2
    rec = 7 + 6 * coord
    out = []
    x = y = 0.0
    for seg in range(max(0, count - 1)):
        base = i + seg * rec
        if base + rec > len(blob):
            break
        mult = half(blob[base:base + 2])
        p = base + 7
        c1 = _point_pair(blob, p, fmt)
        c2 = _point_pair(blob, p + 2 * coord, fmt)
        end = _point_pair(blob, p + 4 * coord, fmt)
        for k in range(1, 5):
            t = k / 4
            u = 1 - t
            bx = (u ** 3 * x + 3 * u * u * t * (x + c1[0])
                  + 3 * u * t * t * (x + c2[0]) + t ** 3 * (x + end[0]))
            by = (u ** 3 * y + 3 * u * u * t * (y + c1[1])
                  + 3 * u * t * t * (y + c2[1]) + t ** 3 * (y + end[1]))
            out.append((bx, by, mult))
        x += end[0]
        y += end[1]
    if not out:
        out.append((0.0, 0.0, 1.0))
    return out


class Ntb(Adapter):
    name = "ntb"
    extensions = (".ntb",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") and b"noteBundle" in head

    def read(self, path):
        report = Report(self.name)
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a zip: %s"
                                  % (os.path.basename(path), e))
        with z:
            if "noteBundle" not in z.namelist():
                raise model.NoteError("no noteBundle in %s"
                                      % os.path.basename(path))
            buf = z.read("noteBundle")
        try:
            root = flatbuf.root(buf)
        except (struct.error, IndexError) as e:
            raise model.NoteError("%s: unreadable noteBundle: %s"
                                  % (os.path.basename(path), e))
        title = None
        page_size = None
        ops = flatbuf.vector_tables(buf, root, 6)
        strokes = []
        known = {1, 3, 15}
        unknown = {}
        elements = []
        for op in ops:
            op_type = flatbuf.field(buf, op, 4, 1, "<B")
            if op_type not in known:
                unknown[op_type] = unknown.get(op_type, 0) + 1
            payload = _ref(buf, op, 5)
            if payload is None:
                continue
            if op_type == 1:
                title = _title(buf, payload) or title
                page_size = _page_size(buf, payload) or page_size
                continue
            if op_type != 15:
                continue
            strokes.append(payload)
        for si, payload in enumerate(strokes, 1):
            origin = flatbuf.raw_field(buf, payload, 1, 8)
            if origin is None:
                continue
            ox, oy = struct.unpack("<ff", origin)
            tool = flatbuf.field(buf, payload, 4, 1, "<B")
            colour_raw = flatbuf.raw_field(buf, payload, 7, 4) or b"\x00\x00\x00\xff"
            r, g, b, a = colour_raw
            width = flatbuf.field(buf, payload, 8, 4, "<f") or 2.0
            got = flatbuf.vector(buf, payload, 9)
            if not got:
                continue
            start, n = got
            blob = buf[start:start + n]
            pts = stroke_points(blob)
            if len(pts) < 2:
                continue
            points = [[round(ox + x, 2), round(oy + y, 2)]
                      for x, y, _m in pts]
            widths = [round(max(0.1, width * m), 3) for _x, _y, m in pts]
            el = {"id": "ntb-%d" % si, "type": "freedraw", "x": 0,
                  "y": 0, "width": 0, "height": 0, "angle": 0,
                  "strokeColor": "#%02x%02x%02x" % (r, g, b),
                  "backgroundColor": "transparent",
                  "strokeWidth": widths[0], "opacity": 100,
                  "points": points, "widths": widths,
                  "pen": {"kind": TOOLS.get(tool, "pen"),
                          "highlighter": tool == 2}}
            if a < 255:
                el["opacity"] = round(a / 255 * 100)
            elements.append(model.normalize_element(
                el, "ntb stroke %d" % si))
        if not elements:
            raise model.NoteError("the note bundle holds no stroke "
                                  "reach reads")
        xs = [p[0] for e in elements for p in e["points"]]
        ys = [p[1] for e in elements for p in e["points"]]
        if page_size:
            width, height = page_size
        else:
            width = max(612.0, (max(xs) - min(xs)) + 80)
            height = max(792.0, (max(ys) - min(ys)) + 80)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title or os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": width, "height": height},
                          "layout": "canvas", "background": None,
                          "elements": elements}]}
        report.exact("strokes", "%d stroke(s), colours, widths and "
                     "tool families" % len(elements))
        report.approx("geometry", "Bézier chains are flattened at four "
                      "samples per segment; control points are read as "
                      "relative to each segment's start")
        if unknown:
            report.lost("operations", "op types with no reader: %s"
                        % ", ".join(str(k) for k in sorted(unknown)))
        report.lost("objects", "text, images, PDF backgrounds and audio "
                    "in the op log are not mapped")
        report.lost("erase masks", "partial erases are not represented")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


    def write(self, doc, path):
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        page = pages[0]
        strokes = []
        for e in page["elements"]:
            pts = outline(e)
            if len(pts) >= 2:
                strokes.append((pts, e))
            if e["type"] == "arrow":
                for head in arrow_head_strokes(
                        pts, e.get("strokeWidth")):
                    if len(head) >= 2:
                        strokes.append((head, e))
        if not strokes:
            raise model.NoteError("modern Notability needs at least "
                                  "one stroke")
        ops = []
        objects = []
        for pts, e in strokes:
            blob = flatbuf.bytes_obj(_point_blob(pts))
            colour = e.get("strokeColor") or "#1e1e1e"
            if not (isinstance(colour, str) and colour.startswith("#")
                    and len(colour) == 7):
                colour = "#1e1e1e"
            try:
                rgb = bytes(int(colour[i:i + 2], 16)
                            for i in (1, 3, 5))
            except ValueError:
                rgb = b"\x1e\x1e\x1e"
            alpha = int(round(max(0, min(100, float(
                e.get("opacity", 100)))) / 100.0 * 255))
            tool = 2 if (e.get("pen") or {}).get("highlighter") else 1
            stroke = flatbuf.table_obj(
                f1=("s8", struct.pack("<ff", pts[0][0], pts[0][1])),
                f4=("u8", tool),
                f7=("s4", rgb + bytes([alpha])),
                f8=("f32", float(e.get("strokeWidth") or 2.0)),
                f9=("ref", blob))
            op = flatbuf.table_obj(f4=("u8", 15), f5=("ref", stroke))
            ops.append(op)
            objects.extend([op, stroke, blob])
        vector = flatbuf.vector_obj(ops)
        root = flatbuf.table_obj(f6=("ref", vector))
        bundle = flatbuf.build([vector] + objects, root)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("version", "1")
            z.writestr("manifest.json", '{"appVersion": "reach"}')
            z.writestr("noteBundle", bundle)
        report.exact("strokes", "%d stroke(s), colours and nominal "
                     "widths" % len(strokes))
        report.approx("geometry", "polyline segments are written as "
                      "cubics; the exact points ride in the sidecar")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: this "
                        "writer emits one note bundle" % (len(pages) - 1))
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") for e in page["elements"])
        shaped = any(e["type"] not in ("freedraw", "path")
                     or e.get("closed") for e in page["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "the op log stores one width per "
                          "stroke; the exact points and channels ride "
                          "in the sidecar")
        return report


def _point_blob(points):
    """A point blob the reader can decode: one cubic per polyline
    segment, control points relative to the segment start."""
    out = bytearray(b"\x00" + struct.pack("<H", len(points))
                    + b"\x03" + struct.pack("<I", 0))
    for i in range(len(points) - 1):
        x0, y0 = float(points[i][0]), float(points[i][1])
        x1, y1 = float(points[i + 1][0]), float(points[i + 1][1])
        dx, dy = x1 - x0, y1 - y0
        out += struct.pack("<e", 1.0)
        out += struct.pack("<e", 1.0)
        out += b"\xff" + struct.pack("<H", 0)
        out += struct.pack("<e", dx / 3.0)
        out += struct.pack("<e", dy / 3.0)
        out += struct.pack("<e", 2.0 * dx / 3.0)
        out += struct.pack("<e", 2.0 * dy / 3.0)
        out += struct.pack("<e", dx)
        out += struct.pack("<e", dy)
    return bytes(out)

def _title(buf, payload):
    sub = _ref(buf, payload, 0)
    if sub is None:
        return None
    inner = _ref(buf, sub, 0)
    if inner is None:
        return None
    n = struct.unpack_from("<I", buf, inner)[0]
    return buf[inner + 4:inner + 4 + n].decode("utf-8", "replace")


def _page_size(buf, payload):
    sub = _ref(buf, payload, 1)
    if sub is None:
        return None
    raw = flatbuf.raw_field(buf, sub, 3, 8)
    if raw is None:
        return None
    w, h = struct.unpack("<ff", raw)
    return (w, h) if w > 0 and h > 0 else None


def _ref(buf, table, index):
    vt = flatbuf._vtable(buf, table)
    vtsize = struct.unpack_from("<H", buf, vt)[0]
    slot = 4 + 2 * index
    if slot + 2 > vtsize:
        return None
    off = struct.unpack_from("<H", buf, vt + slot)[0]
    if not off:
        return None
    at = table + off
    return at + struct.unpack_from("<I", buf, at)[0]


register(Ntb())
