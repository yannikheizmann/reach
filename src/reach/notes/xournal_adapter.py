"""The Xournal++ adapter: an open notebook format, read and
written.

A `.xopp` file is gzip-compressed XML (plain XML is accepted too).
Each page carries its size, an optional pdf background and layers
of strokes; a stroke's text is its points as space-separated
floats, its `width` one number or one per point (pressure), its
colour `#rrggbbaa`, and `fill` the interior alpha (0-255) for a
closed shape. Text elements sit beside the strokes.

Mapping: strokes become freedraw (with widths), filled strokes
become closed paths with the fill alpha, text becomes text. The
format has no object ids, which the report names.
"""
import gzip
import os
import re
import xml.etree.ElementTree as ET

from . import model
from . import flow, policy
from .policy import INK
from .fidelity import Report
from .registry import Adapter, register


def _rgba(hexc):
    c = (hexc or "#000000ff").lstrip("#")
    if c.lower() == "transparent":
        return 0, 0, 0, 0.0
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) == 6:
        c += "ff"
    try:
        r, g, b, a = (int(c[i:i + 2], 16) for i in (0, 2, 4, 6))
    except ValueError:
        r, g, b, a = 0, 0, 0, 255
    return r, g, b, a / 255.0


def _rgb6(color):
    c = (color or "#000000").lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return "#" + c


def _hex(rgba):
    return "#%02x%02x%02x" % rgba[:3]


def _outline(e):
    """The element's point list, shapes as their closed outline."""
    import math
    t = e["type"]
    if t == "rectangle":
        x, y = e.get("x", 0), e.get("y", 0)
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x, y], [x + w, y], [x + w, y + h], [x, y + h],
                [x, y]]
    if t == "diamond":
        x, y = e.get("x", 0), e.get("y", 0)
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x + w / 2, y], [x + w, y + h / 2],
                [x + w / 2, y + h], [x, y + h / 2], [x + w / 2, y]]
    if t == "ellipse":
        x, y = e.get("x", 0), e.get("y", 0)
        rx, ry = e.get("width", 0) / 2, e.get("height", 0) / 2
        cx, cy = x + rx, y + ry
        return [[cx + rx * math.cos(2 * math.pi * i / 48),
                 cy + ry * math.sin(2 * math.pi * i / 48)]
                for i in range(49)]
    x, y = float(e.get("x") or 0), float(e.get("y") or 0)
    return [[px + x, py + y] for px, py in e.get("points") or []]


def _numbers(text):
    return [float(x) for x in re.findall(r"-?[\d.]+(?:e-?\d+)?",
                                         text or "")]


def _read_xml(raw):
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return ET.fromstring(raw)


class Xournal(Adapter):
    name = "xournal"
    extensions = (".xopp", ".xoj")
    capabilities = ("read", "write")
    draws = INK
    blocks = False
    page_meta = ()
    backgrounds = ("pdf", "image")

    @staticmethod
    def detect(head, path):
        try:
            if head[:2] == b"\x1f\x8b":
                return True
            return head.lstrip().startswith(b"<?xml") and b"xournal" \
                in head
        except Exception:
            return False

    def read(self, path):
        report = Report(self.name)
        with open(path, "rb") as f:
            root = _read_xml(f.read())
        pages = []
        lost_images = 0
        styled = 0
        for pno, page_el in enumerate(root.iter("page"), 1):
            W = float(page_el.get("width") or 595)
            H = float(page_el.get("height") or 842)
            bg = None
            for bel in page_el.iter("background"):
                btype = (bel.get("type") or "").lower()
                if btype == "pdf" and bel.get("filename"):
                    bg = {"type": "pdf",
                          "file": os.path.basename(
                              bel.get("filename")),
                          "page": int(bel.get("pageno") or 1)}
                elif btype in ("ruled", "graph", "dotted") or (
                        btype == "solid"
                        and (bel.get("color") or "#ffffffff").lower()
                        not in ("#ffffff", "#ffffffff")):
                    # page ruling and colour have no field of their
                    # own in the model; declare them rather than
                    # dropping them silently
                    styled += 1
            els, opaque = [], []
            fonts = set()
            for layer in page_el.iter("layer"):
                for el in list(layer):
                    tag = el.tag
                    if tag == "stroke":
                        tool = (el.get("tool") or "pen").lower()
                        if tool == "eraser":
                            continue
                        pts = _numbers(el.text)
                        if len(pts) < 2:
                            continue
                        pts = list(zip(pts[0::2], pts[1::2]))
                        widths = _numbers(el.get("width") or "1")
                        r, g, b, a = _rgba(el.get("color"))
                        fill = int(el.get("fill") or 0)
                        closed = (len(pts) > 2
                                  and abs(pts[0][0] - pts[-1][0]) < 1e-3
                                  and abs(pts[0][1] - pts[-1][1]) < 1e-3)
                        el_out = {
                            "id": "x%d-s%d" % (pno, len(els)),
                            "type": "freedraw",
                            "x": 0, "y": 0, "width": 0, "height": 0,
                            "angle": 0,
                            "strokeColor": _hex((r, g, b)),
                            "backgroundColor": "transparent",
                            "strokeWidth": widths[0] if widths else 1,
                            "opacity": round(a * 100, 1),
                            "points": [[round(x, 2), round(y, 2)]
                                       for x, y in pts],
                        }
                        if len(widths) > 1:
                            el_out["widths"] = [
                                round(widths[min(i, len(widths) - 1)],
                                      3) for i in range(len(pts))]
                        if closed and fill > 0:
                            el_out["type"] = "path"
                            el_out["closed"] = True
                            el_out["backgroundColor"] = _hex((r, g, b))
                            el_out["fillOpacity"] = round(
                                fill / 255.0 * 100, 1)
                        els.append(model.normalize_element(
                            el_out, "xournal page %d" % pno))
                    elif tag == "text":
                        els.append(model.normalize_element({
                            "id": "x%d-t%d" % (pno, len(els)),
                            "type": "text",
                            "x": float(el.get("x") or 0),
                            "y": float(el.get("y") or 0),
                            "width": 0, "height": 0, "angle": 0,
                            "strokeColor": _hex(_rgba(
                                el.get("color"))),
                            "backgroundColor": "transparent",
                            "strokeWidth": 1, "opacity": 100,
                            "text": (el.text or "").strip(),
                            "fontSize": float(el.get("size") or 20),
                        }, "xournal page %d" % pno))
                        fonts.add(el.get("font") or "Sans")
                    elif tag == "image":
                        try:
                            import base64
                            raw = base64.b64decode((el.text or "")
                                                   .strip())
                            ext = (".png" if raw[:8].startswith(
                                b"\x89PNG") else ".jpg" if raw[:2] ==
                                b"\xff\xd8" else ".bin")
                            fname = os.path.basename(
                                os.path.splitext(path)[0]) + "-img%d%s" \
                                % (len([
                                    e for e in els
                                    if e["type"] == "image"]) + 1, ext)
                            with open(os.path.join(
                                    os.path.dirname(os.path.abspath(
                                        path)), fname), "wb") as f:
                                f.write(raw)
                            els.append(model.normalize_element({
                                "id": "x%d-i%d" % (pno, len(els)),
                                "type": "image",
                                "x": float(el.get("x") or 0),
                                "y": float(el.get("y") or 0),
                                "width": float(el.get("width") or 0),
                                "height": float(el.get("height") or 0),
                                "angle": 0, "opacity": 100,
                                "file": fname,
                            }, "xournal page %d" % pno))
                        except (ValueError, TypeError):
                            opaque.append({"vendor": "xournal",
                                           "xml": base64.b64encode(
                                               ET.tostring(
                                                   el, encoding=\
                                                   "utf-8")).decode()})
                    else:
                        # an element the model does not draw:
                        # its own XML rides along, for a lossless
                        # same-format round trip
                        import base64
                        opaque.append({
                            "vendor": "xournal",
                            "xml": base64.b64encode(
                                ET.tostring(el, encoding="utf-8")
                            ).decode(),
                        })
            pages.append({"page": {"width": W, "height": H},
                          "background": bg, "elements": els,
                          "opaque": opaque, "_fonts": fonts})
        if not pages:
            raise model.NoteError("the file holds no pages")
        report.exact("pages", "%d page(s)" % len(pages))
        report.exact("strokes", "points, per-point widths, colours, "
                     "fills")
        report.exact("text", "position, size, colour")
        font_names = {f for p in pages for f in p.pop("_fonts", [])}
        if font_names - {"Sans"}:
            report.approx("font", "font family is not modeled: %s"
                          % ", ".join(sorted(font_names - {"Sans"})))
        if styled:
            report.approx("page style", "%d page(s) use ruling or a "
                          "page colour the model has no field for; the "
                          "page reads blank" % styled)
        report.approx("identity", "the format has no object ids; "
                      "ids are minted on import")
        if lost_images:
            report.lost("images", "%d image(s) are not mapped yet"
                        % lost_images)
        with open(path, "rb") as f:
            raw = f.read()
        doc = model.stamp({"type": model.KIND,
                           "version": model.VERSION,
                           "pages": pages}, self.name,
                          os.path.basename(path), raw,
                          report.as_list())
        return doc, report

    def write(self, doc, path):
        report = Report(self.name)
        doc = flow.textualize(doc, report, notes_as="text")
        doc = policy.prune(doc, self, report)
        root = ET.Element("xournal",
                          {"creator": "reach",
                           "fileversion": "4"})
        ET.SubElement(root, "title").text = doc.get("title") \
            or "reach notebook"
        lost = 0
        for pno, page in enumerate(doc["pages"]):
            W, H = page["page"]["width"], page["page"]["height"]
            pel = ET.SubElement(root, "page",
                                {"width": "%.8f" % W,
                                 "height": "%.8f" % H})
            bg = page.get("background")
            if bg and bg.get("type") == "pdf":
                ET.SubElement(pel, "background", {
                    "type": "pdf", "domain": "absolute",
                    "filename": bg["file"],
                    "pageno": str(bg.get("page", 1))})
            elif bg and bg.get("type") == "image":
                from . import pdf_adapter
                one = model.new_document("paper")
                one["pages"][0]["page"] = dict(page["page"])
                one["pages"][0]["background"] = {
                    "type": "image", "file": bg["file"]}
                comp = os.path.splitext(path)[0] + "-page%d-bg.pdf" \
                    % (pno + 1)
                pdf_adapter.write_pdf(one, comp)
                ET.SubElement(pel, "background", {
                    "type": "pdf", "domain": "absolute",
                    "filename": os.path.basename(comp),
                    "pageno": "1"})
            else:
                ET.SubElement(pel, "background",
                              {"type": "solid",
                               "color": "#ffffffff"})
            layer = ET.SubElement(pel, "layer")
            for e in page["elements"]:
                if e["type"] == "image":
                    import base64
                    src = os.path.join(os.path.dirname(
                        os.path.abspath(path)), e.get("file") or "")
                    if not os.path.isfile(src):
                        continue
                    with open(src, "rb") as f:
                        data = f.read()
                    im = ET.SubElement(layer, "image", {
                        "x": "%f" % e["x"], "y": "%f" % e["y"],
                        "width": "%f" % e["width"],
                        "height": "%f" % e["height"]})
                    im.text = base64.b64encode(data).decode()
                    continue
                if e["type"] == "text":
                    t = ET.SubElement(layer, "text", {
                        "font": "Sans", "size": "%f"
                        % float(e.get("fontSize") or 20),
                        "x": "%f" % e["x"], "y": "%f" % e["y"],
                        "color": _rgb6(e.get("strokeColor")) + "ff",
                        "ts": "0", "fn": ""})
                    t.text = e.get("text") or ""
                    continue
                pts = _outline(e)
                if not pts:
                    continue
                widths = e.get("widths")
                alpha = int(round((e.get("opacity", 100) / 100.0)
                                  * 255))
                col = _rgb6(e.get("strokeColor")) + "%02x" % alpha
                attrs = {"tool": "pen", "ts": "0", "fn": "",
                         "color": col}
                if widths:
                    attrs["width"] = " ".join(
                        "%.5f" % w for w in widths)
                else:
                    attrs["width"] = "%.5f" % float(
                        e.get("strokeWidth") or 1)
                if e["type"] == "path" and e.get("closed") \
                        and e.get("backgroundColor") not in (
                            None, "transparent"):
                    f = (e.get("fillOpacity")
                         if e.get("fillOpacity") is not None
                         else 100)
                    attrs["fill"] = str(int(round(f / 100.0
                                                  * 255)))
                    col = _rgb6(e.get("backgroundColor")) + "%02x" % 255
                    attrs["color"] = col
                st = ET.SubElement(layer, "stroke", attrs)
                st.text = " ".join("%.6f %.6f" % (p[0], p[1])
                                   for p in pts)
                if e["type"] == "arrow":
                    from ._draw import arrow_head_strokes
                    for head in arrow_head_strokes(
                            pts, e.get("strokeWidth")):
                        hs = ET.SubElement(layer, "stroke", attrs)
                        hs.text = " ".join("%.6f %.6f" % (p[0], p[1])
                                           for p in head)
            import base64
            for o in page.get("opaque") or []:
                if o.get("vendor") != "xournal":
                    continue
                try:
                    layer.append(ET.fromstring(
                        base64.b64decode(o["xml"])))
                except (KeyError, ValueError, ET.ParseError):
                    continue
        xml = ET.tostring(root, encoding="utf-8",
                          xml_declaration=True)
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(gzip.compress(xml))
        os.replace(tmp, path)
        report.exact("pages", "size, pdf backgrounds, layers")
        report.exact("strokes", "points, widths, colours, fills")
        report.exact("text", "text, position, size, colour")
        styled_text = sum(1 for p in doc["pages"]
                          for e in p["elements"]
                          if e["type"] == "text" and e.get("runs"))
        if styled_text:
            report.approx("text style", "%d text element(s) with "
                          "bold, italic or per-run styling are written "
                          "in one style" % styled_text)
        report.approx("identity", "ids are not part of the format")
        report.approx("shapes", "rectangles, ellipses and diamonds "
                      "are written as their closed outlines")
        report.approx("lines/arrows", "a line or arrow is written as "
                      "its polyline; the head is drawn by reach only")
        foreign = sum(1 for p in doc["pages"]
                      for o in p.get("opaque") or []
                      if o.get("vendor") != "xournal")
        if foreign:
            report.lost("opaque objects", "%d object(s) from another "
                        "vendor have no mapping here" % foreign)
        kept = sum(1 for p in doc["pages"]
                   for o in p.get("opaque") or []
                   if o.get("vendor") == "xournal")
        if kept:
            report.exact("opaque objects", "%d xournal element(s) "
                         "re-emitted verbatim" % kept)
        report.approx("image backgrounds", "an image page background "
                      "is written as a companion one-page PDF")
        report.approx("fills", "xournal fills in the stroke colour; "
                      "a separate interior colour cannot be expressed, "
                      "so a filled path takes its interior colour")
        return report


register(Xournal())
