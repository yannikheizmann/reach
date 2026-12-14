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
import base64
import os
import struct

from . import model, policy
from ._draw import arrow_head_strokes, outline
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
    if name == "azimuth":
        return (2 * value / 65535.0) * 3.141592653589793 - \
            3.141592653589793
    if name == "altitude":
        return (1 - value / 65535.0) * 3.141592653589793 / 2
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
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow")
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
            azimuths, altitudes = [], []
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
                azimuth = values.get("azimuth", constant.get("azimuth"))
                if azimuth is not None:
                    azimuths.append(round(float(azimuth), 4))
                altitude = values.get("altitude", constant.get("altitude"))
                if altitude is not None:
                    altitudes.append(round(float(altitude), 4))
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
            if len(azimuths) == len(pts):
                el["azimuths"] = azimuths
            if len(altitudes) == len(pts):
                el["tilts"] = altitudes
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
        if any(e.get("tilts") or e.get("azimuths") for e in elements):
            report.exact("tilt channels", "azimuth and altitude are "
                         "kept as azimuths/tilts arrays")
        report.approx("nib aspect", "the nib aspect channel is "
                      "PencilKit-only and is not mapped")
        report.lost("erase masks", "PencilKit keeps a partial erase as a "
                    "per-stroke mask; a partially erased stroke would "
                    "read in full")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes"):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as handle:
                handle.write(data)
            report.exact("drawing", "the original PencilKit bytes "
                         "(%d bytes)" % len(data))
            return report
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        page = pages[0]
        inks = []
        strokes = []
        for e in page["elements"]:
            pts = outline(e)
            if len(pts) < 2:
                continue
            inks.append(_ink_msg(e))
            strokes.append(_stroke_msg(
                pts, e, len(inks) - 1, len(strokes)))
            if e["type"] == "arrow":
                for head in arrow_head_strokes(
                        pts, e.get("strokeWidth")):
                    if len(head) >= 2:
                        inks.append(_ink_msg(e))
                        strokes.append(_stroke_msg(
                            head, e, len(inks) - 1, len(strokes)))
        if not strokes:
            raise model.NoteError("PencilKit needs at least one stroke")
        top = _drawing(inks, strokes)
        with open(path, "wb") as f:
            f.write(MAGIC + struct.pack("<H", 1) + top)
        report.exact("strokes", "%d stroke(s), ink colour, width and "
                     "pressure" % len(strokes))
        if any(e.get("tilts") and e.get("azimuths")
               for e in page["elements"]):
            report.exact("tilt channels", "azimuth and altitude arrays "
                         "written per point")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: one "
                        "drawing is one canvas" % (len(pages) - 1))
            report.needs_sidecar = True
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") for e in page["elements"])
        shaped = any(e["type"] not in ("freedraw", "path")
                     or e.get("closed") for e in page["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "the path stores one width and "
                          "force per point at the format's precision; "
                          "exact channels and shape types ride in the "
                          "sidecar")
        return report


def _varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def _tag(field, wire):
    return _varint(field << 3 | wire)


def _pb_var(field, value):
    return _tag(field, 0) + _varint(int(value))


def _pb_bytes(field, data):
    return _tag(field, 2) + _varint(len(data)) + data


def _pb_f32(field, value):
    return _tag(field, 5) + struct.pack("<f", float(value))


def _pb_f64(field, value):
    return _tag(field, 1) + struct.pack("<d", float(value))


def _ink_msg(e):
    value = e.get("strokeColor") or "#1e1e1e"
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        value = "#1e1e1e"
    try:
        r, g, b = (int(value[i:i + 2], 16) / 255.0
                   for i in (1, 3, 5))
    except ValueError:
        r = g = b = 0.12
    a = max(0.0, min(1.0, float(e.get("opacity", 100)) / 100.0))
    colour = _pb_f32(1, r) + _pb_f32(2, g) + _pb_f32(3, b) \
        + _pb_f32(4, a)
    kind = ((e.get("pen") or {}).get("kind") or "").lower()
    if "pencil" in kind:
        ink = "com.apple.ink.pencil"
    elif "marker" in kind or "highlighter" in kind:
        ink = "com.apple.ink.marker"
    else:
        ink = "com.apple.ink.pen"
    return _pb_bytes(1, colour) + _pb_bytes(2, ink.encode("ascii")) \
        + _pb_var(3, 3) + _pb_f64(8, 0.0)


_PI = 3.141592653589793
_HALF_PI = _PI / 2.0
_REPLICA = bytes.fromhex("e1e54bb660024494b114961294bd0c84")


def _force_u16(value):
    return max(0, min(65535, int(float(value) * 1000)))


def _az_u16(value):
    return max(0, min(65535, int(round(
        (float(value) + _PI) / (2 * _PI) * 65535))))


def _alt_u16(value):
    return max(0, min(65535, int(round(
        (1 - float(value) / _HALF_PI) * 65535))))


def _path_msg(points, e):
    """A path message whose channel masks cover all eleven channels.

    PencilKit requires ``per | const == 0x7FF`` and ``per & const == 0``;
    a drawing that leaves a channel unassigned is rejected as malformed.
    Location and time are always per point, force joins them when it
    varies, and azimuth/altitude join when the element carries them.
    Every other channel is written once in the constant block.
    """
    width = max(0.1, float(e.get("strokeWidth") or 1.0))
    n = len(points)
    forces = list(e.get("pressures") or [])
    azimuths = list(e.get("azimuths") or [])
    altitudes = list(e.get("tilts") or [])
    have_tilt = len(azimuths) == n and len(altitudes) == n
    per_force = len(forces) == n and \
        (max(forces) - min(forces)) > 1e-6

    per_bits = [0, 1]
    if per_force:
        per_bits.append(5)
    if have_tilt:
        per_bits.extend((6, 7))
    per = 0
    for bit in per_bits:
        per |= 1 << bit
    const = 0x7FF & ~per

    consts = b""
    for bit in range(11):
        if not (const >> bit) & 1:
            continue
        if bit == 0:
            consts += struct.pack("<ff", float(points[0][0]),
                                  float(points[0][1]))
        elif bit == 1:
            consts += struct.pack("<f", 0.0)
        elif bit == 2:
            consts += struct.pack("<f", width)
        elif bit == 3:
            consts += struct.pack("<H", 1000)
        elif bit == 4:
            consts += struct.pack("<H", 0)
        elif bit == 5:
            consts += struct.pack("<H", _force_u16(
                forces[0] if forces else 0.5))
        elif bit == 6:
            consts += struct.pack("<H", 32767)
        elif bit == 7:
            consts += struct.pack("<H", 0)
        elif bit == 8:
            consts += struct.pack("<H", 32767)
        elif bit == 9:
            consts += struct.pack("<f", width)
        elif bit == 10:
            consts += struct.pack("<H", 0)

    pts = b""
    for i, (x, y) in enumerate(points):
        rec = b""
        for bit in range(11):
            if not (per >> bit) & 1:
                continue
            if bit == 0:
                rec += struct.pack("<ff", float(x), float(y))
            elif bit == 1:
                rec += struct.pack("<f", i * 0.01)
            elif bit == 5:
                rec += struct.pack("<H", _force_u16(forces[i]))
            elif bit == 6:
                rec += struct.pack("<H", _az_u16(azimuths[i]))
            elif bit == 7:
                rec += struct.pack("<H", _alt_u16(altitudes[i]))
        pts += rec

    return (_pb_bytes(1, os.urandom(16)) + _pb_f64(2, 800000000.0)
            + _pb_var(3, n) + _pb_var(4, per) + _pb_var(5, const)
            + _pb_bytes(6, consts) + _pb_bytes(7, pts))


def _stroke_msg(points, e, ink_index, seq):
    width = max(0.1, float(e.get("strokeWidth") or 1.0))
    path = _path_msg(points, e)
    min_x = min(p[0] for p in points)
    min_y = min(p[1] for p in points)
    max_x = max(p[0] for p in points)
    max_y = max(p[1] for p in points)
    outset = max(1.0, width * 0.8)
    bounds = (_pb_f32(1, min_x - outset) + _pb_f32(2, min_y - outset)
              + _pb_f32(3, (max_x - min_x) + 2 * outset)
              + _pb_f32(4, (max_y - min_y) + 2 * outset))
    return (_pb_bytes(1, os.urandom(16))
            + _pb_bytes(2, _pb_var(1, seq) + _pb_var(2, 1)
                        + _pb_var(3, seq + 1))
            + _pb_bytes(3, _pb_var(1, 0) + _pb_var(2, 1)
                        + _pb_var(3, 0))
            + _pb_var(4, ink_index) + _pb_bytes(5, path)
            + _pb_bytes(6, bounds))


def _drawing(inks, strokes):
    """The top-level message: replica table, clocks, inks, strokes, id."""
    top = _pb_var(1, 0)
    top += _pb_bytes(2, b"\x00" * 16)
    top += _pb_bytes(2, _REPLICA)
    top += _pb_bytes(3, _pb_var(1, 0) + _pb_var(2, 0) + _pb_var(3, 0))
    top += _pb_bytes(3, _pb_var(1, len(strokes)) + _pb_var(2, 1)
                     + _pb_var(3, len(strokes)))
    for ink in inks:
        top += _pb_bytes(4, ink)
    for stroke in strokes:
        top += _pb_bytes(5, stroke)
    top += _pb_bytes(7, _pb_var(1, 0) + _pb_var(2, 0) + _pb_var(3, 0))
    top += _pb_bytes(8, os.urandom(16))
    return top


register(PencilKit())
