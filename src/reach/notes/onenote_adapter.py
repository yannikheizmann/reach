"""OneNote `.one`: a text and image reader for MS-ONESTORE.

A `.one` section is a revision store. reach uses the vendored
pyOneNote parser (Apache 2.0, `_pyonenote/`) to walk the object space
and read the property sets. Text nodes become paragraph blocks;
image and embedded-file nodes become image/file elements with their
payloads extracted beside the note. Tables, ink/ISF, page groupings
and the full page graph are declared unread.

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

from . import model
from .fidelity import Report
from .registry import Adapter, register

SECTION_GUID = bytes.fromhex("e4525c7b8cd8a74daeb15378d02996d3")
TEXT_TYPES = ("jcidRichTextOENode",)
IMAGE_TYPES = ("jcidImageNode",)
FILE_TYPES = ("jcidEmbeddedFileNode",)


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

class OneNote(Adapter):
    name = "onenote"
    extensions = (".one",)
    capabilities = ("read",)
    draws = ()
    blocks = True
    page_meta = ()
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
        groups = {}
        page_guids = []
        section_title = ""
        for obj in props:
            guid = _guid(obj.get("identity"))
            groups.setdefault(guid, []).append(obj)
            kind = obj.get("type")
            if kind == "jcidPageNode" and guid not in page_guids:
                page_guids.append(guid)
            if kind == "jcidSectionMetaData":
                section_title = _decode(
                    _props(obj).get("SectionDisplayName"))
        if not page_guids:
            page_guids = [None]
        pages = []
        images = embedded = tables = 0
        text_count = 0
        for number, guid in enumerate(page_guids, 1):
            objs = groups.get(guid, []) if guid else list(props)
            meta = next((o for o in objs
                         if o.get("type") == "jcidPageMetaData"), None)
            page_title = _decode(
                _props(meta).get("CachedTitleString")) if meta else ""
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
                            "spans": [{"text": text}]})
                    else:
                        blocks.append({
                            "id": "onenote-text-%d-%d" % (
                                number, len(blocks) + 1),
                            "type": "paragraph",
                            "spans": [{"text": text}]})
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
            pages.append({
                "page": {"width": 612, "height": 792},
                "layout": "flow", "blocks": blocks,
                "frontmatter": {"oneNoteTitle": page_title} if page_title
                else {"oneNoteTitle": "Untitled"}})
        if not any(p["blocks"] for p in pages):
            raise model.NoteError("the section holds no text or images "
                                  "this reader maps")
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
        report.lost("ink", "OneNote ISF ink is not mapped yet")
        if tables:
            report.exact("tables", "%d table(s) as table blocks"
                         % tables)
        report.approx("page size", "OneNote pages are unbounded; the "
                      "reader uses a 612x792 sheet")
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report
    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") != self.name or not source.get("bytes"):
            raise model.NoteError(
                "writing OneNote from another format is not implemented "
                "yet: the revision-store writer is still to be ported. "
                "Export the source as PDF and import that, or keep the "
                "original .one and use it unchanged.")
        data = base64.b64decode(source["bytes"])
        with open(path, "wb") as f:
            f.write(data)
        report.exact("section", "the original OneNote bytes (%d bytes)"
                     % len(data))
        return report


register(OneNote())
