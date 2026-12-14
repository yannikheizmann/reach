"""Notability legacy `.note`: ink from an NSKeyedArchiver archive.

The classic `.note` export is a zip with one folder per document and
a `Session.plist` inside: an Apple binary plist wrapping an
NSKeyedArchiver archive (`GLKeyedArchiver`). The strokes live in a
`HandwritingObject`: `curvespoints` (float32 x, y pairs, all strokes
concatenated), `curvesnumpoints` (int32 points per stroke),
`curveswidth` (float32 per stroke), `curvescolors` (RGBA per stroke)
and `numcurves`. reach reads all of that and lays the ink on one
continuous page sized to its extent (Notability scrolls rather than
paginates), with translucent colours kept as opacity.

Per-point fractional widths exist but their stroke mapping is not
documented; strokes are drawn at their nominal width and the
fractional blob is declared unread, as are text, PDF backgrounds,
images and audio. The modern `.ntb` export (FlatBuffers) is a
different container and stays refused with its route named.
"""
import base64
import os
import plistlib
import re
import struct
import zipfile

from . import model, policy
from ._draw import arrow_head_strokes, outline
from .fidelity import Report
from .registry import Adapter, register


def _objects(plist):
    """Every dict in the archive's $objects (and the root)."""
    out = []
    for obj in plist.get("$objects") or []:
        if isinstance(obj, dict):
            out.append(obj)
    return out


def _resolve(value, objects, depth=0):
    if depth > 40:
        return None
    if isinstance(value, plistlib.UID):
        return _resolve(objects[value.data], objects, depth + 1) \
            if value.data < len(objects) else None
    if isinstance(value, list):
        return [_resolve(item, objects, depth + 1) for item in value]
    if isinstance(value, dict):
        if "NS.bytes" in value:
            return value["NS.bytes"]
        if "NS.string" in value:
            return _resolve(value["NS.string"], objects, depth + 1)
        if "NS.objects" in value:
            return [_resolve(item, objects, depth + 1)
                    for item in value["NS.objects"]]
        return {key: _resolve(item, objects, depth + 1)
                for key, item in value.items() if key != "$class"}
    return value


def _classname(value, objects):
    if not isinstance(value, dict):
        return None
    klass = value.get("$class")
    if isinstance(klass, plistlib.UID):
        klass = objects[klass.data] if klass.data < len(objects) else None
    if isinstance(klass, dict):
        name = klass.get("$classname")
        if isinstance(name, plistlib.UID):
            name = objects[name.data] if name.data < len(objects) else None
        return name
    return None


def _text_of(value, objects):
    value = _resolve(value, objects)
    if isinstance(value, str):
        return value
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace").rstrip("\x00")
    if isinstance(value, list):
        return "".join(_text_of(item, objects) for item in value)
    if isinstance(value, dict):
        for key in ("NS.bytes", "NS.string", "string", "text"):
            if key in value:
                return _text_of(value[key], objects)
        parts = []
        for key in sorted(value):
            if key.startswith("NS.object"):
                parts.append(_text_of(value[key], objects))
        if parts:
            return "".join(parts)
    return ""


def _flow_text(rich, objects):
    if not isinstance(rich, dict):
        return ""
    backing = _resolve(rich.get("NBAttributedBackingString"), objects)
    if isinstance(backing, dict):
        coding = _resolve(backing.get(
            "NBAttributedBackingStringCodingKey"), objects)
        text = _text_of(coding, objects)
        if text:
            return text
        text = _text_of(backing, objects)
        if text:
            return text
    for key in ("attributedString", "textStore"):
        text = _text_of(rich.get(key), objects)
        if text:
            return text
    return ""


def _point(value):
    if isinstance(value, str):
        numbers = [float(item) for item in
                   re.findall(r"-?\d+(?:\.\d+)?", value)]
        if len(numbers) >= 2:
            return numbers[0], numbers[1]
    return 0.0, 0.0


def _size(value):
    if isinstance(value, str):
        numbers = [float(item) for item in
                   re.findall(r"-?\d+(?:\.\d+)?", value)]
        if len(numbers) >= 2:
            return max(0.0, numbers[0]), max(0.0, numbers[1])
    return 0.0, 0.0


def _colour(value, objects):
    value = _resolve(value, objects)
    if isinstance(value, dict):
        red = value.get("UIRed") or value.get("UIRed-Double") or 0.0
        green = value.get("UIGreen") or value.get("UIGreen-Double") or 0.0
        blue = value.get("UIBlue") or value.get("UIBlue-Double") or 0.0
        return "#%02x%02x%02x" % tuple(
            max(0, min(255, round(float(channel) * 255)))
            for channel in (red, green, blue))
    if isinstance(value, str) and "," in value:
        parts = [float(item) for item in value.split(",")]
        if len(parts) >= 3:
            return "#%02x%02x%02x" % tuple(
                max(0, min(255, round(part * 255)))
                for part in parts[:3])
    return "#1e1e1e"


class Notability(Adapter):
    name = "notability"
    extensions = (".note", ".ntb")
    capabilities = ("read", "write")
    keeps_opaque = True
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text", "image", "note", "audio",
             "video", "file")
    blocks = True
    page_meta = ()
    backgrounds = ("pdf",)

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") \
            and b"Session.plist" in head

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            head = f.read(16)
        if head.startswith(b"noteSN"):
            raise model.NoteError(
                "%s is a Supernote .note (a different binary format); "
                "reach does not read it yet, and Supernote exports "
                "PDF, which the PDF adapter reads in full"
                % os.path.basename(path))
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a classic Notability "
                                  "archive: %s" % (
                                      os.path.basename(path), e))
        with z:
            names = z.namelist()
            sessions = [n for n in names
                        if n.endswith("Session.plist")]
            if not sessions:
                if any(n.endswith("noteBundle") for n in names):
                    raise model.NoteError(
                        "%s is the modern .ntb export (FlatBuffers); "
                        "reach reads the classic .note archive, or "
                        "export the note as PDF" % os.path.basename(path))
                raise model.NoteError("no Session.plist in %s"
                                      % os.path.basename(path))
            elements = []
            blocks = []
            opaque = []
            fractional = 0
            images = pdfs = audio = texts = 0
            background = None
            root = None
            base_dir = os.path.dirname(os.path.abspath(path))
            for session in sessions:
                try:
                    plist = plistlib.loads(z.read(session))
                except Exception as e:
                    raise model.NoteError("%s: unreadable plist: %s"
                                          % (session, e))
                for obj in _objects(plist):
                    if "curvespoints" not in obj:
                        continue
                    pts_raw = obj.get("curvespoints") or b""
                    counts = obj.get("curvesnumpoints") or b""
                    widths = obj.get("curveswidth") or b""
                    colours = obj.get("curvescolors") or b""
                    frac = obj.get("curvesfractionalwidths")
                    if frac:
                        fractional += 1
                    for raw_key in ("curvesfractionalwidths",
                                    "curvesforces",
                                    "curvesaltitudeangles",
                                    "curvesazimuthunitvector",
                                    "curvesstyles"):
                        raw = obj.get(raw_key)
                        if isinstance(raw, plistlib.UID):
                            raw = objects[raw.data] if raw.data < len(objects) else None
                        if isinstance(raw, bytes) and raw:
                            opaque.append({
                                "vendor": "notability",
                                "kind": raw_key,
                                "blob": base64.b64encode(raw).decode("ascii")})
                    n = int(obj.get("numcurves") or 0)
                    counts = list(struct.unpack("<%di" % (
                        len(counts) // 4), counts)) if counts else []
                    widths = list(struct.unpack("<%df" % (
                        len(widths) // 4), widths)) if widths else []
                    pts = struct.unpack("<%df" % (len(pts_raw) // 4),
                                        pts_raw[:len(pts_raw) // 4 * 4]) \
                        if pts_raw else []
                    offset = 0
                    for si in range(min(n, len(counts))):
                        take = counts[si]
                        stroke = pts[offset:offset + 2 * take]
                        offset += 2 * take
                        if len(stroke) < 4:
                            continue
                        points = [[round(stroke[k], 2),
                                   round(stroke[k + 1], 2)]
                                  for k in range(0, len(stroke), 2)]
                        colour = "#1e1e1e"
                        alpha = 255
                        if colours and (si + 1) * 4 <= len(colours):
                            r, g, b, alpha = colours[si * 4:si * 4 + 4]
                            colour = "#%02x%02x%02x" % (r, g, b)
                        w = widths[si] if si < len(widths) else 2.0
                        el = {"id": "nb-%d-%d" % (len(elements) + 1, si),
                              "type": "freedraw", "x": 0, "y": 0,
                              "width": 0, "height": 0, "angle": 0,
                              "strokeColor": colour,
                              "backgroundColor": "transparent",
                              "strokeWidth": max(0.5, float(w)),
                              "opacity": 100, "points": points,
                              "pen": {"kind": "pen",
                                      "highlighter": alpha < 255}}
                        if alpha < 255:
                            el["opacity"] = round(alpha / 255 * 100)
                        elements.append(model.normalize_element(
                            el, "notability stroke %d" % si))
                objects = plist.get("$objects") or []
                top = plist.get("$top") or {}
                root_ref = top.get("$0") or top.get("root")
                root = _resolve(root_ref, objects)
                rich = _resolve(root.get("richText"), objects) \
                    if isinstance(root, dict) else None
                if not isinstance(rich, dict):
                    continue
                flow = _flow_text(rich, objects).strip()
                if flow:
                    blocks.append({
                        "id": "notability-flow",
                        "type": "paragraph",
                        "spans": [{"text": flow}]})
                    texts += 1
                media = _resolve(rich.get("mediaObjects"), objects) or []
                for media_index, item in enumerate(media):
                    if not isinstance(item, dict):
                        continue
                    klass = _classname(item, objects)
                    text_store = item.get("textStore")
                    if text_store:
                        text = _flow_text(
                            _resolve(text_store, objects) or {}, objects)
                        if text.strip():
                            origin = _point(_resolve(
                                item.get("documentOrigin"), objects))
                            size = _size(_resolve(
                                item.get("unscaledContentSize"), objects))
                            elements.append(model.normalize_element({
                                "id": "notability-text-%d" % media_index,
                                "type": "text", "x": round(origin[0], 2),
                                "y": round(origin[1], 2),
                                "width": round(max(40.0, size[0]), 2),
                                "height": round(max(20.0, size[1]), 2),
                                "angle": float(item.get(
                                    "rotationDegrees") or 0),
                                "strokeColor": _colour(
                                    item.get("captionFontColor"),
                                    objects),
                                "backgroundColor": "transparent",
                                "text": text,
                                "fontSize": float(item.get(
                                    "captionFontSize") or 16),
                                "opacity": 100,
                                "runs": [{"text": text}]},
                                "notability text box"))
                            texts += 1
                        continue
                    if "kCanvasMediaObjectPaperAttributes" in item:
                        origin = _point(_resolve(
                            item.get("documentOrigin"), objects))
                        size = _size(_resolve(
                            item.get("unscaledContentSize"), objects))
                        paper = _resolve(item.get("paperStyleObject"),
                                         objects) or {}
                        colour = _colour(paper.get("paperColor"), objects) \
                            if isinstance(paper, dict) else "#fff48e"
                        elements.append(model.normalize_element({
                            "id": "notability-note-%d" % media_index,
                            "type": "note",
                            "x": round(origin[0], 2),
                            "y": round(origin[1], 2),
                            "width": round(max(20.0, size[0]), 2),
                            "height": round(max(20.0, size[1]), 2),
                            "angle": float(item.get(
                                "rotationDegrees") or 0),
                            "strokeColor": "#1e1e1e",
                            "backgroundColor": colour,
                            "strokeWidth": 1, "opacity": 100,
                            "text": ""}, "notability sticky note"))
                        continue
                    figure = _resolve(item.get("figure"), objects)
                    snapshot = None
                    if isinstance(figure, dict):
                        figure_bg = _resolve(
                            figure.get("FigureBackgroundObjectKey"),
                            objects)
                        if isinstance(figure_bg, dict):
                            snapshot = _resolve(figure_bg.get(
                                "kImageObjectSnapshotKey"), objects)
                    relative = snapshot.get("relativePath") \
                        if isinstance(snapshot, dict) else None
                    if isinstance(relative, str) and relative:
                        member = next(
                            (name for name in z.namelist()
                             if name.endswith(relative)), None)
                        if member:
                            data = z.read(member)
                            ext = os.path.splitext(relative)[1] or ".bin"
                            name = "%s-p1-media%d%s" % (
                                os.path.splitext(os.path.basename(path))[0],
                                images + 1, ext)
                            with open(os.path.join(base_dir, name),
                                      "wb") as handle:
                                handle.write(data)
                            images += 1
                            origin = _point(_resolve(
                                item.get("documentOrigin"), objects))
                            size = _size(_resolve(
                                item.get("unscaledContentSize"), objects))
                            elements.append(model.normalize_element({
                                "id": "notability-image-%d" % images,
                                "type": "image",
                                "x": round(origin[0], 2),
                                "y": round(origin[1], 2),
                                "width": round(max(1.0, size[0]), 2),
                                "height": round(max(1.0, size[1]), 2),
                                "angle": float(item.get(
                                    "rotationDegrees") or 0),
                                "opacity": 100, "file": name},
                                "notability image"))
                        continue
                    if klass == "CanvasMediaObject":
                        origin = _point(_resolve(
                            item.get("documentOrigin"), objects))
                        size = _size(_resolve(
                            item.get("unscaledContentSize"), objects))
                        paper = _resolve(item.get("paperStyleObject"),
                                         objects) or {}
                        colour = _colour(paper.get("paperColor"), objects) \
                            if isinstance(paper, dict) else "#fff48e"
                        elements.append(model.normalize_element({
                            "id": "notability-note-%d" % media_index,
                            "type": "note",
                            "x": round(origin[0], 2),
                            "y": round(origin[1], 2),
                            "width": round(max(20.0, size[0]), 2),
                            "height": round(max(20.0, size[1]), 2),
                            "angle": float(item.get(
                                "rotationDegrees") or 0),
                            "strokeColor": "#1e1e1e",
                            "backgroundColor": colour,
                            "strokeWidth": 1, "opacity": 100,
                            "text": ""}, "notability sticky note"))
                pdf_list = _resolve(rich.get("pdfFiles"), objects) or []
                for pdf_index, pdf in enumerate(pdf_list):
                    if not isinstance(pdf, dict):
                        continue
                    filename = pdf.get("pdfFileName")
                    if not isinstance(filename, str):
                        continue
                    member = next((name for name in z.namelist()
                                   if name.endswith("PDFs/" + filename)),
                                  None)
                    if not member:
                        continue
                    ext = os.path.splitext(filename)[1] or ".pdf"
                    name = "%s-paper%d%s" % (
                        os.path.splitext(os.path.basename(path))[0],
                        pdf_index + 1, ext)
                    with open(os.path.join(base_dir, name), "wb") as handle:
                        handle.write(z.read(member))
                    pdfs += 1
                    background = {"type": "pdf", "file": name, "page": 1}
                for member in z.namelist():
                    if not member.startswith(tuple(
                            name.rsplit("/", 1)[0] + "/Recordings/"
                            for name in sessions)):
                        continue
                    ext = os.path.splitext(member)[1].lower()
                    if ext not in (".m4a", ".mp3", ".wav", ".aac", ".caf"):
                        continue
                    name = "%s-audio%d%s" % (
                        os.path.splitext(os.path.basename(path))[0],
                        audio + 1, ext)
                    with open(os.path.join(base_dir, name), "wb") as handle:
                        handle.write(z.read(member))
                    audio += 1
                    elements.append(model.normalize_element({
                        "id": "notability-audio-%d" % audio,
                        "type": "audio", "x": 20, "y": 20 + 40 * audio,
                        "width": 120, "height": 30, "angle": 0,
                        "opacity": 100, "file": name,
                        "vendor": {"name": "notability",
                                   "member": member}},
                        "notability audio"))
        if not elements and not blocks:
            raise model.NoteError("the archive holds no content reach reads")
        xs = [p[0] for e in elements for p in e.get("points") or []]
        ys = [p[1] for e in elements for p in e.get("points") or []]
        for element in elements:
            if element.get("type") in ("image", "text", "note"):
                xs.extend([float(element.get("x") or 0),
                           float(element.get("x") or 0) +
                           float(element.get("width") or 0)])
                ys.extend([float(element.get("y") or 0),
                           float(element.get("y") or 0) +
                           float(element.get("height") or 0)])
        width = max(612.0, (max(xs) - min(xs)) + 80) if xs else 612.0
        height = max(792.0, (max(ys) - min(ys)) + 80) if ys else 792.0
        page = {"page": {"width": width, "height": height},
                "layout": "flow" if blocks else "canvas",
                "background": background, "elements": elements}
        if blocks:
            page["blocks"] = blocks
        if opaque:
            page["opaque"] = opaque
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": (_text_of(_resolve(root.get("name"), objects),
                                  objects) if isinstance(root, dict) else "")
               or os.path.splitext(os.path.basename(path))[0],
               "pages": [page]}
        stroke_count = sum(1 for e in elements
                           if e["type"] in ("freedraw", "path"))
        report.exact("strokes", "%d stroke(s), colours, nominal widths "
                     "and opacity" % stroke_count)
        if texts:
            report.exact("text", "%d text block(s) or box(es)" % texts)
        if images:
            report.exact("images", "%d image(s) extracted" % images)
        if pdfs:
            report.exact("pdf paper", "%d PDF background(s)" % pdfs)
        if audio:
            report.exact("audio", "%d recording(s) extracted" % audio)
        report.approx("page", "one continuous page sized to the content "
                      "(Notability scrolls; paper settings are not "
                      "fully mapped)")
        if fractional:
            report.approx("fractional widths", "the raw fractional-width "
                          "blob is kept in opaque; its stroke mapping is "
                          "not documented, so strokes draw at nominal "
                          "width")
        report.approx("opaque channels", "%d raw ink channel blob(s) kept "
                      "as opaque for a same-format write-back"
                      % len(opaque))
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
            report.exact("archive", "the original Notability bytes "
                         "(%d bytes)" % len(data))
            return report
        doc = policy.prune(doc, self, report)
        pages = doc["pages"]
        page = pages[0]
        title = doc.get("title") or "reach note"
        folder = _safe_name(title)
        base_dir = os.path.dirname(os.path.abspath(path))
        root = {"name": title}
        rich = {}
        media = []
        pdfs = []
        recordings = []
        copied = {}

        def rich_string(value):
            return {
                "NBAttributedBackingString": {
                    "NBAttributedBackingStringCodingKey": {
                        "NS.keys": ["stringKey", "subRangesKey"],
                        "NS.objects": [{"NS.bytes": value.encode("utf-8")},
                                       {"NS.objects": []}]}}}

        def point(value):
            return "{%.10f, %.10f}" % (float(value[0]), float(value[1]))

        def size(value):
            return "{%.10f, %.10f}" % (float(value[0]), float(value[1]))

        def colour_dict(value):
            text = (value or "#1e1e1e").lstrip("#")
            try:
                red, green, blue = (int(text[i:i + 2], 16)
                                    for i in (0, 2, 4))
            except (ValueError, IndexError):
                red = green = blue = 30
            return {"UIRed": red / 255.0, "UIGreen": green / 255.0,
                    "UIBlue": blue / 255.0, "UIAlpha": 1.0,
                    "UIColorComponentCount": 4, "NSColorSpace": 2}

        flow_parts = []
        for block in page.get("blocks") or []:
            from . import flow
            text = flow._text(block)
            if text:
                flow_parts.append(text)
            if block.get("type") == "embed" and block.get("kind") in (
                    "audio", "video") and block.get("file"):
                src = os.path.join(base_dir, block["file"])
                if os.path.isfile(src):
                    with open(src, "rb") as handle:
                        copied["Recordings/" + os.path.basename(
                            block["file"])] = handle.read()
                    recordings.append(os.path.basename(block["file"]))
        for element in page.get("elements") or []:
            kind = element.get("type")
            if kind == "text":
                text = element.get("text") or "".join(
                    span.get("text") or ""
                    for span in element.get("spans") or [])
                if text.strip():
                    media.append({
                        "documentOrigin": point((element.get("x") or 0,
                                                 element.get("y") or 0)),
                        "unscaledContentSize": size((
                            element.get("width") or 240,
                            element.get("height") or 40)),
                        "rotationDegrees": float(
                            element.get("angle") or 0),
                        "textStore": rich_string(text),
                        "captionFontName": "HelveticaNeue",
                        "captionFontSize": float(
                            element.get("fontSize") or 16),
                        "captionFontColor": colour_dict(
                            element.get("strokeColor"))})
                continue
            if kind == "note":
                media.append({
                    "kCanvasMediaObjectPaperAttributes": {},
                    "documentOrigin": point((element.get("x") or 0,
                                             element.get("y") or 0)),
                    "unscaledContentSize": size((
                        element.get("width") or 120,
                        element.get("height") or 80)),
                    "rotationDegrees": float(element.get("angle") or 0),
                    "paperStyleObject": {"paperColor": colour_dict(
                        element.get("backgroundColor") or "#fff48e")}})
                continue
            if kind == "image":
                filename = element.get("file")
                src = os.path.join(base_dir, filename or "")
                if not filename or not os.path.isfile(src):
                    report.lost("images", "%s is not beside the output"
                                % (filename or "image"))
                    continue
                name = os.path.basename(filename)
                with open(src, "rb") as handle:
                    copied["Images/" + name] = handle.read()
                media.append({
                    "documentOrigin": point((element.get("x") or 0,
                                             element.get("y") or 0)),
                    "unscaledContentSize": size((
                        element.get("width") or 1,
                        element.get("height") or 1)),
                    "rotationDegrees": float(element.get("angle") or 0),
                    "figure": {"FigureBackgroundObjectKey": {
                        "kImageObjectSnapshotKey": {
                            "relativePath": "Images/" + name}}}})
                continue
            if kind in ("audio", "video", "file"):
                filename = element.get("file")
                src = os.path.join(base_dir, filename or "")
                if filename and os.path.isfile(src):
                    with open(src, "rb") as handle:
                        copied["Recordings/" + os.path.basename(filename)] =                             handle.read()
                    recordings.append(os.path.basename(filename))
                continue
        background = page.get("background") or {}
        if background.get("type") == "pdf" and background.get("file"):
            src = os.path.join(base_dir, background["file"])
            if os.path.isfile(src):
                name = os.path.basename(background["file"])
                with open(src, "rb") as handle:
                    copied["PDFs/" + name] = handle.read()
                pdfs.append({"pdfFileName": name})
        flow_text = "\n\n".join(flow_parts)
        if flow_text:
            rich.update(rich_string(flow_text))
        if media:
            rich["mediaObjects"] = {"NS.objects": media}
        if pdfs:
            rich["pdfFiles"] = {"NS.objects": pdfs}
        if rich:
            root["richText"] = rich
        # ink
        curves = []
        for element in page.get("elements") or []:
            if element.get("type") not in ("freedraw", "path", "rectangle",
                                           "ellipse", "diamond", "line",
                                           "arrow"):
                continue
            pts = outline(element)
            if len(pts) >= 2:
                curves.append((pts, element))
            if element["type"] == "arrow":
                for head in arrow_head_strokes(
                        pts, element.get("strokeWidth")):
                    if len(head) >= 2:
                        curves.append((head, element))
        if curves:
            points, counts, widths, colours = [], [], [], []
            for pts, element in curves:
                counts.append(len(pts))
                points.extend(float(v) for p in pts for v in p[:2])
                widths.append(float(element.get("strokeWidth") or 2.0))
                colour = element.get("strokeColor") or "#1e1e1e"
                if not (isinstance(colour, str) and colour.startswith("#")
                        and len(colour) == 7):
                    colour = "#1e1e1e"
                try:
                    rgb = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
                except ValueError:
                    rgb = [30, 30, 30]
                alpha = int(round(max(0, min(100, float(
                    element.get("opacity", 100)))) / 100.0 * 255))
                colours.extend(rgb + [alpha])
            root.update({
                "curvescolors": bytes(colours),
                "curvesnumpoints": struct.pack("<%di" % len(counts),
                                               *counts),
                "curvespoints": struct.pack("<%df" % len(points), *points),
                "curveswidth": struct.pack("<%df" % len(widths), *widths),
                "numcurves": len(counts),
                "numpoints": sum(counts)})
        for opaque in page.get("opaque") or []:
            if opaque.get("vendor") != self.name:
                continue
            kind = opaque.get("kind")
            if kind in ("curvesfractionalwidths", "curvesforces",
                        "curvesaltitudeangles", "curvesazimuthunitvector",
                        "curvesstyles"):
                try:
                    root[kind] = base64.b64decode(
                        opaque.get("blob") or "", validate=True)
                except (ValueError, TypeError):
                    pass
        session = {
            "$archiver": "GLKeyedArchiver",
            "$objects": [root],
            "$top": {"$0": plistlib.UID(0)},
            "$version": 100000,
        }
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(folder + "/Session.plist",
                       plistlib.dumps(session, fmt=plistlib.FMT_BINARY))
            z.writestr(folder + "/metadata.plist",
                       plistlib.dumps({"title": title},
                                      fmt=plistlib.FMT_BINARY))
            for name, data in copied.items():
                z.writestr(folder + "/" + name, data)
        report.exact("archive", "a reach-authored classic Notability "
                     "session")
        if flow_text:
            report.exact("text", "flow text as richText")
        if media:
            report.exact("objects", "%d text/note/image object(s)"
                         % len(media))
        if pdfs:
            report.exact("pdf paper", "%d PDF background(s)" % len(pdfs))
        if recordings:
            report.exact("audio", "%d recording file(s)" % len(recordings))
        channels = any(e.get("widths") or e.get("pressures")
                       or e.get("tilts") for e in page["elements"])
        shaped = any(e["type"] not in ("freedraw", "path")
                     or e.get("closed") for e in page["elements"])
        if channels or shaped:
            report.needs_sidecar = True
            report.approx("channels", "per-point widths, pressure, tilt "
                          "and shape types are not native to the classic "
                          "archive; the sidecar keeps them exactly")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: classic "
                        "Notability is one continuous session"
                        % (len(pages) - 1))
        report.approx("format", "reach writes a minimal "
                      "GLKeyedArchiver session; the app acceptance check "
                      "is separate")
        return report


def _safe_name(title):
    name = "".join(c if c.isalnum() or c in " ._-" else "_"
                   for c in str(title)).strip()
    return name or "Document"

register(Notability())
