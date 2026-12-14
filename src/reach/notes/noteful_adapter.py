"""Noteful `.noteful`: the reverse-engineered TLV container.

A `.noteful` file starts with ``AABBCCDE``, stores TLV records and raw
files, and ends with a footer record indexing every object. The
document record points at pages; each page points at a layer whose
field 2 is the ink stream. Ink records are ``f1 01`` strokes and
``f1 02`` colour changes; points are page units, with pressure where
the tool flag says so.

The reader maps strokes to canonical `freedraw` elements (page units
to points, colour and opacity from the RGBA colour record, width from
the stroke, highlighter from the style). Partial eraser masks become
separate visible runs. Paper templates become page ruling. Unknown
ink records and container objects are kept as opaque page objects so a
writer can put them back.

The writer emits a paper-template notebook with one layer per page and
the same stroke stream. Text, images, PDF backgrounds, arbitrary page
fields and foreign objects ride in the sidecar; the visible Notebook
shows ink and paper only. App acceptance is not claimed.

The container, TLV and ink codecs are vendored from the MIT-licensed
`openninoor/noteful-mcp` project (`_noteful/`, license beside it),
whose FORMAT.md documents the format from real notebooks checked
against the app.
"""
import base64
import math
import os
import struct
import time
import uuid

from . import model
from ._noteful import Container
from ._noteful import ink as nink
from ._noteful.tlv import F_ARRAY, F_CLOCK, Field, Record
from .fidelity import Report
from .registry import Adapter, register

APPLE_EPOCH = 978307200
PAGE_SCALE = 1.8333333333333333
A4 = (595.2756, 841.8898)
PAGE_SIZE = (A4[0] * PAGE_SCALE, A4[1] * PAGE_SCALE)
FORMAT_ID = "noteful"
COVER_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4"
    "nWNgYAAAAAMCAQ9Q9QkAAAAASUVORK5CYII=")


def _uuid():
    return uuid.uuid4().hex.upper()


def _now_us():
    return int((time.time() - APPLE_EPOCH) * 1_000_000)


def _clock():
    return struct.pack(">Q", _now_us())


def _field(key, kind, value, clock=False, array=False):
    return Field(key, (F_ARRAY if array else 0) | (F_CLOCK if clock else 0),
                 kind, value, _clock() if clock else None)


def _s(key, value, clock=False):
    return _field(key, 0x05, value, clock)


def _i64(key, value, clock=False):
    return _field(key, 0x02, value, clock)


def _u8(key, value, clock=False):
    return _field(key, 0x01, value, clock)


def _u32(key, value, clock=False):
    return _field(key, 0x12, value, clock)


def _rec(key, fields, clock=False):
    return _field(key, 0x07, Record(fields), clock)


def _ordered(ids, records):
    now = _now_us()
    return Record([
        _field(1, 0x05, ids, array=True),
        _field(2, 0x02, [now + i for i in range(len(ids))], array=True),
        _field(3, 0x01, [1] * len(ids), array=True),
        _field(0, 0x07, records, array=True)])


def _positions(count):
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    out = []
    for i in range(count):
        a, b = divmod(i, len(alphabet))
        out.append("+E" + alphabet[a % len(alphabet)] + alphabet[b] + "aaa")
    return out


def _empty_set():
    return _ordered([], [])


def _layer_record(blob, elements=()):
    return Record([
        _i64(1, 288),
        _field(2, 0x06, blob),
        _field(3, 0x02, [], array=True),
        _field(4, 0x02, [], array=True),
        _field(5, 0x07, _ordered([e[0] for e in elements],
                                 [e[1] for e in elements]))])


def _page_record(page_id, layer_id, template, position, files=()):
    return Record([
        _s(1, page_id),
        _rec(2, [_s(0, layer_id),
                 _field(2, 0x05, list(files), array=True),
                 _field(3, 0x05, [], array=True)]),
        _rec(4, [_field(0, 0x11, 2),
                 _field(1, 0x21, PAGE_SIZE), _u8(2, 0),
                 _i64(3, 0), _s(4, ""), _s(6, template)], clock=True),
        _s(5, position, clock=True),
        _s(6, _uuid()),
        _u8(7, 0, clock=True),
        _u8(9, 0, clock=True)])


def _page_record_pdf(page_id, layer_id, pdf_id, pdf_page, position,
                    files=()):
    return Record([
        _s(1, page_id),
        _rec(2, [_s(0, layer_id),
                 _field(2, 0x05, list(files), array=True),
                 _field(3, 0x05, [], array=True)]),
        _rec(4, [_field(0, 0x11, 1),
                 _field(1, 0x21, PAGE_SIZE), _u8(2, 0),
                 _i64(3, int(pdf_page)), _s(4, pdf_id),
                 _i64(5, 0)], clock=True),
        _s(5, position, clock=True),
        _s(6, _uuid()),
        _u8(7, 0, clock=True),
        _u8(9, 0, clock=True)])


def _document_record(doc_id, pages):
    layers = _ordered([], [])
    layers.fields[0] = _field(1, 0x12, [0], array=True)
    layers.fields[1] = _field(2, 0x02, [_now_us()], array=True)
    layers.fields[2] = _field(3, 0x01, [1], array=True)
    layers.fields[3] = _field(0, 0x07, [Record([
        _s(1, "Layer 1", clock=True), _u32(2, 0), _s(3, "0", clock=True),
        _u8(4, 0, clock=True), _u8(5, 0, clock=True),
        _field(6, 0x03, 1.0, clock=True), _u8(7, 0, clock=True)])],
        array=True)
    return Record([
        _s(1, doc_id),
        _field(2, 0x07, _ordered([p.get(1) for p in pages], pages)),
        _field(3, 0x07, layers),
        _field(7, 0x07, _empty_set()),
        _field(4, 0x07, _empty_set()),
        _field(5, 0x07, _empty_set()),
        _s(6, _uuid()), _u32(8, 0, clock=True), _i64(9, 0),
        _field(10, 0x07, _empty_set())])


def _info_record(doc_id, title, cover_id, first_thumb, size_hint):
    now = time.time() - APPLE_EPOCH
    return Record([
        _s(1, doc_id), _i64(2, 0), _s(3, title, clock=True),
        _s(4, "", clock=True), _field(5, 0x04, now),
        _rec(6, [_u8(i, 0, clock=True) for i in range(1, 7)]),
        _rec(7, [_s(1, cover_id), _s(2, first_thumb)], clock=True),
        _s(8, "", clock=True), _s(9, "", clock=True), _s(10, _uuid()),
        _rec(11, [_i64(0, 0), _rec(1, [
            _field(0, 0x03, [0.0, 0.0, 0.0, 0.0], array=True)])],
             clock=True),
        _field(12, 0x04, now), _field(13, 0x13, size_hint),
        _i64(14, 0), _s(15, "", clock=True)])


def _hex_colour(rgba):
    return "#%02x%02x%02x" % tuple(
        max(0, min(255, round(value * 255))) for value in rgba[:3])


def _rgba(colour, opacity):
    text = (colour or "#000000").lstrip("#")
    if len(text) == 3:
        text = "".join(ch * 2 for ch in text)
    try:
        red, green, blue = (int(text[i:i + 2], 16) for i in (0, 2, 4))
    except (ValueError, IndexError):
        red = green = blue = 0
    alpha = max(0.0, min(1.0, float(opacity) / 100.0))
    return (red / 255.0, green / 255.0, blue / 255.0, alpha)


def _stroke_element(stroke, number):
    runs = stroke.runs() if stroke.mask else [stroke.points]
    out = []
    for run in runs:
        if len(run) < 2:
            continue
        points = [[round(x / PAGE_SCALE, 2), round(y / PAGE_SCALE, 2)]
                  for x, y, _pressure in run]
        element = {
            "id": "noteful-ink-%d-%d" % (number, len(out) + 1),
            "type": "freedraw", "x": 0, "y": 0, "width": 0,
            "height": 0, "angle": 0,
            "strokeColor": _hex_colour(stroke.color),
            "backgroundColor": "transparent",
            "strokeWidth": max(0.2, round(
                stroke.width / PAGE_SCALE, 3)),
            "opacity": max(0, min(100, round(
                stroke.color[3] * 100))),
            "points": points,
            "pressures": [round(max(0.0, min(1.0, pressure)), 3)
                          for _x, _y, pressure in run],
            "pen": {"kind": "highlighter" if stroke.highlighter
                    else "pen",
                    "highlighter": stroke.highlighter},
        }
        out.append(element)
    return out


def _place(frame, local):
    cx, cy, w, h, rotation = frame
    c, s = math.cos(rotation), math.sin(rotation)
    out = []
    for x, y in local:
        dx, dy = x - w / 2, y - h / 2
        out.append((cx + dx * c - dy * s, cy + dx * s + dy * c))
    return out


def _magic_ext(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith(b"GIF87a") or data.startswith(b"GIF89a"):
        return ".gif"
    if data.startswith(b"BM"):
        return ".bmp"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    return ".bin"


def _image_element(file_id, x, y, width, height, angle, pixel_size):
    now = _now_us()
    eid = _uuid()
    return eid, Record([
        _s(1, eid),
        _rec(2, [_field(1, 0x20, [x + width / 2, y + height / 2,
                                  width, height,
                                  math.radians(angle) if angle else 0.0],
                       array=True)], clock=True),
        _u32(4, 0, clock=True),
        _i64(5, now, clock=True),
        _rec(6, [
            _i64(22, 288), _i64(1, 1),
            _field(2, 0x21, (width, height), clock=True),
            _s(10, file_id), _i64(24, 1),
            _field(11, 0x21, (float(pixel_size[0]),
                              float(pixel_size[1])))], clock=True),
        _s(7, "", clock=True),
        _field(8, 0x20, 1.0, clock=True),
        _field(9, 0x11, 0, clock=True),
        _i64(10, now)])


def _read_strokes(blob):
    strokes, opaque = [], []
    for item in nink.decode(blob):
        if isinstance(item, nink.Stroke):
            strokes.append(item)
        else:
            opaque.append(item.raw)
    return strokes, opaque


def _objects_by_name(container):
    return dict(container.objects)


class Noteful(Adapter):
    name = "noteful"
    extensions = (".noteful",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "line", "arrow", "rectangle",
             "ellipse", "diamond")
    blocks = True
    page_meta = ("ruling",)
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head[:4] == bytes.fromhex("AABBCCDE")

    def read(self, path):
        report = Report(self.name)
        try:
            container = Container.read(path)
        except (OSError, ValueError) as exc:
            raise model.NoteError("%s is not a readable .noteful file: %s"
                                  % (os.path.basename(path), exc))
        doc_id = container.doc_id
        info = container.info
        title = str(info.get(3) or os.path.splitext(
            os.path.basename(path))[0])
        document = container.document
        page_list = document.get(2) or Record([])
        order = page_list.get(1) or []
        records = {record.get(1): record
                   for record in (page_list.get(0) or [])}
        pages = []
        images = []
        pdfs = 0
        consumed = {"n:" + doc_id, "d:" + doc_id}
        cover = info.get(7) or Record([])
        if cover.get(1):
            consumed.add(cover.get(1))
        for number, page_id in enumerate(order, 1):
            record = records.get(page_id)
            if record is None:
                continue
            consumed.add(page_id)
            layers = record.get(2) or Record([])
            layer_ids = [value for value in [layers.get(0)] if value]
            consumed.update(layer_ids)
            style = record.get(4) or Record([])
            kind = style.get(0) if style else 2
            size = style.get(1) if style else PAGE_SIZE
            template = style.get(6) if kind != 1 else None
            background = None
            if kind == 1:
                pdf_id = style.get(4)
                data = container.objects.get(pdf_id) if pdf_id else None
                if isinstance(data, bytes) and data:
                    name = "%s-p%d-paper.pdf" % (
                        os.path.splitext(os.path.basename(path))[0],
                        number)
                    with open(os.path.join(
                            os.path.dirname(os.path.abspath(path)),
                            name), "wb") as handle:
                        handle.write(data)
                    background = {"type": "pdf", "file": name,
                                  "page": int(style.get(3) or 0) + 1}
                    pdfs += 1
            elif kind == 2 and style.get(3):
                image_id = style.get(3)
                data = container.objects.get(image_id)
                if isinstance(data, bytes) and data:
                    ext = _magic_ext(data)
                    name = "%s-p%d-paper%s" % (
                        os.path.splitext(os.path.basename(path))[0],
                        number, ext)
                    with open(os.path.join(
                            os.path.dirname(os.path.abspath(path)),
                            name), "wb") as handle:
                        handle.write(data)
                    background = {"type": "image", "file": name}
            elements, opaque = [], []
            for layer_id in layer_ids:
                if layer_id not in container.objects:
                    continue
                layer = container.record(layer_id)
                blob = layer.get(2)
                if not isinstance(blob, bytes):
                    continue
                strokes, raw = _read_strokes(blob)
                for stroke in strokes:
                    elements.extend(_stroke_element(stroke, len(elements)
                                                    + 1))
                opaque.extend(raw)
                element_set = layer.get(5)
                for item in (element_set.get(0) if element_set else []) or []:
                    body = item.get(6)
                    frame = item.get(2).get(1) if item.get(2) else None
                    item_kind = body.get(1) if body else None
                    if item_kind == 1 and body and body.get(10):
                        data = container.objects.get(body.get(10))
                        if isinstance(data, bytes) and data:
                            ext = _magic_ext(data)
                            name = "%s-p%d-img%d%s" % (
                                os.path.splitext(os.path.basename(path))[0],
                                number, len(images) + 1, ext)
                            with open(os.path.join(
                                    os.path.dirname(os.path.abspath(path)),
                                    name), "wb") as handle:
                                handle.write(data)
                            images.append(name)
                            cx, cy, w, h, rotation = frame
                            elements.append({
                                "id": "noteful-image-%d" % len(images),
                                "type": "image",
                                "x": round((cx - w / 2) / PAGE_SCALE, 2),
                                "y": round((cy - h / 2) / PAGE_SCALE, 2),
                                "width": round(w / PAGE_SCALE, 2),
                                "height": round(h / PAGE_SCALE, 2),
                                "angle": round(math.degrees(rotation), 2)
                                if rotation else 0,
                                "opacity": 100, "file": name,
                                "vendor": {"name": FORMAT_ID,
                                           "kind": "image"}})
                            continue
                    if item_kind == 20 and frame and body.get(13):
                        raw_points = body.get(13).get(1) or []
                        local = list(zip(raw_points[::2],
                                         raw_points[1::2]))
                        page_points = _place(frame, local)
                        look = body.get(7) or Record([])
                        colour = look.get(0) if look.get(0) else None
                        width = look.get(2) or 1.0
                        opacity = 100
                        if colour and len(colour) == 4:
                            opacity = round(colour[3] * 100)
                            colour = _hex_colour(colour)
                        else:
                            colour = "#000000"
                        if len(page_points) == 2:
                            element = {
                                "id": "noteful-shape-%d" % len(elements),
                                "type": "line", "x": 0, "y": 0,
                                "width": 0, "height": 0, "angle": 0,
                                "strokeColor": colour,
                                "backgroundColor": "transparent",
                                "strokeWidth": round(
                                    max(0.2, width / PAGE_SCALE), 3),
                                "opacity": opacity,
                                "points": [[round(x / PAGE_SCALE, 2),
                                            round(y / PAGE_SCALE, 2)]
                                           for x, y in page_points],
                                "vendor": {"name": FORMAT_ID,
                                           "kind": "shape"}}
                        else:
                            element = {
                                "id": "noteful-shape-%d" % len(elements),
                                "type": "freedraw", "x": 0, "y": 0,
                                "width": 0, "height": 0, "angle": 0,
                                "strokeColor": colour,
                                "backgroundColor": "transparent",
                                "strokeWidth": round(
                                    max(0.2, width / PAGE_SCALE), 3),
                                "opacity": opacity,
                                "points": [[round(x / PAGE_SCALE, 2),
                                            round(y / PAGE_SCALE, 2)]
                                           for x, y in page_points],
                                "vendor": {"name": FORMAT_ID,
                                           "kind": "shape"}}
                        elements.append(element)
                        continue
                    if item_kind == 3 and frame:
                        cx, cy, w, h, _rotation = frame
                        tap = body.get(5) or Record([])
                        fill = tap.get(1).get(0) if tap.get(1) else None
                        colour = _hex_colour(fill) if fill else "#f5c2c2"
                        opacity = round(fill[3] * 100) if fill else 100
                        elements.append({
                            "id": "noteful-tape-%d" % len(elements),
                            "type": "rectangle",
                            "x": round((cx - w / 2) / PAGE_SCALE, 2),
                            "y": round((cy - h / 2) / PAGE_SCALE, 2),
                            "width": round(w / PAGE_SCALE, 2),
                            "height": round(h / PAGE_SCALE, 2),
                            "angle": 0, "strokeColor": colour,
                            "backgroundColor": colour,
                            "strokeWidth": 1, "opacity": opacity,
                            "vendor": {"name": FORMAT_ID, "kind": "tape"}})
                        continue
                    if item:
                        opaque.append(base64.b64encode(
                            _serialize(item)).decode("ascii"))
            page = {
                "page": {"width": round(float(size[0]) / PAGE_SCALE, 2),
                         "height": round(float(size[1]) / PAGE_SCALE, 2)},
                "layout": "canvas", "background": background,
                "elements": elements,
                "frontmatter": {"notefulTitle": title}}
            if template in ("dot", "grid", "ruled", "blank"):
                page["ruling"] = template
            if opaque:
                page["opaque"] = [
                    {"vendor": FORMAT_ID, "kind": "ink-record",
                     "blob": base64.b64encode(raw).decode("ascii")}
                    for raw in opaque]
            pages.append(page)
            if kind == 1 and background is None:
                report.lost("pdf background", "page %d: the PDF "
                            "background file is missing" % number)
        # Keep container objects this reader did not consume.
        leftovers = []
        for name, data in container.objects.items():
            if name in consumed or name == "n:" + doc_id or \
                    name == "d:" + doc_id:
                continue
            if any(name == item for item in consumed):
                continue
            leftovers.append({
                "vendor": FORMAT_ID, "kind": "object", "name": name,
                "blob": base64.b64encode(data).decode("ascii")})
        if leftovers and pages:
            pages[0].setdefault("opaque", []).extend(leftovers)
        if not pages:
            raise model.NoteError("the .noteful container holds no pages")
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title, "pages": pages}
        report.exact("pages", "%d page(s)" % len(pages))
        inks = sum(1 for page in pages for e in page.get("elements") or []
                   if e.get("type") != "image")
        if inks:
            report.exact("ink", "%d stroke or shape element(s)" % inks)
        if images:
            report.exact("images", "%d image element(s) extracted"
                         % len(images))
        if pdfs:
            report.exact("pdf paper", "%d PDF background(s)" % pdfs)
        if leftovers:
            report.approx("objects", "%d extra container object(s) kept "
                          "as opaque" % len(leftovers))
        report.lost("text and PDF backgrounds", "Noteful text boxes and "
                    "PDF backgrounds are declared; images, shapes, tapes "
                    "and ink map")
        with open(path, "rb") as handle:
            source = handle.read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), source,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes"):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as handle:
                handle.write(data)
            report.exact("container", "the original Noteful bytes "
                         "(%d bytes)" % len(data))
            return report
        doc_id = _uuid()
        cover_id = _uuid()
        objects = {}
        file_ids = [cover_id]
        record_ids = []
        page_records = []
        templates = []
        pdf_written = 0
        for number, page in enumerate(doc["pages"], 1):
            layer_id = _uuid()
            strokes = []
            elements = []
            page_files = []
            for element in page.get("elements") or []:
                if element.get("type") == "image":
                    filename = element.get("file")
                    source = os.path.join(
                        os.path.dirname(os.path.abspath(path)),
                        filename or "")
                    if not filename or not os.path.isfile(source):
                        report.lost("images", "%s is not beside the "
                                    "output" % (filename or "image"))
                        continue
                    with open(source, "rb") as handle:
                        data = handle.read()
                    file_id = _uuid()
                    objects[file_id] = data
                    file_ids.append(file_id)
                    page_files.append(file_id)
                    width = float(element.get("width") or 1)
                    height = float(element.get("height") or 1)
                    eid, record = _image_element(
                        file_id,
                        float(element.get("x") or 0) * PAGE_SCALE,
                        float(element.get("y") or 0) * PAGE_SCALE,
                        width * PAGE_SCALE, height * PAGE_SCALE,
                        float(element.get("angle") or 0),
                        (round(width), round(height)))
                    elements.append((eid, record))
                    continue
                if element.get("type") not in self.draws:
                    continue
                points = element.get("points") or []
                if len(points) < 2:
                    continue
                pressures = element.get("pressures") or []
                if len(pressures) != len(points):
                    pressures = [1.0] * len(points)
                pen = element.get("pen") or {}
                highlighter = bool(pen.get("highlighter"))
                strokes.append(nink.Stroke(
                    points=[(float(x) * PAGE_SCALE,
                             float(y) * PAGE_SCALE,
                             max(0.0, min(1.0, float(p))))
                            for (x, y), p in zip(points, pressures)],
                    color=_rgba(element.get("strokeColor"),
                                element.get("opacity", 100)),
                    width=max(0.1, float(
                        element.get("strokeWidth") or 1.5)
                        * PAGE_SCALE),
                    tool=(nink.TOOL_HIGHLIGHTER if highlighter
                          else nink.TOOL_PEN),
                    style=(nink.STYLE_HIGHLIGHTER if highlighter
                           else nink.STYLE_PEN)))
            objects[layer_id] = _serialize(_layer_record(
                nink.encode(strokes), elements))
            record_ids.append(layer_id)
            template = page.get("ruling") or "dot"
            templates.append(template)
            bg = page.get("background") or {}
            position = _positions(len(doc["pages"]))[number - 1]
            if bg.get("type") == "pdf" and bg.get("file"):
                src = os.path.join(os.path.dirname(
                    os.path.abspath(path)), bg["file"])
                if os.path.isfile(src):
                    pdf_id = _uuid()
                    with open(src, "rb") as handle:
                        objects[pdf_id] = handle.read()
                    file_ids.append(pdf_id)
                    page_records.append(_page_record_pdf(
                        _uuid(), layer_id, pdf_id,
                        max(0, int(bg.get("page") or 1) - 1),
                        position, page_files))
                    pdf_written += 1
                    continue
            page_records.append(_page_record(
                _uuid(), layer_id, template, position, page_files))
        first_thumb = page_records[0].get(6) if page_records else ""
        body_size = sum(len(value) for value in objects.values())
        objects["n:" + doc_id] = _serialize(_info_record(
            doc_id, doc.get("title") or "reach", cover_id, first_thumb,
            body_size))
        objects["d:" + doc_id] = _serialize(_document_record(
            doc_id, page_records))
        objects[cover_id] = COVER_PNG
        for page in doc["pages"]:
            for opaque in page.get("opaque") or []:
                if opaque.get("vendor") != FORMAT_ID:
                    continue
                name = opaque.get("name")
                if opaque.get("kind") != "object" or not name or \
                        name in objects:
                    continue
                try:
                    objects[name] = base64.b64decode(
                        opaque.get("blob") or "", validate=True)
                except (ValueError, TypeError):
                    continue
        footer = Record([
            _field(1, 0x03, 1.2),
            _field(2, 0x05, [doc_id], array=True),
            _field(3, 0x05, sorted(file_ids), array=True),
            _field(4, 0x05, sorted(record_ids), array=True),
            _field(10, 0x05, [], array=True),
            _field(11, 0x02, [], array=True),
            _field(12, 0x02, [], array=True)])
        container = Container(footer=footer, objects=objects,
                              index_order=list(objects))
        with open(path, "wb") as handle:
            handle.write(container.serialize())
        report.exact("container", "a .noteful container with %d page(s)"
                     % len(page_records))
        strokes = sum(1 for p in doc["pages"] for e in p.get("elements") or []
                      if e.get("type") in self.draws)
        images = sum(1 for p in doc["pages"] for e in p.get("elements") or []
                     if e.get("type") == "image")
        report.exact("ink", "%d stroke(s) as Noteful ink" % strokes)
        if images:
            report.exact("images", "%d image element(s)" % images)
        if pdf_written:
            report.exact("pdf paper", "%d PDF background(s)"
                         % pdf_written)
        report.needs_sidecar = True
        report.approx("sidecar", "text, images, PDF backgrounds, page "
                      "fields and foreign objects ride in the sidecar")
        return report


def _serialize(record):
    from ._noteful.tlv import serialize_record
    return serialize_record(record)


register(Noteful())
