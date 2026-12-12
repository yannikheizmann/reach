"""Read a `.goodnotes` archive: page order, page size and paper from
the event log, and each page's live objects (strokes, fills, and
counts of what this reader does not draw).

The layout, recovered from the format's public reverse-engineering
notes:

- `index.notes.pb`   records of `{1: page uuid}` in creation order
- `index.events.pb`  op log: `f54` creates a page (`f2` uuid, `f3`
  layer, `f4` position key), `f3`/`f55` change layer/position;
  a layer's info op (`f1` layer, `f2` info) names its paper (`f4`),
  the paper's page (`f5`, 1-based) and the canvas size (`f8`:
  `{1: w, 2: h}`); registers are `{1: value, 2: {1: version}}` and
  the highest version wins. Pages sort by position key.
- `notes/<uuid>`     a stream of length-delimited records in
  (header, body) pairs; a body is one message whose field number is
  the object kind (7 stroke, 9 fill, 8/21/12 text, 1 image,
  22 connector). Deleted objects carry header `f3 = 1`.
- `attachments/<uuid>`  paper PDFs, images.

A stroke body: `f2` the Apple-LZ4 framed `tpl` geometry, `f4` the
RGBA colour (float sub-fields 1..4), `f6` a translation
`{1: dx, 2: dy}` added to every point. A fill body references its
outline stroke's uuid in `f5` and carries the interior RGBA in `f7`.
"""
import re
import struct
import zipfile

from . import lz4, tpl, wire

UUID = re.compile(
    rb"([0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
    rb"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})")


class ArchiveError(ValueError):
    pass


def uuid_of(v):
    if isinstance(v, (bytes, bytearray)):
        m = UUID.search(bytes(v))
        if m:
            return m.group(1).decode("ascii").upper()
    return None


def _versioned(msg):
    f = wire.parse(msg) if isinstance(msg, (bytes, bytearray)) else {}
    value = f.get(1, [None])[0]
    if not isinstance(value, (bytes, bytearray)) or not value:
        return None
    ver = f.get(2, [None])[0]
    version = 0
    if isinstance(ver, (bytes, bytearray)):
        v = wire.parse(ver).get(1, [0])[0]
        version = v if isinstance(v, int) else 0
    return version, bytes(value)


class PageMeta:
    def __init__(self):
        self.member = None
        self.layer = None
        self.canvas = None
        self.paper = None
        self.paper_page = 0


def _layer_info(records):
    info = {}
    for rec in records:
        t = wire.parse(rec)
        if 1 not in t or 2 not in t:
            continue
        layer = uuid_of(t[1][0])
        msg = t[2][0]
        if not layer or not isinstance(msg, (bytes, bytearray)):
            continue
        paper = None
        canvas = None
        paper_page = 0
        for f, _wt, v in wire.iter_fields(msg):
            if f == 4:
                paper = uuid_of(v) or paper
            elif f == 5 and isinstance(v, int) and v >= 1:
                paper_page = v - 1
            elif f == 8 and isinstance(v, (bytes, bytearray)):
                cf = wire.parse(v)
                if 1 in cf and 2 in cf:
                    w, h = cf[1][0], cf[2][0]
                    if 100 < w < 8000 and 100 < h < 8000:
                        canvas = (float(w), float(h))
        if canvas or paper:
            info[layer] = (paper, canvas, paper_page)
    return info


def _page_metas(events, members):
    """Pages in display order, with layer/canvas/paper."""
    recs = wire.records(events) if events else []
    layers = _layer_info(recs)
    prefix = {}
    for m in members:
        prefix[m[-36:][:32]] = m
    created, layer, position = [], {}, {}

    def assign(reg, page, msg):
        v = _versioned(msg)
        if v and v[0] >= reg.get(page, (-1, b""))[0]:
            reg[page] = v

    for rec in recs:
        t = wire.parse(rec)
        for op in (54, 3, 55):
            if op not in t or not isinstance(t[op][0],
                                             (bytes, bytearray)):
                continue
            body = wire.parse(t[op][0])
            page = uuid_of(body.get(2, [None])[0])
            if not page:
                continue
            if op == 54:
                created.append(page)
                assign(layer, page, body.get(3, [None])[0])
                assign(position, page, body.get(4, [None])[0])
            elif op == 3:
                assign(layer, page, body.get(3, [None])[0])
            else:
                assign(position, page, body.get(3, [None])[0])
    out = []
    for page in created:
        m = PageMeta()
        m.member = prefix.get(page[:32])
        lay = uuid_of(layer[page][1]) if page in layer else None
        m.layer = lay
        if lay and lay in layers:
            m.paper, m.canvas, m.paper_page = layers[lay]
        out.append(m)
    keyed = sorted(out, key=lambda p: position.get(
        p.member[-36:][:32] if p.member else "",
        (0, b""))[1])
    return keyed


def _deleted_pages(events):
    out = set()
    for rec in wire.records(events) if events else []:
        t = wire.parse(rec)
        f1 = t.get(1, [None])[0]
        if not isinstance(f1, (bytes, bytearray)):
            continue
        if 56 in t:
            out.add(bytes(f1).decode("ascii", "ignore").strip()[:32])
    return out


def open_archive(path):
    try:
        z = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as e:
        raise ArchiveError("not a .goodnotes archive: %s" % e)
    return z


def _parse_objects(data):
    """[(kind, id, body_fields, header_bytes, body_bytes)] in file
    order; the raw pair rides along for objects the model does not
    draw."""
    out = []
    header = {}
    hbytes = b""
    for rec in wire.records(data):
        top = wire.parse(rec)
        if len(top) == 1:
            kind = next(iter(top))
            body = top[kind][0]
            if not isinstance(body, (bytes, bytearray)):
                header, hbytes = top, rec
                continue
            fields = wire.parse(bytes(body))
            oid = uuid_of(fields.get(1, [None])[0]) or ""
            deleted = fields.get(14, [0])[0] == 1 or \
                header.get(3, [0])[0] == 1
            if not deleted:
                out.append((kind, oid, fields, hbytes, rec))
            header, hbytes = {}, b""
            continue
        header, hbytes = top, rec
    return out


def _rgba(msg):
    if not isinstance(msg, (bytes, bytearray)):
        return None
    f = wire.parse(msg)
    vals = []
    for i in (1, 2, 3, 4):
        v = f.get(i, [0.0])[0]
        vals.append(float(v) if isinstance(v, (int, float)) else 0.0)
    if len(vals) == 4 and vals[3] == 0.0 and not f.get(4):
        vals[3] = 1.0
    return tuple(vals)


_SHAPE_DEFAULT_WIDTH = 10.3937


def _point_msg(v):
    if not isinstance(v, (bytes, bytearray)):
        return None
    f = wire.parse(v)
    x, y = f.get(1, [None])[0], f.get(2, [None])[0]
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return (float(x), float(y))
    return None


def _transform(local, centre, rot):
    import math
    ca, sa = math.cos(rot), math.sin(rot)
    cx, cy = centre
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca)
            for x, y in local]


def shape_outline(geometry):
    """(points, closed, width_units) of a shape geometry message
    (`f9` on a stroke, `f4` on a fill). Coordinates are canvas
    units; the shape type is the populated field."""
    import math
    f = wire.parse(geometry)
    pts = closed = None

    def pt(v):
        return _point_msg(v)

    cand = f.get(1, [None])[0]
    if isinstance(cand, (bytes, bytearray)):
        poly = [p for p in (pt(v) for v in wire.parse(cand).get(1, []))
                if p]
        if len(poly) >= 2:
            pts = poly
            closed = (len(poly) > 2
                      and math.dist(poly[0], poly[-1]) < 1e-3)
    if pts is None and isinstance(f.get(2, [None])[0],
                                  (bytes, bytearray)):
        b = wire.parse(f[2][0])
        p0, p1, p2 = (pt(b.get(k, [None])[0]) for k in (1, 2, 3))
        if p0 and p1 and p2:
            pts = []
            for i in range(33):
                t = i / 32
                a, bb, c = (1 - t) ** 2, 2 * (1 - t) * t, t * t
                pts.append((a * p0[0] + bb * p1[0] + c * p2[0],
                            a * p0[1] + bb * p1[1] + c * p2[1]))
            closed = False
    for field_no, kind in ((3, "rect"), (4, "ellipse")):
        msg = f.get(field_no, [None])[0]
        if pts is None and isinstance(msg, (bytes, bytearray)):
            g = wire.parse(msg)
            centre, axes = (pt(g.get(1, [None])[0]),
                            pt(g.get(2, [None])[0]))
            if not (centre and axes):
                continue
            rot = g.get(3, [0.0])[0]
            rot = rot if isinstance(rot, (int, float)) else 0.0
            if kind == "rect":
                hw, hh = axes[0] / 2, axes[1] / 2
                local = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh),
                         (-hw, -hh)]
            else:
                local = [(axes[0] * math.cos(2 * math.pi * i / 72),
                          axes[1] * math.sin(2 * math.pi * i / 72))
                         for i in range(73)]
            pts = _transform(local, centre, rot)
            closed = True
    if not pts:
        return None
    w = f.get(15, [None])[0]
    w = w if isinstance(w, (int, float)) and 0.05 < w < 200 \
        else _SHAPE_DEFAULT_WIDTH
    return pts, bool(closed), float(w)


class Stroke:
    def __init__(self, sid, paths, color, fill=None, kind="pen"):
        self.id = sid
        self.paths = paths          # [[(x, y, width), ...], ...]
        self.color = color          # (r, g, b, a) floats
        self.fill = fill
        self.kind = kind


def read_page(data):
    """(strokes, count_text, count_images, opaque) of one page.
    `opaque` holds the raw record pairs of objects the model does
    not draw (text, images, connectors), so writing the same
    format back is lossless."""
    strokes, fills, texts, images, opaque = [], [], 0, 0, []
    for kind, oid, f, hraw, braw in _parse_objects(data):
        if kind == 7:
            color = _rgba(f.get(4, [None])[0]) or (0.0, 0.0, 0.0, 1.0)
            dx = dy = 0.0
            origin = f.get(6, [None])[0]
            if isinstance(origin, (bytes, bytearray)):
                of = wire.parse(origin)
                dx = of.get(1, [0.0])[0] or 0.0
                dy = of.get(2, [0.0])[0] or 0.0
            # a shape-recognised stroke keeps its geometry in f9;
            # its blob is then a bare style template
            geom = f.get(9, [None])[0]
            if isinstance(geom, (bytes, bytearray)) and geom:
                out = shape_outline(bytes(geom))
                if out:
                    pts, closed, w = out
                    strokes.append(Stroke(
                        oid, [[(x + dx, y + dy, w) for x, y in pts]],
                        color))
                    continue
            blob = None
            for v in f.get(2, []):
                if isinstance(v, (bytes, bytearray)) and lz4.is_framed(v):
                    blob = v
                    break
            if blob is None:
                continue
            try:
                paths, pencil = tpl.decode(lz4.decompress(blob))
            except (ValueError, struct.error):
                continue
            if not paths:
                continue
            dx = dy = 0.0
            origin = f.get(6, [None])[0]
            if isinstance(origin, (bytes, bytearray)):
                of = wire.parse(origin)
                dx = of.get(1, [0.0])[0] or 0.0
                dy = of.get(2, [0.0])[0] or 0.0
            paths = [[(x + dx, y + dy, w) for x, y, w in path]
                     for path in paths]
            strokes.append(Stroke(oid, paths, color,
                                  kind="pencil" if pencil else "pen"))
        elif kind == 9:
            fills.append(f)
        elif kind in (8, 21, 12):
            texts += 1
            opaque.append((hraw, braw))
        elif kind == 1:
            images += 1
            opaque.append((hraw, braw))
        elif kind == 22:
            opaque.append((hraw, braw))
    by_id = {s.id: s for s in strokes}
    for f in fills:
        target = f.get(5, [None])[0]
        if not isinstance(target, (bytes, bytearray)):
            continue
        sid = uuid_of(target)
        st = by_id.get(sid)
        if st is None:
            continue
        rgba = _rgba(f.get(7, [None])[0])
        if rgba is not None:
            st.fill = rgba
    strokes.reverse()       # the file lists topmost first
    return strokes, texts, images, opaque


def pdf_page_size(data, index=0):
    """The MediaBox of a paper PDF (page `index`, 0-based; falls back
    to its first box)."""
    boxes = re.findall(rb"/MediaBox\s*\[\s*(-?[\d.]+)\s+"
                       rb"(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]", data)
    if not boxes:
        return None
    x0, y0, x1, y1 = boxes[min(index, len(boxes) - 1)]
    return (float(x1) - float(x0), float(y1) - float(y0))
