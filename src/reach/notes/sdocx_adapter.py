"""Samsung Notes `.sdocx`: the S-Pen object tree, read.

A `.sdocx` is a zip of one `<uuid>.page` member per page. A page is a
page header (size, origin, flags, optional fields) that ends at a
declared offset, then a layer count and layers; a layer is a framed
header followed by an object count and framed objects; a stroke
object is a common object base (skipped by its frame) followed by a
stroke frame holding a flag block, the event array, the tool type and
flag-gated fields such as the colour and pen size.

The layout follows the public MIT reference `sdocx2pdf` (page,
object base, object header and stroke modules). reach reads page
geometry, layers, stroke objects (uncompressed and compressed event
arrays), their colours and pen sizes, and names everything else it
does not map: other object types, the document's string registry (so
pen names and highlighter identity are unknown), page templates and
backgrounds.
"""
import os
import struct
import zipfile

from . import model, policy
from ._draw import arrow_head_strokes, outline
from .fidelity import Report
from .registry import Adapter, register

PAGE_END = b"Page for SAMSUNG S-Pen SDK"


def _u16(b, i):
    return struct.unpack_from("<H", b, i)[0], i + 2


def _u32(b, i):
    return struct.unpack_from("<I", b, i)[0], i + 4


def _i64(b, i):
    return struct.unpack_from("<q", b, i)[0], i + 8


def _f32(b, i):
    return struct.unpack_from("<f", b, i)[0], i + 4


def _f64(b, i):
    return struct.unpack_from("<d", b, i)[0], i + 8


def _bitfield(b, i):
    """(value, next) of a variable-length bitfield."""
    n = b[i]
    i += 1
    if n == 0:
        return 0, i
    value = int.from_bytes(b[i:i + n], "little")
    return value, i + n


def _str16(b, i):
    """A u16-length UTF-16LE string."""
    n, i = _u16(b, i)
    raw = b[i:i + 2 * n]
    return raw.decode("utf-16-le", "replace"), i + 2 * n


def _str8(b, i):
    """A u16-length UTF-8 string."""
    n, i = _u16(b, i)
    raw = b[i:i + n]
    return raw.decode("utf-8", "replace"), i + n


def _flag_block(b, i):
    """(flex_offset, prop_flags, field_flags, next)."""
    flex, i = _u32(b, i)
    prop, i = _bitfield(b, i)
    field, i = _bitfield(b, i)
    return flex, prop, field, i


def _events(b, i, count, compressed, tilt):
    """([(x, y, pressure, t)], next)."""
    out = []
    if not count:
        return out, i
    if not compressed:
        pts = []
        for _ in range(count):
            x, i = _f64(b, i)
            y, i = _f64(b, i)
            pts.append([x, y])
        press = []
        for _ in range(count):
            p, i = _f32(b, i)
            press.append(p)
        for k in range(count):
            t, i = _u32(b, i)
            out.append((pts[k][0], pts[k][1], press[k], t))
        if tilt:
            i += 8 * count
        return out, i
    x, i = _f64(b, i)
    y, i = _f64(b, i)
    press, i = _f32(b, i)
    t, i = _u32(b, i)
    out.append((x, y, press, t))
    deltas = struct.unpack_from("<%dH" % (2 * (count - 1)), b, i)
    i += 2 * (2 * (count - 1))
    dpress = struct.unpack_from("<%dH" % (count - 1), b, i)
    i += 2 * (count - 1)
    dt = struct.unpack_from("<%dH" % (count - 1), b, i)
    i += 2 * (count - 1)
    if tilt:
        i += 4 * (count - 1) + 4 + 4 * (count - 1)

    def fixed_point(v, frac):
        neg = v & 0x8000
        whole = (v & 0x7FFF) >> frac
        part = (v & ((1 << frac) - 1)) / float(1 << frac)
        val = whole + part
        return -val if neg else val

    def small(v):
        neg = v & 0x8000
        whole = (v & 0x7FFF) >> 12
        part = (v & 0xFFF) / 4096.0
        val = whole + part
        return -val if neg else val

    px, py, pp, pt = x, y, press, t
    for k in range(count - 1):
        px += fixed_point(deltas[2 * k], 5)
        py += fixed_point(deltas[2 * k + 1], 5)
        pp += small(dpress[k])
        pt += dt[k]
        out.append((px, py, pp, pt))
    return out, i


class Sdocx(Adapter):
    name = "sdocx"
    extensions = (".sdocx", ".sdoc")
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04")

    def read(self, path):
        report = Report(self.name)
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a zip: %s"
                                  % (os.path.basename(path), e))
        with z:
            pages = sorted(n for n in z.namelist()
                           if n.lower().endswith(".page"))
            if not pages:
                raise model.NoteError("no page member in %s"
                                      % os.path.basename(path))
            out_pages = []
            skipped = {}
            strokes = 0
            for name in pages:
                page = self._page(z.read(name), skipped)
                if page:
                    out_pages.append(page)
                    strokes += sum(1 for e in page["elements"]
                                   if e["type"] == "freedraw")
        if not out_pages:
            raise model.NoteError("the archive holds no readable page")
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": out_pages}
        report.exact("pages", "%d page(s), %d stroke(s) with colours, "
                     "pen sizes and pressure" % (len(out_pages), strokes))
        report.approx("width", "per-point widths use the reference's "
                      "pressure clamp on the pen size")
        if skipped:
            report.lost("objects", "object types not mapped: %s"
                        % ", ".join(str(k) for k in sorted(skipped)))
        report.lost("pen names", "the document's string registry is not "
                    "read, so a highlighter is drawn as a pen of its "
                    "colour and size")
        report.lost("page templates", "templates and background images "
                    "are not mapped")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def _page(self, b, skipped):
        try:
            page_end, i = _u32(b, 0)
            flex, i = _u32(b, i)
            _prop, i = _bitfield(b, i)
            _field, i = _bitfield(b, i)
            _orientation, i = _u32(b, i)
            width, i = _u32(b, i)
            height, i = _u32(b, i)
            _ox, i = _u32(b, i)
            _oy, i = _u32(b, i)
            _uuid, i = _str16(b, i)
            _mtime, i = _i64(b, i)
            _version, i = _u32(b, i)
            _min, i = _u32(b, i)
        except (struct.error, IndexError):
            return None
        i = page_end
        try:
            layers, i = _u16(b, i)
            _current, i = _u16(b, i)
        except (struct.error, IndexError):
            return None
        elements = []
        for _ in range(layers):
            try:
                i, layer_elements = self._layer(b, i, skipped)
            except (struct.error, IndexError):
                break
            elements.extend(layer_elements)
        return {"page": {"width": float(width), "height": float(height)},
                "layout": "canvas", "background": None,
                "elements": elements}

    def _layer(self, b, start, skipped):
        size, i = _u32(b, start)
        end = start + size
        flex, i = _u32(b, i)
        _prop, i = _bitfield(b, i)
        field, i = _bitfield(b, i)
        _layer_id, i = _u32(b, i)
        if flex:
            j = flex
            if field & 1:
                j += 1
            if field & 2:
                j += 4
            for bit in (4, 5, 6):
                if field & bit:
                    if bit == 4:
                        j += 2 * struct.unpack_from("<H", b, j)[0] + 2
                    elif bit == 5:
                        j += 2 * struct.unpack_from("<H", b, j)[0] + 2
                    else:
                        j += 8
            if field & 16:
                j += 4
            if field & 32:
                n = struct.unpack_from("<I", b, j)[0]
                j += 4 + n
        i = end
        count, i = _u32(b, i)
        elements = []
        for _ in range(count):
            otype = b[i]
            child, i = _u16(b, i + 1)
            osize, i = _u32(b, i)
            payload_start = i
            payload_end = i + osize - 32
            if otype == 1:
                stroke = self._stroke(b, payload_start, payload_end)
                if stroke:
                    elements.append(model.normalize_element(
                        stroke, "sdocx stroke"))
            else:
                skipped[otype] = skipped.get(otype, 0) + 1
            i = i + osize             # payload and its hash
            if child:
                pass
        return i + 32, elements        # layer hash

    def _stroke(self, b, start, end):
        # object base frame (inclusive size), skipped
        base_size, _ = _u32(b, start)
        i = start + base_size
        frame_size, _ = _u32(b, i)
        frame_end = i + frame_size
        j = i + 4
        dtype, j = _u16(b, j)
        if dtype != 1:
            return None
        flex, j = _u32(b, j)
        prop, j = _bitfield(b, j)
        field, j = _bitfield(b, j)
        count, j = _u16(b, j)
        compressed = bool(prop & 1)
        tilt = bool(prop & 4)
        events, j = _events(b, j, count, compressed, tilt)
        tool, j = _u16(b, j)
        colour = (0, 0, 0, 255)
        pen_size = None
        k = i + 4 + flex
        widths = {1: 4, 2: 4, 3: 4, 4: 4, 7: 4, 8: 4, 9: 4, 10: 4,
                  11: 4, 12: 4, 13: 4, 14: 2, 15: 4, 16: 2, 17: 4,
                  18: 4, 19: 4, 20: 4, 21: 4, 22: 4, 23: 4, 25: 2}
        for bit in range(26):
            if not field & (1 << bit):
                continue
            if bit not in widths and bit != 24:
                return None       # a field this reader cannot place
            if bit == 2:
                colour = tuple(b[k:k + 4])
            elif bit == 3:
                pen_size, k = _f32(b, k)
                continue
            elif bit == 24:
                n, k = _u16(b, k)
                k += 4 * n
                continue
            k += widths[bit]
        if not events:
            return None
        size = float(pen_size or 2.0)
        b_, g_, r_, a_ = colour
        pts, widths = [], []
        for x, y, pressure, _t in events:
            pts.append([round(x, 2), round(y, 2)])
            widths.append(round(max(0.5, size * min(0.7, max(0.4,
                                                              pressure))),
                                3))
        return {"id": "sdocx-%d" % len(pts), "type": "freedraw",
                "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
                "strokeColor": "#%02x%02x%02x" % (r_, g_, b_),
                "backgroundColor": "transparent",
                "strokeWidth": widths[0], "opacity": 100,
                "points": pts, "widths": widths,
                "pen": {"kind": "pen" if tool != 4 else "eraser",
                        "highlighter": False}}


    def write(self, doc, path):
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        members = []
        total = 0
        for pi, page in enumerate(pages, 1):
            objects = []
            for e in page["elements"]:
                pts = outline(e)
                if len(pts) < 2:
                    continue
                objects.append(_stroke_object(pts, e))
                total += 1
                if e["type"] == "arrow":
                    for head in arrow_head_strokes(
                            pts, e.get("strokeWidth")):
                        if len(head) >= 2:
                            objects.append(_stroke_object(head, e))
                            total += 1
            members.append(("page-%04d.page" % pi,
                            _page_bytes(page["page"]["width"],
                                        page["page"]["height"],
                                        objects)))
        if not total:
            raise model.NoteError("Samsung Notes needs at least one "
                                  "stroke")
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for name, data in members:
                z.writestr(name, data)
            z.writestr("note.note", b"")
            z.writestr("end_tag.bin", b"Document for S-Pen SDK")
        report.exact("pages", "%d page(s), %d stroke object(s)"
                     % (len(pages), total))
        report.approx("width", "the visible stroke uses the reference's "
                      "pressure clamp on the pen size")
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") for p in pages
                       for e in p["elements"])
        shaped = any(e["type"] not in ("freedraw", "path")
                     or e.get("closed") for p in pages
                     for e in p["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "the page stores one pen size and "
                          "pressure events; exact widths and shape types "
                          "ride in the sidecar")
        return report


def _u16b(v):
    return struct.pack("<H", int(v))


def _u32b(v):
    return struct.pack("<I", int(v))


def _bfb(v=0):
    if not v:
        return b"\x00"
    n = (v.bit_length() + 7) // 8
    return bytes([n]) + v.to_bytes(n, "little")


def _s8b(text):
    raw = text.encode("utf-8")
    return _u16b(len(raw)) + raw


def _s16b(text):
    raw = text.encode("utf-16-le")
    return _u16b(len(raw) // 2) + raw


def _base_frame():
    fixed = _u32b(1) + _s8b("reach-base") + struct.pack("<q", 0)
    fixed += struct.pack("<dddd", 0, 0, 20, 20)
    fixed += _u32b(0) + b"\x00"
    block = _u32b(0) + _bfb() + _bfb()
    payload = _u16b(0) + block + fixed
    return _u32b(len(payload) + 4) + payload


def _stroke_frame(points, colour, pen_size):
    fixed = _u16b(len(points))
    for x, y in points:
        fixed += struct.pack("<dd", float(x), float(y))
    for _ in points:
        fixed += struct.pack("<f", 0.5)
    for k in range(len(points)):
        fixed += _u32b(k * 16)
    fixed += _u16b(2)              # S-Pen
    flags = _bfb((1 << 2) | (1 << 3))
    flex_offset = len(_u16b(1)) + 4 + len(_bfb()) + len(flags) \
        + len(fixed)
    flex = bytes([colour[2], colour[1], colour[0], 255]) \
        + struct.pack("<f", float(pen_size))
    block = _u32b(flex_offset) + _bfb() + flags
    payload = _u16b(1) + block + fixed + flex
    return _u32b(len(payload) + 4) + payload


def _stroke_object(points, e):
    payload = _base_frame() + _stroke_frame(
        points, _rgb(e.get("strokeColor")), _pen_size(e))
    return bytes([1]) + _u16b(0) + _u32b(len(payload) + 32) \
        + payload + b"\x00" * 32


def _rgb(value):
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        return (30, 30, 30)
    try:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    except ValueError:
        return (30, 30, 30)


def _pen_size(e):
    # the reader computes width = pen_size * clamp(pressure, .4, .7);
    # pressure is .5, so this pen size yields the visible width
    return max(1.0, float(e.get("strokeWidth") or 2.0) / 0.5)


def _layer_bytes(objects):
    header = _u32b(0) + _bfb() + _bfb() + _u32b(1)
    frame = _u32b(len(header) + 4) + header
    return frame + _u32b(len(objects)) + b"".join(objects) \
        + b"\x00" * 32


def _page_bytes(width, height, objects):
    header = _u32b(0) + _u32b(0) + _bfb() + _bfb()
    header += _u32b(0) + _u32b(round(float(width))) \
        + _u32b(round(float(height))) + _u32b(0) + _u32b(0)
    header += _s16b("reach-page") + struct.pack("<q", 0) \
        + _u32b(1) + _u32b(1)
    page_end = len(header)
    header = _u32b(page_end) + header[4:]
    body = _layer_bytes(objects)
    return header + _u16b(1) + _u16b(0) + body + b"\x00" * 32 \
        + PAGE_END

register(Sdocx())
