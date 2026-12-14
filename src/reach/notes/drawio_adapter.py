"""draw.io / diagrams.net: the open XML diagram format.

A `.drawio` file is one or more diagrams of `mxCell`s: vertices with
a geometry and a style, edges with a source and target or free
points, and labels in a `value`. reach maps vertices to its shapes
(rectangle, ellipse, diamond, text), edges to arrows that remember
their endpoints, and writes the same back. draw.io's richer styles
(sketch, shadows, containers, swimlanes) are approximated by the
geometry and the two colours and declared when they differ.
"""
import base64
import html as htmlmod
import json
import os
import re
import urllib.parse
import xml.etree.ElementTree as ET
import zlib

from . import flow, model, policy
from .fidelity import Report
from .registry import Adapter, register
from .markdown_adapter import parse_spans

SHAPE = {"ellipse": "ellipse", "rhombus": "diamond",
         "rectangle": "rectangle", "text": "text"}
KIND_STYLE = {"ellipse": "ellipse", "diamond": "rhombus",
              "rectangle": "rectangle"}


def _unescape(text):
    return htmlmod.unescape(re.sub(r"<[^>]+>", "", text or "")).strip()


def _style(s):
    out = {}
    for part in (s or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
        elif part.strip():
            out[part.strip()] = "1"
    return out


def _decode(diagram):
    """A diagram's mxGraphModel XML: sometimes base64 + raw deflate
    of the URL-encoded XML."""
    text = (diagram.text or "").strip()
    if text.startswith("<"):
        return text
    try:
        xml = zlib.decompress(base64.b64decode(text), -15).decode(
            "utf-8")
        return urllib.parse.unquote(xml)
    except Exception:
        return ""


class Drawio(Adapter):
    name = "drawio"
    extensions = (".drawio",)
    capabilities = ("read", "write")
    draws = ("rectangle", "ellipse", "diamond", "text", "arrow",
             "line")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        text = head.decode("utf-8", "ignore")
        return "<mxfile" in text or "<mxGraphModel" in text

    def read(self, path):
        report = Report(self.name)
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as e:
            raise model.NoteError("%s is not draw.io XML: %s"
                                  % (os.path.basename(path), e))
        diagrams = [d for d in root.iter() if d.tag == "diagram"]
        if not diagrams and root.tag == "mxGraphModel":
            diagrams = [root]
        pages = []
        styled = 0
        for d in diagrams:
            if d.tag == "mxGraphModel":
                model_el = d
            else:
                inner = d.find("mxGraphModel")
                if inner is not None:
                    model_el = inner
                else:
                    model_el = ET.fromstring(_decode(d)
                                             or "<mxGraphModel/>")
            cells = {}
            for cell in model_el.iter("mxCell"):
                cid = cell.get("id")
                if cid in (None, "0", "1"):
                    continue
                cells[cid] = cell
            elements = []
            for cid, cell in cells.items():
                if cell.get("edge") == "1":
                    continue
                geo = cell.find("mxGeometry")
                if geo is None:
                    continue
                x = float(geo.get("x") or 0)
                y = float(geo.get("y") or 0)
                w = float(geo.get("width") or 0)
                h = float(geo.get("height") or 0)
                st = _style(cell.get("style"))
                label = _unescape(cell.get("value"))
                if st.get("shape") == "ellipse" or st.get("ellipse"):
                    kind = "ellipse"
                elif st.get("shape") == "rhombus" or st.get("rhombus"):
                    kind = "diamond"
                elif st.get("text") or (not w and not h):
                    kind = "text"
                else:
                    kind = "rectangle"
                if kind == "text":
                    el = {"id": cid, "type": "text", "x": x, "y": y,
                          "width": max(w, 40), "height": max(h, 20),
                          "text": label, "fontSize": 14,
                          "spans": parse_spans(label),
                          "strokeColor": _colour(
                              st.get("fontColor")) or "#1e1e1e"}
                else:
                    el = {"id": cid, "type": kind, "x": x, "y": y,
                          "width": w, "height": h,
                          "strokeColor": _colour(
                              st.get("strokeColor")) or "#1e1e1e",
                          "backgroundColor": _colour(
                              st.get("fillColor")) or "transparent",
                          "strokeWidth": float(st.get("strokeWidth")
                                               or 1),
                          "opacity": 100}
                    if label:
                        el["text"] = label
                        el["spans"] = parse_spans(label)
                if st.get("sketch") or st.get("shadow") or \
                        st.get("container"):
                    styled += 1
                elements.append(model.normalize_element(
                    el, "drawio cell %s" % cid))
            for cid, cell in cells.items():
                if cell.get("edge") != "1":
                    continue
                geo = cell.find("mxGeometry")
                pts = []
                if geo is not None:
                    for pt in geo.iter("mxPoint"):
                        pts.append([float(pt.get("x") or 0),
                                    float(pt.get("y") or 0)])
                st = _style(cell.get("style"))
                if st.get("sketch") or st.get("shadow"):
                    styled += 1
                el = {"id": cid, "type": "arrow", "x": 0, "y": 0,
                      "width": 0, "height": 0,
                      "strokeColor": _colour(
                          st.get("strokeColor")) or "#1e1e1e",
                      "strokeWidth": float(st.get("strokeWidth")
                                           or 1),
                      "opacity": 100,
                      "endArrow": st.get("endArrow") != "none",
                      "startArrow": st.get("startArrow") == "classic",
                      "label": _unescape(cell.get("value")),
                      "points": pts or [[0, 0], [0, 0]]}
                if cell.get("source"):
                    el["edgeFrom"] = cell.get("source")
                if cell.get("target"):
                    el["edgeTo"] = cell.get("target")
                if len(el["points"]) < 2:
                    el["points"] = [[0, 0], [0, 0]]
                elements.append(model.normalize_element(
                    el, "drawio edge %s" % cid))
            pages.append({"page": {"width": 1123, "height": 794},
                          "layout": "canvas", "background": None,
                          "elements": elements})
        if not pages:
            raise model.NoteError("the file holds no diagram")
        report.exact("diagrams", "%d diagram(s)" % len(pages))
        if styled:
            report.approx("styles", "%d cell(s) used draw.io styling "
                          "(sketch, shadow, container); geometry and "
                          "colours are kept" % styled)
        raw = open(path, "rb").read()
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(
                   os.path.basename(path))[0], "pages": pages}
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        doc = flow.textualize(doc, report, notes_as="text")
        doc = policy.prune(doc, self, report)
        root = ET.Element("mxfile", {"host": "reach"})
        for pi, page in enumerate(doc["pages"], 1):
            diagram = ET.SubElement(root, "diagram", {
                "id": "page-%d" % pi, "name": "Page %d" % pi})
            graph = ET.SubElement(diagram, "mxGraphModel", {
                "dx": "1123", "dy": "794", "grid": "1"})
            cells = ET.SubElement(graph, "root")
            ET.SubElement(cells, "mxCell", {"id": "0"})
            ET.SubElement(cells, "mxCell", {"id": "1",
                                            "parent": "0"})
            for e in page["elements"]:
                if e["type"] == "arrow":
                    st = "endArrow=%s;strokeColor=%s;strokeWidth=%s" % (
                        "classic" if e.get("endArrow", True)
                        else "none", e.get("strokeColor") or "#1e1e1e",
                        e.get("strokeWidth") or 1)
                    attrs = {"id": e["id"], "value": e.get("label")
                             or "", "style": st, "edge": "1",
                             "parent": "1"}
                    if e.get("edgeFrom"):
                        attrs["source"] = e["edgeFrom"]
                    if e.get("edgeTo"):
                        attrs["target"] = e["edgeTo"]
                    cell = ET.SubElement(cells, "mxCell", attrs)
                    geo = ET.SubElement(cell, "mxGeometry", {
                        "relative": "1", "as": "geometry"})
                    for x, y in e.get("points") or []:
                        ET.SubElement(geo, "mxPoint", {
                            "x": "%g" % x, "y": "%g" % y,
                            "as": "sourcePoint" if (x, y) ==
                            tuple(e["points"][0]) else "targetPoint"})
                elif e["type"] in ("rectangle", "ellipse", "diamond",
                                   "text"):
                    if e["type"] == "text":
                        st = "text;html=1;fontColor=%s" % (
                            e.get("strokeColor") or "#1e1e1e")
                        label = "".join(sp.get("text") or ""
                                        for sp in e.get("spans")
                                        or [{"text": e.get("text")}])
                    else:
                        st = "rounded=0;whiteSpace=wrap;html=1;" \
                             "shape=%s;fillColor=%s;strokeColor=%s;" \
                             "strokeWidth=%s" % (
                                 KIND_STYLE.get(e["type"], "rectangle"),
                                 e.get("backgroundColor")
                                 if e.get("backgroundColor") not in
                                 (None, "transparent") else "none",
                                 e.get("strokeColor") or "#1e1e1e",
                                 e.get("strokeWidth") or 1)
                        label = "".join(sp.get("text") or ""
                                        for sp in e.get("spans") or [])
                    cell = ET.SubElement(cells, "mxCell", {
                        "id": e["id"], "value": htmlmod.escape(label),
                        "style": st, "vertex": "1", "parent": "1"})
                    ET.SubElement(cell, "mxGeometry", {
                        "x": "%g" % (e.get("x") or 0),
                        "y": "%g" % (e.get("y") or 0),
                        "width": "%g" % (e.get("width") or 0),
                        "height": "%g" % (e.get("height") or 0),
                        "as": "geometry"})
        with open(path, "wb") as f:
            f.write(b'<?xml version="1.0" encoding="UTF-8"?>\n')
            f.write(ET.tostring(root, encoding="utf-8"))
        report.exact("diagrams", "%d diagram(s)" % len(doc["pages"]))
        return report


def _colour(value):
    if not value or value in ("none", "default"):
        return None
    value = value.strip()
    if value.startswith("#"):
        v = value[1:]
        if len(v) == 8:
            return "#" + v[:6]
        if len(v) in (3, 6):
            return "#" + v
        return None
    return None


register(Drawio())
