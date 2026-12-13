"""Saber (`.sba` / `.sbn2`): an open note app and its open format.

A `.sba` is a zip holding `main.sbn2`; a `.sbn2` is one BSON
document: pages (`z`) with a size, strokes (`s`) and Quill rich
text (`q`). A stroke names its tool (`ty`), whether pressure is
stored (`pe`), an ARGB colour (`c`), a base size (`s`) and a binary
point array (x, y and pressure when present).

reach reads pages, strokes with their pressures and translucent
colours, and the Quill text as paragraphs laid out on the page.
Saber's pressure-to-width curve is its own code; strokes are drawn
at their base size with the pressure kept, which the report names.
"""
import os
import struct
import zipfile

from . import model
from .fidelity import Report
from .registry import Adapter, register

TOOLS = {"fountainPen": "fountain-pen", "Pencil": "pencil",
         "Highlighter": "highlighter", "Ballpoint": "ballpoint",
         "Brush": "brush", "Marker": "marker", "Eraser": "eraser"}


def bson_decode(data, pos=0):
    """(document dict, next position) of one BSON document."""
    length = struct.unpack_from("<i", data, pos)[0]
    end = pos + length
    i = pos + 4
    out = {}
    while i < end - 1:
        kind = data[i]
        i += 1
        j = data.index(b"\x00", i)
        name = data[i:j].decode("utf-8", "replace")
        i = j + 1
        if kind == 0x01:
            out[name] = struct.unpack_from("<d", data, i)[0]
            i += 8
        elif kind == 0x02:
            n = struct.unpack_from("<i", data, i)[0]
            # BSON counts the trailing NUL inside the length
            out[name] = data[i + 4:i + 3 + n].decode("utf-8", "replace")
            i += 4 + n
        elif kind == 0x03:
            out[name], i = bson_decode(data, i)
        elif kind == 0x04:
            doc, i = bson_decode(data, i)
            out[name] = [doc[k] for k in sorted(
                doc, key=lambda x: int(x) if x.isdigit() else 0)]
        elif kind == 0x05:
            n = struct.unpack_from("<i", data, i)[0]
            # BSON counts the subtype byte inside the length
            out[name] = data[i + 5:i + 4 + n]
            i += 4 + n
        elif kind == 0x08:
            out[name] = data[i] == 1
            i += 1
        elif kind == 0x0A:
            out[name] = None
        elif kind == 0x10:
            out[name] = struct.unpack_from("<i", data, i)[0]
            i += 4
        elif kind == 0x12:
            out[name] = struct.unpack_from("<q", data, i)[0]
            i += 8
        else:
            raise ValueError("unsupported BSON type 0x%02X" % kind)
    return out, end


class Saber(Adapter):
    name = "saber"
    extensions = (".sbn2", ".sba")
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") and b"main.sbn2" in head

    def read(self, path):
        report = Report(self.name)
        if path.lower().endswith(".sba"):
            with zipfile.ZipFile(path) as z:
                data = z.read("main.sbn2")
        else:
            data = open(path, "rb").read()
        try:
            doc, _ = bson_decode(data)
        except (ValueError, struct.error) as e:
            raise model.NoteError("%s is not a Saber document: %s"
                                  % (os.path.basename(path), e))
        pages, lost_tools = [], []
        pressure_kept = 0
        text_blocks = 0
        for page in doc.get("z") or []:
            width = float(page.get("w") or 1000)
            height = float(page.get("h") or 1400)
            elements = []
            for si, stroke in enumerate(page.get("s") or [], 1):
                if not isinstance(stroke, dict):
                    continue
                tool = str(stroke.get("ty") or "")
                family = TOOLS.get(tool, "pen")
                if family == "eraser":
                    continue
                if tool and tool not in TOOLS:
                    lost_tools.append(tool)
                blob = stroke.get("p") or b""
                pe = bool(stroke.get("pe"))
                step = 12 if pe else 8
                pts, press = [], []
                if not blob or len(blob) % step:
                    continue
                for k in range(0, len(blob), step):
                    x, y = struct.unpack_from("<ff", blob, k)
                    pts.append([round(x, 2), round(y, 2)])
                    if pe:
                        press.append(round(
                            struct.unpack_from("<f", blob, k + 8)[0], 3))
                if len(pts) < 2:
                    continue
                argb = int(stroke.get("c") or 0) & 0xFFFFFFFF
                a = (argb >> 24) & 0xFF
                colour = "#%02x%02x%02x" % ((argb >> 16) & 0xFF,
                                            (argb >> 8) & 0xFF,
                                            argb & 0xFF)
                size = float(stroke.get("s") or 5)
                if family == "highlighter":
                    size = max(size, 12)
                el = {"id": "saber-%d-%d" % (len(pages) + 1, si),
                      "type": "freedraw", "x": 0, "y": 0,
                      "width": 0, "height": 0, "angle": 0,
                      "strokeColor": colour,
                      "backgroundColor": "transparent",
                      "strokeWidth": size, "opacity": 100,
                      "points": pts,
                      "pen": {"kind": family,
                              "highlighter": family == "highlighter"}}
                if pe and len(press) == len(pts):
                    el["pressures"] = press
                    pressure_kept += 1
                if a < 255:
                    el["opacity"] = round(a / 255 * 100)
                elements.append(model.normalize_element(
                    el, "saber page %d stroke %d"
                    % (len(pages) + 1, si)))
            # Quill rich text: the page's typed words, in reading order
            quill = page.get("q")
            inserts = []
            if isinstance(quill, dict):
                for op in quill.get("ops") or []:
                    if isinstance(op.get("insert"), str):
                        inserts.append(op["insert"])
            text = "".join(inserts).strip()
            if text:
                text_blocks += 1
                y = 40.0
                for para in text.split("\n"):
                    if not para.strip():
                        y += 24
                        continue
                    elements.append(model.normalize_element({
                        "id": "saber-text-%d" % len(elements),
                        "type": "text", "x": 40, "y": y,
                        "width": max(200, width - 80), "height": 24,
                        "text": para, "fontSize": 16,
                        "strokeColor": "#1e1e1e",
                        "spans": [{"text": para}]},
                        "saber text"))
                    y += 24
            pages.append({"page": {"width": width, "height": height},
                          "layout": "canvas", "background": None,
                          "elements": elements})
        if not pages:
            raise model.NoteError("the Saber document holds no page")
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": pages}
        strokes = sum(1 for p in pages for e in p["elements"]
                      if e["type"] == "freedraw")
        report.exact("pages", "%d page(s), %d stroke(s) with colours "
                     "and tool families" % (len(pages), strokes))
        if pressure_kept:
            report.exact("pressure", "%d stroke(s) keep per-point "
                         "pressure" % pressure_kept)
        report.approx("width", "strokes draw at their base size; "
                      "Saber's pressure-to-width curve is its own")
        if text_blocks:
            report.approx("text layout", "%d page(s) of Quill text "
                          "placed at the margin in reading order"
                          % text_blocks)
        if lost_tools:
            report.lost("tools", "tool names with no family: %s"
                        % ", ".join(sorted(set(lost_tools))))
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


register(Saber())
