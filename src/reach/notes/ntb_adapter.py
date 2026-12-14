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
import base64
import hashlib
import math
import os
import struct
import zipfile

from . import flatbuf, flow, model, policy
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


def _pair(buf, table, index):
    raw = flatbuf.raw_field(buf, table, index, 8)
    if raw is None:
        return None
    return struct.unpack("<ff", raw)


def _asset_bytes(path, member):
    with zipfile.ZipFile(path) as archive:
        return archive.read(member)


def _ntb_shape(buf, payload, inset, number):
    origin = _pair(buf, payload, 1)
    kind = flatbuf.field(buf, payload, 4, 1, "<B")
    shape = _ref(buf, payload, 5)
    if origin is None or shape is None:
        return None
    width = flatbuf.field(buf, payload, 10, 4, "<f") or 2.0
    raw = flatbuf.raw_field(buf, payload, 9, 4) or b"\x1e\x1e\x1e\xff"
    colour = "#%02x%02x%02x" % tuple(raw[:3])
    opacity = round(raw[3] / 255 * 100) if len(raw) >= 4 else 100
    tool = flatbuf.field(buf, payload, 6, 1, "<B") or 0
    if kind == 1:
        start = _pair(buf, shape, 0) or (0.0, 0.0)
        end = _pair(buf, shape, 3)
        if end is None:
            return None
        points = [[round(origin[0] + start[0] - inset, 2),
                   round(origin[1] + start[1], 2)],
                  [round(origin[0] + end[0] - inset, 2),
                   round(origin[1] + end[1], 2)]]
        return model.normalize_element({
            "id": "ntb-shape-%d" % number, "type": "line",
            "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "strokeWidth": round(max(0.2, width), 3),
            "opacity": opacity, "points": points,
            "pen": {"kind": "highlighter" if tool == 2 else "pen",
                    "highlighter": tool == 2}}, "ntb line")
    if kind == 2:
        got = flatbuf.vector(buf, shape, 0)
        if not got:
            return None
        start, count = got
        points = []
        for index in range(count):
            x, y = struct.unpack_from("<ff", buf, start + 8 * index)
            points.append([round(origin[0] + x - inset, 2),
                           round(origin[1] + y, 2)])
        if len(points) < 2:
            return None
        return model.normalize_element({
            "id": "ntb-shape-%d" % number, "type": "path",
            "x": 0, "y": 0, "width": 0, "height": 0, "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "strokeWidth": round(max(0.2, width), 3),
            "opacity": opacity, "points": points, "closed": True,
            "pen": {"kind": "highlighter" if tool == 2 else "pen",
                    "highlighter": tool == 2}}, "ntb polygon")
    if kind == 3:
        size = _pair(buf, shape, 1)
        if size is None:
            return None
        return model.normalize_element({
            "id": "ntb-shape-%d" % number, "type": "ellipse",
            "x": round(origin[0] - inset, 2),
            "y": round(origin[1], 2),
            "width": round(max(1.0, abs(size[0])), 2),
            "height": round(max(1.0, abs(size[1])), 2),
            "angle": 0, "strokeColor": colour,
            "backgroundColor": "transparent",
            "strokeWidth": round(max(0.2, width), 3),
            "opacity": opacity,
            "pen": {"kind": "highlighter" if tool == 2 else "pen",
                    "highlighter": tool == 2}}, "ntb ellipse")
    return None


def _ntb_image(buf, payload, path, inset, number):
    media = _ref(buf, payload, 10)
    if media is None:
        return None
    asset = _ref(buf, media, 0)
    if asset is None:
        return None
    digest = flatbuf.raw_field(buf, asset, 0, 64)
    if digest is None:
        return None
    mime = flatbuf.string(buf, asset, 2) or "image/jpeg"
    if not mime.startswith("image/"):
        return None
    ext = {"image/png": ".png", "image/gif": ".gif"}.get(mime, ".jpg")
    member = "assets/" + digest.hex() + ext
    try:
        data = _asset_bytes(path, member)
    except KeyError:
        return None
    origin = _pair(buf, payload, 3)
    size = _pair(buf, payload, 6)
    if not origin or not size:
        return None
    rotation = flatbuf.field(buf, payload, 4, 4, "<f") or 0.0
    name = "%s-p1-image%d%s" % (
        os.path.splitext(os.path.basename(path))[0], number, ext)
    with open(os.path.join(os.path.dirname(os.path.abspath(path)),
                           name), "wb") as handle:
        handle.write(data)
    return model.normalize_element({
        "id": "ntb-image-%d" % number, "type": "image",
        "x": round(origin[0] - inset, 2), "y": round(origin[1], 2),
        "width": round(max(1.0, abs(size[0])), 2),
        "height": round(max(1.0, abs(size[1])), 2),
        "angle": round(math.degrees(rotation), 2),
        "opacity": 100, "file": name,
        "vendor": {"name": "ntb", "asset": member}}, "ntb image")


def _ntb_sticky(buf, payload, number):
    paper = _ref(buf, payload, 15)
    if paper is None:
        return None
    origin = _pair(buf, payload, 3)
    size = _pair(buf, payload, 6)
    if not origin or not size:
        return None
    raw = flatbuf.raw_field(buf, paper, 4, 4) or b"\xff\xf4\x8e\xff"
    colour = "#%02x%02x%02x" % tuple(raw[:3])
    return model.normalize_element({
        "id": "ntb-note-%d" % number, "type": "note",
        "x": round(origin[0], 2), "y": round(origin[1], 2),
        "width": round(max(1.0, abs(size[0])), 2),
        "height": round(max(1.0, abs(size[1])), 2),
        "angle": 0, "strokeColor": "#1e1e1e",
        "backgroundColor": colour, "strokeWidth": 1,
        "opacity": 100, "text": ""}, "ntb sticky note")


class Ntb(Adapter):
    name = "ntb"
    extensions = (".ntb",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text", "image", "note", "audio",
             "video", "file")
    blocks = True
    page_meta = ()
    backgrounds = ("pdf",)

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
            names = z.namelist()
            if "noteBundle" not in names:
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
        text_parts = []
        images = pdfs = audio = shapes = 0
        background = None
        known = {1, 3, 7, 8, 12, 13, 15, 18, 22}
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
            if op_type == 8:
                text = flatbuf.string(buf, payload, 1)
                if text:
                    text_parts.append(text)
                continue
            if op_type == 18:
                inset = (page_size[0] if page_size else 679.0) / 38.4
                element = _ntb_shape(buf, payload, inset,
                                     len(elements) + 1)
                if element:
                    elements.append(element)
                    shapes += 1
                continue
            if op_type == 22:
                inset = (page_size[0] if page_size else 679.0) / 38.4
                image = _ntb_image(buf, payload, path, inset,
                                  len(elements) + 1)
                if image:
                    elements.append(image)
                    images += 1
                    continue
                sticky = _ntb_sticky(buf, payload, len(elements) + 1)
                if sticky:
                    elements.append(sticky)
                    continue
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
            if not all(math.isfinite(ox + x) and math.isfinite(oy + y)
                       for x, y, _m in pts):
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
        pdf_members = [name for name in names
                       if name.startswith("assets/")
                       and name.lower().endswith(".pdf")]
        if pdf_members:
            member = pdf_members[0]
            try:
                data = _asset_bytes(path, member)
            except KeyError:
                data = None
            if data:
                name = "%s-paper1.pdf" % os.path.splitext(
                    os.path.basename(path))[0]
                with open(os.path.join(
                        os.path.dirname(os.path.abspath(path)), name),
                        "wb") as handle:
                    handle.write(data)
                background = {"type": "pdf", "file": name, "page": 1}
                pdfs += 1
            if len(pdf_members) > 1:
                report.lost("pdf paper", "%d extra PDF asset(s) have "
                            "no page placement" % (len(pdf_members) - 1))
        audio_members = [name for name in names
                         if name.startswith("assets/") and
                         os.path.splitext(name)[1].lower() in (
                             ".m4a", ".mp3", ".wav", ".aac", ".caf")]
        for member in audio_members:
            ext = os.path.splitext(member)[1].lower()
            name = "%s-audio%d%s" % (
                os.path.splitext(os.path.basename(path))[0],
                audio + 1, ext)
            try:
                data = _asset_bytes(path, member)
            except KeyError:
                continue
            with open(os.path.join(
                    os.path.dirname(os.path.abspath(path)), name),
                    "wb") as handle:
                handle.write(data)
            audio += 1
            elements.append(model.normalize_element({
                "id": "ntb-audio-%d" % audio, "type": "audio",
                "x": 20, "y": 20 + 40 * audio, "width": 120,
                "height": 30, "angle": 0, "opacity": 100,
                "file": name, "vendor": {"name": "ntb",
                                         "asset": member}},
                "ntb audio"))
        blocks = []
        flow_text = "".join(text_parts)
        if flow_text.strip():
            blocks.append({"id": "ntb-flow", "type": "paragraph",
                           "spans": [{"text": flow_text}]})
        if not elements and not blocks and background is None:
            raise model.NoteError("the note bundle holds no content "
                                  "reach reads")
        xs = [p[0] for e in elements for p in (e.get("points") or [])]
        ys = [p[1] for e in elements for p in (e.get("points") or [])]
        for element in elements:
            if element.get("type") in ("image", "note", "text"):
                xs.extend([float(element.get("x") or 0),
                           float(element.get("x") or 0) +
                           float(element.get("width") or 0)])
                ys.extend([float(element.get("y") or 0),
                           float(element.get("y") or 0) +
                           float(element.get("height") or 0)])
        if page_size:
            width, height = page_size
        else:
            width = max(612.0, (max(xs) - min(xs)) + 80)
            height = max(792.0, (max(ys) - min(ys)) + 80)
        page = {"page": {"width": width, "height": height},
                "layout": "flow" if blocks else "canvas",
                "background": background, "elements": elements}
        if blocks:
            page["blocks"] = blocks
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title or os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [page]}
        stroke_count = sum(1 for e in elements if e["type"] in (
            "freedraw", "path", "line", "ellipse", "rectangle",
            "diamond", "arrow"))
        report.exact("strokes", "%d stroke/shape element(s), colours, "
                     "widths and tool families" % stroke_count)
        if shapes:
            report.exact("shapes", "%d line/polygon/ellipse op(s)"
                         % shapes)
        if blocks:
            report.exact("text", "flow text as a paragraph block")
        if images:
            report.exact("images", "%d image(s) extracted" % images)
        if pdfs:
            report.exact("pdf paper", "%d PDF background(s)" % pdfs)
        if audio:
            report.exact("audio", "%d audio asset(s)" % audio)
        report.approx("geometry", "Bézier chains are flattened at four "
                      "samples per segment; control points are read as "
                      "relative to each segment's start")
        if unknown:
            report.lost("operations", "op types with no reader: %s"
                        % ", ".join(str(k) for k in sorted(unknown)))
        report.lost("erase masks", "partial erases are not represented")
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
            report.exact("bundle", "the original .ntb bytes (%d bytes)"
                         % len(data))
            return report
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
        ops = []
        objects = []
        assets = {}
        texts = images = notes = media_count = pdf_count = shapes = 0
        page_width = float((page.get("page") or {}).get("width") or 679.0)
        page_height = float((page.get("page") or {}).get("height") or 891.19)
        inset = page_width / 38.4
        # document metadata: paper size
        inner_size = flatbuf.table_obj(
            f3=("s8", struct.pack("<ff", page_width, page_height)))
        paper_sub = flatbuf.table_obj(f0=("ref", inner_size))
        doc_payload = flatbuf.table_obj(f1=("ref", paper_sub))
        doc_op = flatbuf.table_obj(f4=("u8", 1), f5=("ref", doc_payload))
        ops.append(doc_op)
        objects.extend([doc_op, doc_payload, paper_sub, inner_size])
        text_parts = []
        text_elements = 0
        for block in page.get("blocks") or []:
            text = flow._text(block)
            if text:
                text_parts.append(text)
            if block.get("type") == "embed" and block.get("kind") in (
                    "audio", "video") and block.get("file"):
                src = os.path.join(os.path.dirname(
                    os.path.abspath(path)), block["file"])
                if os.path.isfile(src):
                    with open(src, "rb") as handle:
                        data = handle.read()
                    digest = hashlib.sha512(data).digest()
                    ext = os.path.splitext(block["file"])[1].lower()
                    assets["assets/" + digest.hex() + ext] = data
                    media_count += 1
        for element in page.get("elements") or []:
            if element.get("type") == "text":
                text = element.get("text") or "".join(
                    span.get("text") or ""
                    for span in element.get("spans") or [])
                if text:
                    text_parts.append(text)
                    text_elements += 1
        if text_parts:
            texts = 1
            blob = flatbuf.bytes_obj(
                "\n\n".join(text_parts).encode("utf-8"))
            payload = flatbuf.table_obj(f1=("ref", blob))
            op = flatbuf.table_obj(f4=("u8", 8), f5=("ref", payload))
            ops.append(op)
            objects.extend([op, payload, blob])
        z_index = 1
        for element in page.get("elements") or []:
            kind = element.get("type")
            if kind == "image":
                filename = element.get("file")
                src = os.path.join(os.path.dirname(os.path.abspath(path)),
                                   filename or "")
                if not filename or not os.path.isfile(src):
                    report.lost("images", "%s is not beside the output"
                                % (filename or "image"))
                    continue
                with open(src, "rb") as handle:
                    data = handle.read()
                digest = hashlib.sha512(data).digest()
                ext = os.path.splitext(filename)[1].lower() or ".jpg"
                mime = "image/png" if ext == ".png" else "image/jpeg"
                asset_name = "assets/" + digest.hex() + ext
                assets[asset_name] = data
                mime_blob = flatbuf.bytes_obj(mime.encode())
                asset = flatbuf.table_obj(
                    f0=("s64", digest), f2=("ref", mime_blob))
                media = flatbuf.table_obj(
                    f0=("ref", asset),
                    f1=("s8", struct.pack("<ff",
                                          element.get("width") or 1,
                                          element.get("height") or 1)))
                payload = flatbuf.table_obj(
                    f3=("s8", struct.pack(
                        "<ff", float(element.get("x") or 0) + inset,
                        float(element.get("y") or 0))),
                    f4=("f32", math.radians(float(
                        element.get("angle") or 0))),
                    f6=("s8", struct.pack(
                        "<ff", element.get("width") or 1,
                        element.get("height") or 1)),
                    f9=("s8", struct.pack("<Q", z_index)),
                    f10=("ref", media))
                op = flatbuf.table_obj(f4=("u8", 22),
                                       f5=("ref", payload))
                ops.append(op)
                objects.extend([op, payload, media, asset, mime_blob])
                images += 1
                z_index += 1
                continue
            if kind == "note":
                colour = element.get("backgroundColor") or "#fff48e"
                text = (colour or "").lstrip("#")
                try:
                    rgba = bytes(int(text[i:i + 2], 16)
                                 for i in (0, 2, 4)) + b"\xff"
                except (ValueError, IndexError):
                    rgba = b"\xff\xf4\x8e\xff"
                paper = flatbuf.table_obj(f4=("s4", rgba))
                payload = flatbuf.table_obj(
                    f3=("s8", struct.pack("<ff",
                                          element.get("x") or 0,
                                          element.get("y") or 0)),
                    f4=("f32", math.radians(float(
                        element.get("angle") or 0))),
                    f6=("s8", struct.pack(
                        "<ff", element.get("width") or 1,
                        element.get("height") or 1)),
                    f9=("s8", struct.pack("<Q", z_index)),
                    f15=("ref", paper))
                op = flatbuf.table_obj(f4=("u8", 22),
                                       f5=("ref", payload))
                ops.append(op)
                objects.extend([op, payload, paper])
                notes += 1
                z_index += 1
                continue
            if kind in ("audio", "video", "file"):
                filename = element.get("file")
                src = os.path.join(os.path.dirname(os.path.abspath(path)),
                                   filename or "")
                if filename and os.path.isfile(src):
                    with open(src, "rb") as handle:
                        data = handle.read()
                    digest = hashlib.sha512(data).digest()
                    ext = os.path.splitext(filename)[1].lower()
                    assets["assets/" + digest.hex() + ext] = data
                    media_count += 1
                continue
        background = page.get("background") or {}
        if background.get("type") == "pdf" and background.get("file"):
            src = os.path.join(os.path.dirname(os.path.abspath(path)),
                               background["file"])
            if os.path.isfile(src):
                with open(src, "rb") as handle:
                    data = handle.read()
                digest = hashlib.sha512(data).digest()
                assets["assets/" + digest.hex() + ".pdf"] = data
                pdf_count += 1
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
            for name, data in assets.items():
                z.writestr(name, data)
        report.exact("strokes", "%d stroke(s), colours and nominal "
                     "widths" % len(strokes))
        if texts:
            report.exact("text", "flow text as a text op")
        if text_elements:
            report.approx("text boxes", "%d positioned text element(s) "
                          "are written as flow text; the sidecar keeps "
                          "their boxes" % text_elements)
        if images:
            report.exact("images", "%d image op(s)" % images)
        if notes:
            report.exact("notes", "%d sticky note op(s)" % notes)
        if media_count:
            report.exact("audio", "%d audio/video/file asset(s)"
                         % media_count)
        if pdf_count:
            report.exact("pdf paper", "%d PDF background asset(s)"
                         % pdf_count)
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
    inner = _ref(buf, sub, 0)
    if inner is None:
        return None
    raw = flatbuf.raw_field(buf, inner, 3, 8)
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
