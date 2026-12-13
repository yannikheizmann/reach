"""Apple PencilKit `.pkdrawing`: the serialized PencilKit canvas.

The blob is a magic (`wrd\\xf0`), a little-endian u16 version, then
one protobuf message: a table of inks (each an RGBA colour and an
ink id), a list of strokes in z-order, and for each stroke a path
made of control points. Each path declares two bitmasks: the
channels that vary per point and the channels that are constant;
the constant values sit in one block, the per-point values in a
fixed-stride array, both in ascending bit order.

The channel table is documented publicly (Inkterop's notes, from
PencilKit itself): location, time, size.width, aspect, force,
azimuth, altitude, opacity, secondaryWidth. reach reads location,
size.width and force (pressure), keeps per-point widths and
pressures, and declares what it drops (tilt channels, nib aspect,
partial-erase masks).
"""
import os
import struct

from . import model
from .fidelity import Report
from .registry import Adapter, register

MAGIC = b"wrd\xf0"


def varint(buf, i):
    shift = result = 0
    while True:
        b = buf[i]
        i += 1
        result |= (b & 0x7F) << shift
        shift += 7
        if not b & 0x80:
            return result, i


def pb(buf):
    """{field: [values]} of a protobuf message (varint/fixed/length)."""
    out, i = {}, 0
    while i < len(buf):
        key, i = varint(buf, i)
        field, wire = key >> 3, key & 7
        if wire == 0:
            value, i = varint(buf, i)
        elif wire == 1:
            value = buf[i:i + 8]
            i += 8
        elif wire == 2:
            n, i = varint(buf, i)
            value = buf[i:i + n]
            i += n
        elif wire == 5:
            value = buf[i:i + 4]
            i += 4
        else:
            break
        out.setdefault(field, []).append(value)
    return out


def _f32(raw):
    return struct.unpack("<f", raw)[0]


def _f64(raw):
    return struct.unpack("<d", raw)[0]


def _first(msg, field, default=None):
    v = msg.get(field)
    return v[0] if v else default


CHANNELS = {
    0: ("location", 8), 1: ("time", 4), 2: ("width", 4),
    3: ("aspect", 2), 4: ("unknown_a", 2), 5: ("force", 2),
    6: ("azimuth", 2), 7: ("altitude", 2), 8: ("opacity", 2),
    9: ("secondary", 4), 10: ("unknown_b", 2),
}


def _channel_value(name, raw):
    if name == "location":
        return struct.unpack("<ff", raw)
    if name == "width" or name == "secondary":
        return struct.unpack("<f", raw)[0]
    if name == "time":
        return struct.unpack("<f", raw)[0]
    value = struct.unpack("<H", raw)[0]
    if name == "force":
        return value / 1000.0
    if name == "opacity":
        return value * 2 / 65535.0
    return value


def _read_block(buf, i, mask, out):
    for bit in range(11):
        if not mask >> bit & 1:
            continue
        name, size = CHANNELS[bit]
        out[name] = _channel_value(name, buf[i:i + size])
        i += size
    return i


class PencilKit(Adapter):
    name = "pencilkit"
    extensions = (".pkdrawing",)
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(MAGIC)

    def read(self, path):
        report = Report(self.name)
        raw = open(path, "rb").read()
        if not raw.startswith(MAGIC):
            raise model.NoteError("%s is not a PencilKit drawing"
                                  % os.path.basename(path))
        try:
            top = pb(raw[6:])
        except (IndexError, ValueError, struct.error) as e:
            raise model.NoteError("%s: unreadable drawing: %s"
                                  % (os.path.basename(path), e))
        inks = []
        for ink in top.get(4) or []:
            msg = pb(ink)
            colour = (0.0, 0.0, 0.0, 1.0)
            sub = _first(msg, 1)
            if isinstance(sub, bytes):
                m = pb(sub)
                vals = []
                for f in sorted(m):
                    for v in m[f]:
                        if len(v) == 16:
                            vals.extend(struct.unpack("<4f", v))
                        elif len(v) == 4:
                            vals.append(_f32(v))
                if len(vals) >= 4:
                    colour = tuple(vals[:4])
            ink_id = ""
            s = _first(msg, 2)
            if isinstance(s, bytes):
                ink_id = s.decode("utf-8", "replace")
            inks.append({"colour": colour, "id": ink_id})
        elements = []
        approx = 0
        for si, stroke_bytes in enumerate(top.get(5) or [], 1):
            stroke = pb(stroke_bytes)
            ink_index = _first(stroke, 4, 0)
            ink = inks[ink_index] if ink_index < len(inks) else {
                "colour": (0, 0, 0, 1), "id": ""}
            r, g, b, a = ink["colour"]
            colour = "#%02x%02x%02x" % (
                max(0, min(255, int(r * 255))),
                max(0, min(255, int(g * 255))),
                max(0, min(255, int(b * 255))))
            path_bytes = _first(stroke, 5)
            if not isinstance(path_bytes, bytes):
                continue
            pth = pb(path_bytes)
            count = _first(pth, 3, 0) or 0
            per_mask = _first(pth, 4, 0) or 0
            const_mask = _first(pth, 5, 0) or 0
            const_block = _first(pth, 6) or b""
            point_block = _first(pth, 7) or b""
            constant = {}
            j = 0
            for bit in range(11):
                if const_mask >> bit & 1:
                    name, size = CHANNELS[bit]
                    constant[name] = _channel_value(
                        name, const_block[j:j + size])
                    j += size
            pts, widths, pressures = [], [], []
            k = 0
            per = {bit for bit in range(11) if per_mask >> bit & 1}
            stride = sum(CHANNELS[bit][1] for bit in per)
            if not count or stride * count > len(point_block):
                continue
            for _ in range(count):
                values = {}
                k = _read_block(point_block, k, per_mask, values)
                x, y = values.get("location", (0.0, 0.0))
                pts.append([round(float(x), 2), round(float(y), 2)])
                width = values.get("width", constant.get("width"))
                widths.append(round(float(width or 1.0), 3))
                force = values.get("force", constant.get("force"))
                if force is not None:
                    pressures.append(round(float(force), 3))
            if len(pts) < 1:
                continue
            el = {"id": "pk-%d" % si, "type": "freedraw", "x": 0,
                  "y": 0, "width": 0, "height": 0, "angle": 0,
                  "strokeColor": colour,
                  "backgroundColor": "transparent",
                  "strokeWidth": widths[0] if widths else 1.0,
                  "opacity": round(100 * a) if a < 1 else 100,
                  "points": pts,
                  "pen": {"kind": "pencil" if "pencil" in ink["id"]
                          else "marker" if "marker" in ink["id"]
                          else "pen",
                          "highlighter": "marker" in ink["id"]}}
            if len(widths) == len(pts):
                el["widths"] = widths
            if len(pressures) == len(pts):
                el["pressures"] = pressures
            if per_mask & (1 << 0):
                approx += 1
            elements.append(model.normalize_element(
                el, "pencilkit stroke %d" % si))
        if not elements:
            raise model.NoteError("the drawing holds no stroke reach "
                                  "reads")
        xs = [p[0] for e in elements for p in e["points"]]
        ys = [p[1] for e in elements for p in e["points"]]
        width = max(612.0, (max(xs) - min(xs)) + 20)
        height = max(792.0, (max(ys) - min(ys)) + 20)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": width, "height": height},
                          "layout": "canvas", "background": None,
                          "elements": elements}]}
        report.exact("strokes", "%d stroke(s), ink colours, per-point "
                     "widths and pressure" % len(elements))
        report.lost("tilt channels", "azimuth, altitude and the nib "
                    "aspect are PencilKit-only; the ink keeps its "
                    "geometry, width and pressure")
        report.lost("erase masks", "PencilKit keeps a partial erase as a "
                    "per-stroke mask; a partially erased stroke would "
                    "read in full")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


register(PencilKit())
