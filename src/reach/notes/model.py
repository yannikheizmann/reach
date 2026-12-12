"""The canonical note document: `.reachnotes` v1.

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

An element is one dict in the scene vocabulary (freedraw, path,
rectangle, ellipse, diamond, line, arrow, text), with ids and the
fields its kind draws from. Validation is strict about what would
break a renderer and permissive about extra fields, so a richer
vendor document can ride through a format it predates.
"""
import hashlib
import json
import math
import time

VERSION = 1
KIND = "reach-notes"

#: the element kinds the renderers draw
ELEMENT_TYPES = ("freedraw", "path", "rectangle", "diamond",
                 "ellipse", "line", "arrow", "text", "image")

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
    if out["type"] == "text" and not isinstance(out["text"], str):
        raise NoteError("%s: a text element carries text" % where)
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
    opaque = p.get("opaque") or []
    if not isinstance(opaque, list):
        raise NoteError("%s: opaque is a list" % where)
    for i, o in enumerate(opaque):
        if not isinstance(o, dict) or not o.get("vendor"):
            raise NoteError("%s: opaque[%d] names its vendor" % (
                where, i))
    return {
        "page": {"width": w, "height": h},
        "background": bg,
        "elements": [normalize_element(e, "%s element %d"
                                       % (where, i))
                     for i, e in enumerate(els)],
        # objects a vendor format holds that the model does not
        # draw: kept verbatim so a same-format round trip is
        # lossless, and reported lost when written elsewhere
        "opaque": opaque,
    }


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


__all__ = ["KIND", "VERSION", "ELEMENT_TYPES", "NoteError",
           "normalize_element", "normalize_page", "validate",
           "new_document", "stamp", "blank_page"]
