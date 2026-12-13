"""reMarkable v6 (`.rm`): the scene format of the tablet.

One `.rm` file is one page: a sequence of tagged blocks, each a
length-prefixed record, holding lines (strokes) whose points carry
x, y, speed, direction, width and pressure, plus a root text block
for typed text. A notebook is a folder with `<page>.rm` files, a
`.content` JSON naming their order and template, and `.metadata`
with the visible name.

The format is documented by the public rmscene work (MIT) and by
Inkterop's format notes; this reader follows the v6 block layout,
keeps the stored per-point widths (do not re-derive them from
pressure), keeps rgba colours when the file carries them, and
declares what it does not carry: layer structure, group anchors,
the template's drawn art (the ruling name is kept), and the exact
palette when a stroke only names a pen colour.
"""
import json
import os
import struct

from . import model
from .fidelity import Report
from .registry import Adapter, register

HEADER = b"reMarkable .lines file, version=6          "

#: rmscene's PenColor, to the palette rmc renders; approximated
#: unless the stroke carries rgba
PALETTE = {0: "#000000", 1: "#909090", 2: "#ffffff", 3: "#ffff00",
           4: "#00ff00", 5: "#ffc0cb", 6: "#0000ff", 7: "#ff0000",
           8: "#7d7d7d", 9: "#ffff00", 10: "#00ff00", 11: "#00ffff",
           12: "#ff00ff", 13: "#ffff00"}

#: the pen families rmscene names; the stored width governs drawing
TOOLS = {0: "paintbrush", 1: "paintbrush", 2: "pencil", 3: "pencil",
         4: "highlighter", 5: "highlighter", 6: "fineliner",
         7: "fineliner", 8: "ballpoint", 9: "ballpoint",
         10: "marker", 11: "marker", 12: "mechanical-pencil",
         13: "mechanical-pencil", 21: "calligraphy", 23: "shader"}
ERASERS = (14, 15)


class _Reader:
    def __init__(self, data):
        self.data = data
        self.i = 0

    def bytes(self, n):
        out = self.data[self.i:self.i + n]
        if len(out) != n:
            raise EOFError
        self.i += n
        return out

    def u8(self):
        return struct.unpack("<B", self.bytes(1))[0]

    def u16(self):
        return struct.unpack("<H", self.bytes(2))[0]

    def u32(self):
        return struct.unpack("<I", self.bytes(4))[0]

    def f32(self):
        return struct.unpack("<f", self.bytes(4))[0]

    def f64(self):
        return struct.unpack("<d", self.bytes(8))[0]

    def varuint(self):
        shift = result = 0
        while True:
            b = self.u8()
            result |= (b & 0x7F) << shift
            shift += 7
            if not b & 0x80:
                return result

    def tag(self, index=None, kind=None):
        pos = self.i
        x = self.varuint()
        idx, typ = x >> 4, x & 0xF
        if (index is not None and idx != index) or \
                (kind is not None and typ != kind):
            self.i = pos
            raise ValueError("tag")
        return idx, typ

    def crdt(self):
        return (self.u8(), self.varuint())


KIND_ID, KIND_LEN, KIND_F64, KIND_F32, KIND_U8 = 0xF, 0xC, 0x8, 0x4, 0x1


def _subblock(r):
    r.tag(kind=KIND_LEN)
    length = r.u32()
    return r.i + length


def _read_item(r, block_end):
    r.tag(1, KIND_ID)
    r.crdt()
    r.tag(2, KIND_ID)
    item = r.crdt()
    r.tag(3, KIND_ID)
    r.crdt()
    r.tag(4, KIND_ID)
    r.crdt()
    r.tag(5, KIND_F32)
    deleted = r.u32()
    value = None
    if r.i < block_end:
        end = _subblock(r)
        kind = r.u8()
        if kind == 0x03:
            r.tag(1, KIND_F32)
            tool = int(r.u32())
            r.tag(2, KIND_F32)
            colour = int(r.u32())
            r.tag(3, KIND_F64)
            thickness = r.f64()
            r.tag(4, KIND_F32)
            r.f32()
            points_end = _subblock(r)
            v2 = (points_end - r.i) % 0x0E == 0 and \
                (points_end - r.i) // 0x0E > 0
            size = 0x0E if v2 else 0x18
            points = []
            while r.i < points_end:
                if size == 0x0E:
                    x, y = r.f32(), r.f32()
                    speed = r.u16()
                    width = r.u16()
                    direction = r.u8()
                    pressure = r.u8()
                else:
                    x, y = r.f32(), r.f32()
                    speed = r.f32() * 4
                    direction = 255 * r.f32() / 6.283185307179586
                    width = int(round(r.f32() * 4))
                    pressure = r.f32() * 255
                points.append({"x": x, "y": y, "width": width,
                               "pressure": pressure,
                               "direction": direction,
                               "speed": speed})
            r.i = points_end
            rgba = None
            while r.i < end:
                try:
                    idx, typ = r.tag()
                except ValueError:
                    r.i = end
                    break
                if idx == 6 and typ == KIND_ID:
                    r.crdt()
                elif idx == 7 and typ == KIND_ID:
                    r.crdt()
                elif idx == 8 and typ == KIND_F32:
                    packed = r.u32()
                    rgba = ((packed >> 16) & 0xFF,
                            (packed >> 8) & 0xFF,
                            packed & 0xFF,
                            (packed >> 24) & 0xFF)
                else:
                    r.i = end
                    break
            value = {"tool": tool, "colour": colour,
                     "thickness": thickness, "points": points,
                     "rgba": rgba}
        elif kind == 0x02:
            try:
                r.tag(2, KIND_ID)
                r.crdt()
            except ValueError:
                pass
        r.i = end
    return item, deleted, value


def _paper_size(r, block_end):
    """SceneInfo (0x0D): tag 5 holds a subblock of (width, height)."""
    size = None
    while r.i < block_end:
        try:
            idx, typ = r.tag()
        except (ValueError, EOFError):
            break
        if typ == KIND_LEN:
            n = r.u32()
            sub = r.i + n
            if idx == 5 and n >= 8:
                size = (r.u32(), r.u32())
            r.i = sub
        else:
            _skip_value(r, typ)
    return size


def _skip_value(r, typ):
    if typ == KIND_U8:
        r.u8()
    elif typ == KIND_F32:
        r.u32()
    elif typ == KIND_F64:
        r.f64()
    elif typ == KIND_ID:
        r.crdt()
    elif typ == KIND_LEN:
        end = _subblock(r)
        r.i = end


def parse_rm(data):
    """(lines, paper_size) of one page's .rm bytes."""
    if not data.startswith(HEADER):
        raise ValueError("not a version 6 .rm file")
    r = _Reader(data)
    r.i = len(HEADER)
    lines, paper = [], None
    skipped = {}
    while r.i + 8 <= len(data):
        start = r.i
        try:
            length = r.u32()
        except EOFError:
            break
        r.u8()                      # unknown, always 0
        r.u8()                      # min version
        current = r.u8()
        btype = r.u8()
        end = start + 8 + length          # length counts the payload
        if end > len(data) or end <= start:
            break
        try:
            if btype == 0x05:
                _item, deleted, value = _read_item(r, end)
                if value is not None and not deleted:
                    lines.append(value)
            elif btype == 0x0D:
                paper = _paper_size(r, end)
            else:
                skipped[btype] = skipped.get(btype, 0) + 1
        except (EOFError, ValueError, struct.error):
            pass
        r.i = end
    return lines, paper, skipped


class Remarkable(Adapter):
    name = "remarkable"
    extensions = (".rm",)
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(HEADER)

    def read(self, path):
        report = Report(self.name)
        if os.path.isdir(path):
            title, order = None, []
            content = os.path.join(path, ".content")
            if os.path.isfile(content):
                try:
                    meta = json.load(open(content, encoding="utf-8"))
                except ValueError:
                    meta = {}
                title = meta.get("visibleName")
                for pg in (meta.get("cPages") or {}).get("pages") or []:
                    if pg.get("deleted") is not None:
                        continue
                    order.append((pg.get("id"),
                                  (pg.get("template") or {}).get("value")))
                if not order:
                    order = [(f[:-3], None) for f in sorted(
                        os.listdir(path)) if f.endswith(".rm")]
            md = os.path.join(path, ".metadata")
            if title is None and os.path.isfile(md):
                try:
                    title = json.load(open(md, encoding="utf-8")).get(
                        "visibleName")
                except ValueError:
                    title = None
            pages = []
            for name, template in order:
                rm = os.path.join(path, name + ".rm")
                if not os.path.isfile(rm):
                    pages.append({"page": {"width": 1620,
                                           "height": 2160},
                                  "layout": "canvas",
                                  "background": None, "elements": []})
                    continue
                pages.append(_page(rm, template, report))
        else:
            pages = [_page(path, None, report)]
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title if os.path.isdir(path) else
               os.path.splitext(os.path.basename(path))[0],
               "pages": pages}
        report.exact("pages", "%d page(s)" % len(pages))
        report.approx("palette", "pen colours named by the enums map to "
                      "the public palette; a stroke with rgba keeps it")
        report.lost("templates", "a page's template is kept as its "
                    "ruling name; the drawn template art is not")
        report.lost("layers", "layer and group structure is flattened "
                    "into paint order")
        raw = open(path, "rb").read() if os.path.isfile(path) else None
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(os.path.normpath(path)),
                           raw, report.as_list()), report


def _page(rm, template, report):
    data = open(rm, "rb").read()
    try:
        lines, paper, skipped = parse_rm(data)
    except ValueError as e:
        raise model.NoteError("%s: %s" % (os.path.basename(rm), e))
    if skipped:
        report.lost("objects", "%d block(s) of kinds not read: %s"
                    % (sum(skipped.values()),
                       ", ".join("0x%02X" % k for k in sorted(skipped))))
    elements = []
    for i, line in enumerate(lines, 1):
        if line["tool"] in ERASERS:
            continue
        pts = line["points"]
        if len(pts) < 2:
            continue
        xs = [p["x"] for p in pts]
        ys = [p["y"] for p in pts]
        x0, y0 = min(xs), min(ys)
        widths = [max(0.25, p["width"] / 4.0) for p in pts]
        pressures = [p["pressure"] / 255.0 for p in pts]
        tool = line["tool"]
        pen = TOOLS.get(tool, "pen")
        colour = "#1e1e1e"
        if line.get("rgba"):
            r, g, b, a = line["rgba"]
            colour = "#%02x%02x%02x" % (r, g, b)
        elif line["colour"] in PALETTE:
            colour = PALETTE[line["colour"]]
        el = {"id": "rm-%d-%d-%.2f" % (i, tool, line.get("thickness", 0)),
              "type": "freedraw", "x": 0, "y": 0,
              "width": 0, "height": 0, "angle": 0,
              "strokeColor": colour,
              "backgroundColor": "transparent",
              "strokeWidth": widths[0], "opacity": 100,
              "points": [[round(p["x"], 2), round(p["y"], 2)]
                         for p in pts],
              "widths": [round(w, 3) for w in widths],
              "pressures": [round(pr, 3) for pr in pressures],
              "pen": {"kind": pen,
                      "highlighter": "highlighter" in pen}}
        if not line.get("rgba") and tool in (4, 5, 23):
            el["opacity"] = 45
        elements.append(model.normalize_element(
            el, "%s stroke %d" % (os.path.basename(rm), i)))
    xs = [p[0] for e in elements for p in e["points"]]
    ys = [p[1] for e in elements for p in e["points"]]
    if paper:
        width, height = paper
    else:
        width = max(1620, (max(xs) - min(xs) + 200) if xs else 1620)
        height = max(2160, (max(ys) - min(ys) + 200) if ys else 2160)
    ruling = None
    if template:
        t = template.lower()
        ruling = ("dotted" if "dot" in t else "lined" if "line" in t or
                  "rule" in t else "grid" if "grid" in t or "graph" in t
                  else "blank")
    return {"page": {"width": width, "height": height},
            "layout": "canvas", "background": None,
            "ruling": ruling, "elements": elements}


register(Remarkable())
