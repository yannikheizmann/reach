"""Onyx Boox Notes (`.note`): a zip of protobuf metadata and point blobs.

A single-note archive roots everything at `<noteId>/`: `note_info`
(document metadata and page order), `pageModel/pb/<uuid>` (page
entries), `point/<pageId>/...points` (all strokes of a page, each a
16-byte big-endian record with x, y, tilt, pressure and a
cumulative time), and `shape/<pageId>#...zip` (nested zips holding
protobuf stroke metadata: UUID, colour, thickness, pen type, text).

The format is documented publicly by the MIT `boox-note-optimizer`
project and Inkterop's format notes. reach reads pages in the
document's page order, strokes with their pressure and colour, text
boxes as text, and declares what it does not map (templates,
background images, charcoal grain, rich-text formatting). Width for
the constant pens is the stored thickness; the two variable pens use
the published fits, declared approximated.
"""
import io
import json
import os
import struct
import uuid as _uuid
import zipfile

from . import model, policy
from ._draw import arrow_head_strokes, outline
from .fidelity import Report
from .registry import Adapter, register

#: Boox pen type -> reach pen family
PENS = {2: "ballpoint", 5: "fountain", 15: "highlighter",
        21: "marker", 22: "charcoal", 37: "fill", 40: "shape",
        60: "calligraphy", 61: "calligraphy"}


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
    """A protobuf message as {field: [values]}: varints and fixed
    widths as ints, length-delimited values as bytes."""
    out, i = {}, 0
    while i < len(buf):
        key, i = varint(buf, i)
        field, wire = key >> 3, key & 7
        if wire == 0:
            value, i = varint(buf, i)
        elif wire == 1:
            value = struct.unpack_from("<q", buf, i)[0]
            i += 8
        elif wire == 2:
            n, i = varint(buf, i)
            value = buf[i:i + n]
            i += n
        elif wire == 5:
            value = struct.unpack_from("<I", buf, i)[0]
            i += 4
        else:
            break
        out.setdefault(field, []).append(value)
    return out


def _s(msg, field, default=None):
    v = msg.get(field)
    if not v:
        return default
    raw = v[0]
    return raw.decode("utf-8", "replace") if isinstance(raw, bytes) \
        else raw


def _i(msg, field, default=0):
    v = msg.get(field)
    return v[0] if v else default


def _f(msg, field, default=0.0):
    v = msg.get(field)
    if not v:
        return default
    return struct.unpack("<f", struct.pack("<I", v[0] & 0xFFFFFFFF))[0]


def _points(blob):
    """{shapeUUID: [points]} of one page's #points member."""
    if len(blob) < 80:
        return {}
    index_start = struct.unpack_from(">I", blob, len(blob) - 4)[0]
    if not 0 < index_start < len(blob):
        return {}
    strokes = {}
    i = index_start
    while i + 44 <= len(blob) - 4:
        uuid = blob[i:i + 36].decode("ascii", "replace").strip()
        offset, size = struct.unpack_from(">II", blob, i + 36)
        i += 44
        chunk = blob[offset:offset + size]
        pts = []
        j = 4
        while j + 16 <= len(chunk):
            x, y = struct.unpack_from(">ff", chunk, j)
            pressure = struct.unpack_from(">H", chunk, j + 10)[0]
            t = struct.unpack_from(">I", chunk, j + 12)[0]
            pts.append({"x": x, "y": y,
                        "pressure": pressure / 4095.0, "t": t})
            j += 16
        if pts:
            strokes[uuid] = pts
    return strokes


def _shapes(z, prefix, page_id):
    """{shapeUUID: shape fields} of one page's nested shape zips."""
    out = {}
    for name in z.namelist():
        if not name.startswith(prefix + "shape/"):
            continue
        if not name.lower().endswith(".zip"):
            continue
        stem = os.path.basename(name)
        if not stem.startswith(page_id + "#"):
            continue
        try:
            inner = z.read(name)
            import io
            with zipfile.ZipFile(io.BytesIO(inner)) as iz:
                for member in iz.namelist():
                    data = iz.read(member)
                    top = pb(data)
                    for entry in top.get(1, []):
                        if not isinstance(entry, bytes):
                            continue
                        msg = pb(entry)
                        uuid = _s(msg, 1)
                        if uuid:
                            out[uuid] = msg
        except (zipfile.BadZipFile, ValueError, struct.error):
            continue
    return out


class Boox(Adapter):
    name = "boox"
    extensions = (".note", ".boox")
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") and b"note_info" in head

    def read(self, path):
        report = Report(self.name)
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a zip: %s"
                                  % (os.path.basename(path), e))
        with z:
            names = z.namelist()
            info_name = next((n for n in names
                              if n.endswith("note/pb/note_info")), None)
            if not info_name:
                raise model.NoteError("no note_info in %s"
                                      % os.path.basename(path))
            prefix = info_name[:-len("note/pb/note_info")]
            info = pb(z.read(info_name))
            # a multi-note archive wraps each note's metadata at field 1
            if set(info) == {1}:
                info = pb(info[1][0])
            title = _s(info, 6) or os.path.splitext(
                os.path.basename(path))[0]
            order = []
            names_json = _s(info, 20)
            if names_json:
                try:
                    parsed = json.loads(names_json)
                    if isinstance(parsed, list):
                        order = [str(x) for x in parsed]
                except ValueError:
                    order = []
            size = (_f(info, 22, 1860.0), _f(info, 23, 2480.0))
            page_ids = order or []
            for name in names:
                if name.startswith(prefix + "point/"):
                    pid = name[len(prefix + "point/"):].split("/")[0]
                    if pid and pid not in page_ids:
                        page_ids.append(pid)
            pages = []
            text_boxes = 0
            approx_widths = 0
            unknown_pens = set()
            media_files = sum(1 for n in names
                              if "/media/" in n or "/resource/" in n)
            for pid in page_ids:
                blob_name = next((n for n in names
                                  if n.startswith(prefix + "point/"
                                                  + pid + "/")
                                  and n.endswith("#points")), None)
                if not blob_name:
                    continue
                strokes = _points(z.read(blob_name))
                shapes = _shapes(z, prefix, pid)
                elements = []
                for si, (uuid, pts) in enumerate(strokes.items(), 1):
                    shape = shapes.get(uuid, {})
                    pen = _i(shape, 12)
                    if pen and pen not in PENS:
                        unknown_pens.add(pen)
                    family = PENS.get(pen, "pen")
                    text = _s(shape, 10)
                    if text and family in ("text", 0):
                        pass
                    if text:
                        text_boxes += 1
                        elements.append(model.normalize_element({
                            "id": "boox-%s-%d" % (pid[:8], si),
                            "type": "text", "x": pts[0]["x"],
                            "y": pts[0]["y"], "width": 300,
                            "height": 30, "text": text,
                            "fontSize": 16,
                            "spans": [{"text": text}]},
                            "boox text %s" % uuid))
                        continue
                    argb = _i(shape, 4) & 0xFFFFFFFF
                    colour = "#%02x%02x%02x" % (
                        (argb >> 16) & 0xFF, (argb >> 8) & 0xFF,
                        argb & 0xFF)
                    thickness = struct.unpack(
                        "<f", struct.pack("<I", _i(shape, 5))
                    )[0] if _i(shape, 5) else 1.0
                    mean_p = sum(p["pressure"] for p in pts) / len(pts)
                    if pen in (5, 60, 61):
                        widths = [max(0.5, thickness * 1.37 *
                                      (p["pressure"] ** 0.59))
                                  for p in pts]
                        approx_widths += 1
                    elif pen == 21:
                        widths = [max(0.5, thickness * 2.35 *
                                      (p["pressure"] ** 0.43))
                                  for p in pts]
                        approx_widths += 1
                    else:
                        widths = [max(0.5, thickness)] * len(pts)
                    el = {"id": "boox-%s-%d" % (pid[:8], si),
                          "type": "freedraw", "x": 0, "y": 0,
                          "width": 0, "height": 0, "angle": 0,
                          "strokeColor": colour,
                          "backgroundColor": "transparent",
                          "strokeWidth": widths[0], "opacity": 100,
                          "points": [[round(p["x"], 2),
                                      round(p["y"], 2)] for p in pts],
                          "widths": [round(w, 3) for w in widths],
                          "pressures": [round(p["pressure"], 3)
                                        for p in pts],
                          "pen": {"kind": family,
                                  "highlighter": family == "highlighter"}}
                    if family == "highlighter" and argb >> 24 < 255:
                        el["opacity"] = round((argb >> 24) / 255 * 100)
                    elements.append(model.normalize_element(
                        el, "boox stroke %s" % uuid))
                pages.append({"page": {"width": size[0],
                                       "height": size[1]},
                              "layout": "canvas", "background": None,
                              "elements": elements})
            if not pages:
                raise model.NoteError("the archive holds no readable "
                                      "page")
            doc = {"type": model.KIND, "version": model.VERSION,
                   "title": title, "pages": pages}
            strokes_n = sum(1 for p in pages for e in p["elements"]
                            if e["type"] == "freedraw")
            report.exact("pages", "%d page(s), %d stroke(s), colours "
                         "and pressures" % (len(pages), strokes_n))
            if approx_widths:
                report.approx("width", "%d variable-width stroke(s) use "
                              "the published fits; the rest draw at the "
                              "stored thickness" % approx_widths)
            if text_boxes:
                report.approx("text", "%d text box(es) placed at their "
                              "first anchor; rich-text formatting is "
                              "flattened" % text_boxes)
            if unknown_pens:
                report.approx("pen types", "pen type(s) with no family "
                              "read as plain ink: %s"
                              % ", ".join(str(p) for p in
                                          sorted(unknown_pens)))
            if media_files:
                report.lost("images", "%d media/resource file(s) in the "
                            "archive are not mapped" % media_files)
            report.lost("templates", "page templates and background "
                        "images are not mapped")
            report.lost("charcoal", "charcoal grain is a device "
                        "texture; strokes draw as ink")
            raw = open(path, "rb").read()
            return model.stamp(model.validate(doc), self.name,
                               os.path.basename(path), raw,
                               report.as_list()), report


    def write(self, doc, path):
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        page_ids = [str(_uuid.uuid4()) for _ in pages]
        width = pages[0]["page"]["width"]
        height = pages[0]["page"]["height"]
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for pid, page in zip(page_ids, pages):
                strokes = []
                shapes = []
                for e in page["elements"]:
                    if e["type"] == "text":
                        rid = str(_uuid.uuid4())
                        strokes.append((rid, [[e["x"], e["y"]],
                                             [e["x"] + 1, e["y"] + 1]]))
                        shapes.append((rid, _shape_msg(
                            rid, 0, 0, 1.0, e.get("text") or "")))
                        continue
                    pts = outline(e)
                    if len(pts) < 2:
                        continue
                    rid = str(_uuid.uuid4())
                    strokes.append((rid, pts))
                    shapes.append((rid, _shape_msg(
                        rid, _pen(e), _argb(e), _thickness(e), "")))
                    if e["type"] == "arrow":
                        for head in arrow_head_strokes(
                                pts, e.get("strokeWidth")):
                            if len(head) >= 2:
                                hid = str(_uuid.uuid4())
                                strokes.append((hid, head))
                                shapes.append((hid, _shape_msg(
                                    hid, _pen(e), _argb(e),
                                    _thickness(e), "")))
                z.writestr("point/%s/reach#points" % pid,
                           _points_blob(strokes))
                z.writestr("shape/%s#reach.zip" % pid,
                           _shapes_zip(shapes))
            info = _pb_bytes(6, (doc.get("title") or "reach note")
                             .encode("utf-8"))
            info += _pb_bytes(20, json.dumps(page_ids).encode("utf-8"))
            info += _pb_fixed32(22, struct.unpack(
                "<I", struct.pack("<f", float(width)))[0])
            info += _pb_fixed32(23, struct.unpack(
                "<I", struct.pack("<f", float(height)))[0])
            z.writestr("note/pb/note_info", info)
            z.writestr("end_tag.bin", b"Document for Onyx Boox")
        report.exact("pages", "%d page(s) with point blobs and shape "
                     "metadata" % len(pages))
        report.approx("width", "variable pens use the published "
                      "pressure fits; constant pens use the stored "
                      "thickness")
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") or e.get("runs")
                       for p in pages for e in p["elements"])
        shaped = any(e["type"] not in ("freedraw", "path", "text")
                     for p in pages for e in p["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "the visible blob stores pressure "
                          "and thickness; exact widths, runs and shape "
                          "types ride in the sidecar")
        return report


def _varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def _pb_varint(field, value):
    return _varint(field << 3) + _varint(int(value))


def _pb_bytes(field, data):
    return _varint((field << 3) | 2) + _varint(len(data)) + data


def _pb_fixed32(field, value):
    return _varint((field << 3) | 5) + struct.pack("<I", int(value))


def _shape_msg(rid, pen, argb, thickness, text):
    out = _pb_bytes(1, rid.encode("ascii"))
    if argb:
        out += _pb_varint(4, argb)
    out += _pb_varint(5, struct.unpack(
        "<I", struct.pack("<f", float(thickness)))[0])
    if text:
        out += _pb_bytes(10, text.encode("utf-8"))
    out += _pb_varint(12, int(pen))
    return out


def _shapes_zip(shapes):
    top = b"".join(_pb_bytes(1, msg) for _rid, msg in shapes)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("shapes", top)
    return buf.getvalue()


def _points_blob(strokes):
    body = bytearray()
    index = bytearray()
    for rid, pts in strokes:
        if len(pts) < 2:
            continue
        chunk = b"\x00\x00\x00\x00"
        for k, (x, y) in enumerate(pts):
            chunk += struct.pack(">ffHHI", float(x), float(y), 0,
                                 2048, k * 16)
        off = len(body)
        body += chunk
        index += rid.encode("ascii")[:36].ljust(36, b" ") \
            + struct.pack(">II", off, len(chunk))
    return bytes(body) + bytes(index) \
        + struct.pack(">I", len(body))


def _pen(e):
    kind = ((e.get("pen") or {}).get("kind") or "").lower()
    if "highlighter" in kind:
        return 15
    return {"fountain": 5, "marker": 21, "calligraphy": 60,
            "charcoal": 22, "ballpoint": 2}.get(kind, 2)


def _argb(e):
    value = e.get("strokeColor") or "#1e1e1e"
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        value = "#1e1e1e"
    try:
        r, g, b = (int(value[i:i + 2], 16) for i in (1, 3, 5))
    except ValueError:
        r, g, b = 30, 30, 30
    alpha = int(round(max(0, min(100, float(
        e.get("opacity", 100)))) / 100.0 * 255))
    return (alpha << 24) | (r << 16) | (g << 8) | b


def _thickness(e):
    return max(1.0, float(e.get("strokeWidth") or 2.0))

register(Boox())
