"""The GoodNotes adapter: read an archive into the canonical note
document, and write one back.

Reading maps pages in display order, their paper (a PDF page),
strokes with per-point pen widths and colours, shapes with their
geometry and fills, typed text from the app's RTF boxes, images
from their attachments and connectors as arrows. Objects the model
does not draw stay in the opaque bucket, so a same-format round
trip loses nothing.

Writing produces a structurally valid archive: strokes as `tpl`
paths, shapes as f9 geometry with their fill objects, arrows as
kind-22 connectors, text as RTF boxes, images as attachments and
the paper PDF as page paper.
"""
import base64
import io
import os
import re
import struct
import time
import uuid
import zipfile

from .. import model
from .. import flow, policy
from ..policy import INK
from .._draw import bounds_of
from ..fidelity import Report
from ..registry import Adapter, register
from . import archive, lz4, tpl, wire

_WIDTH_TO_UNITS = 12.0 / 11.0      # the uniform pen rule, inverted
_SCHEMA = 24

# A native export always carries thumbnail.jpg. GoodNotes regenerates it
# on open, but its importer looks the member up while importing, so a
# minimal valid JPEG keeps the archive self-contained.
_THUMBNAIL = base64.b64decode(
    "/9j/4AAQSkZJRgABAQAASABIAAD/4QBMRXhpZgAATU0AKgAAAAgAAYdpAAQAAAABAAAAGgAAAAAAA6ABAAMAAAABAAEAAKACAAQAAAABAAABYaADAAQAAAABAAAB8wAAAAD/7QA4UGhvdG9zaG9wIDMuMAA4QklNBAQAAAAAAAA4QklNBCUAAAAAABDUHYzZjwCyBOmACZjs+EJ+/8AAEQgB8wFhAwEiAAIRAQMRAf/EAB8AAAEFAQEBAQEBAAAAAAAAAAABAgMEBQYHCAkKC//EALUQAAIBAwMCBAMFBQQEAAABfQECAwAEEQUSITFBBhNRYQcicRQygZGhCCNCscEVUtHwJDNicoIJChYXGBkaJSYnKCkqNDU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6g4SFhoeIiYqSk5SVlpeYmZqio6Slpqeoqaqys7S1tre4ubrCw8TFxsfIycrS09TV1tfY2drh4uPk5ebn6Onq8fLz9PX29/j5+v/EAB8BAAMBAQEBAQEBAQEAAAAAAAABAgMEBQYHCAkKC//EALURAAIBAgQEAwQHBQQEAAECdwABAgMRBAUhMQYSQVEHYXETIjKBCBRCkaGxwQkjM1LwFWJy0QoWJDThJfEXGBkaJicoKSo1Njc4OTpDREVGR0hJSlNUVVZXWFlaY2RlZmdoaWpzdHV2d3h5eoKDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uLj5OXm5+jp6vLz9PX29/j5+v/bAEMAAgICAgICAwICAwQDAwMEBQQEBAQFBwUFBQUFBwgHBwcHBwcICAgICAgICAoKCgoKCgsLCwsLDQ0NDQ0NDQ0NDf/bAEMBAgICAwMDBgMDBg0JBwkNDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDQ0NDf/dAAQAF//aAAwDAQACEQMRAD8A/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//Q/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//R/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//S/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//T/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//U/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//V/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//W/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//X/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//Q/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//R/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//S/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//T/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//U/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//V/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//W/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//X/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//Q/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//R/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//S/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//T/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//U/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//V/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//W/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//X/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//Q/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//R/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//S/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//T/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//U/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//V/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//W/fyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//Z")


def _hex(rgba):
    r, g, b = [max(0, min(255, round(c * 255))) for c in rgba[:3]]
    return "#%02x%02x%02x" % (r, g, b)


def _rgba_msg(color, alpha=1.0):
    c = color.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    r, g, b = (int(c[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (wire.field_float(1, r) + wire.field_float(2, g)
            + wire.field_float(3, b) + wire.field_float(4, alpha))


def _paper_size(attachments, meta):
    data = attachments.get(meta.paper or "")
    if not data or not data.startswith(b"%PDF"):
        return None
    return archive.pdf_page_size(data, meta.paper_page)


def read_document(path):
    report = Report("goodnotes")
    z = archive.open_archive(path)
    names = z.namelist()
    members = sorted(n for n in names if n.startswith("notes/"))
    events = z.read("index.events.pb") \
        if "index.events.pb" in names else b""
    metas = [m for m in archive._page_metas(events, members) if m.member]
    listed = {m.member for m in metas}
    for m in members:                    # pages the log missed
        if m not in listed:
            pm = archive.PageMeta()
            pm.member = m
            metas.append(pm)
    deleted = archive._deleted_pages(events)
    attachments = {n.split("/")[-1]: z.read(n)
                   for n in names if n.startswith("attachments/")}
    pages, lost_text, lost_images, arrows_read = [], 0, 0, 0
    texts_read = 0
    rich_read = 0
    flow_read = 0
    paper_files = {}
    with open(path, "rb") as f:
        source = f.read()
    base = os.path.splitext(os.path.basename(path))[0]
    for m in metas:
        if m.member[-36:][:32] in deleted:
            continue
        try:
            data = z.read(m.member)
        except KeyError:
            continue
        img_counter = [0]
        base_out = os.path.splitext(os.path.basename(path))[0]

        def save_image(blob):
            ext = (".png" if blob[:8].startswith(b"\x89PNG")
                   else ".jpg" if blob[:2] == b"\xff\xd8"
                   else ".bin")
            img_counter[0] += 1
            fname = "%s-img%d%s" % (base_out, img_counter[0], ext)
            with open(os.path.join(os.path.dirname(
                    os.path.abspath(path)), fname), "wb") as f:
                f.write(blob)
            return fname
        (items, opaque, images_lost, texts_lost,
         unknown_kinds) = archive.read_page(
            data, attachments, save_image)
        lost_text += texts_lost
        lost_images += images_lost
        arrows_read += sum(1 for k, _r in items if k == "arrow")
        texts_read += sum(1 for k, _r in items if k == "text")
        rich_read += sum(1 for k, r in items
                         if k == "text" and r.get("runs"))
        flow_read += sum(1 for k, r in items
                         if k == "text" and r.get("flow"))
        canvas = m.canvas
        size = _paper_size(attachments, m) or canvas
        if not size:
            size = (841.89, 1190.55)
        scale = (size[0] / canvas[0]) if canvas else 1.0
        bg = None
        if m.paper and m.paper in attachments \
                and attachments[m.paper].startswith(b"%PDF"):
            fname = base + "-paper.pdf"
            paper_files[fname] = attachments[m.paper]
            bg = {"type": "pdf", "file": fname,
                  "page": m.paper_page + 1}
        elements = []
        for kind, rec in items:
            if kind == "stroke":
                s = rec
                total = len(s.paths)
                for i, sub in enumerate(s.paths):
                    if len(sub) < 2:
                        continue
                    pts = [[round(x * scale, 2),
                            round(y * scale, 2)] for x, y, _w in sub]
                    widths = [max(0.05, round(w * scale, 3))
                              for _x, _y, w in sub]
                    alpha = max(0.0, min(1.0, s.color[3]))
                    el = {
                        "id": "%s%s" % (
                            s.id or "stroke",
                            "" if total == 1 else "-%d" % (i + 1)),
                        "type": "freedraw",
                        "x": 0, "y": 0, "width": 0, "height": 0,
                        "angle": 0,
                        "strokeColor": _hex(s.color),
                        "backgroundColor": "transparent",
                        "strokeWidth": widths[0],
                        "opacity": round(alpha * 100, 1),
                        "points": pts,
                        "widths": widths,
                    }
                    hint = getattr(s, "shape", None)
                    if hint == "rect":
                        el["shape"] = "rectangle"
                    elif hint == "ellipse":
                        el["shape"] = "ellipse"
                    elif hint == "polygon":
                        el["shape"] = "polygon"
                    if hint:
                        # a shape-recognised stroke is a closed path
                        # with its shape named, filled or not
                        el["type"] = "path"
                        el["closed"] = True
                    if s.fill is not None:
                        el["type"] = "path"
                        el["closed"] = True
                        el["backgroundColor"] = _hex(s.fill)
                        el["fillOpacity"] = round(
                            max(0.0, min(1.0, s.fill[3])) * 100, 1)
                    elements.append(el)
            elif kind == "text":
                tr = rec
                elements.append({
                    "id": tr["id"] or "text%d" % len(elements),
                    "type": "text",
                    "x": round(tr["x"] * scale, 2),
                    "y": round(tr["y"] * scale, 2),
                    "width": round(tr["width"] * scale, 2),
                    "height": round(tr["height"] * scale, 2),
                    "angle": 0,
                    "strokeColor": tr["color"],
                    "backgroundColor": "transparent",
                    "strokeWidth": 1, "opacity": 100,
                    "text": tr["text"],
                    "fontSize": round(max(4.0, tr["fontSize"] * scale),
                                      2),
                })
                if tr.get("runs"):
                    elements[-1]["runs"] = tr["runs"]
                if tr.get("flow"):
                    elements[-1]["flow"] = tr["flow"]
                if tr.get("textBox"):
                    elements[-1]["textBox"] = True
                if tr.get("rtfLists"):
                    elements[-1]["rtfLists"] = tr["rtfLists"]
            elif kind == "arrow":
                ar = rec
                elements.append({
                    "id": ar["id"] or "arrow%d" % len(elements),
                    "type": "arrow",
                    "x": 0, "y": 0, "width": 0, "height": 0,
                    "angle": 0,
                    "strokeColor": ar["strokeColor"],
                    "backgroundColor": "transparent",
                    "strokeWidth": round(ar["strokeWidth"] * scale, 3),
                    "opacity": ar["opacity"],
                    "points": [[round(x * scale, 2),
                                round(y * scale, 2)]
                               for x, y in ar["points"]],
                })
            elif kind == "image":
                im = rec
                elements.append({
                    "id": im["id"] or "img%d" % len(elements),
                    "type": "image",
                    "x": round(im["x"] * scale, 2),
                    "y": round(im["y"] * scale, 2),
                    "width": round(im["width"] * scale, 2),
                    "height": round(im["height"] * scale, 2),
                    "angle": 0, "opacity": 100,
                    "file": im["file"],
                })
        pages.append({"page": {"width": round(size[0], 2),
                               "height": round(size[1], 2)},
                      "background": bg, "elements": elements,
                      "opaque": opaque})
    if not pages:
        raise archive.ArchiveError("the archive holds no pages")
    doc = model.stamp({"type": model.KIND, "version": model.VERSION,
                       "pages": pages}, "goodnotes",
                      os.path.basename(path), source,
                      report.as_list())
    # the paper PDFs ride beside the document
    for fname, data in paper_files.items():
        with open(os.path.join(os.path.dirname(
                os.path.abspath(path)), fname), "wb") as f:
            f.write(data)
    report.exact("pages", "%d page(s) in display order"
                 % len(pages))
    report.exact("strokes", "points, per-point widths, colours, "
                 "fills and ids")
    if arrows_read:
        report.exact("arrows", "%d connector(s) read as arrows with "
                     "their route, colour and width" % arrows_read)
    if rich_read:
        report.exact("text style", "%d text object(s) read with "
                     "native runs: content, bold, italic, underline, "
                     "strike, per-run colour and size, font, list and "
                     "alignment" % rich_read)
    if texts_read - rich_read:
        report.approx("text", "%d text object(s) read: content, size "
                      "and colour; formatting as plain text and list "
                      "markers" % (texts_read - rich_read))
    if flow_read:
        report.approx("flow text", "%d flowing paragraph(s) laid out "
                      "in reading order by reach's rules" % flow_read)
    if paper_files:
        report.approx("paper", "the paper PDF is referenced as the "
                      "page background")
    if lost_text:
        report.lost("text", "%d text object(s) are not mapped yet"
                    % lost_text)
    if lost_images:
        report.lost("images", "%d image(s) are not mapped yet"
                    % lost_images)
    if unknown_kinds:
        report.approx("unmapped objects", "%d object(s) of a kind "
                      "reach has no branch for are kept verbatim; "
                      "they survive a GoodNotes round trip and are "
                      "lost in any other target" % unknown_kinds)
    report.exact("source", "the archive is kept in the lossless "
                 "bucket")
    doc["conversion"]["report"] = report.as_list()
    return doc, report


# ------------------------------------------------------------- writing

_POSITION_ALPHABET = ("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                      "abcdefghijklmnopqrstuvwxyz")
_WHITE_TEMPLATE = ("9FE8F365-4BEE-5057-8573-1A56C77CAC19"
                   "_a3_1_2 - White")


def _member_rank(name):
    if name == "document.info.pb":
        return 0
    if name == "index.search.pb":
        return 1
    if name == "index.notes.pb":
        return 2
    if name.startswith("search/"):
        return 3
    if name.startswith("notes/"):
        return 4
    if name == "index.events.pb":
        return 5
    if name == "thumbnail.jpg":
        return 6
    if name == "index.attachments.pb":
        return 7
    if name.startswith("attachments/"):
        return 8
    if name == "schema.pb":
        return 9
    return 10


def _page_position(index):
    """A fixed-width base-62 key that preserves document order."""
    digits = []
    for _ in range(5):
        index, digit = divmod(index, len(_POSITION_ALPHABET))
        digits.append(_POSITION_ALPHABET[digit])
    if index:
        raise model.NoteError("too many GoodNotes pages")
    return "".join(reversed(digits))


def _blank_paper_pdf(width, height):
    """A one-page white PDF the size of the canvas. Every GoodNotes page
    has a paper attachment, and a page without one has no drawing
    surface, so a page with no canonical background gets this."""
    w = float(width)
    h = float(height)
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        ("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %g %g] "
         "/Contents 4 0 R /Resources << >> >>" % (w, h)).encode("ascii"),
        b"<< /Length 0 >>\nstream\n\nendstream",
    ]
    out = bytearray(b"%PDF-1.4\n%\x80\x80\x80\x80\n")
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(out))
        out += ("%d 0 obj\n" % i).encode("ascii") + body + b"\nendobj\n"
    xref = len(out)
    out += ("xref\n0 %d\n" % (len(objs) + 1)).encode("ascii")
    out += b"0000000000 65535 f \n"
    for off in offsets:
        out += ("%010d 00000 n \n" % off).encode("ascii")
    out += ("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"
            % (len(objs) + 1, xref)).encode("ascii")
    return bytes(out)


class _Page:
    def __init__(self):
        # Native exports use consecutive IDs for page creation and its member.
        page_id = uuid.uuid4().int & ~1
        self.event_id = str(uuid.UUID(int=page_id)).upper()
        self.uuid = str(uuid.UUID(int=page_id + 1)).upper()
        self.layer = str(uuid.uuid4()).upper()
        self.records = []
        self.used = set()
        self.seq = 0
        self.author = 0
        self.local = 5381
        self.varied_widths = 0
        self.last_clock = 0

    def next_seq(self):
        self.seq += 1
        return 40000 + self.seq

    def next_clock(self):
        return (int(time.time() * 1000) + self.seq
                + len(self.records)) & 0x7FFFFFFF


_UUID_ID = re.compile(r"^[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-"
                      r"[0-9A-F]{4}-[0-9A-F]{12}$")


def _oid(page, e):
    """The object id for an element: its own when the model holds a
    goodnotes id (a same-format round trip keeps ids), a fresh one
    otherwise."""
    cand = str(e.get("id") or "").upper()
    if _UUID_ID.match(cand) and cand not in page.used:
        page.used.add(cand)
        return cand
    oid = str(uuid.uuid4()).upper()
    page.used.add(oid)
    return oid


def _header(page, oid, cls=24):
    """The record header a native export writes for every object:
    identity, the object clock, the author, a sequence number, the
    local actor and the schema class. The object clock is remembered so
    the body can carry the same version, which native objects always do."""
    clock = page.next_clock()
    page.last_clock = clock
    return (wire.field_bytes(1, oid)
            + wire.field_bytes(2, wire.field_varint(1, 2)
                               + wire.field_varint(2, clock))
            + wire.field_varint(8, page.author)
            + wire.field_varint(9, page.next_seq())
            + wire.field_varint(14, page.local)
            + wire.field_varint(16, cls))


def _point_msg(x, y):
    return wire.field_float(1, float(x)) + wire.field_float(2, float(y))


def _shape_geometry(e, pts):
    """Geometry shared by a shape stroke and its fill."""
    kind = e.get("shape") if e.get("type") == "path" else e.get("type")
    if kind in ("rectangle", "ellipse"):
        if e.get("type") == "path" or not (e.get("width")
                                           and e.get("height")):
            # a hinted path keeps its geometry in its points
            x, y, w, h = bounds_of(pts)
        else:
            x = float(e.get("x") or 0)
            y = float(e.get("y") or 0)
            w = float(e.get("width") or 0)
            h = float(e.get("height") or 0)
        # the geometry's fields 1 and 2 are point *messages*
        # a rectangle's field 2 is its full size, an ellipse's is
        # its semi-axes
        axes = (w, h) if kind == "rectangle" else (w / 2, h / 2)
        inner = (wire.field_bytes(1, _point_msg(x + w / 2,
                                                y + h / 2))
                 + wire.field_bytes(2, _point_msg(*axes))
                 + wire.field_float(3, float(e.get("angle") or 0)))
        geometry = wire.field_bytes(3 if kind == "rectangle" else 4,
                                    inner)
    else:
        # field 1 is a polygon message of repeated point messages
        poly = b"".join(wire.field_bytes(1, _point_msg(px, py))
                        for px, py in pts)
        geometry = wire.field_bytes(1, poly)
    return geometry


def _signed_varint(v):
    return int(v) & ((1 << 64) - 1)


def _char_attrs(run):
    """One run's character attributes: colour, size, font, weight
    (bold at -30, regular at -60), italic, underline and strike."""
    out = wire.field_bytes(3, _rgba_msg(run.get("color") or "#111111",
                                       1.0))
    size = run.get("size")
    if size:
        out += wire.field_float(40, float(size))
    font = run.get("font")
    if font:
        out += wire.field_bytes(30, str(font).encode("utf-8"))
    if run.get("italic"):
        out += wire.field_varint(50, 1)
    if run.get("underline"):
        out += wire.field_varint(2, 1)
    if run.get("strike"):
        out += wire.field_varint(1, 1)
    weight = -30 if run.get("bold") else -60
    return out + wire.field_varint(60, _signed_varint(weight))


def _paragraph_attrs(run):
    """The run's paragraph style: list kind and alignment, when it
    is the run that starts the paragraph."""
    out = b""
    kind = run.get("list")
    if kind == "numbered":
        out += wire.field_bytes(3, wire.field_varint(1, 1))
    elif kind == "bullet":
        out += wire.field_bytes(3, b"")
    align = {"center": 2, "right": 3}.get(run.get("align"))
    if align:
        out += wire.field_varint(4, align)
    return out


def _rgb_parts(color):
    c = (color or "#111111").lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _rtf_text(text):
    """RTF for a run's text: ASCII only, escapes and control words."""
    out = []
    for ch in str(text):
        if ch == "\\":
            out.append("\\\\")
        elif ch == "{":
            out.append("\\{")
        elif ch == "}":
            out.append("\\}")
        elif ch == "\n":
            out.append("\\par ")
        elif ch == "\t":
            out.append("\\tab ")
        elif ord(ch) > 127:
            out.append("\\u%d?" % ord(ch))
        else:
            out.append(ch)
    return "".join(out)


def _flow_rtf(e, runs):
    """The Cocoa RTF of a flowing paragraph: font and colour tables,
    one group per run with its full style, the stored list marker and
    the paragraph's line pitch and alignment."""
    flow = e.get("flow") or {}
    fonts, colors = [], []

    def font_index(name):
        name = name or "Helvetica"
        if name not in fonts:
            fonts.append(name)
        return fonts.index(name)

    def color_index(color):
        rgb = _rgb_parts(color)
        if rgb not in colors:
            colors.append(rgb)
        return colors.index(rgb) + 1

    marker = flow.get("marker") or ""
    listtext = ("{\\listtext\t" + marker + "}") if marker else ""
    groups = []
    for i, run in enumerate(runs):
        text = run.get("text") or ""
        if i == 0 and marker:
            text = marker + text
        attrs = "\\f%d\\fs%d\\cf%d" % (
            font_index(run.get("font")),
            max(1, round(float(run.get("size") or 18.0) * 2)),
            color_index(run.get("color")))
        attrs += "\\b" if run.get("bold") else "\\b0"
        attrs += "\\i" if run.get("italic") else "\\i0"
        attrs += "\\ul" if run.get("underline") else "\\ulnone"
        attrs += "\\strike" if run.get("strike") else "\\strike0"
        groups.append("{" + attrs + " " + _rtf_text(text) + "}")
    align = {"center": "\\qc", "right": "\\qr"}.get(
        runs[0].get("align"), "\\ql")
    pitch = float(flow.get("pitch") or 0)
    sl = ("\\sl-%d" % max(1, int(round(pitch * 20)))) if pitch else ""
    font_table = "".join("{\\f%d %s;}" % (i, name)
                         for i, name in enumerate(fonts or ["Helvetica"]))
    color_table = "{\\colortbl;" + "".join(
        "\\red%d\\green%d\\blue%d;" % rgb
        for rgb in (colors or [(0, 0, 0)])) + "}"
    return ("{\\rtf1\\ansi\\ansicpg1252\\cocoartf2908"
            "{\\fonttbl" + font_table + "}" + color_table
            + "\\pard" + sl + align + " " + listtext
            + "".join(groups) + "\\par}")


def _flow_body(oid, e):
    """A kind-12 flowing paragraph: the RTF in f3, its index in f13
    and its indent in f27, with no geometry."""
    runs = e.get("runs") or []
    flow = e.get("flow")
    if not runs or not isinstance(flow, dict):
        return None
    rtf = _flow_rtf(e, runs)
    if not rtf:
        return None
    try:
        data = rtf.encode("cp1252", "replace")
    except UnicodeEncodeError:
        return None
    index = int(flow.get("index") or 0)
    indent = int(flow.get("indent") or 0)
    return (wire.field_bytes(1, oid)
            + wire.field_bytes(2, b"")
            + wire.field_bytes(3, data)
            + wire.field_bytes(13, wire.field_bytes(
                1, wire.field_varint(1, index)))
            + wire.field_varint(25, 1)
            + wire.field_bytes(27, wire.field_varint(1, indent))
            + wire.field_varint(28, 24))


def _marker_number(marker):
    m = re.match(r"^\s*\(?(\d+)[.)]?\s*(?:\t|$)", marker or "")
    return int(m.group(1)) if m else None


def _list_numbering(pages):
    """{ (page, element): [number per run] } for numbered runs, in
    reading order, sharing one counter per list id across boxes."""
    counters = {}
    out = {}
    for pi, page in enumerate(pages):
        texts = [(ei, e) for ei, e in enumerate(page["elements"])
                 if e["type"] == "text"]
        texts.sort(key=lambda pair: (float(pair[1].get("y") or 0),
                                     float(pair[1].get("x") or 0)))
        for ei, e in texts:
            nums = []
            for run in e.get("runs") or []:
                if run.get("list") != "numbered":
                    nums.append(None)
                    continue
                key = run.get("listId")
                if key is None:
                    key = ("box", pi, ei)
                number = _marker_number(run.get("marker"))
                if number is None:
                    number = counters.get(key, 0) + 1
                counters[key] = number
                nums.append(number)
            out[(pi, ei)] = nums
    return out


def _list_definitions(pages):
    """{ ls id: (listtable, listoverridetable) } from every element."""
    found = {}
    for page in pages:
        for e in page["elements"]:
            groups = e.get("rtfLists") or []
            table = next((g for g in groups
                          if "listtable" in g[:60]), None)
            override = next((g for g in groups
                             if "listoverridetable" in g[:60]), None)
            if not override:
                continue
            for m in re.finditer(r"\\listid(\d+)(.*?)\\ls(\d+)",
                                 override, re.S):
                found[int(m.group(3))] = (table, override)
    return found


def _textbox_lists(e, definitions):
    """The list tables this box needs, borrowing a definition when
    the box references a list another box defines."""
    lists = list(e.get("rtfLists") or [])
    defined = set()
    for group in lists:
        for m in re.finditer(r"\\listid(\d+)(.*?)\\ls(\d+)",
                             group, re.S):
            defined.add(int(m.group(3)))
    used = {int(r["listId"]) for r in e.get("runs") or []
            if r.get("listId") is not None}
    for ls in used:
        if ls in defined:
            continue
        table, override = definitions.get(ls, (None, None))
        if table and table not in lists:
            lists.append(table)
        if override and override not in lists:
            lists.append(override)
    return lists


def _textbox_rtf(e, runs, lists, numbers=None):
    """The Cocoa RTF of a text box: font and colour tables, preserved
    list tables, one styled group per run, and each paragraph's
    alignment, list id, level and marker."""
    fonts, colors = [], []

    def font_index(name):
        name = name or "Helvetica"
        if name not in fonts:
            fonts.append(name)
        return fonts.index(name)

    def color_index(color):
        rgb = _rgb_parts(color)
        if rgb not in colors:
            colors.append(rgb)
        return colors.index(rgb) + 1

    parts = []
    at_start = True
    for ridx, run in enumerate(runs):
        text = run.get("text") or ""
        pieces = text.split("\n")
        for idx, piece in enumerate(pieces):
            if at_start and piece:
                para = "\\pard" + {
                    "center": "\\qc", "right": "\\qr",
                    "justify": "\\qj"}.get(run.get("align"), "\\ql")
                list_id = run.get("listId")
                if list_id is not None:
                    para += "\\ls%d\\ilvl%d" % (
                        int(list_id), int(run.get("level") or 0))
                parts.append(para)
                marker = run.get("marker")
                if not marker and run.get("list") == "numbered":
                    num = 1
                    if numbers and ridx < len(numbers) and numbers[ridx]:
                        num = numbers[ridx]
                    marker = "%d.\t" % num
                elif not marker and run.get("list") == "bullet":
                    marker = "\u2022\t"
                if marker:
                    parts.append("{\\listtext\t" + marker + "}")
                    piece = marker + piece
                at_start = False
            content = _rtf_text(piece)
            if idx < len(pieces) - 1:
                content += "\\par "
            if content:
                attrs = "\\f%d\\fs%d\\cf%d" % (
                    font_index(run.get("font")),
                    max(1, round(float(run.get("size") or 18.0) * 2)),
                    color_index(run.get("color")))
                attrs += "\\b" if run.get("bold") else "\\b0"
                attrs += "\\i" if run.get("italic") else "\\i0"
                attrs += "\\ul" if run.get("underline") else "\\ulnone"
                attrs += "\\strike" if run.get("strike") else "\\strike0"
                parts.append("{" + attrs + " " + content + "}")
            if idx < len(pieces) - 1:
                at_start = True
    font_table = "".join("{\\f%d %s;}" % (i, name)
                         for i, name in enumerate(fonts or ["Helvetica"]))
    color_table = "{\\colortbl;" + "".join(
        "\\red%d\\green%d\\blue%d;" % rgb
        for rgb in (colors or [(0, 0, 0)])) + "}"
    return ("{\\rtf1\\ansi\\ansicpg1252\\cocoartf2908"
            "{\\fonttbl" + font_table + "}" + color_table
            + "".join(lists or []) + "".join(parts) + "\\par}")


def _textbox_body(oid, e, numbers=None, definitions=None):
    """A kind-8 text box: placement matrix in f2 and its RTF in f3."""
    runs = e.get("runs") or []
    if not runs:
        return None
    lists = _textbox_lists(e, definitions or {})
    rtf = _textbox_rtf(e, runs, lists, numbers)
    if not rtf:
        return None
    text = "".join(run.get("text") or "" for run in runs)
    size = float(runs[0].get("size") or e.get("fontSize") or 18.0)
    width = float(e.get("width") or 0) or \
        max(60.0, len(text) * size * 0.55)
    height = float(e.get("height") or 0) or \
        max(size, (text.count("\n") + 1) * size * 1.3)
    matrix = (wire.field_bytes(
        1, _point_msg(float(e.get("x") or 0),
                      float(e.get("y") or 0)))
        + wire.field_bytes(2, _point_msg(width, height)))
    try:
        data = rtf.encode("cp1252", "replace")
    except UnicodeEncodeError:
        return None
    return (wire.field_bytes(1, oid)
            + wire.field_bytes(2, matrix)
            + wire.field_bytes(3, data))


def _rich_text_body(oid, e):
    """A kind-21 text object: the runs in an Apple LZ4 frame of the
    same shape a native export writes, with the placement in f20, the
    content size in f32.f2, the defaults in f32.f5 and a zero
    inset."""
    runs = []
    for run in e.get("runs") or []:
        text = run.get("text")
        if text is None:
            continue
        msg = (wire.field_bytes(1, str(text).encode("utf-8"))
               + wire.field_bytes(2, _char_attrs(run)))
        para = _paragraph_attrs(run)
        if para:
            msg += wire.field_bytes(3, para)
        runs.append(wire.field_bytes(1, msg))
    raw = b"".join(runs)
    if not raw:
        return None
    frame = lz4.compress(raw)
    first = (e.get("runs") or [{}])[0]
    size = float(first.get("size") or e.get("fontSize") or 18.0)
    text = "".join(str(r.get("text") or "") for r in e["runs"])
    width = float(e.get("width") or 0) or \
        max(60.0, len(text) * size * 0.55)
    height = float(e.get("height") or 0) or \
        max(size, (text.count("\n") + 1) * size * 1.3)
    content = (wire.field_bytes(1, wire.field_bytes(2, frame))
               + wire.field_bytes(2, _point_msg(width, height))
               + wire.field_bytes(5, wire.field_bytes(
                   1, _char_attrs(first)))
               + wire.field_bytes(10, wire.field_float(1, 0.0)
                                  + wire.field_float(2, 0.0)
                                  + wire.field_float(3, 0.0)
                                  + wire.field_float(4, 0.0)))
    return (wire.field_bytes(1, oid)
            + wire.field_bytes(20, wire.field_bytes(
                1, _point_msg(float(e.get("x") or 0),
                              float(e.get("y") or 0))))
            + wire.field_bytes(32, content))


def _ink_body(oid, points, width, widths=None):
    # the uniform layout stores width * 11/12 (the reader brings it
    # back); the pressure layout stores true canvas units
    # Native strokes use the uniform layout; the newer pressure layout
    # reach used to write is not one the app itself produces. A varied
    # width becomes its mean here and the exact channel stays in the
    # sidecar.
    uniform = (sum(widths) / len(widths)) if widths else width
    blob = tpl.encode_polyline(points, uniform * _WIDTH_TO_UNITS)
    if blob is None:
        return None
    return (wire.field_bytes(1, oid)
            + wire.field_bytes(2, lz4.compress(blob)))


def _element_points(e):
    pts = e.get("points") or []
    if e["type"] in ("line", "arrow") and len(pts) == 2 \
            and pts[0] == [0, 0]:
        return [[e.get("x", 0), e.get("y", 0)],
                [e["x"] + e.get("width", 0),
                 e["y"] + e.get("height", 0)]]
    if e["type"] == "rectangle":
        x, y = e["x"], e["y"]
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x, y], [x + w, y], [x + w, y + h], [x, y + h],
                [x, y]]
    if e["type"] == "diamond":
        x, y = e["x"], e["y"]
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x + w / 2, y], [x + w, y + h / 2],
                [x + w / 2, y + h], [x, y + h / 2], [x + w / 2, y]]
    if e["type"] == "ellipse":
        import math
        x, y = e["x"], e["y"]
        w, h = e.get("width", 0) / 2, e.get("height", 0) / 2
        cx, cy = x + w, y + h
        return [[cx + w * math.cos(2 * math.pi * i / 32),
                 cy + h * math.sin(2 * math.pi * i / 32)]
                for i in range(33)]
    if e["type"] == "text":
        return None
    return [[p[0], p[1]] for p in pts]


def _stroke_records(p, e, pts, width, ws=None):
    """The records of one ink object: its header, its pen body, and
    the fill record that references it when it is filled."""
    oid = _oid(p, e)
    if ws and (max(ws) - min(ws)) > 0.01:
        p.varied_widths += 1
    body = _ink_body(oid, pts, width, ws)
    if body is None:
        return []
    col = _rgba_msg(e.get("strokeColor") or "#111111",
                    (e.get("opacity") or 100) / 100.0)
    shape_kind = (e.get("shape") if e.get("type") == "path"
                  else e.get("type"))
    native = shape_kind in ("rectangle", "ellipse", "diamond",
                            "polygon")
    geometry = _shape_geometry(e, pts) if native else None
    body_extra = (wire.field_bytes(9, geometry + wire.field_float(15, width))
                  if geometry else b"")
    header = _header(p, oid, cls=24)
    seq = p.seq
    clock = p.last_clock
    body = (body + wire.field_bytes(4, col) + body_extra
            + wire.field_bytes(6, b"")
            + wire.field_bytes(7, wire.field_bytes(
                1, wire.field_varint(1, seq)
                + wire.field_varint(2, p.next_clock())))
            + wire.field_bytes(9, b"")
            + wire.field_bytes(15, wire.field_varint(1, 2)
                               + wire.field_varint(2, clock))
            + wire.field_bytes(20, b"")
            + wire.field_varint(21, 24))
    out = [header, wire.field_bytes(7, body)]
    if (native or (e["type"] == "path" and e.get("closed"))) \
            and e.get("backgroundColor") not in (None, "transparent"):
        if geometry is None:
            # A fill needs a closed contour even when its outline was ink.
            contour = pts if pts[0] == pts[-1] else [*pts, pts[0]]
            geometry = _shape_geometry(e, contour)
        outline = archive.shape_outline(geometry)
        x, y, w, h = bounds_of(outline[0] if outline else pts)
        bounds = (wire.field_bytes(1, _point_msg(x, y))
                  + wire.field_bytes(2, _point_msg(w, h)))
        fid = str(uuid.uuid4()).upper()
        fbody = (wire.field_bytes(1, fid)
                 + wire.field_bytes(2, bounds)
                 + wire.field_bytes(4, geometry)
                 + wire.field_bytes(5, oid)
                 + wire.field_bytes(6, b"")
                 + wire.field_bytes(
                     7, _rgba_msg(
                         e["backgroundColor"],
                         (e.get("fillOpacity")
                          if e.get("fillOpacity") is not None
                          else 100) / 100.0))
                 + wire.field_varint(18, _SCHEMA))
        out.append(_header(p, fid))
        out.append(wire.field_bytes(9, fbody))
    return out


def _elbow_of(pts):
    """(elbow, vertical) of an orthogonal four-point route, or None:
    the connector format stores one bend plus its direction."""
    if len(pts) != 4:
        return None
    if abs(pts[1][0] - pts[0][0]) < 1e-6 \
            and abs(pts[2][1] - pts[1][1]) < 1e-6:
        return (pts[2][0], pts[1][1]), 1     # vertical, then across
    if abs(pts[1][1] - pts[0][1]) < 1e-6 \
            and abs(pts[2][0] - pts[1][0]) < 1e-6:
        return (pts[1][0], pts[2][1]), 0     # across, then vertical
    return None


def _connector_records(p, e, pts):
    """The record of an arrow as a native connector: a straight
    connector, an elbow connector for an orthogonal four-point route,
    or the leading segments as ink with the last as a straight
    connector."""
    pts = [[float(x), float(y)] for x, y in pts or []]
    if len(pts) < 2:
        return []
    width = float(e.get("strokeWidth") or 1)
    out = []
    route, bend = pts, _elbow_of(pts)
    elbow, vertical = bend if bend else (None, 0)
    if elbow is None and len(pts) > 2:
        # keep every bend: everything but the last leg is ink
        for a, b in zip(pts[:-2], pts[1:-1]):
            out.extend(_stroke_records(p, e, [a, b], width))
        route = pts[-2:]
    start, end = route[0], route[-1]
    f21 = wire.field_bytes(1, wire.field_bytes(1,
                                               _point_msg(*start)))
    if elbow is not None:
        f21 += wire.field_bytes(2, _point_msg(*elbow))
    f21 += wire.field_bytes(3, wire.field_bytes(1, _point_msg(*end)))
    if elbow is not None:
        f21 += wire.field_varint(4, vertical)
    f21 += wire.field_bytes(5, _point_msg(
        (start[0] + end[0]) / 2, (start[1] + end[1]) / 2))
    col = _rgba_msg(e.get("strokeColor") or "#111111",
                    (e.get("opacity") or 100) / 100.0)
    f32 = (wire.field_float(1, width * _WIDTH_TO_UNITS)
           + wire.field_bytes(3, wire.field_bytes(1, col)))
    body = (wire.field_bytes(21, f21)
            + wire.field_varint(31, 2)
            + wire.field_bytes(32, f32))
    oid = _oid(p, e)
    out.append(_header(p, oid, cls=24))
    out.append(wire.field_bytes(22, body))
    return out


def write_document(doc, path):
    report = Report("goodnotes")
    doc = flow.textualize(doc, report, notes_as="text")
    doc = policy.prune(doc, GoodNotes(), report)
    pages = doc["pages"]
    archive_pages = []
    lost_text = lost_paper = 0
    split_arrows = 0
    lost_image_files = 0
    written_attachments = set()
    rich_written = plain_written = flow_written = box_written = 0
    papers = {}            # paper uuid -> pdf bytes
    page_paper = {}        # page uuid -> (paper uuid, page)
    author = uuid.uuid4().int & ((1 << 63) - 1)
    base_dir = os.path.dirname(os.path.abspath(path))
    for page in pages:
        bg = page.get("background")
        if bg and bg.get("type") == "pdf":
            src = os.path.join(base_dir, bg["file"])
            if os.path.isfile(src):
                with open(src, "rb") as f:
                    data = f.read()
                if data.startswith(b"%PDF"):
                    pu = str(uuid.uuid4()).upper()
                    papers[pu] = data
                    page_paper[id(page)] = (pu, int(bg.get("page", 1)))
                    continue
            lost_paper += 1
        elif bg and bg.get("type") == "image":
            src = os.path.join(base_dir, bg["file"])
            if os.path.isfile(src):
                # an image page rides as a one-page pdf paper
                from .. import pdf_adapter
                one = model.new_document("paper")
                one["pages"][0]["page"] = dict(page["page"])
                one["pages"][0]["background"] = {
                    "type": "image", "file": bg["file"]}
                tmp_pdf = os.path.join(base_dir, ".reach-paper-"
                                       + str(uuid.uuid4()) + ".pdf")
                try:
                    pdf_adapter.write_pdf(one, tmp_pdf)
                    with open(tmp_pdf, "rb") as f:
                        papers[str(uuid.uuid4()).upper()] = f.read()
                    page_paper[id(page)] = (
                        list(papers)[-1], 1)
                finally:
                    if os.path.exists(tmp_pdf):
                        os.unlink(tmp_pdf)
                continue
            lost_paper += 1
    for page in pages:
        if id(page) in page_paper:
            continue
        pu = str(uuid.uuid4()).upper()
        papers[pu] = _blank_paper_pdf(page["page"]["width"],
                                      page["page"]["height"])
        page_paper[id(page)] = (pu, 1)
    numbering = _list_numbering(pages)
    definitions = _list_definitions(pages)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for pi, page in enumerate(pages):
            p = _Page()
            p.author = author
            W, H = page["page"]["width"], page["page"]["height"]
            records = []
            import base64
            for o in page.get("opaque") or []:
                if o.get("vendor") != "goodnotes":
                    continue
                try:
                    records.append(base64.b64decode(o["header"]))
                    records.append(base64.b64decode(o["body"]))
                except (KeyError, ValueError):
                    continue
                # an object the reader could not map may name an
                # attachment; its bytes ride in the entry so the
                # object still has its image after the round trip
                au = o.get("attachment")
                data = o.get("data")
                if au and data and au not in written_attachments:
                    try:
                        z.writestr("attachments/" + au,
                                   base64.b64decode(data))
                        written_attachments.add(au)
                    except (KeyError, ValueError):
                        pass
            # the file lists objects topmost first; the reader
            # reverses to paint order, so write ours reversed
            for ei in reversed(range(len(page["elements"]))):
                e = page["elements"][ei]
                if e.get("type") == "text":
                    oid = _oid(p, e)
                    if isinstance(e.get("flow"), dict):
                        body = _flow_body(oid, e)
                        if body is not None:
                            records.append(_header(p, oid, cls=24))
                            records.append(wire.field_bytes(12, body))
                            flow_written += 1
                            continue
                    if e.get("textBox"):
                        body = _textbox_body(
                            oid, e, numbering.get((pi, ei)),
                            definitions)
                        if body is not None:
                            records.append(_header(p, oid, cls=24))
                            records.append(wire.field_bytes(8, body))
                            box_written += 1
                            continue
                    if e.get("runs"):
                        native = _rich_text_body(oid, e)
                        if native is not None:
                            records.append(_header(p, oid, cls=35))
                            records.append(wire.field_bytes(21, native))
                            rich_written += 1
                            continue
                    plain_written += 1
                    txt = e.get("text") or ""
                    size = float(e.get("fontSize") or 14)
                    color = e.get("strokeColor") or "#111111"
                    c = color.lstrip("#")
                    if len(c) == 3:
                        c = "".join(ch * 2 for ch in c)
                    r_, g_, b_ = (int(c[i:i + 2], 16)
                                  for i in (0, 2, 4))
                    body_rtf = (txt.replace("\\", "\\\\")
                                .replace("{", "\\{")
                                .replace("}", "\\}")
                                .replace("\n", "\\par "))
                    rtf = ("{\\rtf1\\ansi\\ansicpg1252\\deff0"
                           "{\\fonttbl{\\f0\\fnil Helvetica;}}"
                           "{\\colortbl;\\red%d\\green%d\\blue%d;}"
                           "\\f0\\fs%d\\cf1 %s\\par}"
                           % (r_, g_, b_, int(round(size * 2)),
                              body_rtf)).encode("cp1252", "replace")
                    point = lambda x, y: (wire.field_float(1, x)
                                          + wire.field_float(2, y))
                    width = float(e.get("width") or 0) or \
                        max(40.0, len(txt) * size * 0.55)
                    height = float(e.get("height") or 0) or \
                        max(size, (txt.count("\n") + 1) * size * 1.3)
                    matrix = (wire.field_bytes(
                        1, point(float(e.get("x") or 0),
                                 float(e.get("y") or 0)))
                        + wire.field_bytes(2, point(width, height)))
                    body = (wire.field_bytes(1, oid)
                            + wire.field_bytes(2, matrix)
                            + wire.field_bytes(3, rtf))
                    records.append(_header(p, oid, cls=35))
                    records.append(wire.field_bytes(8, body))
                    continue
                if e.get("type") == "image":
                    src = os.path.join(base_dir, e.get("file") or "")
                    if not os.path.isfile(src):
                        lost_image_files += 1
                    if os.path.isfile(src):
                        with open(src, "rb") as f:
                            blob = f.read()
                        au = str(uuid.uuid4()).upper()
                        z.writestr("attachments/" + au, blob)
                        oid = _oid(p, e)
                        header = (_header(p, oid)
                                  + wire.field_bytes(4, au))
                        point = lambda x, y: (
                            wire.field_float(1, x)
                            + wire.field_float(2, y))
                        matrix = (wire.field_bytes(
                            1, point(float(e.get("x") or 0),
                                     float(e.get("y") or 0)))
                            + wire.field_bytes(
                                2, point(float(e.get("width") or 1),
                                         float(e.get("height") or 1))))
                        body = (wire.field_bytes(1, oid)
                                + wire.field_bytes(2, matrix))
                        records.append(header)
                        records.append(wire.field_bytes(1, body))
                    continue
                if e.get("type") == "arrow":
                    pts = _element_points(e)
                    if pts:
                        if len(pts) > 2 and _elbow_of(pts) is None:
                            split_arrows += 1
                        records.extend(_connector_records(p, e, pts))
                    continue
                pts = _element_points(e)
                if not pts:
                    continue
                if len(pts) == 1:
                    pts = [pts[0], [pts[0][0] + 0.01,
                                    pts[0][1] + 0.01]]
                width = float(e.get("strokeWidth") or 1)
                ws = None
                if isinstance(e.get("widths"), list):
                    ws = [max(0.05, float(w)) for w in e["widths"]]
                    if len(ws) != len(pts):
                        ws = None
                records.extend(_stroke_records(p, e, pts, width, ws))
            data = b"".join(
                wire.varint(len(r)) + r for r in records)
            z.writestr("notes/" + p.uuid, data)
            archive_pages.append((p, W, H, page))
        for pu, data in papers.items():
            z.writestr("attachments/" + pu, data)

        # the page list, in order
        for index_name, prefix, ids in (
                ("notes", "notes/", [p.uuid for p, _, _, _ in archive_pages]),
                ("attachments", "attachments/", [
                    name[len("attachments/"):] for name in z.namelist()
                    if name.startswith("attachments/")])):
            entries = [wire.field_bytes(1, uid)
                       + wire.field_bytes(2, prefix + uid) for uid in ids]
            z.writestr("index.%s.pb" % index_name, b"".join(
                wire.varint(len(r)) + r for r in entries))
        # A page search member is a protobuf index, not the 5-byte
        # record an attachment uses. It carries the page id and the
        # content id that links the page to its notes bundle.
        content_ids = {p.uuid: uuid.uuid4().int & ((1 << 63) - 1)
                       for p, _, _, _ in archive_pages}
        search_records = []
        for p, _, _, _ in archive_pages:
            search_doc = (wire.field_bytes(5, p.event_id)
                          + wire.field_varint(12, content_ids[p.uuid])
                          + wire.field_bytes(13, "auto")
                          + wire.field_float(14, 5.0)
                          + wire.field_varint(15, 26)
                          + wire.field_varint(16, 1))
            z.writestr("search/" + p.uuid, search_doc)
            search_records.append(
                wire.field_bytes(1, p.uuid)
                + wire.field_bytes(2, "search/" + p.uuid))
        z.writestr("index.search.pb", b"".join(
            wire.varint(len(r)) + r for r in search_records))
        z.writestr("thumbnail.jpg", _THUMBNAIL)

        def stamp(clock):
            return (wire.field_varint(1, 1)
                    + wire.field_varint(2, clock))

        def versioned(value, clock):
            return (wire.field_bytes(1, value)
                    + wire.field_bytes(2, stamp(clock)))

        def floats4(values):
            return b"".join(wire.field_float(i, v)
                            for i, v in enumerate(values, 1))

        def page_view(clock):
            a = floats4((0.8660254, 0.8660254, 0.8660254, 1.0))
            b = floats4((1.0, 1.0, 1.0, 1.0))
            return (wire.field_bytes(1, wire.field_bytes(
                        2, wire.field_bytes(1, a)
                        + wire.field_bytes(2, b)))
                    + wire.field_bytes(2, stamp(clock)))

        # GoodNotes gets the notebook identity from the first f30 event.
        # document.info.pb is empty even in native exports.
        schema = _SCHEMA
        doc_id = str(uuid.uuid4()).upper()
        title = doc.get("title") or os.path.splitext(os.path.basename(path))[0]
        created = int(time.time() * 1000)
        identity = wire.field_bytes(1, doc_id)
        events = []

        def next_clock():
            return (created + len(events)) & 0x7FFFFFFF

        def add_event(kind, entity_id, body, author_field, tick_field,
                      schema_field):
            tick = created + len(events)
            body += (wire.field_double(10, tick)
                     + wire.field_bytes(11, str(uuid.uuid4()).upper())
                     + wire.field_varint(author_field, author)
                     + wire.field_varint(tick_field, tick)
                     + wire.field_varint(schema_field, schema))
            events.append(wire.field_bytes(1, entity_id)
                          + wire.field_bytes(kind, body))

        notebook = (identity
                    + wire.field_bytes(2, versioned(title, next_clock()))
                    + wire.field_bytes(6, versioned("P", next_clock()))
                    + wire.field_bytes(9, "auto")
                    + wire.field_bytes(17, b"")
                    + wire.field_bytes(18, b"")
                    + wire.field_bytes(
                        19, wire.field_bytes(2, stamp(next_clock()))))
        add_event(30, doc_id, notebook, 13, 14, 20)
        for member in z.infolist():
            if not member.filename.startswith("attachments/"):
                continue
            uid = member.filename.split("/", 1)[1]
            attachment = (wire.field_bytes(1, uid)
                          + wire.field_bytes(2, uid)
                          + wire.field_varint(5, member.file_size)
                          + wire.field_bytes(6, doc_id)
                          + wire.field_bytes(12, wire.field_varint(1, 1)
                                             + wire.field_varint(2, 1)))
            add_event(6, uid, attachment, 14, 15, 16)
            if uid in papers:
                # The paper registration a native export writes: it ties
                # the paper attachment to the document and a template id.
                paper_event = (wire.field_bytes(1, uid)
                               + wire.field_bytes(2, doc_id)
                               + wire.field_varint(14, 1)
                               + wire.field_bytes(
                                   16, str(uuid.uuid4()).upper()))
                add_event(103, uid, paper_event, 18, 19, 20)
        for pos, (p, W, H, page_ref) in enumerate(archive_pages, 1):
            inner = (identity + wire.field_bytes(2, p.event_id)
                     + wire.field_bytes(3, versioned(
                         p.layer, next_clock()))
                     + wire.field_bytes(4, versioned(
                         _page_position(pos), next_clock()))
                     + wire.field_bytes(17, page_view(next_clock())))
            layer = (identity + wire.field_bytes(2, p.layer)
                     + wire.field_double(7, 29.333333333333332)
                     + wire.field_bytes(8, _point_msg(W, H))
                     + wire.field_bytes(9, _WHITE_TEMPLATE))
            paper = page_paper.get(id(page_ref))
            if paper:
                layer += wire.field_bytes(4, paper[0])
                layer += wire.field_varint(5, paper[1])
                layer += wire.field_varint(6, 1)
            layer += wire.field_bytes(
                12, wire.field_double(1, 29.333333333333332)
                + wire.field_bytes(2, stamp(next_clock())))
            layer += wire.field_bytes(
                13, wire.field_varint(1, 1)
                + wire.field_bytes(2, stamp(next_clock())))
            layer += wire.field_bytes(
                17, wire.field_varint(1, 1)
                + wire.field_bytes(2, stamp(next_clock())))
            layer += wire.field_bytes(
                19, wire.field_bytes(2, stamp(next_clock())))
            # The text-area frame: the page's writable/visible content
            # rect. A native layer always carries it and the app copies
            # it into the template's text_areas. Without it the template
            # has an empty area and the imported ink is clipped away.
            margin_x, margin_y = 44.0, 58.666668
            area = (wire.field_bytes(
                        1, wire.field_bytes(1, _point_msg(margin_x,
                                                         margin_y))
                        + wire.field_bytes(2, _point_msg(
                            max(1.0, W - 2 * margin_x),
                            max(1.0, H - 2 * margin_y))))
                    + wire.field_float(2, 28.416668)
                    + wire.field_float(3, 0.9166667)
                    + wire.field_varint(5, 1))
            layer += wire.field_bytes(18, area)
            add_event(2, p.layer, layer, 15, 16, 21)
            add_event(54, p.event_id, inner, 13, 14, 15)
            # Native exports identify the page member separately from its
            # creation event, including which document owns the content.
            content = wire.field_bytes(1, p.uuid) + wire.field_bytes(16, doc_id)
            add_event(102, p.uuid, content, 13, 14, 15)
            # Native pages also announce their content bundle and then
            # activate it. Without these two events the renderer builds
            # an empty object graph for the page.
            content_id = content_ids[p.uuid]
            bundle = (wire.field_varint(1, 1)
                      + wire.field_bytes(2, doc_id)
                      + wire.field_bytes(4, p.uuid)
                      + wire.field_varint(5, content_id)
                      + wire.field_bytes(6, "auto"))
            add_event(105, p.uuid, bundle, 13, 14, 15)
            active = (identity + wire.field_bytes(2, p.uuid)
                      + wire.field_varint(12, content_id)
                      + wire.field_bytes(13, "auto")
                      + wire.field_varint(14, 1)
                      + wire.field_bytes(15, str(uuid.uuid4()).upper()))
            add_event(104, p.uuid, active, 17, 18, 19)
        z.writestr("index.events.pb", b"".join(
            wire.varint(len(r)) + r for r in events))
        z.writestr("schema.pb", wire.field_varint(1, schema))
        z.writestr("document.info.pb", b"")
    # Native archives put document.info.pb first, then the indexes, the
    # search and notes members, the event log, thumbnail, attachments
    # index and members, and schema.pb last.
    with zipfile.ZipFile(buf) as src:
        members = [(name, src.read(name)) for name in src.namelist()]
    members.sort(key=lambda item: (_member_rank(item[0]), item[0]))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in members:
            out.writestr(name, data)
    foreign = sum(1 for p in pages for o in p.get("opaque") or []
                  if o.get("vendor") != "goodnotes")
    if foreign:
        report.lost("opaque objects", "%d object(s) from another "
                    "vendor have no mapping here" % foreign)
    opaque = sum(1 for p in pages for o in p.get("opaque") or []
                 if o.get("vendor") == "goodnotes")
    if opaque:
        report.exact("opaque objects", "%d goodnotes object(s) "
                     "re-emitted verbatim" % opaque)
    if lost_text:
        report.lost("text", "%d unmapped text object(s) remain in "
                    "the opaque bucket" % lost_text)
    if lost_image_files:
        report.lost("images", "%d image file(s) were not beside the "
                    "document" % lost_image_files)
    if rich_written or box_written:
        report.exact("text style", "%d text object(s) written as "
                     "native styled text (%d run objects, %d text "
                     "boxes) with bold, italic, underline, strike, "
                     "per-run colour, size, font, list and alignment"
                     % (rich_written + box_written, rich_written,
                        box_written))
    if plain_written:
        report.approx("text", "%d text element(s) written as Cocoa "
                      "RTF text boxes" % plain_written)
    if flow_written:
        report.exact("flow text", "%d flowing paragraph(s) written "
                     "as native kind-12 paragraphs" % flow_written)
    if lost_paper:
        report.lost("paper", "%d page background(s) were not found "
                    "beside the document" % lost_paper)
    if papers:
        report.approx("paper", "%d paper PDF(s) embedded as page "
                      "paper (an image page rides as a one-page pdf)"
                      % len(papers))
    report.exact("images", "embedded as attachments with their "
                 "placement")
    varied = sum(getattr(p, "varied_widths", 0)
                 for p, _, _, _ in archive_pages)
    if varied:
        report.approx("widths", "%d stroke(s) with per-point widths are "
                      "drawn at their mean; the exact widths ride in the "
                      "sidecar" % varied)
    report.exact("strokes", "written as uniform-width paths")
    diamonds = sum(1 for p in pages for e in p["elements"]
                   if e.get("type") == "diamond"
                   or e.get("shape") == "diamond")
    if diamonds:
        report.approx("shapes", "rectangles and ellipses as f9 "
                      "geometry; %d diamond(s) as polygon corner "
                      "points (the format has no diamond field)"
                      % diamonds)
    else:
        report.exact("shapes", "rectangles and ellipses as f9 "
                     "geometry, polygons as corner points")
    report.approx("dots", "a one-point stroke is written as a "
                  "hundredth-of-a-point segment")
    if split_arrows:
        report.approx("arrows", "straight and elbow arrows as native "
                      "connectors; %d polyline arrow(s) keep their "
                      "leading legs as ink and their last as a "
                      "connector" % split_arrows)
    else:
        report.exact("arrows", "arrows as native connectors (straight "
                     "or elbow) with the app's own head")
    report.approx("lines", "a plain line is written as its stroke; a "
                  "connector always carries the app's arrowhead")
    report.exact("document", "index and event log written")
    return report


class GoodNotes(Adapter):
    name = "goodnotes"
    extensions = (".goodnotes",)
    capabilities = ("read", "write")
    draws = INK
    blocks = False
    page_meta = ()
    backgrounds = ("pdf", "image")
    keeps_opaque = True

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04")

    def read(self, path):
        return read_document(path)

    def write(self, doc, path):
        return write_document(model.validate(doc), path)


register(GoodNotes())
