"""OneNote `.one`: text, images and ink from MS-ONESTORE.

A `.one` section is a revision store. reach uses the vendored
pyOneNote parser (Apache 2.0, `_pyonenote/`) to walk the object space
and read the property sets. Each page node is expanded through its
object graph, so content that lives in another object space still
belongs to the page. Text nodes become paragraph blocks; table nodes
become table blocks; image and embedded-file nodes become image/file
elements with their payloads extracted beside the note. The ink
hierarchy (InkContainer, InkDataNode, InkStrokeNode) becomes
freedraw elements with colour, width, opacity, pressure and the
documented path codec.

Writing is currently a same-format round trip: if the document came
from a `.one` and still carries its source bytes, the original
section is written back exactly. Writing a `.one` from another
format needs the revision-store writer and is not implemented yet;
the adapter says so instead of pretending.
"""
import base64
import os
import re
import struct

from . import _onenote_ink, _onenote_store, flow, model
from .fidelity import Report
from .registry import Adapter, register

SECTION_GUID = bytes.fromhex("e4525c7b8cd8a74daeb15378d02996d3")
TEXT_TYPES = ("jcidRichTextOENode",)
IMAGE_TYPES = ("jcidImageNode",)
FILE_TYPES = ("jcidEmbeddedFileNode",)
REVISION_TYPES = ("jcidVersionHistoryContent", "jcidVersionHistoryMetaData",
                  "jcidRevisionMetaData", "jcidVersionProxy")

#: JCIDs and property ids used by the writer (MS-ONE / MS-ONESTORE).
PAGE_NODE = 0x0006000B
PAGE_META = 0x00020030
RICH_TEXT_NODE = 0x0006000E
INK_CONTAINER = 0x00060014
INK_DATA_NODE = 0x0002003B
INK_STROKE_NODE = 0x00020047
STROKE_PROPERTIES_NODE = 0x00120048

PAGE_WIDTH = 0x14001C01
PAGE_HEIGHT = 0x14001C02
PAGE_CHILDREN = 0x24001C20
CACHED_TITLE = 0x1C001CF3
OFFSET_HORIZ = 0x14001C14
OFFSET_VERT = 0x14001C15
INK_DATA = 0x20003415
INK_STROKES = 0x24003416
INK_STROKE_PROPERTIES = 0x20003409
INK_PATH = 0x1C00340B
INK_DIMENSIONS = 0x1C00340A
INK_WIDTH = 0x1400340D
INK_HEIGHT = 0x1400340C
INK_COLOR = 0x1400340F
INK_TRANSPARENCY = 0x0C003414
INK_PEN_TIP = 0x0C003412
INK_RASTER_OPERATION = 0x0C003413
RICH_TEXT = 0x1C001C22
TEXT_RUN_FORMATTING = 0x24001E13
PARAGRAPH_STYLE_OBJECT = 0x0012004D
BOLD = 0x08001C04
ITALIC = 0x08001C05
UNDERLINE = 0x08001C06
STRIKETHROUGH = 0x08001C07
FONT = 0x1C001C0A
FONT_SIZE = 0x10001C0B
FONT_COLOR = 0x14001C0C
WZ_HYPERLINK_URL = 0x1C001E20
NOTE_TAG = 0x00120043
NOTE_TAG_LABEL = 0x1C003468

X_GUID = _onenote_ink.X_GUID
Y_GUID = _onenote_ink.Y_GUID
PRESSURE_GUID = _onenote_ink.PRESSURE_GUID


def _vendored():
    try:
        from ._pyonenote.patch import apply as _apply
        _apply()
        from ._pyonenote.OneDocument import OneDocment
    except Exception as exc:  # pragma: no cover - vendored import guard
        raise model.NoteError("the vendored OneNote parser is "
                              "unavailable: %s" % exc)
    return OneDocment


def _clean(text):
    if not isinstance(text, str):
        return ""
    return (text.replace("\x00", "").replace("\x0b", "")
            .replace("\ufffd", "").replace("\u202f", " ").strip())


def _looks_garbled(text):
    if not text:
        return False
    non_ascii = sum(1 for c in text if ord(c) > 0xFF)
    return len(text) > 2 and non_ascii / len(text) > 0.3


def _decode(value, ascii_mode=False):
    if isinstance(value, bool):
        return ""
    if isinstance(value, bytes):
        try:
            return _clean(value.decode("utf-16-le" if not ascii_mode
                                       else "ascii", "replace")
                          .rstrip("\x00"))
        except UnicodeDecodeError:
            return _clean(value.decode("latin-1", "replace"))
    if not isinstance(value, str):
        return _clean(str(value)) if value is not None else ""
    text = value.strip()
    if not text:
        return ""
    if all(c in "0123456789abcdefABCDEF" for c in text):
        try:
            raw = bytes.fromhex(text)
            return _clean(raw.decode(
                "utf-16-le" if not ascii_mode else "ascii",
                "replace").rstrip("\x00"))
        except (ValueError, UnicodeDecodeError):
            pass
    if ascii_mode and _looks_garbled(text):
        try:
            raw = text.encode("utf-16-le")
            return _clean(raw.decode("ascii", "replace").rstrip("\x00"))
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    return _clean(text)


def _props(obj):
    value = obj.get("val") or {}
    return value if isinstance(value, dict) else {}


def _magic_ext(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    if data.startswith(b"BM"):
        return ".bmp"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    return ".bin"



def _guid(identity):
    match = re.search(r"\(([^,]+),", identity or "")
    return match.group(1).strip() if match else ""


def _int(value):
    if isinstance(value, int):
        return value
    if isinstance(value, bytes):
        return int.from_bytes(value[:4].ljust(4, b"\x00"), "little")
    if isinstance(value, str):
        match = re.search(r"\d+", value)
        if match:
            return int(match.group())
    return 0


def _raw_props(node):
    """The property set's values without the parser's display formatting.
    Bytes stay bytes, floats stay their four raw bytes, and object
    references become identity strings."""
    props = getattr(node, "propertySet", None)
    if props is None:
        return {}
    body = props.body
    out = {}
    for prid, data in zip(body.rgPrids, body.rgData):
        name = str(prid)
        if name == "Unknown":
            continue
        kind = prid.type
        if kind == 0x3:
            value = data[0] if isinstance(data, bytes) else data
        elif kind in (0x4, 0x5, 0x6):
            value = bytes(data)
        elif kind == 0x7:
            value = data.Data
        elif kind in (0x8, 0x9):
            value = [str(item) for item in data]
        elif kind == 0x2:
            value = bool(data)
        elif kind == 0x1:
            value = None
        else:
            value = data
        out[name] = value
    return out


def _objects(parser):
    """identity -> {"type", "props"} for every readable object."""
    nodes = []
    parser.__class__.traverse_nodes(parser.root_file_node_list, nodes, [])
    objects = {}
    for node in nodes:
        props = getattr(node, "propertySet", None)
        if props is None:
            continue
        data = getattr(node, "data", None)
        base = getattr(data, "base", data)
        body = getattr(base, "body", base)
        identity = getattr(body, "oid", None)
        if identity is None:
            continue
        objects[str(identity)] = {
            "type": str(getattr(body, "jcid", "")),
            "props": _raw_props(node)}
    return objects


def _references(props):
    out = []
    for value in props.values():
        if isinstance(value, list):
            out.extend(str(item) for item in value
                       if str(item).startswith("<ExtendedGUID>"))
        elif isinstance(value, str) and value.startswith("<ExtendedGUID>"):
            out.append(value)
    return out


def _page_order(page_id, objects):
    """Page objects in depth-first order, following every reference."""
    order, visited, stack = [], set(), [page_id]
    while stack:
        identity = stack.pop()
        if identity in visited:
            continue
        visited.add(identity)
        obj = objects.get(identity)
        if obj is None:
            continue
        order.append(identity)
        stack.extend(reversed([
            ref for ref in _references(obj.get("props") or {})
            if ref not in visited]))
    return order, visited


def _half_inches(value, default):
    if isinstance(value, bytes) and len(value) >= 4:
        return struct.unpack_from("<f", value)[0] * 36.0
    return default


def _title_of(page_id, order, objects, formatted):
    """A page title from page metadata or the page's title object.

    Page metadata in the page's own object space carries the cached
    title. A title object's first outline is not always the title (in
    an app-authored section the second can be the date), so metadata
    wins when the page space has one.
    """
    guid = _guid(page_id or "")
    for obj in formatted.values():
        if obj.get("type") == "jcidPageMetaData" and guid and \
                _guid(obj.get("identity")) == guid:
            text = _decode((obj.get("val") or {}).get("CachedTitleString"))
            if text:
                return text
    for identity in order:
        if objects.get(identity, {}).get("type") != "jcidTitleNode":
            continue
        stack, seen = [identity], set()
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            obj = formatted.get(current) or {}
            value = (obj.get("val") or {}).get("RichEditTextUnicode")
            if value:
                text = _decode(value)
                if text:
                    return text
            stack.extend(reversed(_references(
                objects.get(current, {}).get("props") or {})))
    return ""


def _uint(value):
    if isinstance(value, int):
        return value
    if isinstance(value, bytes):
        return int.from_bytes(value[:4].ljust(4, b"\x00"), "little")
    return 0


def _colour(value):
    raw = _uint(value) & 0xFFFFFF
    return "#%02x%02x%02x" % (raw & 0xFF, (raw >> 8) & 0xFF,
                              (raw >> 16) & 0xFF)


def _spans_for(obj, text, objects):
    """One text node's formatting as canonical spans."""
    refs = _props(obj).get("TextRunFormatting") or []
    if not refs:
        return [{"text": text}]
    styled = objects.get(str(refs[0])) or {}
    props = styled.get("props") or {}
    span = {"text": text}
    if props.get("Bold") is True:
        span["bold"] = True
    if props.get("Italic") is True:
        span["italic"] = True
    if props.get("Underline") is True:
        span["underline"] = True
    if props.get("Strikethrough") is True:
        span["strike"] = True
    size = _uint(props.get("FontSize"))
    if size:
        span["size"] = float(size)
    colour = _uint(props.get("FontColor"))
    if colour:
        span["color"] = _colour(props.get("FontColor"))
    font = _decode(props.get("Font"))
    if font:
        span["font"] = font
    link = _decode(props.get("WzHyperlinkUrl"))
    if link:
        span["link"] = link
    return [span]


def _table(objs, start):
    """(table block, next index) of a TableNode and its row/cell trail."""
    props = _props(objs[start])
    row_count = _int(props.get("RowCount"))
    col_count = _int(props.get("ColumnCount"))
    if row_count < 1 or col_count < 1:
        return None, start + 1
    rows = []
    row = None
    i = start + 1
    while i < len(objs) and len(rows) < row_count:
        obj = objs[i]
        kind = obj.get("type")
        if kind == "jcidTableRowNode":
            if row is not None:
                rows.append(row)
            row = []
            i += 1
            continue
        if kind == "jcidTableCellNode":
            if row is None:
                break
            cell_text = []
            refs = _props(obj).get("ElementChildNodesOfVersionHistory")
            max_outlines = len(refs) if isinstance(refs, list) else 1
            outlines = 0
            out_of_line = set()
            i += 1
            while i < len(objs):
                inner = objs[i]
                ik = inner.get("type")
                if ik in ("jcidTableCellNode", "jcidTableRowNode",
                          "jcidTableNode"):
                    break
                if ik == "jcidOutlineElementNode":
                    outlines += 1
                    if outlines > max_outlines:
                        break
                if ik in TEXT_TYPES:
                    p = _props(inner)
                    text = _decode(p.get("RichEditTextUnicode")) \
                        if "RichEditTextUnicode" in p \
                        else _decode(p.get("TextExtendedAscii"), True)
                    if text:
                        cell_text.append(text)
                i += 1
            if row is not None:
                row.append([{"text": " ".join(cell_text)}])
            continue
        if kind in ("jcidOutlineNode", "jcidOutlineElementNode",
                    "jcidNumberListNode"):
            i += 1
            continue
        break
    if row is not None:
        rows.append(row)
    rows = [list(reversed(r)) for r in reversed(rows)]
    rows = [r[:col_count] for r in rows[:row_count]]
    return {"id": "onenote-table-%d" % start, "type": "table",
            "rows": rows}, i


def _paragraph_styles(path, parser):
    """CompactID -> style id from ReadOnly paragraph-style objects."""
    from ._pyonenote.FileNode import ObjectSpaceObjectPropSet
    nodes = []
    parser.__class__.traverse_nodes(parser.root_file_node_list, nodes, [])
    styles = {}
    for node in nodes:
        data = getattr(node, "data", None)
        if data is None:
            continue
        if type(data).__name__ != \
                "ReadOnlyObjectDeclaration2RefCountFND":
            continue
        base = data.base
        ref = base.ref
        if ref.stp == 0 or ref.cb == 0:
            continue
        try:
            with open(path, "rb") as f:
                f.seek(ref.stp)
                props = dict(ObjectSpaceObjectPropSet(
                    f, parser).body.get_properties())
        except Exception:
            continue
        style = props.get("ParagraphStyleId", "")
        if style:
            styles[str(base.body.oid)] = style.replace(
                "\x00", "").strip()
    return styles

def _utf16(text):
    return _onenote_store.Data((text or "").encode("utf-16-le"))


def _colour_ref(value):
    text = value or "#000000"
    try:
        text = text.lstrip("#")
        if len(text) == 3:
            text = "".join(ch * 2 for ch in text)
        red, green, blue = (int(text[i:i + 2], 16)
                            for i in (0, 2, 4))
    except (ValueError, TypeError):
        red = green = blue = 0
    return (blue << 16) | (green << 8) | red


def _uint_bytes(value):
    out = bytearray()
    while value > 0x7F:
        out.append(0x80 | (value & 0x7F))
        value >>= 7
    out.append(value)
    return bytes(out)


def _sint_bytes(value):
    return _uint_bytes((abs(value) << 1) | (1 if value < 0 else 0))


def _deltas(values):
    out, previous = [], 0
    for value in values:
        out.append(value - previous)
        previous = value
    return out


def _shape_points(element):
    kind = element.get("type")
    if kind in ("freedraw", "path", "line", "arrow"):
        return list(element.get("points") or [])
    x = float(element.get("x") or 0)
    y = float(element.get("y") or 0)
    width = float(element.get("width") or 0)
    height = float(element.get("height") or 0)
    if kind == "rectangle":
        return [[x, y], [x + width, y], [x + width, y + height],
                [x, y + height], [x, y]]
    if kind == "diamond":
        return [[x + width / 2, y], [x + width, y + height / 2],
                [x + width / 2, y + height], [x, y + height / 2],
                [x + width / 2, y]]
    if kind == "ellipse":
        import math
        points = []
        for step in range(33):
            angle = 2 * math.pi * step / 32
            points.append([x + width / 2 + width / 2 * math.cos(angle),
                           y + height / 2 + height / 2 * math.sin(angle)])
        return points
    return []


def _ink_dimensions(has_pressure):
    out = bytearray()
    for guid, lower, upper, unit, resolution in (
            (X_GUID, -2147483648, 2147483647, 2, 1000.0),
            (Y_GUID, -2147483648, 2147483647, 2, 1000.0)):
        out += guid.bytes_le
        out += struct.pack("<iiIf", lower, upper, unit, resolution)
    if has_pressure:
        out += PRESSURE_GUID.bytes_le
        out += struct.pack("<iiIf", 0, 1023, 0, 1.0)
    return bytes(out)


def _write_ink(writer, element):
    points = _shape_points(element)
    if len(points) < 2:
        return None
    xs = [round(float(x) * 2540.0 / 72.0) for x, _y in points]
    ys = [round(float(y) * 2540.0 / 72.0) for _x, y in points]
    pressures = element.get("pressures") or []
    has_pressure = len(pressures) == len(points)
    raw_pressures = [round(min(1.0, max(0.0, float(value))) * 1023)
                     for value in pressures] if has_pressure else []
    values = _deltas(xs) + _deltas(ys)
    if has_pressure:
        values += _deltas(raw_pressures)
    path = bytearray(_sint_bytes(len(values)))
    for value in values:
        path += _sint_bytes(value)
    opacity = max(0, min(100, float(element.get("opacity", 100))))
    transparency = round((100 - opacity) / 100 * 255)
    width = float(element.get("strokeWidth") or 0) or 1.5
    pen = element.get("pen") or {}
    properties = writer.add(STROKE_PROPERTIES_NODE, [
        (INK_DIMENSIONS, _onenote_store.Data(
            _ink_dimensions(has_pressure))),
        (INK_WIDTH, width * 2540.0 / 72.0),
        (INK_HEIGHT, width * 2540.0 / 72.0),
        (INK_COLOR, _colour_ref(element.get("strokeColor"))),
        (INK_TRANSPARENCY, transparency),
        (INK_PEN_TIP, 1 if pen.get("tip") == "square" else 0),
        (INK_RASTER_OPERATION, 9 if pen.get("highlighter") else 13)])
    stroke = writer.add(INK_STROKE_NODE, [
        (INK_PATH, _onenote_store.Data(bytes(path))),
        (INK_STROKE_PROPERTIES, properties)])
    data = writer.add(INK_DATA_NODE,
                      [(INK_STROKES, _onenote_store.Refs([stroke]))])
    return writer.add(INK_CONTAINER, [
        (OFFSET_HORIZ, 0.0), (OFFSET_VERT, 0.0),
        (INK_DATA, data)])


def _write_text(writer, text, span=None):
    props = [(RICH_TEXT, _utf16(text))]
    if isinstance(span, dict) and len(span) > 1:
        style = []
        if span.get("bold"):
            style.append((BOLD, True))
        if span.get("italic"):
            style.append((ITALIC, True))
        if span.get("underline"):
            style.append((UNDERLINE, True))
        if span.get("strike"):
            style.append((STRIKETHROUGH, True))
        if span.get("size"):
            style.append((FONT_SIZE, int(round(float(span["size"])))))
        if span.get("color"):
            style.append((FONT_COLOR, _colour_ref(span["color"])))
        if span.get("font"):
            style.append((FONT, _utf16(span["font"])))
        if span.get("link"):
            style.append((WZ_HYPERLINK_URL, _utf16(span["link"])))
        if style:
            ref = writer.add(PARAGRAPH_STYLE_OBJECT, style)
            props.append((TEXT_RUN_FORMATTING,
                          _onenote_store.Refs([ref])))
    return writer.add(RICH_TEXT_NODE, props)


def _write_page(section, writer, page, number, report, counters,
                default_title=""):
    start_namespace = writer.namespace
    content = []
    for element in page.get("elements") or []:
        kind = element.get("type")
        if kind in ("text", "note"):
            text = element.get("text")
            if text is None:
                text = "".join(span.get("text") or ""
                               for span in element.get("spans") or [])
            if text:
                content.append(_write_text(
                    writer, text,
                    (element.get("spans") or [None])[0]))
                counters["text"] += 1
            continue
        if kind in ("freedraw", "path", "line", "arrow",
                    "rectangle", "ellipse", "diamond"):
            ink = _write_ink(writer, element)
            if ink is not None:
                content.append(ink)
                counters["ink"] += 1
            continue
        report.approx("objects", "%s element has no OneNote object; "
                      "the sidecar keeps it" % kind)
        counters["skipped"] += 1
    if writer.namespace != start_namespace:
        writer.namespace = section.namespace()
    width = float((page.get("page") or {}).get("width") or 612)
    height = float((page.get("page") or {}).get("height") or 792)
    writer.add(PAGE_NODE, [
        (PAGE_WIDTH, max(2.0, min(44.0, width / 36.0))),
        (PAGE_HEIGHT, max(2.0, min(44.0, height / 36.0))),
        (PAGE_CHILDREN, _onenote_store.Refs(content))])
    title = (page.get("frontmatter") or {}).get("oneNoteTitle") \
        or (default_title if number == 1 else "") \
        or "Page %d" % number
    writer.add(PAGE_META, [(CACHED_TITLE, _utf16(title))])
    for tag in page.get("tags") or []:
        writer.add(NOTE_TAG, [(NOTE_TAG_LABEL, _utf16(tag))])


def _write_section(doc, path, report):
    section = _onenote_store.Section()
    counters = {"text": 0, "ink": 0, "skipped": 0}
    for number, page in enumerate(doc["pages"], 1):
        writer = _onenote_store.ObjectWriter(
            section, 0 if number == 1 else section.namespace())
        _write_page(section, writer, page, number, report, counters,
                    doc.get("title") or "")
    section.write(path)
    return counters


class OneNote(Adapter):
    name = "onenote"
    extensions = (".one",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "line", "arrow", "rectangle",
             "ellipse", "diamond", "text", "note")
    blocks = True
    page_meta = ("tags",)
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(SECTION_GUID)

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            raw = f.read()
        if not raw.startswith(SECTION_GUID):
            raise model.NoteError("%s is not a OneNote section file"
                                  % os.path.basename(path))
        try:
            with open(path, "rb") as f:
                parser = _vendored()(f)
                props = parser.get_properties()
                files = parser.get_files()
                styles = _paragraph_styles(path, parser)
        except Exception as exc:
            raise model.NoteError(
                "%s: OneNote reader failed: %s. The section may use "
                "a store shape this reader does not cover; export it "
                "as PDF from OneNote." % (os.path.basename(path), exc))
        objects = _objects(parser)
        formatted = {obj.get("identity"): obj for obj in props}
        page_ids = []
        section_title = ""
        tag_labels = []
        for obj in props:
            if obj.get("type") == "jcidSectionMetaData":
                section_title = _decode(
                    _props(obj).get("SectionDisplayName"))
            if obj.get("type") == "jcidNoteTagSharedDefinitionContainer":
                label = _decode(_props(obj).get("NoteTagLabel"))
                if label and label not in tag_labels:
                    tag_labels.append(label)
        for identity, obj in objects.items():
            if obj.get("type") == "jcidPageNode" and \
                    identity not in page_ids:
                page_ids.append(identity)
        if not page_ids:
            page_ids = [None]
        pages = []
        images = embedded = tables = 0
        text_count = ink_strokes = ink_empty = 0
        for number, page_id in enumerate(page_ids, 1):
            if page_id:
                _dfs, visited = _page_order(page_id, objects)
                objs = [obj for obj in props
                        if obj.get("identity") in visited
                        and obj.get("type") not in REVISION_TYPES]
                order = [obj.get("identity") for obj in objs]
            else:
                order, objs = list(objects), list(props)
                visited = set(order)
            page_title = _title_of(page_id, order, objects, formatted) \
                if page_id else ""
            ink_elements, ink_stats = _onenote_ink.elements(
                objects,
                [identity for identity in order
                 if objects.get(identity, {}).get("type") ==
                 "jcidInkContainer"], number)
            ink_strokes += ink_stats["strokes"]
            ink_empty += ink_stats["empty"]
            blocks = []
            seen = set()
            list_nodes = {
                str(o.get("identity")): _props(o) for o in objs
                if o.get("type") == "jcidNumberListNode"}
            list_at = {}
            consumed = set()
            current_list = None
            for idx, o in enumerate(objs):
                if idx in consumed:
                    continue
                if o.get("type") == "jcidOutlineElementNode":
                    refs = _props(o).get("ListNodes")
                    if refs:
                        node = list_nodes.get(str(refs[0]), {})
                        fmt = str(node.get("NumberListFormat") or "")
                        ordered = bool(fmt) and ord(fmt[0]) == 0x03
                        j, texts = idx + 1, []
                        while j < len(objs):
                            nk = objs[j].get("type")
                            if nk in ("jcidOutlineElementNode",
                                      "jcidOutlineNode",
                                      "jcidTableNode",
                                      "jcidTableRowNode",
                                      "jcidTableCellNode"):
                                break
                            if nk in TEXT_TYPES:
                                p = _props(objs[j])
                                text = _decode(p.get("RichEditTextUnicode")) \
                                    if "RichEditTextUnicode" in p \
                                    else _decode(p.get("TextExtendedAscii"),
                                                 True)
                                if text and text not in seen:
                                    texts.append(text)
                                    seen.add(text)
                            j += 1
                        if texts:
                            if current_list is None or \
                                    current_list["ordered"] != ordered:
                                current_list = {
                                    "id": "onenote-list-%d-%d" % (
                                        number, idx),
                                    "type": "list",
                                    "ordered": ordered, "items": []}
                                list_at[idx] = current_list
                            current_list["items"].append({
                                "spans": [{"text": " ".join(texts)}]})
                            consumed.update(range(idx + 1, j))
                            text_count += len(texts)
                        continue
                if o.get("type") not in ("jcidOutlineNode",
                                         "jcidNumberListNode",
                                         "jcidOutlineElementNode"):
                    current_list = None
            i = 0
            while i < len(objs):
                if i in list_at:
                    blocks.append(list_at[i])
                    i += 1
                    continue
                if i in consumed:
                    i += 1
                    continue
                obj = objs[i]
                kind = obj.get("type")
                if kind == "jcidTableNode":
                    table, next_i = _table(objs, i)
                    if table:
                        blocks.append(table)
                        tables += 1
                    i = max(i + 1, next_i - 1)
                    continue
                i += 1
                if kind in TEXT_TYPES:
                    p = _props(obj)
                    if "RichEditTextUnicode" in p:
                        text = _decode(p.get("RichEditTextUnicode"))
                    else:
                        text = _decode(p.get("TextExtendedAscii"), True)
                    if not text or text in seen:
                        continue
                    seen.add(text)
                    text_count += 1
                    refs = p.get("ParagraphStyle") or []
                    style = styles.get(str(refs[0]), "") if refs else ""
                    level = 0
                    if style == "PageTitle":
                        level = 1
                    elif len(style) == 2 and style[0] in "hH" \
                            and style[1].isdigit():
                        level = max(1, min(6, int(style[1])))
                    if level:
                        blocks.append({
                            "id": "onenote-text-%d-%d" % (
                                number, len(blocks) + 1),
                            "type": "heading", "level": level,
                            "spans": _spans_for(obj, text, objects)})
                    else:
                        blocks.append({
                            "id": "onenote-text-%d-%d" % (
                                number, len(blocks) + 1),
                            "type": "paragraph",
                            "spans": _spans_for(obj, text, objects)})
                elif kind in IMAGE_TYPES:
                    p = _props(obj)
                    data = p.get("PictureContainer")
                    if isinstance(data, list):
                        by_identity = {
                            entry.get("identity"): entry.get("content")
                            for entry in files.values()
                            if isinstance(entry, dict)
                            and entry.get("identity")}
                        for ref in data:
                            data = by_identity.get(str(ref))
                            if data:
                                break
                    if isinstance(data, bytes) and data:
                        ext = _magic_ext(data)
                        name = _decode(p.get("ImageFilename")) \
                            or "image%d%s" % (images + 1, ext)
                        name = os.path.basename(name)
                        if not name:
                            name = "image%d%s" % (images + 1, ext)
                        if not name.lower().endswith(
                                (".png", ".jpg", ".jpeg", ".gif",
                                 ".bmp", ".webp")):
                            name += ext
                        name = "%s-p%d-%s" % (
                            os.path.splitext(os.path.basename(path))[0],
                            number, name)
                        with open(os.path.join(
                                os.path.dirname(os.path.abspath(path)),
                                name), "wb") as f:
                            f.write(data)
                        images += 1
                        blocks.append({
                            "id": "onenote-image-%d" % images,
                            "type": "embed", "kind": "image",
                            "file": name,
                            "caption": _decode(p.get("ImageAltText"))})
                elif kind in FILE_TYPES:
                    p = _props(obj)
                    data = p.get("EmbeddedFileContainer")
                    if isinstance(data, bytes) and data:
                        name = _decode(p.get("EmbeddedFileName")) \
                            or "onenote-file-%d.bin" % (embedded + 1)
                        if os.path.basename(name) != name:
                            name = "onenote-file-%d.bin" % (embedded + 1)
                        with open(os.path.join(
                                os.path.dirname(os.path.abspath(path)),
                                name), "wb") as f:
                            f.write(data)
                        embedded += 1
                        blocks.append({
                            "id": "onenote-file-%d" % embedded,
                            "type": "embed", "kind": "file",
                            "file": name})
            page_props = (objects.get(page_id) or {}).get("props", {}) \
                if page_id else {}
            width = _half_inches(page_props.get("PageWidth"), 612.0)
            height = _half_inches(page_props.get("PageHeight"), 792.0)
            for element in ink_elements:
                for x, y in element["points"]:
                    width = max(width, x + 1)
                    height = max(height, y + 1)
            page = {
                "page": {"width": round(width, 2),
                         "height": round(height, 2)},
                "layout": "flow" if blocks else "canvas",
                "blocks": blocks,
                "frontmatter": {"oneNoteTitle": page_title} if page_title
                else {"oneNoteTitle": "Untitled"}}
            if ink_elements:
                page["elements"] = ink_elements
            if tag_labels:
                page["tags"] = list(tag_labels)
            pages.append(page)
        if not any(p["blocks"] or p.get("elements") for p in pages):
            report.lost("content", "the section holds no text, images "
                        "or ink this reader maps; a sidecar may still "
                        "carry the reach document")
        title = section_title or (
            pages[0].get("frontmatter") or {}).get("oneNoteTitle") \
            or os.path.splitext(os.path.basename(path))[0]
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": title, "pages": pages}
        report.exact("pages", "%d page(s)" % len(pages))
        report.exact("text", "%d paragraph(s)" % text_count)
        if images:
            report.exact("images", "%d image(s) extracted" % images)
        if embedded:
            report.exact("files", "%d embedded file(s) extracted"
                         % embedded)
        if ink_strokes:
            report.exact("ink", "%d stroke(s) as freedraw elements"
                         % ink_strokes)
        elif ink_empty:
            report.lost("ink", "%d ink container(s) had no readable "
                        "stroke path" % ink_empty)
        else:
            report.exact("ink", "the section carries no ink objects")
        if tables:
            report.exact("tables", "%d table(s) as table blocks"
                         % tables)
        if tag_labels:
            report.exact("note tags", "%d note tag label(s)"
                         % len(tag_labels))
        report.exact("revision history", "historical objects are "
                     "excluded from current page content")
        page_size = any(
            _half_inches(((objects.get(identity) or {}).get("props")
                          or {}).get("PageWidth"), 0.0)
            for identity in page_ids if identity)
        if page_size:
            report.exact("page size", "from each page's PageWidth and "
                         "PageHeight; grown to hold ink that runs past "
                         "the nominal sheet")
        else:
            report.approx("page size", "OneNote pages are unbounded; the "
                          "reader uses a 612x792 sheet when the page "
                          "carries no size")
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report
    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes"):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as f:
                f.write(data)
            report.exact("section", "the original OneNote bytes "
                         "(%d bytes)" % len(data))
            return report
        canvas = flow.textualize(doc, report, notes_as="text")
        counters = _write_section(canvas, path, report)
        report.exact("section", "a reach-authored object-space section")
        report.exact("pages", "%d page(s)" % len(doc["pages"]))
        if counters["text"]:
            report.exact("text", "%d text object(s)" % counters["text"])
        if counters["ink"]:
            report.exact("ink", "%d stroke(s) as ink objects"
                         % counters["ink"])
        if counters["skipped"]:
            report.approx("objects", "%d element(s) are not visible in "
                          "the section; the sidecar keeps them"
                          % counters["skipped"])
        report.needs_sidecar = True
        report.approx("sidecar", "the one section is written from a "
                      "reach object-space builder; a sidecar keeps the "
                      "full canonical document")
        return report


register(OneNote())
