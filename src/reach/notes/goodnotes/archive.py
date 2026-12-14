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
import base64
import re
import struct
import zipfile

from . import lz4, tpl, wire

UUID = re.compile(
    rb"([0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
    rb"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})")


class ArchiveError(ValueError):
    pass


def check_export_structure(z):
    """Check the document and member links used by reach's exports."""
    schema = wire.first(z.read("schema.pb"), 1)
    events = [wire.parse(r) for r in wire.records(z.read("index.events.pb"))]

    def event_body(event, kind):
        body = event.get(kind, [b""])[0]
        return wire.parse(body)

    if not schema or not events:
        raise ArchiveError("archive has no schema or event log")
    creation = event_body(events[0], 30)
    document_id = creation.get(1, [None])[0]
    if (not uuid_of(document_id) or events[0].get(1) != [document_id]
            or creation.get(20) != [schema]):
        raise ArchiveError("archive has no matching document creation ID")
    members = set(z.namelist())
    for namespace, kind, owner_field in (
            ("notes", 102, 16), ("attachments", 6, 6)):
        prefix = namespace + "/"
        indexed = set()
        registered = set()
        for event in events:
            body = event_body(event, kind)
            if body.get(owner_field) == [document_id]:
                if body.get(1) != event.get(1):
                    raise ArchiveError("mismatched %s registration ID" % namespace)
                registered.add(prefix.encode() + body[1][0])
        for entry in wire.records(z.read("index.%s.pb" % namespace)):
            uid = wire.first(entry, 1)
            path = wire.first(entry, 2)
            if not uuid_of(uid) or path != prefix.encode() + uid:
                raise ArchiveError("invalid %s index entry" % namespace)
            indexed.add(path)
        actual = {name.encode() for name in members if name.startswith(prefix)}
        if indexed != actual or registered != actual:
            raise ArchiveError("unlinked %s archive members" % namespace)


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
        # Native layer events carry the layer UUID in f2 of their body.
        # Older reach exports put it only in the outer record.
        layer = uuid_of(wire.first(msg, 2)) or layer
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
                    if (isinstance(w, (int, float))
                            and isinstance(h, (int, float))
                            and 0 < w < float("inf")
                            and 0 < h < float("inf")):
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
    for page in sorted(created, key=lambda uid: position.get(uid, (0, b""))[1]):
        m = PageMeta()
        m.member = prefix.get(page[:32])
        lay = uuid_of(layer[page][1]) if page in layer else None
        m.layer = lay
        if lay and lay in layers:
            m.paper, m.canvas, m.paper_page = layers[lay]
        out.append(m)
    return out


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


def document_title(events):
    """Read the notebook title from its versioned creation record."""
    for record in wire.records(events):
        body = wire.first(record, 30)
        if isinstance(body, bytes):
            title = _versioned(wire.first(body, 2))
            if title:
                return title[1].decode("utf-8", "replace")
    return None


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
                out.append((kind, oid, fields, hbytes, rec, header))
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
    shape_kind = None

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
            if closed:
                shape_kind = "polygon"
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
            shape_kind = kind
    if not pts:
        return None
    w = f.get(15, [None])[0]
    w = w if isinstance(w, (int, float)) and 0.05 < w < 200 \
        else _SHAPE_DEFAULT_WIDTH
    return pts, bool(closed), float(w), shape_kind


class Stroke:
    def __init__(self, sid, paths, color, fill=None, kind="pen",
                 shape=None):
        self.id = sid
        self.shape = shape
        self.paths = paths          # [[(x, y, width), ...], ...]
        self.color = color          # (r, g, b, a) floats
        self.fill = fill
        self.kind = kind


def _point(v):
    if not isinstance(v, (bytes, bytearray)):
        return None
    f = wire.parse(v)
    x, y = f.get(1, [None])[0], f.get(2, [None])[0]
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return (float(x), float(y))
    return None


def _matrix(msg):
    """(top-left, size) of a placement matrix message: fields 1 and
    2 are point messages."""
    f = wire.parse(msg)
    p1, p2 = _point(f.get(1, [None])[0]), _point(f.get(2, [None])[0])
    if p1 and p2:
        return p1, p2
    return None


def _rtf_group(text, start):
    """(end index, the group) of the brace group starting at `start`."""
    depth = 0
    i = start
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i + 1, text[start:i + 1]
        i += 1
    return len(text), text[start:]


def _rtf_destination(text, name):
    """(start, end) of a destination group ``{\name ...}``, or None."""
    needle = "{\\" + name
    i = text.find(needle)
    if i < 0:
        return None
    j, _ = _rtf_group(text, i)
    return i, j


_LIST_TOKEN = re.compile(
    r"^\s*(?:\d+[.)]|[\u2022\u25e6\u25aa\u25ab\u2023\u25cf\u25cb"
    r"\u25c6\u25c7\u25a0\u25a1])\s*\t")


def _rtf_tables(text):
    """(fonts, colours, list groups, text): the font, colour and list
    tables read, and every destination the page does not show removed
    except ``listtext``, which the run parser turns into paragraph
    metadata."""
    fonts = {}
    group = _rtf_destination(text, "fonttbl")
    if group:
        table = text[group[0]:group[1]]
        inner = re.sub(r"^\{\\fonttbl", "", table)
        if inner.endswith("}"):
            inner = inner[:-1]
        for entry in inner.split(";"):
            m = re.search(r"\\f(\d+)", entry)
            if not m:
                continue
            name = re.sub(r"\\[a-zA-Z]+-?\d* ?", "", entry)
            name = name.replace("{", "").replace("}", "").strip()
            if name:
                fonts[int(m.group(1))] = name
    colors = ["#000000"]
    group = _rtf_destination(text, "colortbl")
    if group:
        table = text[group[0]:group[1]]
        for m in re.finditer(r"\\red(\d+)\\green(\d+)\\blue(\d+)",
                             table):
            colors.append("#%02x%02x%02x" % tuple(
                min(255, int(v)) for v in m.groups()))
    lists = []
    for name in ("listtable", "listoverridetable"):
        while True:
            i = text.find("{\\*\\" + name)
            if i < 0:
                break
            j, raw = _rtf_group(text, i)
            lists.append(raw)
            text = text[:i] + text[j:]
    for name in ("fonttbl", "colortbl", "stylesheet", "info", "pict",
                 "expandedcolortbl"):
        while True:
            group = _rtf_destination(text, name)
            if not group:
                break
            text = text[:group[0]] + text[group[1]:]
    while True:
        i = text.find("{\\*")
        if i < 0:
            break
        end, _ = _rtf_group(text, i)
        text = text[:i] + text[end:]
    return fonts, colors, lists, text


def _rtf_group_text(group):
    """The plain text of a small group such as ``{\\listtext\t1.\t}``."""
    s = group[1:-1] if group.startswith("{") else group
    s = re.sub(r"\\[a-zA-Z]+-?\d* ?", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\\'([0-9a-fA-F]{2})",
               lambda m: bytes([int(m.group(1), 16)]).decode(
                   "cp1252", "replace"), s)
    s = re.sub(r"\\u(-?\d+)\??",
               lambda m: chr(int(m.group(1)) % 65536), s)
    return s.replace("\\\\", "\\")


def _rtf_parse(rtf):
    """(runs, list groups) of a Cocoa RTF document."""
    fonts, colors, lists, text = _rtf_tables(
        rtf.decode("cp1252", "replace"))
    base = {"bold": False, "italic": False, "underline": False,
            "strike": False, "size": 14.0, "color": "#111111",
            "font": None, "align": "left", "list_id": None,
            "level": 0}
    stack = [dict(base)]
    runs = []
    at_start = True
    pending = [None]
    pending_buf = [""]

    def key(st):
        return (st["bold"], st["italic"], st["underline"],
                st["strike"], st["size"], st["color"], st["font"])

    def emit(piece):
        nonlocal at_start
        if not piece:
            return
        marker = pending[0] if at_start else None
        if marker:
            if not pending_buf[0] and piece.startswith(marker):
                piece = piece[len(marker):]
            elif not pending_buf[0] and marker.startswith(piece):
                pending_buf[0] = piece
                return
            else:
                probe = pending_buf[0] + piece
                if marker.startswith(probe):
                    pending_buf[0] = probe
                    return
                if probe.startswith(marker):
                    piece = probe[len(marker):]
                else:
                    piece = probe
                pending_buf[0] = ""
            if not piece:
                return
        st = stack[-1]
        k = key(st)
        if runs and runs[-1]["_key"] == k and not at_start:
            runs[-1]["text"] += piece
        else:
            run = {"text": piece, "_key": k,
                   "bold": st["bold"], "italic": st["italic"],
                   "underline": st["underline"], "strike": st["strike"],
                   "size": st["size"], "color": st["color"]}
            if st["font"]:
                run["font"] = st["font"]
            if at_start:
                if st["align"] != "left":
                    run["align"] = st["align"]
                if st["list_id"] is not None:
                    run["listId"] = st["list_id"]
                if st["level"]:
                    run["level"] = st["level"]
            if marker:
                raw = marker.strip("\t")
                run["marker"] = (raw + "\t") if raw else marker
                run["list"] = "numbered" if re.match(
                    r"^\s*\d+[.)]?$", raw.strip()) else "bullet"
                pending[0] = None
            runs.append(run)
        at_start = piece.endswith("\n")

    def apply(word, param):
        st = stack[-1]
        if word in ("b", "i", "ul", "strike", "strikedl"):
            name = {"b": "bold", "i": "italic", "ul": "underline",
                    "strike": "strike", "strikedl": "strike"}[word]
            st[name] = param != 0
        elif word == "ulnone":
            st["underline"] = False
        elif word == "plain":
            stack[-1] = dict(base)
        elif word == "pard":
            st["align"] = "left"
            st["list_id"] = None
            st["level"] = 0
        elif word == "ls" and param is not None:
            st["list_id"] = param
        elif word == "ilvl" and param is not None:
            st["level"] = param
        elif word == "fs" and param is not None:
            st["size"] = max(1.0, param / 2.0)
        elif word == "cf" and param is not None:
            st["color"] = colors[param] if 0 < param < len(colors) \
                else "#111111"
        elif word == "f" and param is not None:
            st["font"] = fonts.get(param)
        elif word in ("qc", "qr", "ql", "qj"):
            st["align"] = {"qc": "center", "qr": "right",
                           "ql": "left", "qj": "justify"}[word]
        elif word == "par" or word == "line":
            emit("\n")
        elif word == "tab" or word == "~":
            emit("\t")

    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "{":
            if text.startswith("{\\listtext", i):
                end, group = _rtf_group(text, i)
                raw = _rtf_group_text(group).strip("\t")
                pending[0] = (raw + "\t") if raw else None
                i = end
                continue
            stack.append(dict(stack[-1]))
            i += 1
        elif ch == "}":
            if len(stack) > 1:
                stack.pop()
            i += 1
        elif ch == "\\":
            j = i + 1
            if j >= n:
                break
            c = text[j]
            if c in "\\{}":
                emit(c)
                i = j + 1
            elif c == "'":
                hexpair = text[j + 1:j + 3]
                try:
                    emit(bytes([int(hexpair, 16)]).decode(
                        "cp1252", "replace"))
                except ValueError:
                    pass
                i = j + 3
            elif c in "~-":
                if c == "~":
                    emit("\u00a0")
                i = j + 1
            elif c == "_":
                emit("\u2011")
                i = j + 1
            elif c.isalpha():
                k = j
                while k < n and text[k].isalpha():
                    k += 1
                word = text[j:k]
                sign = 1
                if k < n and text[k] == "-":
                    sign, k = -1, k + 1
                start = k
                while k < n and text[k].isdigit():
                    k += 1
                param = sign * int(text[start:k]) if k > start else None
                if k < n and text[k] == " ":
                    k += 1
                if word == "u" and param is not None:
                    emit(chr(param % 65536))
                    if k < n and text[k] == "?":
                        k += 1
                else:
                    apply(word, param)
                i = k
            else:
                i = j + 1
        else:
            j = i
            while j < n and text[j] not in "\\{}":
                j += 1
            emit(text[i:j])
            i = j
    if runs:
        while runs and not runs[0]["text"].strip():
            runs.pop(0)
        if runs:
            runs[0]["text"] = runs[0]["text"].lstrip()
        while runs and not runs[-1]["text"].strip():
            runs.pop()
        if runs:
            runs[-1]["text"] = runs[-1]["text"].rstrip()
        for run in runs:
            run.pop("_key", None)
    return [r for r in runs if r["text"]], lists


def _rtf_runs(rtf):
    return _rtf_parse(rtf)[0]


def _anchor(v):
    if not isinstance(v, (bytes, bytearray)):
        return None
    inner = wire.parse(bytes(v)).get(1, [None])[0]
    return _point(inner)


def read_connector(fields):
    """A kind-22 connector as an arrow element (canvas units): the
    route from f21.f1 to f21.f3 (with its elbow when present), the
    width from f32.f1 and the colour from f32.f3.f1."""
    # only the connector shape the published format describes is
    # mapped; a variant with other fields stays opaque so a
    # same-format round trip keeps it byte for byte
    if set(fields) - {21, 31, 32}:
        return None
    if fields.get(31) and fields[31][0] not in (2, 2.0):
        return None
    f21b = fields.get(21, [None])[0]
    f32b = fields.get(32, [None])[0]
    if not isinstance(f21b, (bytes, bytearray)) \
            or not isinstance(f32b, (bytes, bytearray)):
        return None
    f21 = wire.parse(bytes(f21b))
    if set(f21) - {1, 2, 3, 4, 5}:
        return None
    start, end = _anchor(f21.get(1, [None])[0]), \
        _anchor(f21.get(3, [None])[0])
    if not start or not end:
        return None
    route = [start, end]
    elbow = _point(f21.get(2, [None])[0])
    if elbow:
        if f21.get(4, [0])[0] == 1:
            route = [start, (start[0], elbow[1]),
                     (end[0], elbow[1]), end]
        else:
            route = [start, (elbow[0], start[1]),
                     (elbow[0], end[1]), end]
    style = wire.parse(bytes(f32b))
    if set(style) - {1, 3}:
        return None
    w = style.get(1, [None])[0]
    w = (w if isinstance(w, (int, float)) and w > 0 else 1.0) \
        * tpl.UNIFORM_WIDTH_FACTOR
    colour = style.get(3, [None])[0]
    rgba = None
    if isinstance(colour, (bytes, bytearray)):
        inner = wire.parse(bytes(colour)).get(1, [None])[0]
        rgba = _rgba(inner)
    rgba = rgba or (0.0, 0.0, 0.0, 1.0)
    return {
        "id": "",
        "type": "arrow",
        "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
        "strokeColor": "#%02x%02x%02x" % tuple(
            max(0, min(255, round(c * 255))) for c in rgba[:3]),
        "backgroundColor": "transparent",
        "strokeWidth": w,
        "opacity": round(max(0.0, min(1.0, rgba[3])) * 100, 1),
        "points": [[round(x, 3), round(y, 3)] for x, y in route],
    }


def _opaque_entry(hraw, braw, **extra):
    """A raw object pair in the model's opaque bucket."""
    entry = {"vendor": "goodnotes",
             "header": base64.b64encode(hraw).decode(),
             "body": base64.b64encode(braw).decode()}
    entry.update(extra)
    return entry


def _hex_rgba(rgba):
    return "#%02x%02x%02x" % tuple(
        max(0, min(255, round(c * 255))) for c in rgba[:3])


def _attrs_of(msg):
    """(colour hex, size) of a character-attribute message."""
    if not isinstance(msg, (bytes, bytearray)):
        return None, None
    f = wire.parse(bytes(msg))
    color = None
    col = f.get(3, [None])[0]
    if isinstance(col, (bytes, bytearray)):
        rgba = _rgba(bytes(col))
        if rgba:
            color = _hex_rgba(rgba)
    size = f.get(40, [None])[0]
    if not (isinstance(size, (int, float)) and size > 0):
        size = None
    return color, size


_DEFAULT_WEIGHT = -60
_INHERIT_WEIGHT = -404


def _signed(v):
    v = int(v)
    return v - (1 << 64) if v >= 1 << 63 else v


def _char_style(msg, base):
    """A character-attribute message resolved over a base style:
    colour, size, font, weight (bold), italic, underline, strike."""
    out = dict(base)
    if not isinstance(msg, (bytes, bytearray)):
        return out
    f = wire.parse(bytes(msg))
    color, size = _attrs_of(bytes(msg))
    if color:
        out["color"] = color
    if size:
        out["size"] = size
    font = f.get(30, [None])[0]
    if isinstance(font, (bytes, bytearray)) and font:
        out["font"] = bytes(font).decode("utf-8", "replace")
    weight = f.get(60, [None])[0]
    if isinstance(weight, int):
        weight = _signed(weight)
        if weight != _INHERIT_WEIGHT:
            out["bold"] = weight > _DEFAULT_WEIGHT
    for field_no, name in ((2, "underline"), (1, "strike"),
                           (50, "italic")):
        v = f.get(field_no, [None])[0]
        if isinstance(v, int):
            out[name] = v != 0
    return out


def _paragraph_style(msg):
    """The alignment and list kind a paragraph-attribute message
    carries."""
    out = {}
    if not isinstance(msg, (bytes, bytearray)):
        return out
    f = wire.parse(bytes(msg))
    align = f.get(4, [None])[0]
    if isinstance(align, int):
        out["align"] = {2: "center", 3: "right"}.get(align, "left")
    lst = f.get(3, [None])[0]
    if isinstance(lst, (bytes, bytearray)):
        style = wire.parse(bytes(lst)).get(1, [None])[0]
        if style is None:
            out["list"] = "bullet"
        elif isinstance(style, int):
            out["list"] = "numbered" if _signed(style) == 1 else None
    return out


def _list_kind(msg):
    """'bullet' or 'numbered' of a paragraph-attribute message, or
    None. An empty list style is a bullet, style 1 is numbered."""
    if not isinstance(msg, (bytes, bytearray)):
        return None
    f = wire.parse(bytes(msg))
    lst = f.get(3, [None])[0]
    if not isinstance(lst, (bytes, bytearray)):
        return None
    style = wire.parse(bytes(lst)).get(1, [None])[0]
    if style is None:
        return "bullet"
    if isinstance(style, int) and style in (1, 2 ** 64 - 1 + 2):
        return "numbered"
    if isinstance(style, int) and style >= 2 ** 63:
        return "numbered" if style - 2 ** 64 == 1 else None
    return None


def read_text_object(fields, oid=""):
    """A kind-21 Cocoa text object as a text record (canvas units),
    or None: placement in f20.f1, size in f32.f2, runs in f32.f1.f2,
    defaults in f32.f5.f1 and the inset in f32.f10."""
    f20 = fields.get(20, [None])[0]
    f32 = fields.get(32, [None])[0]
    if not isinstance(f20, (bytes, bytearray)) \
            or not isinstance(f32, (bytes, bytearray)):
        return None
    origin = _point(wire.parse(bytes(f20)).get(1, [None])[0])
    if not origin:
        return None
    content = wire.parse(bytes(f32))
    size = _point(content.get(2, [None])[0]) or (0.0, 0.0)
    container = content.get(1, [None])[0]
    blob = None
    if isinstance(container, (bytes, bytearray)):
        blob = wire.parse(bytes(container)).get(2, [None])[0]
    if not isinstance(blob, (bytes, bytearray)) or not blob:
        return None
    raw = bytes(blob)
    try:
        if lz4.is_framed(raw):
            raw = lz4.decompress(raw)
    except (ValueError, struct.error):
        return None
    base = {"color": "#111111", "size": 18.0, "bold": False,
            "italic": False, "underline": False, "strike": False,
            "font": None}
    dmsg = content.get(5, [None])[0]
    if isinstance(dmsg, (bytes, bytearray)):
        base = _char_style(
            wire.parse(bytes(dmsg)).get(1, [None])[0], base)
    inset = content.get(10, [None])[0]
    top = left = 0.0
    if isinstance(inset, (bytes, bytearray)):
        ins = wire.parse(bytes(inset))
        if isinstance(ins.get(1, [None])[0], (int, float)):
            top = float(ins[1][0])
        if isinstance(ins.get(2, [None])[0], (int, float)):
            left = float(ins[2][0])
    parts, runs = [], []
    started, numbers = False, 0
    for rmsg in wire.parse(raw).get(1, []):
        if not isinstance(rmsg, (bytes, bytearray)):
            continue
        run = wire.parse(bytes(rmsg))
        t = run.get(1, [None])[0]
        if not isinstance(t, (bytes, bytearray)):
            continue
        piece = bytes(t).decode("utf-8", "replace")
        style = _char_style(run.get(2, [None])[0], base)
        para = _paragraph_style(run.get(3, [None])[0])
        # the native run, as stored: the app redraws list markers
        native = {"text": piece}
        for key in ("color", "size", "bold", "italic", "underline",
                    "strike", "font"):
            if style.get(key) not in (None, False) or \
                    key in ("color", "size"):
                native[key] = style[key]
        native.update(para)
        runs.append(native)
        kind = para.get("list")
        for i, seg in enumerate(piece.split("\n")):
            if i:
                parts.append("\n")
                started = False
            if not seg:
                continue
            if not started:
                # the first text of a paragraph carries its list
                # marker; the app draws the marker itself, so the
                # portable text carries it for other readers
                started = True
                numbers = numbers + 1 if kind == "numbered" else 0
                if kind == "numbered":
                    seg = "%d. %s" % (numbers, seg)
                elif kind == "bullet":
                    seg = "\u2022 " + seg
            parts.append(seg)
    text = "".join(parts)
    if not text:
        return None
    return {
        "id": oid or "text",
        "x": origin[0] + left, "y": origin[1] + top,
        "width": size[0], "height": size[1],
        "text": text,
        "fontSize": runs[0].get("size") if runs else base["size"],
        "color": runs[0].get("color") if runs else base["color"],
        "runs": runs,
    }


def read_flow_text(fields, oid=""):
    """A kind-12 "start typing" paragraph: Cocoa RTF with no
    geometry. Returns the paragraph's styled runs and its layout
    hints (index, indent, pitch); the page lays it out in reading
    order."""
    rtf = fields.get(3, [None])[0]
    if not isinstance(rtf, (bytes, bytearray)):
        return None
    runs = _rtf_runs(bytes(rtf))
    if not runs:
        return None
    # the stored list marker is literal text; the app draws its own,
    # so the run loses it and carries the list kind instead
    first = runs[0]
    marker = first.pop("marker", "") or ""
    if marker:
        display = marker.replace("\t", " ")
    else:
        m = re.match(r"^(?:(\d+)\.|\u2022)\t", first["text"])
        display = ""
        if m:
            marker = m.group(0)
            display = marker.replace("\t", " ")
            first["text"] = first["text"][m.end():]
            first["list"] = "numbered" if m.group(1) else "bullet"
            runs[0] = first
            if not first["text"]:
                runs.pop(0)
    if not runs:
        return None
    text = display + "".join(r["text"] for r in runs)
    text = text.replace("\t", " ")
    if not text.strip():
        return None
    size = runs[0].get("size") or 18.0
    color = runs[0].get("color") or "#111111"
    m = re.search(r"\\sl(-?\d+)", bytes(rtf).decode("cp1252", "replace"))
    pitch = abs(int(m.group(1))) / 20.0 if m else max(size * 1.4,
                                                       size + 4)
    indent = 0
    f27 = fields.get(27, [None])[0]
    if isinstance(f27, (bytes, bytearray)):
        v = wire.parse(bytes(f27)).get(1, [None])[0]
        if isinstance(v, int):
            indent = v
    index = 0
    f13 = fields.get(13, [None])[0]
    if isinstance(f13, (bytes, bytearray)):
        v = wire.parse(bytes(f13)).get(1, [None])[0]
        if isinstance(v, (bytes, bytearray)):
            v = wire.parse(bytes(v)).get(1, [None])[0]
        if isinstance(v, int):
            index = v
    return {"id": oid or "text", "text": text, "fontSize": size,
            "color": color, "width": 0.0, "height": pitch,
            "runs": runs,
            "flow": {"index": index, "indent": indent,
                     "pitch": round(pitch, 3), "marker": marker}}


def read_page(data, attachments=None, save_image=None):
    """(items, opaque, lost images, lost texts, unknown kinds) of
    one page, where
    items are `(kind, record)` in paint order (`stroke`, `arrow`,
    `text`, `image`). Images are extracted as files through
    `save_image`; `opaque` holds the raw record pairs of every
    unmodeled object, so a same-format write loses nothing."""
    items, fills, opaque = [], [], []
    unknown = 0
    flows = []
    lost_images = 0
    texts_lost = 0
    attachments = attachments or {}
    for kind, oid, f, hraw, braw, hfields in _parse_objects(data):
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
                    pts, closed, w, shape_kind = out
                    items.append(("stroke", Stroke(
                        oid, [[(x + dx, y + dy, w) for x, y in pts]],
                        color, shape=shape_kind)))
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
            pen_style = f.get(3, [0])[0]
            if f.get(5, [0])[0] == 1:
                pen_kind = "highlighter"
            elif pen_style == 5 or pencil:
                pen_kind = "pencil"
            elif pen_style == 1:
                pen_kind = ("marker" if f.get(20, [b""])[0]
                            == b"\n\x00" else "fountain")
            else:
                pen_kind = "pen"
            items.append(("stroke", Stroke(oid, paths, color, kind=pen_kind)))
        elif kind == 9:
            fills.append(f)
        elif kind == 8:
            rtf = None
            for v in f.values():
                for x in v:
                    if isinstance(x, (bytes, bytearray)) \
                            and b"\\rtf1" in x:
                        rtf = bytes(x)
                        break
            mat = _matrix(f.get(2, [None])[0]) \
                if isinstance(f.get(2), list) else None
            runs, lists = _rtf_parse(rtf) if rtf else ([], [])
            if runs and mat:
                text = "".join(
                    ((r.get("marker") or "").replace("\t", " ")
                     + r["text"]) for r in runs)
                record = {
                    "id": oid or "text",
                    "x": mat[0][0], "y": mat[0][1],
                    "width": mat[1][0], "height": mat[1][1],
                    "text": text,
                    "fontSize": runs[0].get("size") or 14.0,
                    "color": runs[0].get("color") or "#111111",
                    "runs": runs,
                    "textBox": True,
                }
                if lists:
                    record["rtfLists"] = lists
                items.append(("text", record))
            else:
                texts_lost += 1
                opaque.append(_opaque_entry(hraw, braw))
        elif kind == 21:
            text = read_text_object(f, oid)
            if text is not None:
                items.append(("text", text))
            else:
                texts_lost += 1
                opaque.append(_opaque_entry(hraw, braw))
        elif kind == 12:
            flow = read_flow_text(f, oid)
            if flow is not None:
                flows.append(flow)
            else:
                texts_lost += 1
                opaque.append(_opaque_entry(hraw, braw))
        elif kind == 1:
            mat = _matrix(f.get(2, [None])[0]) \
                if isinstance(f.get(2), list) else None
            uuid = None
            for hf in (7, 4):
                u = uuid_of(hfields.get(hf, [None])[0])
                if u:
                    uuid = u
                    break
            blob = attachments.get(uuid or "")
            if mat and blob and save_image:
                fname = save_image(blob)
                if fname:
                    items.append(("image", {
                        "x": mat[0][0], "y": mat[0][1],
                        "width": mat[1][0], "height": mat[1][1],
                        "file": fname, "id": oid}))
                    continue
                lost_images += 1
            else:
                lost_images += 1
            extra = {}
            if blob and uuid:
                extra = {"attachment": uuid,
                         "data": base64.b64encode(blob).decode()}
            opaque.append(_opaque_entry(hraw, braw, **extra))
        elif kind == 22:
            arrow = read_connector(f)
            if arrow is not None:
                items.append(("arrow", arrow))
            else:
                opaque.append(_opaque_entry(hraw, braw))
        else:
            # a live object whose kind has no branch above: keep the
            # record whole so a same-format round trip still returns
            # it, and count it so the read report names it instead
            # of dropping it silently
            opaque.append(_opaque_entry(hraw, braw))
            unknown += 1
    by_id = {s.id: s for kind, s in items if kind == "stroke"}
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
    # flowing paragraphs carry no geometry: lay them out in reading
    # order below the page's first baseline, one pitch apart
    flows.sort(key=lambda r: r["flow"]["index"])
    baseline = 91.63
    for flow in flows:
        size = flow["fontSize"]
        meta = flow["flow"]
        flow["x"] = 44.0 + meta["indent"] * 31.0
        flow["y"] = baseline - size
        baseline += meta["pitch"]
        items.append(("text", flow))
    items.reverse()         # the file lists topmost first
    return items, opaque, lost_images, texts_lost, unknown


def pdf_page_size(data, index=0):
    """The MediaBox of a paper PDF (page `index`, 0-based; falls back
    to its first box)."""
    boxes = re.findall(rb"/MediaBox\s*\[\s*(-?[\d.]+)\s+"
                       rb"(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]", data)
    if not boxes:
        return None
    x0, y0, x1, y1 = boxes[min(index, len(boxes) - 1)]
    return (float(x1) - float(x0), float(y1) - float(y0))
