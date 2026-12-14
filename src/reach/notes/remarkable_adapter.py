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
import base64
import json
import os
import struct
import uuid

from . import flow, model, policy
from ._draw import arrow_head_strokes, outline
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


def _read_tagged_string(r, end):
    """A tagged string: varuint length, ascii flag, UTF-8 bytes."""
    try:
        length = r.varuint()
        r.u8()
        return r.bytes(length).decode("utf-8", "replace")
    except (EOFError, UnicodeDecodeError):
        r.i = end
        return ""


def _root_text(r, block_end):
    """(text, x, y, width) of a v6 root-text block."""
    try:
        r.tag(1, KIND_ID)
        r.crdt()
    except (EOFError, ValueError):
        return None
    text_parts = []
    pos_x = pos_y = 0.0
    width = 0.0
    while r.i < block_end:
        try:
            idx, typ = r.tag()
        except (EOFError, ValueError):
            break
        if typ == KIND_LEN:
            n = r.u32()
            end = r.i + n
            if idx == 2:
                # text items: nested subblocks 1 -> 1 -> items
                while r.i < end:
                    try:
                        i2, t2 = r.tag()
                    except (EOFError, ValueError):
                        break
                    if t2 != KIND_LEN:
                        _skip_value(r, t2)
                        continue
                    n2 = r.u32()
                    end2 = r.i + n2
                    if i2 == 1:
                        while r.i < end2:
                            try:
                                i3, t3 = r.tag()
                            except (EOFError, ValueError):
                                break
                            if t3 != KIND_LEN:
                                _skip_value(r, t3)
                                continue
                            n3 = r.u32()
                            end3 = r.i + n3
                            if i3 == 1:
                                try:
                                    count = r.varuint()
                                except EOFError:
                                    count = 0
                                for _ in range(count):
                                    try:
                                        i4, t4 = r.tag()
                                    except (EOFError, ValueError):
                                        break
                                    if t4 != KIND_LEN:
                                        _skip_value(r, t4)
                                        continue
                                    n4 = r.u32()
                                    end4 = r.i + n4
                                    while r.i < end4:
                                        try:
                                            i5, t5 = r.tag()
                                        except (EOFError, ValueError):
                                            break
                                        if t5 != KIND_LEN:
                                            _skip_value(r, t5)
                                            continue
                                        n5 = r.u32()
                                        end5 = r.i + n5
                                        if i5 == 6:
                                            text_parts.append(
                                                _read_tagged_string(r, end5))
                                        r.i = end5
                                    r.i = end4
                            r.i = end3
                    r.i = end2
            elif idx == 3:
                # final section: pos_x, pos_y f64
                try:
                    if end - r.i >= 16:
                        pos_x, pos_y = struct.unpack("<dd", r.bytes(16))
                except EOFError:
                    pass
            r.i = end
        elif typ == KIND_F32 and idx == 4:
            width = r.f32()
        else:
            _skip_value(r, typ)
    return "".join(text_parts), pos_x, pos_y, width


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
    lines, texts, paper = [], [], None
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
            elif btype == 0x07:
                text = _root_text(r, end)
                if text and text[0].strip():
                    texts.append(text)
            else:
                skipped[btype] = skipped.get(btype, 0) + 1
        except (EOFError, ValueError, struct.error):
            pass
        r.i = end
    return lines, texts, paper, skipped


class Remarkable(Adapter):
    name = "remarkable"
    extensions = (".rm",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text")
    blocks = True
    page_meta = ("ruling",)
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(HEADER)

    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes") and \
                not os.path.isdir(path):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as handle:
                handle.write(data)
            report.exact("page", "the original reMarkable bytes (%d bytes)"
                         % len(data))
            return report
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        title = doc.get("title") or "reach notebook"
        if os.path.isdir(path) or not path.lower().endswith(".rm"):
            os.makedirs(path, exist_ok=True)
            ids = []
            for pi, page in enumerate(pages, 1):
                pid = str(uuid.uuid4())
                ids.append((pid, page))
                with open(os.path.join(path, pid + ".rm"), "wb") as f:
                    f.write(_rm_page_bytes(page))
            content = {
                "visibleName": title,
                "cPages": {"pages": [
                    {"id": pid,
                     "template": {"value": _template(page)}}
                    for pid, page in ids]},
            }
            with open(os.path.join(path, ".content"), "w",
                      encoding="utf-8") as f:
                json.dump(content, f)
            with open(os.path.join(path, ".metadata"), "w",
                      encoding="utf-8") as f:
                json.dump({"visibleName": title,
                           "type": "DocumentType"}, f)
        else:
            with open(path, "wb") as f:
                f.write(_rm_page_bytes(pages[0]))
            if len(pages) > 1:
                report.lost("pages", "%d page(s) beyond the first: one "
                            ".rm file is one page" % (len(pages) - 1))
                report.needs_sidecar = True
        strokes = sum(len([e for e in p["elements"]
                           if e["type"] in ("freedraw", "path",
                                            "rectangle", "ellipse",
                                            "diamond", "line", "arrow")])
                      for p in pages)
        report.exact("pages", "%d page(s), %d stroke(s)" % (len(pages),
                                                           strokes))
        report.approx("palette", "a stroke carries rgba, so the colour "
                      "is exact; the pen enum is a family name")
        if any(p.get("ruling") for p in pages):
            report.exact("ruling", "%d page template(s) written as "
                         "the notebook template" % len(
                             [p for p in pages if p.get("ruling")]))
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") for p in pages
                       for e in p["elements"])
        shaped = any(e["type"] not in ("freedraw", "path")
                     or e.get("closed") for p in pages
                     for e in p["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "the point record stores width "
                          "and pressure; exact channels and shape types "
                          "ride in the sidecar")
        if any(p.get("blocks") for p in pages):
            report.needs_sidecar = True
            report.approx("blocks as text", "block structure and media "
                          "embeds ride in the sidecar; the .rm page "
                          "shows their text")
        return report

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
        lines, texts, paper, skipped = parse_rm(data)
    except ValueError as e:
        raise model.NoteError("%s: %s" % (os.path.basename(rm), e))
    if skipped:
        report.lost("objects", "%d block(s) of kinds not read: %s"
                    % (sum(skipped.values()),
                       ", ".join("0x%02X" % k for k in sorted(skipped))))
    elements = []
    blocks = []
    for text, tx, ty, twidth in texts:
        if tx or ty or twidth:
            elements.append(model.normalize_element({
                "id": "rm-text-%d" % (len(elements) + 1),
                "type": "text", "x": round(float(tx), 2),
                "y": round(float(ty), 2),
                "width": round(max(40.0, float(twidth) or 240.0), 2),
                "height": max(24.0, 22.0 * (text.count("\n") + 1)),
                "angle": 0, "strokeColor": "#1e1e1e",
                "backgroundColor": "transparent", "text": text,
                "fontSize": 16, "opacity": 100},
                "remarkable root text"))
        else:
            blocks.append({"id": "rm-text-%d" % (len(blocks) + 1),
                           "type": "paragraph",
                           "spans": [{"text": text}]})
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
    xs = [p[0] for e in elements for p in (e.get("points") or [])]
    ys = [p[1] for e in elements for p in (e.get("points") or [])]
    for element in elements:
        if element.get("type") == "text":
            xs.extend([float(element.get("x") or 0),
                       float(element.get("x") or 0) +
                       float(element.get("width") or 0)])
            ys.extend([float(element.get("y") or 0),
                       float(element.get("y") or 0) +
                       float(element.get("height") or 0)])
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
    page = {"page": {"width": width, "height": height},
            "layout": "flow" if blocks else "canvas",
            "background": None, "ruling": ruling,
            "elements": elements}
    if blocks:
        page["blocks"] = blocks
    return page


def _varuint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def _tag(index, kind):
    return _varuint(index << 4 | kind)


def _block(kind, minv, cur, payload):
    return struct.pack("<I", len(payload)) + bytes([0, minv, cur, kind]) \
        + payload


def _crdt(part1, part2):
    return bytes([part1]) + _varuint(part2)


def _scene_info(width, height):
    payload = _tag(5, 0xC) + struct.pack("<I", 8) \
        + struct.pack("<II", int(width), int(height))
    return _block(0x0D, 0, 1, payload)


def _line_block(tool, colour, points, rgba):
    payload = _tag(1, 0xF) + _crdt(0, 1)
    payload += _tag(2, 0xF) + _crdt(1, 2)
    payload += _tag(3, 0xF) + _crdt(0, 0)
    payload += _tag(4, 0xF) + _crdt(0, 0)
    payload += _tag(5, 0x4) + struct.pack("<I", 0)
    inner = bytes([0x03])
    inner += _tag(1, 0x4) + struct.pack("<I", tool)
    inner += _tag(2, 0x4) + struct.pack("<I", colour)
    inner += _tag(3, 0x8) + struct.pack("<d", 2.0)
    inner += _tag(4, 0x4) + struct.pack("<f", 0.0)
    pts = b"".join(struct.pack("<ffHHBB", x, y, 0, w, 0, p)
                   for x, y, w, p in points)
    inner += _tag(5, 0xC) + struct.pack("<I", len(pts)) + pts
    inner += _tag(6, 0xF) + _crdt(0, 1)
    if rgba is not None:
        r, g, b, a = rgba
        packed = (a << 24) | (r << 16) | (g << 8) | b
        inner += _tag(8, 0x4) + struct.pack("<I", packed)
    payload += _tag(6, 0xC) + struct.pack("<I", len(inner)) + inner
    return _block(0x05, 2, 2, payload)


def _hex_rgba(value):
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        return None
    try:
        return (int(value[1:3], 16), int(value[3:5], 16),
                int(value[5:7], 16), 255)
    except ValueError:
        return None


def _tool(e):
    kind = ((e.get("pen") or {}).get("kind") or "").lower()
    if "highlighter" in kind:
        return 4
    return {"paintbrush": 0, "pencil": 2, "fineliner": 6,
            "ballpoint": 8, "marker": 10,
            "mechanical-pencil": 12}.get(kind, 6)


def _line_for(e, pts):
    rgba = _hex_rgba(e.get("strokeColor"))
    colour = 0
    points = []
    widths = e.get("widths") or []
    pressures = e.get("pressures") or []
    base = float(e.get("strokeWidth") or 2.0)
    for i, (x, y) in enumerate(pts):
        w = widths[i] if i < len(widths) else base
        p = pressures[i] if i < len(pressures) else 0.5
        points.append((float(x), float(y),
                       max(0, min(65535, int(round(w * 4)))),
                       max(0, min(255, int(round(p * 255))))))
    return _line_block(_tool(e), colour, points, rgba)


def _root_text_block(text, x, y, width):
    def tagged_string(value):
        raw = value.encode("utf-8")
        return (_tag(6, 0xC) + struct.pack("<I", len(raw) + 2)
                + varuint_local(len(raw)) + b"\x01" + raw)

    def varuint_local(n):
        out = bytearray()
        while True:
            b = n & 0x7F
            n >>= 7
            out.append(b | (0x80 if n else 0))
            if not n:
                return bytes(out)

    def subblock(payload):
        return _tag(0, 0xC) + struct.pack("<I", len(payload)) + payload

    item = bytearray()
    item += _tag(2, 0xF) + _crdt(0, 1)
    item += _tag(3, 0xF) + _crdt(0, 0)
    item += _tag(4, 0xF) + _crdt(0, 2)
    item += _tag(5, 0x4) + struct.pack("<I", 0)
    item += tagged_string(text)
    text_items = bytearray(varuint_local(1)) + subblock(bytes(item))
    text_items = _tag(1, 0xC) + struct.pack("<I", len(text_items))         + bytes(text_items)
    text_items = _tag(1, 0xC) + struct.pack("<I", len(text_items))         + bytes(text_items)
    formats = subblock(subblock(varuint_local(0)))
    last = struct.pack("<dd", float(x), float(y))
    payload = _tag(1, 0xF) + _crdt(0, 0)
    payload += _tag(2, 0xC) + struct.pack("<I", len(text_items) + len(formats)) \
        + bytes(text_items) + bytes(formats)
    payload += _tag(3, 0xC) + struct.pack("<I", len(last)) + last
    payload += _tag(4, 0x4) + struct.pack("<f", float(width))
    return _block(0x07, 1, 1, payload)


def _rm_page_bytes(page):
    out = HEADER
    out += _scene_info(page["page"]["width"], page["page"]["height"])
    text_parts = []
    for block in page.get("blocks") or []:
        text = flow._text(block)
        if text:
            text_parts.append(text)
    for e in page["elements"]:
        if e.get("type") == "text":
            text = e.get("text") or "".join(
                span.get("text") or "" for span in e.get("spans") or [])
            if text:
                out += _root_text_block(
                    text, float(e.get("x") or 0),
                    float(e.get("y") or 0),
                    float(e.get("width") or 240))
            continue
        pts = outline(e)
        if len(pts) >= 2:
            out += _line_for(e, pts)
        if e["type"] == "arrow":
            for head in arrow_head_strokes(pts, e.get("strokeWidth")):
                if len(head) >= 2:
                    out += _line_for(e, head)
    if text_parts:
        out += _root_text_block("\n\n".join(text_parts), 0.0, 0.0,
                                float(page["page"]["width"]))
    return out

def _template(page):
    ruling = (page.get("ruling") or "").lower()
    if "dot" in ruling:
        return "P Dots S"
    if "line" in ruling or "rule" in ruling:
        return "P Lines"
    if "grid" in ruling or "graph" in ruling:
        return "P Grid"
    return "P Blank"

register(Remarkable())
