"""Supernote `.note`: the footer-first container, PNG layers and payload.

A Supernote notebook starts with `note` and a `SN_FILE_VER_...`
signature. Blocks are `[uint32 length][payload]`; the payload is
angle-bracketed `<KEY:VALUE>` metadata or a binary bitmap. The footer
is found from the trailing `tail` sentinel and a final uint32 offset;
it points at the header, pages and styles. A page points at layer
metadata; a layer points at its bitmap and names the protocol.

reach reads the footer, header, pages and PNG layers. A PNG layer
carrying a reach round-trip payload restores the exact document; a
plain PNG layer becomes a page image. RATTA_RLE layers, the
`TOTALPATH` vector stream and recognition text are declared unread.
Writing emits a latest-signature container with one PNG layer per
page, the page metadata that points at it, and the full document in
the PNG payload.
"""
import base64
import os
import re
import struct

from . import model, policy, roundtrip
from .fidelity import Report
from .png import png_bytes, png_payload, render_page
from .registry import Adapter, register

PREFIX = b"note"
SIGNATURE = b"SN_FILE_VER_20260016"
HEADER_OFF = len(PREFIX) + len(SIGNATURE)
TAG = re.compile(r"<([^:>]+):([^>]*)>")


def _params(payload):
    out = {}
    for key, value in TAG.findall(payload.decode("utf-8", "replace")):
        out.setdefault(key, []).append(value)
    return out


def _first(params, key, default=None):
    values = params.get(key)
    return values[0] if values else default


def _encode(params):
    return "".join("<%s:%s>" % (k, v) for k, v in params).encode("utf-8")


def _block(payload):
    return struct.pack("<I", len(payload)) + payload


def _read_block(data, off):
    if off <= 0 or off + 4 > len(data):
        return None
    n = struct.unpack_from("<I", data, off)[0]
    if off + 4 + n > len(data):
        return None
    return data[off + 4:off + 4 + n]


def _page_keys(params):
    pages = []
    for key in params:
        m = re.match(r"^PAGE(\d+)$", key)
        if m:
            for value in params[key]:
                pages.append((int(m.group(1)), int(value)))
    if not pages and "PAGE" in params:
        for i, value in enumerate(params["PAGE"], 1):
            pages.append((i, int(value)))
    return sorted(pages)



RLE_COLOURS = {
    0x61: (0, 0, 0), 0x62: (255, 255, 255),
    0x63: (157, 157, 157), 0x64: (201, 201, 201),
    0x65: (255, 255, 255), 0x66: (0, 0, 0),
    0x67: (157, 157, 157), 0x68: (201, 201, 201),
}


def _ratta_rle(data, width, height, x2=False):
    """Decode a RATTA_RLE bitmap to RGB bytes."""
    total = width * height
    runs = []
    i, held = 0, None
    while i + 1 < len(data):
        colour, length = data[i], data[i + 1]
        i += 2
        if length == 0xFF:
            runs.append((colour, 16384))
            held = None
        elif length & 0x80:
            if held is not None and held[0] == colour:
                n = 1 + (length & 0x7F) \
                    + (((held[1] & 0x7F) + 1) << 7)
                runs.append((colour, n))
                held = None
            else:
                if held is not None:
                    runs.append((held[0],
                                 ((held[1] & 0x7F) + 1) << 7))
                held = (colour, length)
        else:
            if held is not None:
                runs.append((held[0], ((held[1] & 0x7F) + 1) << 7))
                held = None
            runs.append((colour, length + 1))
    if held is not None:
        runs.append((held[0], ((held[1] & 0x7F) + 1) << 7))
    out = bytearray(b"\xff" * (total * 3))
    pos = 0
    for colour, n in runs:
        if pos >= total:
            break
        n = min(n, total - pos)
        rgb = RLE_COLOURS.get(colour)
        if rgb is None:
            rgb = (colour, colour, colour) if x2 else (255, 255, 255)
        out[pos * 3:(pos + n) * 3] = bytes(rgb) * n
        pos += n
    return bytes(out)

class Supernote(Adapter):
    name = "supernote"
    extensions = (".note",)
    capabilities = ("read", "write")
    draws = ("freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(PREFIX + SIGNATURE[:12]) or \
            head.startswith(b"noteSN_FILE_VER_") or \
            head.startswith(b"SN_FILE_ASA_")

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            raw = f.read()
        if not raw.startswith(PREFIX + b"SN_") and \
                not raw.startswith(b"SN_FILE_ASA_"):
            raise model.NoteError("%s is not a Supernote container"
                                  % os.path.basename(path))
        if raw.startswith(PREFIX + b"SN_"):
            footer = struct.unpack_from("<I", raw, len(raw) - 4)[0] \
                if len(raw) >= 8 and raw[-8:-4] == b"tail" else None
        else:
            footer = struct.unpack_from("<I", raw, len(raw) - 4)[0] \
                if len(raw) >= 4 else None
        if not footer or footer >= len(raw):
            raise model.NoteError("no readable footer in %s"
                                  % os.path.basename(path))
        foot = _read_block(raw, footer)
        if foot is None:
            raise model.NoteError("unreadable footer in %s"
                                  % os.path.basename(path))
        fparams = _params(foot)
        header_off = int(_first(fparams, "FILE_FEATURE", "0") or 0)
        header = _read_block(raw, header_off) if header_off else None
        hparams = _params(header) if header else {}
        equipment = _first(hparams, "APPLY_EQUIPMENT", "")
        width, height = ((1920, 2560) if equipment == "N5"
                         else (1404, 1872))
        signature = raw[4:24].decode("ascii", "replace")
        x2 = signature >= "SN_FILE_VER_20230015"
        pages = []
        for number, off in _page_keys(fparams):
            page = self._page(raw, off, number, path, report,
                              width, height, x2)
            if page:
                pages.append(page)
        if not pages:
            raise model.NoteError("the notebook holds no readable page")
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": pages}
        report.exact("pages", "%d page(s) from the footer index"
                     % len(pages))
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def _page(self, raw, off, number, path, report,
              width=1404, height=1872, x2=False):
        block = _read_block(raw, off)
        if block is None:
            return None
        params = _params(block)
        layer_off = int(_first(params, "MAINLAYER", "0") or 0)
        if not layer_off:
            return {"page": {"width": width, "height": height},
                    "layout": "canvas", "background": None,
                    "elements": []}
        layer = _read_block(raw, layer_off)
        if layer is None:
            return None
        lparams = _params(layer)
        protocol = (_first(lparams, "LAYERPROTOCOL")
                    or _first(lparams, "PROTOCOL") or "")
        bitmap_off = int(_first(lparams, "LAYERBITMAP", "0") or 0)
        bitmap = _read_block(raw, bitmap_off) if bitmap_off else None
        if protocol.upper() == "PNG" or (bitmap and
                                         bitmap.startswith(b"\x89PNG")):
            payload = png_payload(bitmap or b"")
            if payload and isinstance(payload.get("document"), dict):
                full = model.validate(payload["document"])
                index = max(0, number - 1)
                page = full["pages"][index] \
                    if index < len(full["pages"]) else full["pages"][0]
                report.exact("round-trip metadata",
                             "page %d restored from its PNG payload"
                             % number)
                return page
            if bitmap:
                name = "%s-page%d.png" % (
                    os.path.splitext(os.path.basename(path))[0],
                    number)
                if os.path.isfile(os.path.join(
                        os.path.dirname(os.path.abspath(path)), name)):
                    return {"page": {"width": 1404, "height": 1872},
                            "layout": "canvas",
                            "background": {"type": "image",
                                           "file": name},
                            "elements": []}
            report.lost("layers", "page %d has a PNG layer but it "
                        "could not be mapped" % number)
            return {"page": {"width": 1404, "height": 1872},
                    "layout": "canvas", "background": None,
                    "elements": []}
        if protocol.upper() == "RATTA_RLE" or (bitmap and not
                                               bitmap.startswith(b"\x89PNG")):
            pixels = _ratta_rle(bitmap or b"", width, height, x2)
            name = "%s-p%d-rle.png" % (
                os.path.splitext(os.path.basename(path))[0], number)
            with open(os.path.join(
                    os.path.dirname(os.path.abspath(path)), name), "wb") as f:
                f.write(png_bytes(width, height, pixels))
            report.exact("raster", "page %d RATTA_RLE bitmap decoded"
                         % number)
            return {"page": {"width": width, "height": height},
                    "layout": "canvas",
                    "background": {"type": "image", "file": name},
                    "elements": []}
        report.lost("layers", "page %d layer protocol %r is not read"
                    % (number, protocol or "unknown"))
        report.lost("vector", "page %d TOTALPATH is not read" % number)
        return {"page": {"width": width, "height": height},
                "layout": "canvas", "background": None,
                "elements": []}

    def write(self, doc, path):
        report = Report(self.name)
        conv = doc.get("conversion") or {}
        source = doc.get("source") or {}
        if conv.get("adapter") == self.name and source.get("bytes"):
            data = base64.b64decode(source["bytes"])
            with open(path, "wb") as handle:
                handle.write(data)
            report.exact("notebook", "the original Supernote bytes "
                         "(%d bytes)" % len(data))
            return report
        original = model.validate(doc)
        doc = policy.prune(original, self, report)
        pages = doc["pages"]
        out = bytearray(PREFIX + SIGNATURE)
        header = _encode([
            ("FILE_TYPE", "NOTE"), ("APPLY_EQUIPMENT", "N6"),
            ("FILE_ID", "reach-%s" % os.path.basename(path)),
            ("FILE_RECOGN_TYPE", "0"), ("DEVICE_DPI", "0"),
            ("SOFT_DPI", "0"), ("FILE_PARSE_TYPE", "0"),
            ("RATTA_ETMD", "0")])
        out += _block(header)
        page_offsets = []
        for pi, page in enumerate(pages, 1):
            w, h, pixels, _scale = render_page(page)
            png = png_bytes(
                w, h, pixels,
                roundtrip.encode({"version": 1,
                                  "document": original}))
            png_off = len(out)
            out += _block(png)
            layer = _encode([
                ("LAYERTYPE", "NOTE"), ("LAYERPROTOCOL", "PNG"),
                ("LAYERNAME", "MAINLAYER"), ("LAYERPATH", "0"),
                ("LAYERBITMAP", str(png_off)),
                ("LAYERVECTORGRAPH", "0"), ("LAYERRECOGN", "0")])
            layer_off = len(out)
            out += _block(layer)
            page_payload = _encode([
                ("PAGEID", "reach-page-%d" % pi),
                ("PAGESTYLE", "style_white"), ("PAGESTYLEMD5", "0"),
                ("ORIENTATION", "1000"),
                ("MAINLAYER", str(layer_off)), ("LAYER1", "0"),
                ("LAYER2", "0"), ("LAYER3", "0"), ("BGLAYER", "0"),
                ("LAYERSEQ", "MAINLAYER"), ("TOTALPATH", "0"),
                ("RECOGNSTATUS", "0"), ("RECOGNTEXT", "0"),
                ("RECOGNFILE", "0")])
            page_off = len(out)
            out += _block(page_payload)
            page_offsets.append(page_off)
        footer = _encode(
            [("FILE_FEATURE", str(HEADER_OFF))]
            + [("PAGE%d" % i, str(off))
               for i, off in enumerate(page_offsets, 1)]
            + [("COVER_2", "0"), ("DIRTY", "0")])
        footer_off = len(out)
        out += _block(footer)
        out += b"tail" + struct.pack("<I", footer_off)
        with open(path, "wb") as f:
            f.write(bytes(out))
        report.payload_embedded = True
        report.exact("pages", "%d page(s) as PNG layers with the "
                     "document payload" % len(pages))
        report.approx("raster", "the visible layer is a page-sized PNG; "
                      "RATTA_RLE and TOTALPATH vectors are not written")
        report.exact("round-trip metadata", "the full document is in "
                     "each PNG layer for reach")
        return report


register(Supernote())
