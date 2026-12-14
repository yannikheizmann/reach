"""The native adapter: `.reachnotes` itself, exactly.

Reading validates; writing validates; nothing is translated, so
the report is always exact. This is the format the other
adapters aim at.
"""
import json
import os

from . import model
from . import policy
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
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ("image",)
    """A photograph as a one-page note: the image is the page's
    background, the page takes the image's pixel size at 96 dpi.
    The source file stays beside the document (the background
    names it), so nothing is re-encoded."""
    name = "image"
    extensions = (".png", ".jpg", ".jpeg", ".webp")
    capabilities = ("read",)

    @staticmethod
    def detect(head, path):
        return (head.startswith(b"\x89PNG\r\n\x1a\n")
                or head.startswith(b"\xff\xd8\xff")
                or (head[:4] == b"RIFF" and head[8:12] == b"WEBP"))

    def read(self, path):
        report = Report(self.name)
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
        with open(path, "rb") as fh:
            raw = fh.read()
        doc = model.stamp(model.validate(doc), self.name,
                          os.path.basename(path), raw,
                          report.as_list())
        return doc, report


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
