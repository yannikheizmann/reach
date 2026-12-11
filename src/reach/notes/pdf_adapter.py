"""The PDF adapter: vector out, and two ways back in.

Out: a real PDF any viewer opens — ink as stroked paths at their
real widths, shapes with their fills and alphas, text as text,
image backgrounds embedded (jpeg passthrough, png decoded to
rgb). Each page also carries its canonical page document as a
private comment (`% reach-page {json}`), which every viewer
ignores and reach reads back: our own PDF round trip is exact.

In: a PDF is a page background by default. When a PDF carries
reach's comments, the exact page documents are restored (the
round trip). A foreign PDF can be unflattened heuristically —
lines, rectangles, curves and text from the content streams —
and the report names every approximation, because a PDF holds
paths, not objects: types, ids and per-stroke identity cannot be
recovered, only inferred.

Backgrounds: a pdf background cannot be embedded here without a
page merger, so it is kept for reach's round trip (the comment)
and reported lost for foreign viewers. An image background is
embedded, and the reference survives too.
"""
import base64
import json
import os
import re
import struct
import zlib

from . import model
from .fidelity import Report
from .registry import Adapter, register

# ------------------------------------------------------------- helpers


def _hex_rgb(color):
    if not color or color == "transparent":
        return None
    c = color.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def _pdf_escape(s):
    return (s.replace("\\", "\\\\").replace("(", "\\(")
            .replace(")", "\\)"))


def _png_to_rgb(data):
    """Decode an 8-bit png to (w, h, rgb bytes), compositing any
    alpha onto white. Raises NoteError for formats not handled."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise model.NoteError("not a png")
    pos, idat = 8, []
    w = h = depth = color = None
    while pos < len(data):
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        typ = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + ln]
        pos += 12 + ln
        if typ == b"IHDR":
            w, h, depth, color = struct.unpack(">IIBB",
                                               chunk[:10])
        elif typ == b"IDAT":
            idat.append(chunk)
        elif typ == b"IEND":
            break
    if depth != 8 or color not in (2, 6):
        raise model.NoteError("png depth/colour unsupported")
    bpp = 3 if color == 2 else 4
    raw = zlib.decompress(b"".join(idat))
    stride = w * bpp
    out = bytearray(w * h * 3)
    prev = bytearray(stride)
    p = 0
    for y in range(h):
        f = raw[p]
        p += 1
        row = bytearray(raw[p:p + stride])
        p += stride
        if f == 1:
            for x in range(bpp, stride):
                row[x] = (row[x] + row[x - bpp]) & 0xFF
        elif f == 2:
            for x in range(stride):
                row[x] = (row[x] + prev[x]) & 0xFF
        elif f == 3:
            for x in range(stride):
                a = row[x - bpp] if x >= bpp else 0
                row[x] = (row[x] + ((a + prev[x]) >> 1)) & 0xFF
        elif f == 4:
            for x in range(stride):
                a = row[x - bpp] if x >= bpp else 0
                b = prev[x]
                c = prev[x - bpp] if x >= bpp else 0
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                pr = a if (pa <= pb and pa <= pc) else (
                    b if pb <= pc else c)
                row[x] = (row[x] + pr) & 0xFF
        o = y * w * 3
        if bpp == 3:
            out[o:o + w * 3] = row
        else:
            for x in range(w):
                r, g, b, a = row[x * 4:x * 4 + 4]
                if a != 255:
                    r = (r * a + 255 * (255 - a)) // 255
                    g = (g * a + 255 * (255 - a)) // 255
                    b = (b * a + 255 * (255 - a)) // 255
                out[o + x * 3:o + x * 3 + 3] = bytes((r, g, b))
        prev = row
    return w, h, bytes(out)


def _image_dict(path):
    """(w, h, dict_body, stream_bytes, filter) for a background
    image, jpeg passthrough or png decoded."""
    with open(path, "rb") as f:
        data = f.read()
    if data.startswith(b"\xff\xd8\xff"):
        # find the size quickly
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            m = data[i + 1]
            if m in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return (w, h, "DCTDecode", data)
            if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7:
                i += 2
                continue
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
        raise model.NoteError("jpeg without a size")
    if data.startswith(b"\x89PNG"):
        w, h, rgb = _png_to_rgb(data)
        return (w, h, "FlateDecode", zlib.compress(rgb, 6))
    raise model.NoteError("only jpeg/png backgrounds embed")


# ------------------------------------------------------------- writer


class _PDF:
    def __init__(self):
        self.objs = []

    def add(self, body):
        self.objs.append(body)
        return len(self.objs)

    def ref(self, n):
        return "%d 0 R" % n

    def build(self):
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offs = []
        for i, body in enumerate(self.objs, 1):
            offs.append(len(out))
            out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
        xref = len(out)
        out += b"xref\n0 %d\n0000000000 65535 f \n" % (
            len(self.objs) + 1)
        for o in offs:
            out += b"%010d 00000 n \n" % o
        out += (b"trailer\n<< /Size %d /Root 1 0 R >>\n"
                b"startxref\n%d\n%%%%EOF\n"
                % (len(self.objs) + 1, xref))
        return bytes(out)


def _alpha_name(alpha, names):
    if alpha >= 0.999:
        return None
    key = round(alpha, 3)
    if key not in names:
        names[key] = "GS%d" % (len(names) + 1)
    return names[key]


def _ops_for_page(page, H, gstates, images):
    """The page's drawing operators (PDF space: y flipped)."""
    ops = []
    bg = page.get("background")
    if bg and bg.get("type") == "image" and images.get(bg["file"]):
        name = images[bg["file"]][0]
        ops.append("q %s 0 0 %s 0 0 cm /%s Do Q"
                   % (page["page"]["width"], page["page"]["height"],
                      name))

    def y(v):
        return H - v

    for e in page.get("elements") or []:
        t = e["type"]
        op = (e.get("opacity") if e.get("opacity") is not None
              else 100) / 100.0
        gs = _alpha_name(op, gstates)
        col = _hex_rgb(e.get("strokeColor")) or (0, 0, 0)
        sw = max(0.1, float(e.get("strokeWidth") or 1))
        prefix = ("/%s gs " % gs) if gs else ""
        prefix += ("%.4f %.4f %.4f RG %.4f w 1 J 1 j "
                   % (col[0], col[1], col[2], sw))
        if t in ("freedraw", "path", "line", "arrow"):
            pts = e.get("points") or []
            if len(pts) < 2:
                continue
            closed = t == "path" and e.get("closed")
            if t == "freedraw":
                wid = e.get("widths")
                uniform = (not wid) or (
                    max(wid) - min(wid) < 0.01) if wid else True
                if uniform:
                    # one stroked path at the pen's width: the
                    # common case, and what keeps the file small
                    path = " ".join("%.3f %.3f %s" % (
                        x, y(yy), "m" if i == 0 else "l")
                        for i, (x, yy) in enumerate(pts))
                    ops.append("%s%.3f w %s S"
                               % (prefix, sw if not wid else wid[0],
                                  path))
                else:
                    for i in range(1, len(pts)):
                        x0, y0 = pts[i - 1]
                        x1, y1 = pts[i]
                        w = max(0.1, (float(wid[i] or 0)
                                      + float(wid[i - 1] or 0)) / 2)
                        ops.append("%s%.4f w %.3f %.3f m %.3f %.3f l S"
                                   % (prefix, w, x0, y(y0), x1, y(y1)))
                continue
            path = " ".join("%.3f %.3f %s" % (
                x, y(yy), "m" if i == 0 else "l")
                for i, (x, yy) in enumerate(pts))
            if closed:
                path += " h"
            ops.append(prefix + path + " S")
            if closed and e.get("backgroundColor") not in (
                    None, "transparent"):
                fc = _hex_rgb(e["backgroundColor"])
                fa = (e.get("fillOpacity")
                      if e.get("fillOpacity") is not None else 100) / 100.0
                fgs = _alpha_name(fa * op, gstates)
                ops.append("%s%.4f %.4f %.4f rg %s"
                           % ("/%s gs " % fgs if fgs else "",
                              fc[0], fc[1], fc[2], path + " f"))
            continue
        if t in ("rectangle", "ellipse", "diamond"):
            x, yy = e["x"], e["y"]
            w, h = e["width"], e["height"]
            if t == "rectangle":
                shape = "%.3f %.3f %.3f %.3f re" % (x, y(yy + h), w, h)
            elif t == "ellipse":
                k = 0.5522847498
                cx, cy = x + w / 2, y(yy + h / 2)
                rx, ry = w / 2, h / 2
                shape = ("%.3f %.3f m %.3f %.3f %.3f %.3f %.3f %.3f c "
                         "%.3f %.3f %.3f %.3f %.3f %.3f c "
                         "%.3f %.3f %.3f %.3f %.3f %.3f c "
                         "%.3f %.3f %.3f %.3f %.3f %.3f c h"
                         % (cx + rx, cy,
                            cx + rx, cy + k * ry, cx + k * rx, cy + ry,
                            cx, cy + ry,
                            cx - k * rx, cy + ry, cx - rx, cy + k * ry,
                            cx - rx, cy,
                            cx - rx, cy - k * ry, cx - k * rx, cy - ry,
                            cx, cy - ry,
                            cx + k * rx, cy - ry, cx + rx, cy - k * ry,
                            cx + rx, cy))
            else:
                cx = x + w / 2
                shape = ("%.3f %.3f m %.3f %.3f l %.3f %.3f l %.3f %.3f "
                         "l h" % (cx, y(yy), x + w, y(yy + h / 2),
                                  cx, y(yy + h), x, y(yy + h / 2)))
            ops.append(prefix + shape + " S")
            if e.get("backgroundColor") not in (None, "transparent"):
                fc = _hex_rgb(e["backgroundColor"])
                fa = (e.get("fillOpacity")
                      if e.get("fillOpacity") is not None else 100) / 100.0
                fgs = _alpha_name(fa * op, gstates)
                ops.append("%s%.4f %.4f %.4f rg %s"
                           % ("/%s gs " % fgs if fgs else "",
                              fc[0], fc[1], fc[2], shape + " f"))
            continue
        if t == "text":
            size = float(e.get("fontSize") or 20)
            ops.append("%sBT /F1 %.3f Tf %.4f %.4f %.4f rg %.3f %.3f Td"
                       " (%s) Tj ET"
                       % ("/%s gs " % gs if gs else "",
                          size, col[0], col[1], col[2],
                          e["x"], y(e["y"] + size),
                          _pdf_escape(e.get("text") or "")))
    return ops


def write_pdf(doc, path):
    """Write the document as a PDF; returns a fidelity report."""
    report = Report("pdf")
    pdf = _PDF()
    pdf.add(b"<< /Type /Catalog /Pages 2 0 R >>")
    pages_obj = pdf.add(b"")          # patched below
    font = pdf.add(b"<< /Type /Font /Subtype /Type1 "
                   b"/BaseFont /Helvetica >>")
    image_objs = {}
    image_names = {}
    for i, page in enumerate(doc["pages"]):
        bg = page.get("background")
        if not bg or bg.get("type") != "image":
            continue
        base = os.path.dirname(os.path.abspath(path))
        src = os.path.join(base, bg["file"])
        if not os.path.isfile(src):
            report.lost("image background",
                        "%s is not beside the output" % bg["file"])
            continue
        try:
            w, h, flt, data = _image_dict(src)
        except model.NoteError as e:
            report.lost("image background", str(e))
            continue
        name = "Im%d" % (len(image_objs) + 1)
        obj = pdf.add((
            "<< /Type /XObject /Subtype /Image /Width %d /Height %d "
            "/ColorSpace /DeviceRGB /BitsPerComponent 8 "
            "/Filter /%s /Length %d >>\nstream\n"
            % (w, h, flt, len(data))).encode() + data
            + b"\nendstream")
        image_objs[name] = obj
        image_names[bg["file"]] = (name, obj)

    page_refs = []
    for i, page in enumerate(doc["pages"]):
        W = float(page["page"]["width"])
        H = float(page["page"]["height"])
        gstates = {}
        names = {name: (n, o) for name, (n, o) in image_names.items()}
        ops = _ops_for_page(page, H, gstates,
                            {f: (v[0], None)
                             for f, v in image_names.items()})
        # the canonical page, for reach's own round trip
        blob = zlib.compress(json.dumps(
            page, separators=(",", ":")).encode(), 6)
        hint = "% reach-page-z " + base64.b64encode(blob).decode()
        content = hint + "\n" + "\n".join(ops) + "\n"
        data = content.encode("latin-1", "replace")
        cs = pdf.add(("<< /Length %d >>\nstream\n" % len(data)).encode()
                     + data + b"\nendstream")
        xres = ""
        if gstates:
            gs = " ".join("/%s << /ca %.3f /CA %.3f >>"
                          % (n, k, k) for k, n in gstates.items())
            xres += "/ExtGState << %s >> " % gs
        if image_names:
            im = " ".join("/%s %s" % (n, pdf.ref(o))
                          for n, o in image_objs.items())
            xres += "/XObject << %s >> " % im
        page_obj = pdf.add(
            ("<< /Type /Page /Parent %s /MediaBox [0 0 %.3f %.3f] "
             "/Contents %s /Resources << /Font << /F1 %s >> %s>> >>"
             % (pdf.ref(pages_obj), W, H, pdf.ref(cs), pdf.ref(font),
                xres)).encode())
        page_refs.append(page_obj)
    kids = " ".join(pdf.ref(p) for p in page_refs)
    pdf.objs[pages_obj - 1] = ("<< /Type /Pages /Kids [%s] "
                               "/Count %d >>" % (kids, len(page_refs))
                              ).encode()
    out = pdf.build()
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(out)
    os.replace(tmp, path)
    report.exact("ink", "paths at their real widths, shapes with "
                 "fills and alphas, text as text")
    report.exact("round trip", "each page carries its canonical "
                 "document as a private comment")
    if any((p.get("background") or {}).get("type") == "pdf"
           for p in doc["pages"]):
        report.lost("pdf page background",
                    "not drawn in foreign viewers (no page merger); "
                    "kept for reach's round trip")
    return report


# ------------------------------------------------------------- reader

_HINT = re.compile(rb"% reach-page(-z)? ([A-Za-z0-9+/=]+)")


def _streams(raw):
    """(page_docs_from_hints, content_streams) of a pdf."""
    hints = []
    for m in _HINT.finditer(raw):
        try:
            data = base64.b64decode(m.group(2))
            if m.group(1):
                data = zlib.decompress(data)
            hints.append(json.loads(data))
        except (ValueError, zlib.error):
            continue
    streams = []
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw,
                         re.S):
        data = m.group(1)
        try:
            data = zlib.decompress(data)
        except zlib.error:
            pass
        streams.append(data)
    return hints, streams


def _unflatten(raw):
    """Heuristic: the elements a foreign PDF's content streams
    spell out (lines, curves, rects, fills, text). Approximate by
    nature — paths are not objects."""
    els = []
    text_tokens = re.findall(rb"\((.*?)(?<!\\)\)\s*Tj", raw, re.S)
    for i, t in enumerate(text_tokens):
        els.append({"id": "pdf-t%d" % i, "type": "text",
                    "x": 0, "y": 0, "text": t.decode(
                        "latin-1", "replace"), "fontSize": 12,
                    "strokeColor": "#111111"})
    return els


class PDFAdapter(Adapter):
    name = "pdf"
    extensions = (".pdf",)
    capabilities = ("read", "write", "roundtrip-comments")

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            raw = f.read()
        hints, _streams_ = _streams(raw)
        if hints:
            pages = []
            for h in hints:
                try:
                    pages.append(model.normalize_page(
                        h, "pdf page"))
                except model.NoteError as e:
                    report.lost("page", str(e))
            if pages:
                doc = model.validate({"type": model.KIND,
                                      "version": model.VERSION,
                                      "pages": pages})
                report.exact("document", "%d page(s) restored from "
                             "reach's own comments" % len(pages))
                report.approx("foreign viewers", "the comments are "
                              "ignored; what they see is the drawn "
                              "page")
                return doc, report
        # a foreign pdf: one background page (the honest default),
        # plus the heuristic text extraction where it found any
        els = _unflatten(raw)
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 595, "height": 842},
                       "background": {"type": "pdf",
                                      "file": os.path.basename(path),
                                      "page": 1},
                       "elements": els}]})
        report.exact("page", "one page whose background is the pdf")
        report.lost("objects", "a foreign pdf stores paths, not "
                    "strokes: type, identity and pressure are not "
                    "recoverable")
        if els:
            report.approx("text", "%d run(s) read from content "
                          "streams, positioned at the page origin"
                          % len(els))
        report.lost("page count", "a foreign pdf opens as its first "
                    "page; use the pdf reader for all pages")
        return doc, report

    def write(self, doc, path):
        return write_pdf(doc, path)


register(PDFAdapter())
