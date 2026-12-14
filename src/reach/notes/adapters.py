"""The native adapter: `.reachnotes` itself, exactly.

Reading validates; writing validates; nothing is translated, so
the report is always exact. This is the format the other
adapters aim at.
"""
import json
import os
import struct
import zlib

from . import model, roundtrip
from . import policy
from ._draw import arrow_head_strokes, outline
from .fidelity import Report
from .registry import Adapter, register


class Native(Adapter):
    name = "reachnotes"
    extensions = (".reachnotes",)
    capabilities = ("read", "write")
    draws = None                      # every element type, verbatim
    blocks = True
    page_meta = ("frontmatter", "tags", "cover", "icon", "ruling")
    backgrounds = ("pdf", "image")
    keeps_opaque = True

    def read(self, path):
        with open(path, encoding="utf-8") as f:
            try:
                doc = json.load(f)
            except ValueError as e:
                raise model.NoteError(
                    "%s is not valid JSON: %s"
                    % (os.path.basename(path), e))
        report = Report(self.name)
        try:
            doc = model.validate(doc)
        except model.NoteError as e:
            raise model.NoteError("%s: %s"
                                  % (os.path.basename(path), e))
        pages = len(doc["pages"])
        els = sum(len(p["elements"]) for p in doc["pages"])
        report.exact("document", "%d page(s), %d element(s)"
                     % (pages, els))
        return doc, report

    def write(self, doc, path):
        doc = model.validate(doc)
        report = Report(self.name)
        doc = policy.prune(doc, self, report)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(doc, f, separators=(",", ":"))
        os.replace(tmp, path)
        report = Report(self.name)
        report.exact("document", "written as JSON")
        return report


register(Native())


class Image(Adapter):
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow")
    blocks = False
    page_meta = ()
    backgrounds = ("image",)
    """A photograph as a one-page note: the image is the page's
    background, the page takes the image's pixel size at 96 dpi.
    Writing rasterizes the visible strokes and shapes into a PNG and
    embeds the full canonical document in a tEXt chunk, so reach
    restores everything the pixels do not show."""
    name = "image"
    extensions = (".png", ".jpg", ".jpeg", ".webp")
    capabilities = ("read", "write")

    @staticmethod
    def detect(head, path):
        return (head.startswith(b"\x89PNG\r\n\x1a\n")
                or head.startswith(b"\xff\xd8\xff")
                or (head[:4] == b"RIFF" and head[8:12] == b"WEBP"))

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as fh:
            raw = fh.read()
        payload = _png_payload(raw)
        if payload and isinstance(payload.get("document"), dict):
            try:
                doc = model.validate(payload["document"])
            except model.NoteError as exc:
                report.approx("round-trip metadata",
                              "the embedded document is invalid: %s"
                              % exc)
            else:
                conv = dict(doc.get("conversion") or {})
                conv["adapter"] = self.name
                conv["source"] = os.path.basename(path)
                doc["conversion"] = conv
                report.exact("round-trip metadata",
                             "full document restored from the PNG "
                             "text chunk")
                return doc, report
        w, h = _pixel_size(path)
        name = os.path.basename(path)
        doc = model.new_document(title=os.path.splitext(name)[0])
        doc["pages"] = [{
            "page": {"width": w, "height": h},
            "background": {"type": "image", "file": name},
            "elements": [],
        }]
        report.exact("page", "one page, the image's own pixels")
        report.approx("page size", "pixels at 96 dpi; the viewer "
                      "scales to the sheet")
        doc = model.stamp(model.validate(doc), self.name,
                          os.path.basename(path), raw,
                          report.as_list())
        return doc, report



    def write(self, doc, path):
        if not path.lower().endswith(".png"):
            raise model.NoteError("the image writer emits PNG; use a "
                                  ".png target")
        report = Report(self.name)
        original = model.validate(doc)
        doc = policy.prune(original, self, report)
        pages = doc["pages"]
        page = pages[0] if pages else model.blank_page()
        width = int(round(float(page["page"]["width"])))
        height = int(round(float(page["page"]["height"])))
        scale = min(1.0, 4000.0 / max(1, width, height))
        w = max(1, int(round(width * scale)))
        h = max(1, int(round(height * scale)))
        pixels = bytearray(b"\xff" * (w * h * 3))
        for e in page["elements"]:
            pts = outline(e)
            if len(pts) < 2:
                continue
            colour = _rgb(e.get("strokeColor"))
            stroke = max(1, int(round(float(
                e.get("strokeWidth") or 1.0) * scale)))
            for a, b in zip(pts, pts[1:]):
                _line(pixels, w, h, a[0] * scale, a[1] * scale,
                      b[0] * scale, b[1] * scale, colour, stroke)
            if e["type"] == "arrow":
                for head in arrow_head_strokes(
                        pts, e.get("strokeWidth")):
                    for a, b in zip(head, head[1:]):
                        _line(pixels, w, h, a[0] * scale,
                              a[1] * scale, b[0] * scale,
                              b[1] * scale, colour, stroke)
        payload = roundtrip.encode({"version": 1,
                                    "document": original})
        raw = _png_bytes(w, h, pixels, payload)
        with open(path, "wb") as f:
            f.write(raw)
        report.payload_embedded = True
        report.exact("image", "%dx%d PNG with the visible strokes "
                     "and shapes" % (w, h))
        report.approx("raster", "the pixels show strokes and shapes; "
                      "text, media and paper are not drawn")
        report.exact("round-trip metadata", "the full document is in "
                     "the PNG text chunk for reach")
        if len(pages) > 1:
            report.lost("pages", "%d page(s) beyond the first: one "
                        "image is one page" % (len(pages) - 1))
        if scale < 1:
            report.approx("scale", "the page is scaled to %d px for "
                          "the raster" % max(w, h))
        return report

def _rgb(value):
    if not (isinstance(value, str) and value.startswith("#")
            and len(value) == 7):
        return (30, 30, 30)
    try:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    except ValueError:
        return (30, 30, 30)


def _line(pixels, w, h, x0, y0, x1, y1, colour, width):
    x0, y0 = int(round(x0)), int(round(y0))
    x1, y1 = int(round(x1)), int(round(y1))
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    r = max(0, width // 2)
    while True:
        _dot(pixels, w, h, x0, y0, r, colour)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy


def _dot(pixels, w, h, x, y, r, colour):
    for yy in range(y - r, y + r + 1):
        if yy < 0 or yy >= h:
            continue
        for xx in range(x - r, x + r + 1):
            if xx < 0 or xx >= w:
                continue
            if (xx - x) ** 2 + (yy - y) ** 2 > r * r + r:
                continue
            i = (yy * w + xx) * 3
            pixels[i:i + 3] = bytes(colour)


def _png_chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def _png_bytes(w, h, pixels, payload=None):
    raw = b"".join(b"\x00" + bytes(pixels[y * w * 3:(y + 1) * w * 3])
                   for y in range(h))
    out = b"\x89PNG\r\n\x1a\n"
    out += _png_chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                           0, 0, 0))
    out += _png_chunk(b"IDAT", zlib.compress(raw, 6))
    if payload:
        out += _png_chunk(b"tEXt", b"reach-roundtrip\x00"
                          + payload.encode("ascii"))
    out += _png_chunk(b"IEND", b"")
    return out


def _png_payload(raw):
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    i = 8
    while i + 8 <= len(raw):
        n = struct.unpack(">I", raw[i:i + 4])[0]
        tag = raw[i + 4:i + 8]
        data = raw[i + 8:i + 8 + n]
        i += 12 + n
        if tag == b"tEXt" and data.startswith(b"reach-roundtrip\x00"):
            return roundtrip.decode(data.split(b"\x00", 1)[1])
        if tag == b"IEND":
            break
    return None
def _pixel_size(path):
    """(width, height) of a png, jpeg or webp, by signature."""
    with open(path, "rb") as f:
        head = f.read(64)
        if head.startswith(b"\x89PNG\r\n\x1a\n"):
            import struct
            return struct.unpack(">II", head[16:24])
        if head.startswith(b"\xff\xd8"):
            f.seek(0)
            data = f.read()
            i = 2
            while i < len(data) - 9:
                if data[i] != 0xFF:
                    i += 1
                    continue
                m = data[i + 1]
                if m in (0xC0, 0xC1, 0xC2, 0xC3):
                    import struct
                    h, w = struct.unpack(">HH", data[i + 5:i + 9])
                    return w, h
                if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7:
                    i += 2
                    continue
                seg = int.from_bytes(data[i + 2:i + 4], "big")
                i += 2 + seg
            raise model.NoteError("jpeg without a size header")
        if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            kind = head[12:16]
            if kind == b"VP8X":
                w = int.from_bytes(head[24:27], "little") + 1
                h = int.from_bytes(head[27:30], "little") + 1
                return w, h
            raise model.NoteError("webp without a VP8X size")
    raise model.NoteError("not an image: %r" % path)


register(Image())
