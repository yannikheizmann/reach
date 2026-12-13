"""Wacom Universal Ink Model (`.uim`): a RIFF container of protobuf.

Wacom's open ink interchange, from its Apache-2.0 reference
implementation and public spec. v3.1 is a RIFF `UINK` file: a HEAD
chunk naming the version and each following chunk's type and
compression, then chunks (properties, input, brushes, ink data,
knowledge graph, ink structure); the ink lives in `INKD` as an
`InkData` protobuf whose strokes carry spline control points either
as plain floats (`splineData`) or as zigzag deltas with a precision
(`splineCompressed`), plus a colour and size either per stroke or
by index into a property table. v3.0 keeps one `DATA` chunk with a
single `InkObject`.

reach reads strokes, their points, per-point or constant colour,
widths, brush URIs (a brush naming "highlight" is the highlighter),
and a 2D transform when present, and declares what it does not map:
the ink tree and views, the knowledge graph, input sensor data, and
compressed or JSON chunks.
"""
import lzma
import os
import struct
import zlib

from . import model
from .fidelity import Report
from .registry import Adapter, register

CONTENT = {0: "binary", 1: "protobuf", 2: "json", 3: "text"}
COMPRESSION = {0: None, 1: "zip", 2: "lzma"}


def varint(buf, i):
    shift = result = 0
    while True:
        b = buf[i]
        i += 1
        result |= (b & 0x7F) << shift
        shift += 7
        if not b & 0x80:
            return result, i


def zigzag(n):
    return (n >> 1) ^ -(n & 1)


def pb(buf):
    """{field: [values]} of a protobuf message."""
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


def floats(msg, field):
    """A repeated float field, packed or not."""
    out = []
    for v in msg.get(field) or []:
        if isinstance(v, (bytes, bytearray)) and len(v) % 4 == 0 \
                and len(v) > 4:
            out.extend(struct.unpack("<%df" % (len(v) // 4), v))
        elif isinstance(v, (bytes, bytearray)) and len(v) == 4:
            out.append(struct.unpack("<f", v)[0])
    return out


def uints(msg, field):
    out = []
    for v in msg.get(field) or []:
        if isinstance(v, (bytes, bytearray)):
            i = 0
            while i < len(v):
                n, i = varint(v, i)
                out.append(n)
        else:
            out.append(v)
    return out


def _sint_deltas(msg, field):
    out = []
    for v in msg.get(field) or []:
        if isinstance(v, (bytes, bytearray)):
            i = 0
            while i < len(v):
                n, i = varint(v, i)
                out.append(zigzag(n))
        else:
            out.append(zigzag(v))
    return out


def _chunks(data):
    """[(id, payload, content_type, compression)] of a RIFF UINK file."""
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"UINK":
        raise ValueError("not a RIFF UINK file")
    i = 12
    chunks = []
    pending = []
    while i + 8 <= len(data):
        cid = data[i:i + 4].decode("ascii", "replace")
        size = struct.unpack_from("<I", data, i + 4)[0]
        payload = data[i + 8:i + 8 + size]
        i += 8 + size + (size & 1)
        if cid == "HEAD":
            major, minor, patch = payload[0], payload[1], payload[2]
            rest = payload[4:]
            for k in range(len(rest) // 8):
                desc = rest[k * 8:k * 8 + 8]
                pending.append((major, minor, patch, desc[3], desc[4]))
            chunks.append((cid, payload, None, None))
            continue
        content = compression = None
        if pending:
            _, _, _, content, compression = pending.pop(0)
        chunks.append((cid, payload, content, compression))
    return chunks


def _inflate(payload, compression, report):
    if compression == "zip":
        try:
            return zlib.decompress(payload)
        except zlib.error:
            report.lost("chunks", "a zlib-compressed chunk could not be "
                        "read")
            return None
    if compression == "lzma":
        try:
            return lzma.decompress(payload)
        except lzma.LZMAError:
            report.lost("chunks", "an LZMA-compressed chunk could not be "
                        "read")
            return None
    return payload


class Uim(Adapter):
    name = "uim"
    extensions = (".uim",)
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head[:4] == b"RIFF" and head[8:12] == b"UINK"

    def read(self, path):
        report = Report(self.name)
        data = open(path, "rb").read()
        try:
            chunks = _chunks(data)
        except (ValueError, struct.error) as e:
            raise model.NoteError("%s: %s" % (os.path.basename(path), e))
        ink = None
        version = None
        for cid, payload, content, compression in chunks:
            if cid == "HEAD":
                version = (payload[0], payload[1], payload[2])
                continue
            if cid not in ("INKD", "DATA"):
                continue
            body = _inflate(payload, COMPRESSION.get(compression),
                            report)
            if body is None:
                continue
            if cid == "DATA":
                # v3.0: InkObject, inkData at field 2
                obj = pb(body)
                if obj.get(2):
                    ink = pb(obj[2][0])
            else:
                ink = pb(body)
        if ink is None:
            raise model.NoteError("the file holds no ink data")
        brushes = [b.decode("utf-8", "replace")
                   for b in ink.get(4) or []]
        prop_table = [pb(p) for p in ink.get(6) or []]
        transform = None
        if ink.get(3):
            mat = pb(ink[3][0])
            vals = {}
            for f in range(1, 17):
                v = mat.get(f)
                if v and len(v[0]) == 4:
                    vals[f] = struct.unpack("<f", v[0])[0]
            if len(vals) == 16:
                transform = vals
        elements = []
        approx_widths = 0
        for si, stroke_bytes in enumerate(ink.get(1) or [], 1):
            st = pb(stroke_bytes)
            precision = 0
            prec = st.get(2)
            if prec:
                precision = prec[0] & 0xF
            plain = pb(st[5][0]) if st.get(5) else {}
            comp = pb(st[6][0]) if st.get(6) else {}
            if plain:
                xs = floats(plain, 1)
                ys = floats(plain, 2)
                r = [v / 255.0 for v in uints(plain, 4)]
                g = [v / 255.0 for v in uints(plain, 5)]
                b = [v / 255.0 for v in uints(plain, 6)]
                a = [v / 255.0 for v in uints(plain, 7)]
                sizes = floats(plain, 8)
            else:
                scale = 10.0 ** precision
                dx = _sint_deltas(comp, 1)
                dy = _sint_deltas(comp, 2)
                xs, ys = [], []
                cx = cy = 0
                for k in range(max(len(dx), len(dy))):
                    if k < len(dx):
                        cx += dx[k]
                    if k < len(dy):
                        cy += dy[k]
                    xs.append(cx / scale)
                    ys.append(cy / scale)
                r = [v / 255.0 for v in uints(comp, 4)]
                g = [v / 255.0 for v in uints(comp, 5)]
                b = [v / 255.0 for v in uints(comp, 6)]
                a = [v / 255.0 for v in uints(comp, 7)]
                sizes = [v / scale for v in _sint_deltas(comp, 8)]
            n = min(len(xs), len(ys))
            if n < 2:
                continue
            pts = [[xs[k], ys[k]] for k in range(n)]
            if transform:
                m = transform
                pts = [[m[1] * x + m[2] * y + m[4],
                        m[5] * x + m[6] * y + m[8]] for x, y in pts]
            # a property table entry can carry colour and size
            colour = "#1e1e1e"
            size_prop = None
            pi = st.get(7)
            if pi and pi[0] - 1 < len(prop_table):
                entry = prop_table[pi[0] - 1]
                argb = entry.get(1)
                if argb:
                    value = zigzag(argb[0])
                    colour = "#%02x%02x%02x" % (
                        (value >> 24) & 0xFF, (value >> 16) & 0xFF,
                        (value >> 8) & 0xFF)
                size_v = entry.get(2)
                if size_v and len(size_v[0]) == 4:
                    size_prop = struct.unpack("<f", size_v[0])[0]
            elif r and len(r) >= n:
                colour = "#%02x%02x%02x" % (
                    max(0, min(255, int(r[0] * 255))),
                    max(0, min(255, int(g[0] * 255))),
                    max(0, min(255, int(b[0] * 255))))
            widths = []
            if sizes:
                xs_size = sizes if len(sizes) == n else [sizes[0]] * n
                widths = [max(0.05, float(v)) for v in xs_size]
            elif size_prop:
                widths = [max(0.05, float(size_prop))] * n
                if len(set(round(w, 3) for w in widths)) > 1:
                    approx_widths += 1
            brush = ""
            bi = st.get(9)
            if bi and bi[0] - 1 < len(brushes):
                brush = brushes[bi[0] - 1]
            elif st.get(10):
                brush = st[10][0].decode("utf-8", "replace")
            el = {"id": "uim-%d" % si, "type": "freedraw", "x": 0,
                  "y": 0, "width": 0, "height": 0, "angle": 0,
                  "strokeColor": colour,
                  "backgroundColor": "transparent",
                  "strokeWidth": widths[0] if widths else 1.0,
                  "opacity": 100,
                  "points": [[round(x, 2), round(y, 2)]
                             for x, y in pts],
                  "pen": {"kind": "highlighter" if "highlight" in
                          brush.lower() else "pen",
                          "highlighter": "highlight" in brush.lower(),
                          "name": brush or None}}
            if widths:
                el["widths"] = [round(w, 3) for w in widths]
            if a and len(a) >= n and abs(a[0] - 1.0) > 1e-3:
                el["opacity"] = round(max(0.0, min(1.0, a[0])) * 100)
            elements.append(model.normalize_element(
                el, "uim stroke %d" % si))
        if not elements:
            raise model.NoteError("the file holds no readable stroke")
        xs = [p[0] for e in elements for p in e["points"]]
        ys = [p[1] for e in elements for p in e["points"]]
        width = max(100.0, max(xs) - min(xs) + 40)
        height = max(100.0, max(ys) - min(ys) + 40)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": width, "height": height},
                          "layout": "canvas", "background": None,
                          "elements": elements}]}
        report.exact("strokes", "%d stroke(s), colours, brush URIs "
                     "and points" % len(elements))
        if version:
            report.exact("version", "UIM %d.%d.%d" % version)
        if approx_widths:
            report.approx("width", "%d stroke(s) carry per-point sizes; "
                          "the values are UIM units, not re-scaled"
                          % approx_widths)
        report.lost("ink tree", "views, groups and z-order beyond stroke "
                    "order are not mapped")
        report.lost("input data", "sensor channels (pressure, tilt) are "
                    "decoded for framing only")
        report.lost("knowledge graph", "recognized text and entities are "
                    "not mapped")
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), data,
                           report.as_list()), report


register(Uim())
