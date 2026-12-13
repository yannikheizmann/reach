"""Notability legacy `.note`: ink from an NSKeyedArchiver archive.

The classic `.note` export is a zip with one folder per document and
a `Session.plist` inside: an Apple binary plist wrapping an
NSKeyedArchiver archive (`GLKeyedArchiver`). The strokes live in a
`HandwritingObject`: `curvespoints` (float32 x, y pairs, all strokes
concatenated), `curvesnumpoints` (int32 points per stroke),
`curveswidth` (float32 per stroke), `curvescolors` (RGBA per stroke)
and `numcurves`. reach reads all of that and lays the ink on one
continuous page sized to its extent (Notability scrolls rather than
paginates), with translucent colours kept as opacity.

Per-point fractional widths exist but their stroke mapping is not
documented; strokes are drawn at their nominal width and the
fractional blob is declared unread, as are text, PDF backgrounds,
images and audio. The modern `.ntb` export (FlatBuffers) is a
different container and stays refused with its route named.
"""
import os
import plistlib
import struct
import zipfile

from . import model
from .fidelity import Report
from .registry import Adapter, register


def _objects(plist):
    """Every dict in the archive's $objects (and the root)."""
    out = []
    for obj in plist.get("$objects") or []:
        if isinstance(obj, dict):
            out.append(obj)
    return out


class Notability(Adapter):
    name = "notability"
    extensions = (".note", ".ntb")
    capabilities = ("read",)
    draws = ()
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        return head.startswith(b"PK\x03\x04") \
            and b"Session.plist" in head

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            head = f.read(16)
        if head.startswith(b"noteSN"):
            raise model.NoteError(
                "%s is a Supernote .note (a different binary format); "
                "reach does not read it yet, and Supernote exports "
                "PDF, which the PDF adapter reads in full"
                % os.path.basename(path))
        try:
            z = zipfile.ZipFile(path)
        except zipfile.BadZipFile as e:
            raise model.NoteError("%s is not a classic Notability "
                                  "archive: %s" % (
                                      os.path.basename(path), e))
        with z:
            names = z.namelist()
            sessions = [n for n in names
                        if n.endswith("Session.plist")]
            if not sessions:
                if any(n.endswith("noteBundle") for n in names):
                    raise model.NoteError(
                        "%s is the modern .ntb export (FlatBuffers); "
                        "reach reads the classic .note archive, or "
                        "export the note as PDF" % os.path.basename(path))
                raise model.NoteError("no Session.plist in %s"
                                      % os.path.basename(path))
            elements = []
            fractional = 0
            for session in sessions:
                try:
                    plist = plistlib.loads(z.read(session))
                except Exception as e:
                    raise model.NoteError("%s: unreadable plist: %s"
                                          % (session, e))
                for obj in _objects(plist):
                    if "curvespoints" not in obj:
                        continue
                    pts_raw = obj.get("curvespoints") or b""
                    counts = obj.get("curvesnumpoints") or b""
                    widths = obj.get("curveswidth") or b""
                    colours = obj.get("curvescolors") or b""
                    frac = obj.get("curvesfractionalwidths")
                    if frac:
                        fractional += 1
                    n = int(obj.get("numcurves") or 0)
                    counts = list(struct.unpack("<%di" % (
                        len(counts) // 4), counts)) if counts else []
                    widths = list(struct.unpack("<%df" % (
                        len(widths) // 4), widths)) if widths else []
                    pts = struct.unpack("<%df" % (len(pts_raw) // 4),
                                        pts_raw[:len(pts_raw) // 4 * 4]) \
                        if pts_raw else []
                    offset = 0
                    for si in range(min(n, len(counts))):
                        take = counts[si]
                        stroke = pts[offset:offset + 2 * take]
                        offset += 2 * take
                        if len(stroke) < 4:
                            continue
                        points = [[round(stroke[k], 2),
                                   round(stroke[k + 1], 2)]
                                  for k in range(0, len(stroke), 2)]
                        colour = "#1e1e1e"
                        alpha = 255
                        if colours and (si + 1) * 4 <= len(colours):
                            r, g, b, alpha = colours[si * 4:si * 4 + 4]
                            colour = "#%02x%02x%02x" % (r, g, b)
                        w = widths[si] if si < len(widths) else 2.0
                        el = {"id": "nb-%d-%d" % (len(elements) + 1, si),
                              "type": "freedraw", "x": 0, "y": 0,
                              "width": 0, "height": 0, "angle": 0,
                              "strokeColor": colour,
                              "backgroundColor": "transparent",
                              "strokeWidth": max(0.5, float(w)),
                              "opacity": 100, "points": points,
                              "pen": {"kind": "pen",
                                      "highlighter": alpha < 255}}
                        if alpha < 255:
                            el["opacity"] = round(alpha / 255 * 100)
                        elements.append(model.normalize_element(
                            el, "notability stroke %d" % si))
        if not elements:
            raise model.NoteError("the archive holds no ink reach reads")
        xs = [p[0] for e in elements for p in e["points"]]
        ys = [p[1] for e in elements for p in e["points"]]
        width = max(612.0, (max(xs) - min(xs)) + 80)
        height = max(792.0, (max(ys) - min(ys)) + 80)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0],
               "pages": [{"page": {"width": width, "height": height},
                          "layout": "canvas", "background": None,
                          "elements": elements}]}
        report.exact("strokes", "%d stroke(s), colours, nominal widths "
                     "and opacity" % len(elements))
        report.approx("page", "one continuous page sized to the ink "
                      "(Notability scrolls; paper settings are not "
                      "mapped)")
        if fractional:
            report.lost("fractional widths", "per-point width fractions "
                        "are present but their stroke mapping is not "
                        "documented; strokes draw at the nominal width")
        report.lost("objects", "text, PDF backgrounds, images and audio "
                    "in the session are not mapped")
        raw = open(path, "rb").read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report


register(Notability())
