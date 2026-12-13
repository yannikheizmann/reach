"""The canonical note document: `.reachnotes` v2.

The interchange core. Every adapter reads into this model and
writes from it; nothing vendor specific lives here, and nothing
silently drops: whatever a conversion cannot carry is named in a
fidelity report (see fidelity.py) and, where the source allows,
kept in the document's own lossless bucket.

The on-disk shape is the one the viewer and the crawler already
read (reach-notes/version/pages), so a document is exactly what
a note file is:

    {"type": "reach-notes", "version": 1,
     "title": "Lecture 3",
     "pages": [{"page": {"width": 841.89, "height": 1190.55},
                "background": {"type": "pdf", "file": "l.pdf",
                                "page": 1} | null,
                "elements": [{...}, ...]}],
     "meta": {...}, "conversion": {...}}

A page is a CANVAS (elements with coordinates) or a FLOW document
(blocks, no coordinates; `layout: "flow"`). Both carry optional
page metadata: frontmatter, tags, cover, icon, ruling. Blocks are
the vocabulary of text notes (Obsidian, Notion, markdown, HTML);
elements are the vocabulary of ink and canvas notes (GoodNotes,
Xournal++, Excalidraw, tldraw).

An element is one dict in the scene vocabulary (freedraw, path,
rectangle, ellipse, diamond, line, arrow, text, image, note,
frame, audio, video, file), with ids and the fields its kind draws
from. Validation is strict about what would
break a renderer and permissive about extra fields, so a richer
vendor document can ride through a format it predates.
"""
import hashlib
import json
import math
import time

VERSION = 2
KIND = "reach-notes"

#: the element kinds the renderers draw
ELEMENT_TYPES = ("freedraw", "path", "rectangle", "diamond",
                 "ellipse", "line", "arrow", "text", "image",
                 "note", "frame", "audio", "video", "file")

#: the block kinds a flow page carries
BLOCK_TYPES = ("heading", "paragraph", "list", "quote", "callout",
               "toggle", "code", "table", "math", "divider", "embed",
               "database", "child-page", "comment", "raw")

#: fields every element needs, and the fields each kind needs
_REQ = ("id", "type")
_REQ_BY_TYPE = {
    "freedraw": ("points",),
    "path": ("points",),
    "rectangle": ("x", "y", "width", "height"),
    "diamond": ("x", "y", "width", "height"),
    "ellipse": ("x", "y", "width", "height"),
    "text": ("x", "y", "text"),
    "line": ("points",),
    "arrow": ("points",),
    "image": ("x", "y", "width", "height", "file"),
    "note": ("x", "y", "width", "height"),
    "frame": ("x", "y", "width", "height"),
    "audio": ("x", "y", "width", "height", "file"),
    "video": ("x", "y", "width", "height", "file"),
    "file": ("x", "y", "width", "height", "file"),
}

#: fields a block kind cannot do without
_REQ_BY_BLOCK = {
    "heading": ("spans",),
    "paragraph": ("spans",),
    "list": ("items",),
    "quote": ("spans",),
    "callout": ("spans",),
    "toggle": ("spans",),
    "code": ("text",),
    "table": ("rows",),
    "math": ("text",),
    "divider": (),
    "embed": (),
    "database": ("properties", "rows"),
    "child-page": ("title",),
    "comment": ("spans",),
    "raw": ("format", "text"),
}


class NoteError(ValueError):
    """A document (or a conversion argument) that cannot be
    trusted: the message says what and where."""


def _num(v, field, where):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise NoteError("%s: %s must be a number" % (where, field))
    if math.isnan(v) or math.isinf(v):
        raise NoteError("%s: %s must be finite" % (where, field))
    return v


def _color(v, field, where):
    if v is None or v == "transparent":
        return v
    if not isinstance(v, str) or not v.startswith("#") \
            or len(v) not in (4, 7):
        raise NoteError("%s: %s must be a hex colour or "
                        "transparent" % (where, field))
    return v


def normalize_element(e, where):
    """One element, validated and with its geometry normalized.
    Extra fields ride through untouched (a vendor's document may
    carry more than this model knows)."""
    if not isinstance(e, dict):
        raise NoteError("%s: an element is an object" % where)
    for f in _REQ:
        if f not in e:
            raise NoteError("%s: element missing %r" % (where, f))
    if e["type"] not in ELEMENT_TYPES:
        raise NoteError("%s: unknown element type %r (use %s)"
                        % (where, e["type"],
                           ", ".join(ELEMENT_TYPES)))
    out = dict(e)
    out["id"] = str(out["id"])
    out["type"] = str(out["type"])
    for f in _REQ_BY_TYPE[out["type"]]:
        if f not in out:
            raise NoteError("%s: %s element missing %r"
                            % (where, out["type"], f))
    if "points" in out:
        pts = out["points"]
        if not isinstance(pts, list) or not pts:
            raise NoteError("%s: points is a nonempty list of "
                            "[x, y]" % where)
        clean = []
        for p in pts:
            if not isinstance(p, (list, tuple)) or len(p) < 2:
                raise NoteError("%s: a point is [x, y]" % where)
            clean.append([_num(p[0], "point x", where),
                          _num(p[1], "point y", where)])
        out["points"] = clean
    for f in ("x", "y", "width", "height", "angle", "strokeWidth",
              "fontSize", "opacity", "fillOpacity"):
        if f in out and out[f] is not None:
            _num(out[f], f, where)
    for f in ("strokeColor", "backgroundColor"):
        if f in out:
            _color(out[f], f, where)
    for f in ("z",):
        if f in out and out[f] is not None:
            _num(out[f], f, where)
    for f in ("layer", "group", "align", "fontFamily", "label"):
        if f in out and out[f] is not None and \
                not isinstance(out[f], str):
            raise NoteError("%s: %s is a string" % (where, f))
    for f in ("startArrow", "endArrow", "locked", "hidden"):
        if f in out and out[f] is not None and \
                not isinstance(out[f], bool):
            raise NoteError("%s: %s is a boolean" % (where, f))
    if out.get("text") is not None and \
            not isinstance(out["text"], str):
        raise NoteError("%s: text is a string" % where)
    if out["type"] == "text" and not isinstance(out.get("text"), str):
        raise NoteError("%s: a text element carries text" % where)
    for f in ("pressures", "tilts"):
        if out.get(f) is not None:
            seq = out[f]
            if not isinstance(seq, list):
                raise NoteError("%s: %s is a list" % (where, f))
            out[f] = [_num(v, f, where) for v in seq]
    if out.get("spans") is not None:
        out["spans"] = normalize_spans(out["spans"],
                                       "%s spans" % where)
    pen = out.get("pen")
    if pen is not None:
        if not isinstance(pen, dict):
            raise NoteError("%s: pen is an object" % where)
        for f in ("kind", "name", "color"):
            if pen.get(f) is not None and \
                    not isinstance(pen[f], str):
                raise NoteError("%s: pen.%s is a string"
                                % (where, f))
        if pen.get("size") is not None:
            _num(pen["size"], "pen.size", where)
        if pen.get("highlighter") is not None and \
                not isinstance(pen["highlighter"], bool):
            raise NoteError("%s: pen.highlighter is a boolean"
                            % where)
    if out["type"] == "text" and out.get("runs") is not None:
        runs = out["runs"]
        if not isinstance(runs, list):
            raise NoteError("%s: runs is a list" % where)
        for run in runs:
            if not isinstance(run, dict) \
                    or not isinstance(run.get("text"), str):
                raise NoteError("%s: a run is an object with text"
                                % where)
            if "size" in run and run["size"] is not None:
                _num(run["size"], "run size", where)
            if "color" in run:
                _color(run["color"], "run color", where)
    if out["type"] == "image":
        if not isinstance(out.get("file"), str) or not out["file"]:
            raise NoteError("%s: an image element names its file"
                            % where)
        for f in ("width", "height"):
            if not out.get(f):
                raise NoteError("%s: an image element has size"
                                % where)
    return out


def normalize_span(sp, where):
    """One inline run of a block's text."""
    if not isinstance(sp, dict):
        raise NoteError("%s: a span is an object" % where)
    if not isinstance(sp.get("text"), str):
        raise NoteError("%s: a span carries text" % where)
    out = dict(sp)
    for f in ("bold", "italic", "strike", "underline", "code",
              "highlight"):
        if out.get(f) is not None and not isinstance(out[f], bool):
            raise NoteError("%s: %s is a boolean" % (where, f))
    for f in ("color", "size"):
        if out.get(f) is not None:
            if f == "color":
                _color(out[f], f, where)
            else:
                _num(out[f], f, where)
    for f in ("link", "wikilink", "tag", "footnote", "math"):
        if out.get(f) is not None and \
                not isinstance(out[f], str):
            raise NoteError("%s: %s is a string" % (where, f))
    mention = out.get("mention")
    if mention is not None:
        if not isinstance(mention, dict) or \
                not isinstance(mention.get("kind"), str) or \
                not isinstance(mention.get("target"), str):
            raise NoteError("%s: a mention is {kind, target}"
                            % where)
    return out


def normalize_spans(spans, where):
    if not isinstance(spans, list):
        raise NoteError("%s: spans is a list" % where)
    return [normalize_span(sp, "%s span %d" % (where, i))
            for i, sp in enumerate(spans)]


def _spans_or_empty(b, f, where):
    if b.get(f) is None:
        b[f] = []
    else:
        b[f] = normalize_spans(b[f], "%s.%s" % (where, f))


def _strings(b, fields, where):
    for f in fields:
        if b.get(f) is not None and not isinstance(b[f], str):
            raise NoteError("%s: %s is a string" % (where, f))


def normalize_block(b, where, depth=0):
    """One block of a flow page, validated. Blocks nest (lists,
    callouts), so the recursion is bounded rather than trusted."""
    if depth > 12:
        raise NoteError("%s: blocks nest too deeply" % where)
    if not isinstance(b, dict):
        raise NoteError("%s: a block is an object" % where)
    if b.get("type") not in BLOCK_TYPES:
        raise NoteError("%s: unknown block type %r (use %s)"
                        % (where, b.get("type"),
                           ", ".join(BLOCK_TYPES)))
    if b.get("id") is not None:
        b = dict(b)
        b["id"] = str(b["id"])
    else:
        b = dict(b)
    for f in _REQ_BY_BLOCK[b["type"]]:
        if f not in b:
            raise NoteError("%s: %s block missing %r"
                            % (where, b["type"], f))
    kind = b["type"]
    if kind == "heading":
        b["level"] = int(b.get("level", 1))
        if not 1 <= b["level"] <= 6:
            raise NoteError("%s: a heading level is 1 to 6" % where)
        _spans_or_empty(b, "spans", where)
    elif kind in ("paragraph", "quote", "comment"):
        _spans_or_empty(b, "spans", where)
    elif kind == "callout":
        _spans_or_empty(b, "spans", where)
        _strings(b, ("icon", "color", "flavour"), where)
        for f in ("foldable", "folded"):
            if b.get(f) is not None and not isinstance(b[f], bool):
                raise NoteError("%s: %s is a boolean" % (where, f))
        if b.get("children") is not None:
            b["children"] = [normalize_block(c, "%s child %d"
                                             % (where, i), depth + 1)
                             for i, c in enumerate(b["children"])]
    elif kind == "toggle":
        _spans_or_empty(b, "spans", where)
        for f in ("open",):
            if b.get(f) is not None and not isinstance(b[f], bool):
                raise NoteError("%s: %s is a boolean" % (where, f))
        if b.get("children") is not None:
            b["children"] = [normalize_block(c, "%s child %d"
                                             % (where, i), depth + 1)
                             for i, c in enumerate(b["children"])]
    elif kind == "list":
        b["ordered"] = bool(b.get("ordered", False))
        if b.get("start") is not None:
            b["start"] = int(b["start"])
        if not isinstance(b["items"], list):
            raise NoteError("%s: list items is a list" % where)
        items = []
        for i, it in enumerate(b["items"]):
            w = "%s item %d" % (where, i)
            if not isinstance(it, dict):
                raise NoteError("%s: an item is an object" % w)
            it = dict(it)
            _spans_or_empty(it, "spans", w)
            if it.get("checked") is not None and \
                    not isinstance(it["checked"], bool):
                raise NoteError("%s: checked is a boolean" % w)
            if it.get("children") is not None:
                it["children"] = [normalize_block(c, "%s child %d"
                                                  % (w, k), depth + 1)
                                  for k, c in enumerate(it["children"])]
            items.append(it)
        b["items"] = items
    elif kind == "code":
        _strings(b, ("language", "caption"), where)
        if not isinstance(b["text"], str):
            raise NoteError("%s: code text is a string" % where)
    elif kind == "table":
        def cells(row, w):
            if not isinstance(row, list):
                raise NoteError("%s: a row is a list of cells" % w)
            return [normalize_spans(c, "%s cell %d" % (w, k))
                    for k, c in enumerate(row)]
        if b.get("header") is not None:
            b["header"] = cells(b["header"], "%s.header" % where)
        if not isinstance(b["rows"], list):
            raise NoteError("%s: table rows is a list" % where)
        b["rows"] = [cells(row, "%s row %d" % (where, i))
                     for i, row in enumerate(b["rows"])]
        if b.get("align") is not None:
            if not isinstance(b["align"], list):
                raise NoteError("%s: align is a list" % where)
            for a in b["align"]:
                if a not in ("left", "center", "right"):
                    raise NoteError("%s: align is left, center or "
                                    "right" % where)
    elif kind == "math":
        if not isinstance(b["text"], str):
            raise NoteError("%s: math text is a string" % where)
    elif kind == "embed":
        if b.get("kind") not in (None, "link", "image", "audio",
                                 "video", "pdf", "note", "canvas",
                                 "bookmark"):
            raise NoteError("%s: unknown embed kind %r"
                            % (where, b.get("kind")))
        _strings(b, ("url", "file", "caption", "title"), where)
        for f in ("width", "height"):
            if b.get(f) is not None:
                _num(b[f], f, where)
    elif kind == "database":
        if not isinstance(b["properties"], list):
            raise NoteError("%s: properties is a list" % where)
        props = []
        for i, pr in enumerate(b["properties"]):
            w = "%s property %d" % (where, i)
            if not isinstance(pr, dict) or \
                    not isinstance(pr.get("name"), str) or \
                    not isinstance(pr.get("type"), str):
                raise NoteError("%s: {name, type}" % w)
            props.append(dict(pr))
        b["properties"] = props
        if not isinstance(b["rows"], list):
            raise NoteError("%s: rows is a list" % where)
        rows = []
        for i, r in enumerate(b["rows"]):
            w = "%s row %d" % (where, i)
            if not isinstance(r, dict):
                raise NoteError("%s: a row is an object" % w)
            r = dict(r)
            if r.get("cells") is not None and \
                    not isinstance(r["cells"], dict):
                raise NoteError("%s: cells is an object" % w)
            rows.append(r)
        b["rows"] = rows
        if b.get("views") is not None and \
                not isinstance(b["views"], list):
            raise NoteError("%s: views is a list" % where)
        _strings(b, ("title",), where)
    elif kind == "child-page":
        _strings(b, ("title", "key", "page"), where)
        if b.get("page") is not None:
            b["page"] = int(b["page"])
            if b["page"] < 1:
                raise NoteError("%s: page is 1 or higher" % where)
    elif kind == "raw":
        _strings(b, ("format", "text"), where)
    return b


def normalize_page(p, where):
    if not isinstance(p, dict):
        raise NoteError("%s: a page is an object" % where)
    size = p.get("page") or {}
    if not isinstance(size, dict):
        raise NoteError("%s: page.page is an object" % where)
    w = _num(size.get("width", 1123), "page.width", where)
    h = _num(size.get("height", 1587), "page.height", where)
    if w <= 0 or h <= 0:
        raise NoteError("%s: page size must be positive" % where)
    bg = p.get("background")
    if bg is not None:
        if not isinstance(bg, dict):
            raise NoteError("%s: background is an object or null"
                            % where)
        if bg.get("type") not in ("pdf", "image"):
            raise NoteError("%s: background.type is pdf or image"
                            % where)
        if not isinstance(bg.get("file"), str) or not bg["file"]:
            raise NoteError("%s: a background names its file"
                            % where)
        if bg["type"] == "pdf":
            pg = bg.get("page", 1)
            if not isinstance(pg, int) or pg < 1:
                raise NoteError("%s: a pdf background names its "
                                "page (1 or higher)" % where)
    els = p.get("elements") or []
    if not isinstance(els, list):
        raise NoteError("%s: elements is a list" % where)
    blocks = p.get("blocks") or []
    if not isinstance(blocks, list):
        raise NoteError("%s: blocks is a list" % where)
    layout = p.get("layout") or ("flow" if blocks and not els
                                 else "canvas")
    if layout not in ("canvas", "flow"):
        raise NoteError("%s: layout is canvas or flow" % where)
    opaque = p.get("opaque") or []
    if not isinstance(opaque, list):
        raise NoteError("%s: opaque is a list" % where)
    for i, o in enumerate(opaque):
        if not isinstance(o, dict) or not o.get("vendor"):
            raise NoteError("%s: opaque[%d] names its vendor" % (
                where, i))
    front = p.get("frontmatter")
    if front is not None and not isinstance(front, dict):
        raise NoteError("%s: frontmatter is an object" % where)
    cover = p.get("cover")
    if cover is not None:
        if not isinstance(cover, dict) or \
                not isinstance(cover.get("file"), str):
            raise NoteError("%s: cover is {file}" % where)
    icon = p.get("icon")
    if icon is not None and not isinstance(icon, str):
        raise NoteError("%s: icon is a string" % where)
    tags = p.get("tags") or []
    if not isinstance(tags, list) or \
            any(not isinstance(t, str) for t in tags):
        raise NoteError("%s: tags is a list of strings" % where)
    ruling = p.get("ruling")
    if ruling is not None and not isinstance(ruling, str):
        raise NoteError("%s: ruling is a string" % where)
    out = dict(p)
    out.update({
        "page": {"width": w, "height": h},
        "layout": layout,
        "background": bg,
        "ruling": ruling,
        "elements": [normalize_element(e, "%s element %d"
                                       % (where, i))
                     for i, e in enumerate(els)],
        "blocks": [normalize_block(b, "%s block %d" % (where, i))
                   for i, b in enumerate(blocks)],
        "frontmatter": front,
        "cover": cover,
        "icon": icon,
        "tags": tags,
        # objects a vendor format holds that the model does not
        # draw: kept verbatim so a same-format round trip is
        # lossless, and reported lost when written elsewhere
        "opaque": opaque,
    })
    return out


def validate(doc):
    """The whole document, normalized. Raises NoteError with the
    precise place. This is the gate every adapter's output
    passes before anything is written."""
    if not isinstance(doc, dict):
        raise NoteError("a document is an object")
    if doc.get("type") != KIND:
        raise NoteError("not a %s document (type %r)"
                        % (KIND, doc.get("type")))
    if doc.get("version", VERSION) != VERSION:
        raise NoteError("unsupported document version %r"
                        % doc.get("version"))
    pages = doc.get("pages")
    if not isinstance(pages, list) or not pages:
        raise NoteError("a document carries at least one page")
    out = dict(doc)
    out["version"] = VERSION
    out["pages"] = [normalize_page(p, "page %d" % (i + 1))
                    for i, p in enumerate(pages)]
    if out.get("title") is not None:
        out["title"] = str(out["title"])
    meta = out.get("meta")
    if meta is not None and not isinstance(meta, dict):
        raise NoteError("meta is an object")
    conv = out.get("conversion")
    if conv is not None and not isinstance(conv, dict):
        raise NoteError("conversion is an object")
    return out


def new_document(title=None, pages=None, meta=None):
    doc = {"type": KIND, "version": VERSION,
           "pages": pages or [{"page": {"width": 1123,
                                        "height": 1587},
                               "background": None,
                               "elements": []}]}
    if title:
        doc["title"] = str(title)
    if meta:
        doc["meta"] = meta
    return validate(doc)


def stamp(doc, adapter, source_name=None, source_bytes=None,
          report=None):
    """Record where a document came from, and keep the source in
    the lossless bucket when its bytes are given: a re-export can
    always fall back to the original, so nothing is ever gone
    without a copy."""
    conv = {
        "adapter": adapter,
        "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    if source_name:
        conv["source"] = source_name
    if source_bytes is not None:
        conv["source_sha256"] = hashlib.sha256(
            source_bytes).hexdigest()
        conv["source_size"] = len(source_bytes)
    if report:
        conv["report"] = report
    doc["conversion"] = conv
    if source_bytes is not None:
        import base64
        doc["source"] = {
            "name": source_name or "source",
            "encoding": "base64",
            "bytes": base64.b64encode(source_bytes).decode("ascii"),
        }
    return validate(doc)


#: what a fresh document of a size looks like (used by the
#: adapters' tests and the CLI)
def blank_page(width=1123, height=1587):
    return {"page": {"width": width, "height": height},
            "background": None, "elements": []}


__all__ = ["KIND", "VERSION", "ELEMENT_TYPES", "BLOCK_TYPES",
           "NoteError", "normalize_element", "normalize_span",
           "normalize_spans", "normalize_block", "normalize_page",
           "validate", "new_document", "stamp", "blank_page"]
