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
from . import flow, policy
from .policy import INK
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
    """Decode a non-interlaced png to (w, h, rgb bytes), compositing
    any alpha onto white. Handles grey, truecolour, palette (with
    tRNS), grey+alpha and RGBA at 8 or 16 bits per sample. Raises
    NoteError for what it cannot draw honestly."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise model.NoteError("not a png")
    pos, idat, palette, trns = 8, [], b"", b""
    w = h = depth = color = interlace = None
    while pos < len(data):
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        typ = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + ln]
        pos += 12 + ln
        if typ == b"IHDR":
            (w, h, depth, color, _comp, _filt,
             interlace) = struct.unpack(">IIBBBBB", chunk[:13])
        elif typ == b"PLTE":
            palette = chunk
        elif typ == b"tRNS":
            trns = chunk
        elif typ == b"IDAT":
            idat.append(chunk)
        elif typ == b"IEND":
            break
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(color)
    if (channels is None or depth not in (8, 16)
            or interlace not in (0, None) or (color == 3 and depth != 8)):
        raise model.NoteError("png depth/colour unsupported")
    sb = 2 if depth == 16 else 1
    bpp = channels * sb
    raw = zlib.decompress(b"".join(idat))
    stride = w * bpp
    out = bytearray(w * h * 3)
    prev = bytearray(stride)
    p = 0

    def sample(row, i):
        # 16-bit samples are big-endian; the high byte is the value
        return row[i] if sb == 1 else row[i]

    def blend(r, g, b, a):
        if a != 255:
            r = (r * a + 255 * (255 - a)) // 255
            g = (g * a + 255 * (255 - a)) // 255
            b = (b * a + 255 * (255 - a)) // 255
        return r, g, b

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
        for x in range(w):
            base = x * bpp
            if color == 3:
                idx = row[base]
                r, g, b = palette[idx * 3:idx * 3 + 3]
                a = trns[idx] if idx < len(trns) else 255
            elif color == 0:
                r = g = b = sample(row, base)
                a = 255
            elif color == 4:
                r = g = b = sample(row, base)
                a = sample(row, base + sb)
            elif color == 2:
                r = sample(row, base)
                g = sample(row, base + sb)
                b = sample(row, base + 2 * sb)
                a = 255
            else:
                r = sample(row, base)
                g = sample(row, base + sb)
                b = sample(row, base + 2 * sb)
                a = sample(row, base + 3 * sb)
            out[o + x * 3:o + x * 3 + 3] = bytes(blend(r, g, b, a))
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


def _ops_for_page(page, H, gstates, images, elem_images=None):
    """The page's drawing operators (PDF space: y flipped)."""
    ops = []
    bg = page.get("background")
    if bg and bg.get("type") == "image" and images.get(bg["file"]):
        name = images[bg["file"]][0]
        ops.append("%s 0 0 %s 0 0 cm /%s Do"
                   % (page["page"]["width"], page["page"]["height"],
                      name))

    def y(v):
        return H - v

    elem_images = elem_images or {}
    for e in page.get("elements") or []:
        t = e["type"]
        if t == "path" and e.get("shape") in ("rectangle", "ellipse",
                                              "diamond"):
            from ._draw import bounds_of
            bx, by, bw, bh = bounds_of(e.get("points"))
            e = dict(e, type=e["shape"], x=bx, y=by, width=bw,
                     height=bh)
            t = e["type"]
        if t == "image":
            name = elem_images.get(e["id"])
            if not name:
                continue
            op = (e.get("opacity")
                  if e.get("opacity") is not None else 100) / 100.0
            gs = _alpha_name(op, gstates)
            ix = float(e.get("x") or 0)
            iy = float(e.get("y") or 0)
            iw = float(e.get("width") or 1)
            ih = float(e.get("height") or 1)
            ops.append("%s%.3f %.3f %.3f %.3f %.3f %.3f cm /%s Do"
                       % ("/%s gs " % gs if gs else "", iw, 0, 0, ih,
                          ix, H - iy - ih, name))
            continue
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
            if not pts:
                continue
            if len(pts) == 1:
                pts = [pts[0], [pts[0][0] + 0.01,
                                pts[0][1] + 0.01]]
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
    # A drawing's alpha and image transform must not affect later items.
    return ["q " + op + " Q" for op in ops]


def _background_elements(paper, page_no, save_dir, prefix):
    """(elements, extracted images) of a paper pdf's page, or
    ([], 0) when it cannot be read."""
    with open(paper, "rb") as f:
        raw = f.read()
    pages, objs = _page_tree(raw)
    if not pages:
        return [], 0
    idx = min(max(1, int(page_no or 1)), len(pages)) - 1
    _n, body = pages[idx]
    H = _page_parts(body, objs)[1]
    cfield = re.search(rb"/Contents\s*(\[(.*?)\]|(\d+)\s+0\s+R)",
                       body, re.S)
    refs = []
    if cfield:
        if cfield.group(2) is not None:
            refs = _refs(cfield.group(2))
        elif cfield.group(3):
            refs = [int(cfield.group(3))]
    content = b"\n".join(_stream_of(objs, r) for r in refs)
    imgs = _page_images(raw, body, objs)
    counter = [0]

    def saver(name, data, mime):
        ext = ".jpg" if "jpeg" in mime else ".png"
        counter[0] += 1
        fname = "%s-img%d%s" % (prefix, counter[0], ext)
        with open(os.path.join(save_dir, fname), "wb") as f:
            f.write(data)
        return fname
    els, _lost = _unflatten(content, H, imgs, saver)
    return els, counter[0]


def write_pdf(doc, path):
    """Write the document as a PDF; returns a fidelity report."""
    report = Report("pdf")
    doc = flow.textualize(doc, report, notes_as="text")
    doc = policy.prune(doc, PDFAdapter(), report)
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
        # a pdf-page background is redrawn as vector elements, so
        # foreign viewers see the paper too (the page's canonical
        # document still rides in the comment)
        draw_page = page
        bg = page.get("background") or {}
        if bg.get("type") == "pdf" and bg.get("file"):
            paper = os.path.join(os.path.dirname(
                os.path.abspath(path)), bg["file"])
            if not os.path.isfile(paper):
                report.lost("pdf background", "the paper file %r is "
                            "not beside the output" % bg["file"])
            if os.path.isfile(paper):
                bg_els, bg_imgs = _background_elements(
                    paper, bg.get("page", 1),
                    os.path.dirname(os.path.abspath(path)),
                    "paper-p%d" % (i + 1))
                if bg_els:
                    # the paper's own size may differ from the page
                    draw_page = {"page": page["page"],
                                 "background": None,
                                 "elements": bg_els
                                 + list(page.get("elements") or [])}
                    report.approx("pdf background", "the paper page "
                                  "is redrawn as vector elements (%d)"
                                  % len(bg_els))
                else:
                    report.lost("pdf background", "the paper page "
                                "holds no drawable content")
        # per-element images embed like backgrounds
        elem_images = {}
        for e in draw_page.get("elements") or []:
            if e.get("type") != "image" or not e.get("file"):
                continue
            src = os.path.join(os.path.dirname(os.path.abspath(path)),
                               e["file"])
            if not os.path.isfile(src):
                report.lost("image", "%s not beside the output"
                            % e["file"])
                continue
            try:
                iw, ih, flt, data = _image_dict(src)
            except model.NoteError as ex:
                report.lost("image", str(ex))
                continue
            name = "Ei%d" % (len(elem_images) + 1)
            obj = pdf.add((
                "<< /Type /XObject /Subtype /Image /Width %d "
                "/Height %d /ColorSpace /DeviceRGB /BitsPerComponent 8 "
                "/Filter /%s /Length %d >>\nstream\n"
                % (iw, ih, flt, len(data))).encode() + data
                + b"\nendstream")
            image_objs[name] = obj
            elem_images[e["id"]] = name
        ops = _ops_for_page(draw_page, H, gstates,
                            {f: (v[0], None)
                             for f, v in image_names.items()},
                            elem_images)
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
        if image_names or elem_images:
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
    styled_text = sum(1 for p in doc["pages"] for e in p["elements"]
                      if e["type"] == "text" and e.get("runs"))
    if styled_text:
        report.approx("text style", "%d text element(s) with bold, "
                      "italic or per-run colour and size are written "
                      "in one style" % styled_text)
    report.approx("dots", "a one-point stroke is drawn as a "
                  "hundredth-of-a-point segment")
    report.exact("round trip", "each page carries its canonical "
                 "document as a private comment")
    opaque = sum(1 for p in doc["pages"]
                 for o in p.get("opaque") or [])
    if opaque:
        report.lost("opaque objects", "%d vendor object(s) have no "
                    "mapping in PDF" % opaque)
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


def _tokens(data):
    """(kind, value) of a content stream: numbers, names, strings,
    arrays and operators. Enough for the operators reach reads."""
    i, n = 0, len(data)
    while i < n:
        c = data[i:i + 1]
        if c in b" \t\r\n":
            i += 1
            continue
        if c == b"%":
            j = data.find(b"\n", i)
            i = n if j < 0 else j + 1
            continue
        if c == b"(":
            depth, j, out = 1, i + 1, bytearray()
            while j < n and depth:
                ch = data[j:j + 1]
                if ch == b"\\":
                    nxt = data[j + 1:j + 2]
                    if nxt in b"nrtbf":
                        out += {b"n": b"\n", b"r": b"\r",
                                b"t": b"\t", b"b": b"\b",
                                b"f": b"\f"}[nxt]
                        j += 2
                    elif nxt in b"()\\":
                        out += nxt
                        j += 2
                    elif nxt.isdigit():
                        digits = b""
                        k = j + 1
                        while k < n and len(digits) < 3 \
                                and data[k:k + 1] in b"01234567":
                            digits += data[k:k + 1]
                            k += 1
                        out.append(int(digits, 8) & 0xFF)
                        j = k
                    elif nxt in b"\r\n":
                        j += 2
                        if nxt == b"\r" and data[j:j + 1] == b"\n":
                            j += 1
                    else:
                        out += nxt
                        j += 2
                    continue
                if ch == b"(":
                    depth += 1
                elif ch == b")":
                    depth -= 1
                    if not depth:
                        break
                out += ch
                j += 1
            yield ("str", bytes(out))
            i = j + 1
            continue
        if c == b"<":
            if data[i:i + 2] == b"<<":
                i += 2                     # a dictionary opens
                continue
            j = data.find(b">", i + 1)
            if j < 0:
                i = n
                continue
            digits = bytes(ch for ch in data[i + 1:j]
                           if ch in b"0123456789abcdefABCDEF")
            if len(digits) % 2:
                digits += b"0"
            try:
                yield ("str", bytes.fromhex(digits.decode("ascii")))
            except ValueError:
                pass
            i = j + 1
            continue
        if c == b">" and data[i:i + 2] == b">>":
            i += 2
            continue
        if c == b"/":
            j = i + 1
            while j < n and data[j:j + 1] not in b" \t\r\n[]()<>/%":
                j += 1
            yield ("name", data[i + 1:j].decode("latin-1"))
            i = j
            continue
        if c in b"+-.0123456789":
            m = re.match(rb"[-+]?[\d.]+", data[i:])
            if m:
                try:
                    yield ("num", float(m.group(0)))
                except ValueError:
                    pass
                i += len(m.group(0))
                continue
        m = re.match(rb"[A-Za-z*'\"]+", data[i:])
        if m:
            yield ("op", m.group(0).decode("latin-1"))
            i += len(m.group(0))
            continue
        i += 1


def _decode_text(values):
    """The text of a show operator: strings joined, with PDF escapes
    already resolved and UTF-16 (BOM or zero-heavy) and Latin-1
    decoded. A TJ gap of a fifth of an em or more becomes a space,
    so words do not run together."""
    out = []
    for v in values:
        if isinstance(v, (int, float)):
            if v <= -200 and out and not out[-1].endswith((" ", "\n")):
                out.append(" ")
            continue
        if not isinstance(v, bytes):
            continue
        if v[:2] == b"\xfe\xff":
            out.append(v[2:].decode("utf-16-be", "replace"))
        elif v[:2] == b"\xff\xfe":
            out.append(v[2:].decode("utf-16-le", "replace"))
        elif len(v) >= 4 and len(v) % 2 == 0 and \
                sum(1 for i in range(0, len(v), 2) if v[i] == 0) >= \
                len(v) // 4:
            out.append(v.decode("utf-16-be", "replace"))
        else:
            out.append(v.decode("latin-1", "replace"))
    return re.sub(r" {2,}", " ", "".join(out))


def _unflatten(raw, height, images=None, save_image=None):
    """Read the elements a foreign PDF's first content stream spells
    out: paths as strokes or filled shapes, text as text. Approximate
    by nature — a PDF holds paths, not objects with ids, widths or
    pressure. Returned coordinates are page space (top-left)."""
    els, lost_images = [], 0

    def col(v, default):
        return default if v is None else v

    stroke = fill = None
    width = 1.0
    alpha = 1.0
    path = []          # subpaths of the current path
    cur = None
    text_size = 12.0
    text_pos = (0.0, 0.0)
    rect = None
    cm_stack = []
    last_name = None
    stack = []
    pending = []

    def flush_path(stroke_it, fill_it):
        nonlocal path
        if not path:
            return
        for sub in path:
            if len(sub) < 2:
                continue
            pts = [[round(x, 2), round(height - y, 2)]
                   for x, y in sub]
            closed = (abs(pts[0][0] - pts[-1][0]) < 0.02
                      and abs(pts[0][1] - pts[-1][1]) < 0.02)
            el = {"id": "pdf-e%d" % len(els), "type": "freedraw",
                  "x": 0, "y": 0, "width": 0, "height": 0,
                  "angle": 0,
                  "strokeColor": (stroke or "#111111"),
                  "backgroundColor": "transparent",
                  "strokeWidth": max(0.3, width),
                  "opacity": round(alpha * 100, 1),
                  "points": pts}
            if fill_it and fill:
                el["type"] = "path"
                el["closed"] = True
                el["backgroundColor"] = fill
                el["fillOpacity"] = 100
            elif closed and len(pts) >= 4 and _is_rect(pts):
                el["type"] = "rectangle"
                el["x"] = min(p[0] for p in pts)
                el["y"] = min(p[1] for p in pts)
                el["width"] = max(p[0] for p in pts) - el["x"]
                el["height"] = max(p[1] for p in pts) - el["y"]
                el["points"] = None
            if el.get("points") is None:
                el.pop("points", None)
            els.append(el)
        path = []

    def set_color(vals, is_fill):
        nonlocal stroke, fill
        if len(vals) >= 3:
            c = "#%02x%02x%02x" % tuple(
                max(0, min(255, round(v * 255))) for v in vals[-3:])
            if is_fill:
                fill = c
            else:
                stroke = c

    for kind, val in _tokens(raw):
        if kind == "op":
            op = val
            if op == "q":
                stack.append((stroke, fill, width, alpha))
                cm_stack.append(rect)
            elif op == "Q":
                if stack:
                    stroke, fill, width, alpha = stack.pop()
                rect = cm_stack.pop() if cm_stack else None
            elif op in ("RG", "rg"):
                set_color(pending, op == "rg")
                pending = []
            elif op in ("G", "g"):
                set_color(pending, op == "g")
                pending = []
            elif op == "w":
                if pending:
                    width = float(pending[-1])
                pending = []
            elif op in ("m", "l"):
                if len(pending) >= 2:
                    pt = (float(pending[-2]), float(pending[-1]))
                    if op == "m":
                        path.append([pt])
                    elif path:
                        path[-1].append(pt)
                pending = []
            elif op == "c":
                if len(pending) >= 6:
                    x0, y0 = (path[-1][-1] if path else
                              (float(pending[-6]), float(pending[-5])))
                    x1, y1, x2, y2, x3, y3 = [
                        float(v) for v in pending[-6:]]
                    for t in range(1, 9):
                        u = t / 8
                        bx = ((1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * x1
                              + 3 * (1 - u) * u ** 2 * x2 + u ** 3 * x3)
                        by = ((1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * y1
                              + 3 * (1 - u) * u ** 2 * y2 + u ** 3 * y3)
                        if path:
                            path[-1].append((bx, by))
                pending = []
            elif op == "re":
                if len(pending) >= 4:
                    x, y, w, h = [float(v) for v in pending[-4:]]
                    path.append([(x, y), (x + w, y), (x + w, y + h),
                                 (x, y + h), (x, y)])
                pending = []
            elif op == "h":
                if path and len(path[-1]) > 2:
                    path[-1].append(path[-1][0])
                pending = []
            elif op in ("S", "s"):
                flush_path(True, False)
                pending = []
            elif op in ("f", "F", "f*"):
                flush_path(False, True)
                pending = []
            elif op in ("B", "b", "B*", "b*"):
                flush_path(True, True)
                pending = []
            elif op == "n":
                path = []
                pending = []
            elif op == "Tf":
                if pending:
                    text_size = float(pending[-1])
                pending = []
            elif op in ("Td", "TD"):
                if len(pending) >= 2:
                    text_pos = (float(pending[-2]),
                                float(pending[-1]))
                pending = []
            elif op == "Tm":
                if len(pending) >= 6:
                    text_pos = (float(pending[-2]),
                                float(pending[-1]))
                pending = []
            elif op in ("Tj", "TJ", "'", '"'):
                if op in ("'", '"'):
                    # show text on the next line: move first
                    text_pos = (text_pos[0],
                                text_pos[1] - text_size * 1.2)
                txt = _decode_text(pending)
                if txt:
                    els.append({"id": "pdf-t%d" % len(els),
                                "type": "text",
                                "x": round(text_pos[0], 2),
                                "y": round(height - text_pos[1]
                                           - text_size, 2),
                                "width": 0, "height": 0, "angle": 0,
                                "strokeColor": stroke or "#111111",
                                "backgroundColor": "transparent",
                                "strokeWidth": 1,
                                "opacity": round(alpha * 100, 1),
                                "text": txt, "fontSize": text_size})
                pending = []
            elif op == "cm":
                if len(pending) >= 6:
                    a_, b_, c_, d_, e_, f_ = [
                        float(v) for v in pending[-6:]]
                    rect = (e_, f_, abs(a_), abs(d_))
                pending = []
            elif op == "Do":
                if (last_name and images and rect
                        and last_name in images and save_image):
                    data, mime = images[last_name]
                    fname = save_image(last_name, data, mime)
                    if fname:
                        e_, f_, a_, d_ = rect
                        els.append(model.normalize_element({
                            "id": "pdf-i%d" % len(els),
                            "type": "image",
                            "x": round(e_, 2),
                            "y": round(height - f_ - d_, 2),
                            "width": round(a_, 2),
                            "height": round(d_, 2),
                            "angle": 0, "opacity": 100,
                            "file": fname,
                        }, "pdf image"))
                    else:
                        lost_images += 1
                else:
                    lost_images += 1
                last_name = None
                pending = []
            elif op == "gs":
                pending = []
            else:
                pending = []
        elif kind == "num":
            pending.append(val)
        elif kind == "name":
            last_name = val
        elif kind == "str":
            # text strings are shown by Tj/TJ/'/", not on their own
            pending.append(val)
    return els, lost_images


def _objects(raw):
    objs = {}
    for m in re.finditer(rb"(\d+)\s+0\s+obj(.*?)endobj", raw,
                         re.S):
        objs[int(m.group(1))] = m.group(2)
    return objs


def _refs(raw_field):
    return [int(n) for n in re.findall(rb"(\d+)\s+0\s+R",
                                       raw_field or b"")]


def _page_tree(raw, objs=None):
    """Every page object of the document, in order, as full object
    bodies (following /Pages /Kids). Falls back to scanning for
    /Type /Page when the tree cannot be walked."""
    objs = objs or _objects(raw)
    root = next((i for i, b in objs.items()
                 if re.search(rb"/Type\s*/Catalog\b", b)), None)
    pages = []

    def walk(n, depth=0):
        if depth > 12 or n not in objs:
            return
        body = objs[n]
        if re.search(rb"/Type\s*/Pages\b", body):
            kids = re.search(rb"/Kids\s*\[(.*?)\]", body, re.S)
            for k in _refs(kids.group(1) if kids else b""):
                walk(k, depth + 1)
        elif re.search(rb"/Type\s*/Page\b", body):
            pages.append((n, body))
    if root is not None:
        walk(root)
    if not pages:
        pages = [(n, b) for n, b in objs.items()
                 if re.search(rb"/Type\s*/Page\b", b)]
    return pages, objs


def _page_parts(body, objs):
    """(width, height) of a page object."""
    m = re.search(rb"/MediaBox\s*\[\s*(-?[\d.]+)\s+"
                  rb"(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]",
                  body)
    if not m:
        return 595.0, 842.0
    return (float(m.group(3)) - float(m.group(1)),
            float(m.group(4)) - float(m.group(2)))


def _stream_of(objs, n):
    body = objs.get(n) or b""
    m = re.search(rb"stream\r?\n(.*?)\r?\nendstream", body, re.S)
    if not m:
        return b""
    data = m.group(1)
    try:
        return zlib.decompress(data)
    except zlib.error:
        return data


def _page_content(raw):
    """The first page's content stream(s), decoded."""
    objs = {}
    for m in re.finditer(rb"(\d+)\s+0\s+obj(.*?)endobj", raw,
                         re.S):
        objs[int(m.group(1))] = m.group(2)
    page = next((b for b in objs.values()
                 if re.search(rb"/Type\s*/Page\b", b)), None)
    if page is None:
        return b""
    refs = [int(x) for x in re.findall(
        rb"/Contents\s*(\d+)\s+0\s+R", page)]
    out = b""
    for n in refs:
        body = objs.get(n) or b""
        m = re.search(rb"stream\r?\n(.*?)\r?\nendstream", body,
                      re.S)
        if not m:
            continue
        data = m.group(1)
        try:
            data = zlib.decompress(data)
        except zlib.error:
            pass
        out += data + b"\n"
    return out


def _png_from_rgb(w, h, rgb):
    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    rows = b"".join(b"\x00" + rgb[y * w * 3:(y + 1) * w * 3]
                    for y in range(h))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows, 6))
            + chunk(b"IEND", b""))


def _page_images(raw, page=None, objs=None):
    """{name: (bytes, mime)} of a page's image XObjects."""
    if objs is None:
        objs = _objects(raw)
    if page is None:
        page = next((b for b in objs.values()
                     if re.search(rb"/Type\s*/Page\b", b)), b"")
    out = {}
    for name, ref in re.findall(
            rb"/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R",
            (re.search(rb"/XObject\s*<<(.*?)>>", page, re.S)
             or [b"", b""])[1]):
        body = objs.get(int(ref))
        if not body:
            continue
        m = re.search(rb"stream\r?\n(.*?)\r?\nendstream", body,
                      re.S)
        if not m:
            continue
        data = m.group(1)
        if b"/DCTDecode" in body:
            out[name.decode()] = (data, "image/jpeg")
            continue
        if b"/FlateDecode" in body:
            wm = re.search(rb"/Width\s+(\d+)", body)
            hm = re.search(rb"/Height\s+(\d+)", body)
            cs = re.search(rb"/ColorSpace\s*/(\w+)", body)
            if not (wm and hm):
                continue
            w, h = int(wm.group(1)), int(hm.group(1))
            try:
                px = zlib.decompress(data)
            except zlib.error:
                continue
            if cs and cs.group(1) == b"DeviceRGB" and len(px) == w * h * 3:
                out[name.decode()] = (_png_from_rgb(w, h, px),
                                      "image/png")
    return out


def _is_rect(pts):
    if len(pts) not in (5, 4):
        return False
    xs = sorted({round(p[0], 2) for p in pts})
    ys = sorted({round(p[1], 2) for p in pts})
    return len(xs) == 2 and len(ys) == 2


class PDFAdapter(Adapter):
    name = "pdf"
    extensions = (".pdf",)
    capabilities = ("read", "write", "roundtrip-comments")
    draws = INK
    blocks = False
    page_meta = ()
    backgrounds = ("pdf", "image")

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
                doc = model.stamp(doc, self.name,
                                  os.path.basename(path), raw,
                                  report.as_list())
                return doc, report
        # a foreign pdf: every page's content stream unflattened,
        # with the pdf itself as each page's background
        pages_objs, objs = _page_tree(raw)
        if not pages_objs:
            pages_objs = [(None, b"")]
        base = os.path.splitext(os.path.basename(path))[0]
        out_pages = []
        lost_images = 0
        extracted = 0
        element_count = 0
        for pno, (_num, body) in enumerate(pages_objs, 1):
            W, H = _page_parts(body, objs)
            cfield = re.search(
                rb"/Contents\s*(\[(.*?)\]|(\d+)\s+0\s+R)", body,
                re.S)
            refs = []
            if cfield:
                if cfield.group(2) is not None:
                    refs = _refs(cfield.group(2))
                elif cfield.group(3):
                    refs = [int(cfield.group(3))]
            content = b"\n".join(_stream_of(objs, r) for r in refs)
            imgs = _page_images(raw, body, objs)
            counter = [0]

            def save_image(name, data, mime, pno=pno, counter=counter):
                ext = ".jpg" if "jpeg" in mime else ".png"
                counter[0] += 1
                fname = "%s-p%d-img%d%s" % (base, pno, counter[0], ext)
                with open(os.path.join(os.path.dirname(
                        os.path.abspath(path)), fname), "wb") as f:
                    f.write(data)
                return fname
            els, p_lost = _unflatten(content, H, imgs, save_image)
            extracted += counter[0]
            lost_images += p_lost
            element_count += len(els)
            out_pages.append({
                "page": {"width": W, "height": H},
                "background": {"type": "pdf",
                               "file": os.path.basename(path),
                               "page": pno},
                "elements": els,
            })
        report.exact("pages", "%d page(s) read from the page tree"
                     % len(out_pages))
        report.approx("paths", "%d element(s) read from the content "
                      "streams: lines, curves and rectangles as "
                      "strokes or fills" % element_count)
        report.approx("identity", "a pdf holds paths, not objects: "
                      "ids, pressure and object types are inferred")
        report.approx("text", "runs as text, at their recorded "
                      "position and size")
        if extracted:
            report.exact("images", "%d embedded image(s) extracted "
                         "as image elements" % extracted)
        if lost_images:
            report.lost("images", "%d embedded image(s) could not be "
                        "extracted" % lost_images)
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": out_pages})
        doc = model.stamp(doc, self.name, os.path.basename(path), raw,
                          report.as_list())
        return doc, report
        # a foreign pdf: its first content stream unflattened over
        # the pdf as background, so paths and text are editable
        m = re.search(rb"/MediaBox\s*\[\s*(-?[\d.]+)\s+"
                      rb"(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]",
                      raw)
        W, H = 595.0, 842.0
        if m:
            W = float(m.group(3)) - float(m.group(1))
            H = float(m.group(4)) - float(m.group(2))
        content = _page_content(raw)
        imgs = _page_images(raw)
        counter = [0]

        def save_image(name, data, mime):
            ext = ".jpg" if "jpeg" in mime else ".png"
            fname = os.path.splitext(os.path.basename(path))[0] \
                + "-img%d%s" % (counter[0] + 1, ext)
            counter[0] += 1
            with open(os.path.join(os.path.dirname(
                    os.path.abspath(path)), fname), "wb") as f:
                f.write(data)
            return fname
        els, lost_images = _unflatten(content, H, imgs, save_image)
        report.exact("page", "one page whose background is the pdf")
        report.approx("paths", "%d element(s) read from the content "
                      "stream: lines, curves and rectangles as strokes "
                      "or fills" % len(els))
        report.approx("identity", "a pdf holds paths, not objects: "
                      "ids, pressure and object types are inferred")
        report.approx("text", "runs as text, at their recorded "
                      "position and size")
        extracted = counter[0]
        if extracted:
            report.exact("images", "%d embedded image(s) extracted "
                         "as image elements" % extracted)
        if lost_images:
            report.lost("images", "%d embedded image(s) could not be "
                        "extracted" % lost_images)
        report.lost("page count", "a foreign pdf opens as its first "
                    "page; use the pdf reader for all pages")
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": W, "height": H},
                       "background": {"type": "pdf",
                                      "file": os.path.basename(path),
                                      "page": 1},
                       "elements": els}]})
        return doc, report

    def write(self, doc, path):
        return write_pdf(doc, path)


register(PDFAdapter())
