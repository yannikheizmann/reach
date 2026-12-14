"""JSON Canvas: the open infinite-canvas format (Obsidian's
`.canvas`, spec 1.0). Nodes are text, file, link or group; edges
connect them. reach maps the four node kinds onto its own elements
and an edge onto an arrow that remembers what it joined, so a
canvas round-trips, and a document written from other formats
becomes a canvas of text boxes, pictures, frames and links."""
import json
import os

from . import flow, model, policy
from .fidelity import Report
from .markdown_adapter import parse_spans, render_spans
from .registry import Adapter, register

PRESETS = {"1": "#e03131", "2": "#f08c00", "3": "#f1c40f",
           "4": "#2f9e44", "5": "#1098ad", "6": "#7048e8"}
COLOUR_BACK = {v: k for k, v in PRESETS.items()}
MEDIA = {"image": "image", "audio": "audio", "video": "video",
         "pdf": "file"}


def _colour(value):
    if value is None:
        return None
    return PRESETS.get(str(value), value if str(value).startswith("#")
                       else None)


def _canvas_colour(hex_value):
    if not hex_value:
        return None
    return COLOUR_BACK.get(hex_value.lower(), hex_value)


class JsonCanvas(Adapter):
    name = "jsoncanvas"
    extensions = (".canvas",)
    capabilities = ("read", "write")
    draws = ("note", "frame", "image", "audio", "video", "file",
             "arrow", "text")
    blocks = False
    page_meta = ()
    backgrounds = ()

    @staticmethod
    def detect(head, path):
        text = head.decode("utf-8", "ignore")
        return '"nodes"' in text and ('"edges"' in text
                                      or '"fromNode"' in text)

    def read(self, path):
        report = Report(self.name)
        with open(path, encoding="utf-8") as f:
            try:
                scene = json.load(f)
            except ValueError as e:
                raise model.NoteError("%s is not valid JSON: %s"
                                      % (os.path.basename(path), e))
        nodes = scene.get("nodes") or []
        edges = scene.get("edges") or []
        elements, opaque = [], []
        unknown = 0
        for n in nodes:
            t = n.get("type")
            if t == "text":
                elements.append(model.normalize_element({
                    "id": str(n["id"]), "type": "note",
                    "x": float(n.get("x") or 0),
                    "y": float(n.get("y") or 0),
                    "width": float(n.get("width") or 200),
                    "height": float(n.get("height") or 60),
                    "text": _plain(n.get("text") or ""),
                    "spans": parse_spans(n.get("text") or ""),
                    "backgroundColor": _colour(n.get("color")),
                }, "canvas node %s" % n.get("id")))
            elif t == "file":
                ext = os.path.splitext(n.get("file") or "")[1].lower()
                kind = MEDIA.get(ext.lstrip("."), None)
                if kind is None:
                    kind = ("image" if ext in (".png", ".jpg", ".jpeg",
                                               ".gif", ".webp", ".svg")
                            else "file")
                el = {"id": str(n["id"]), "type": kind,
                      "x": float(n.get("x") or 0),
                      "y": float(n.get("y") or 0),
                      "width": float(n.get("width") or 200),
                      "height": float(n.get("height") or 150),
                      "file": n.get("file")}
                if n.get("subpath"):
                    el["subpath"] = str(n["subpath"])
                elements.append(model.normalize_element(
                    el, "canvas node %s" % n.get("id")))
            elif t == "link":
                elements.append(model.normalize_element({
                    "id": str(n["id"]), "type": "text",
                    "x": float(n.get("x") or 0),
                    "y": float(n.get("y") or 0),
                    "width": float(n.get("width") or 200),
                    "height": float(n.get("height") or 60),
                    "text": n.get("url") or "",
                    "url": n.get("url"),
                    "spans": [{"text": n.get("url") or "",
                               "link": n.get("url")}],
                }, "canvas node %s" % n.get("id")))
            elif t == "group":
                elements.append(model.normalize_element({
                    "id": str(n["id"]), "type": "frame",
                    "x": float(n.get("x") or 0),
                    "y": float(n.get("y") or 0),
                    "width": float(n.get("width") or 400),
                    "height": float(n.get("height") or 300),
                    "label": n.get("label"),
                    "backgroundColor": _colour(n.get("color")),
                }, "canvas node %s" % n.get("id")))
            else:
                unknown += 1
                opaque.append({"vendor": "jsoncanvas", "node": n})
        for e in edges:
            a = next((x for x in nodes if x.get("id")
                      == e.get("fromNode")), None)
            b = next((x for x in nodes if x.get("id")
                      == e.get("toNode")), None)
            if not a or not b:
                opaque.append({"vendor": "jsoncanvas", "edge": e})
                continue
            ax, ay = _anchor(a, e.get("fromSide"))
            bx, by = _anchor(b, e.get("toSide"))
            elements.append(model.normalize_element({
                "id": str(e["id"]), "type": "arrow",
                "x": 0, "y": 0, "width": abs(bx - ax),
                "height": abs(by - ay),
                "strokeColor": _colour(e.get("color")) or "#1e1e1e",
                "strokeWidth": 2, "opacity": 100,
                "startArrow": e.get("fromEnd") == "arrow",
                "endArrow": e.get("toEnd", "arrow") == "arrow",
                "label": e.get("label"),
                "edgeFrom": e.get("fromNode"),
                "edgeTo": e.get("toNode"),
                "points": [[ax, ay], [bx, by]],
            }, "canvas edge %s" % e.get("id")))
        width, height = _extent(elements)
        doc = {"type": model.KIND, "version": model.VERSION,
               "title": os.path.splitext(os.path.basename(path))[0],
               "pages": [{"page": {"width": width, "height": height},
                          "layout": "canvas",
                          "background": None,
                          "elements": elements, "blocks": [],
                          "opaque": opaque}]}
        report.exact("nodes", "%d node(s), %d edge(s)"
                     % (len(nodes), len(edges)))
        if unknown:
            report.approx("nodes", "%d node(s) of an unknown type kept "
                          "verbatim" % unknown)
        report.approx("page size", "the canvas extent plus a margin; "
                      "the format has no sheet")
        with open(path, "rb") as f:
            raw = f.read()
        return model.stamp(model.validate(doc), self.name,
                           os.path.basename(path), raw,
                           report.as_list()), report

    def write(self, doc, path):
        report = Report(self.name)
        doc = _with_flow(doc, report)
        doc = _render_vectors(doc, report,
                              os.path.dirname(os.path.abspath(path)))
        doc = policy.prune(doc, self, report)
        nodes, edges = [], []
        dropped_arrows = 0
        for pi, page in enumerate(doc["pages"], 1):
            for e in page["elements"]:
                t = e["type"]
                if t == "note":
                    node = {"id": e["id"], "type": "text",
                            "text": render_spans(e.get("spans")
                                                 or [{"text":
                                                      e.get("text")
                                                      or ""}]),
                            "x": e["x"], "y": e["y"],
                            "width": e["width"], "height": e["height"]}
                    colour = _canvas_colour(e.get("backgroundColor"))
                    if colour:
                        node["color"] = colour
                    nodes.append(node)
                elif t in ("image", "audio", "video", "file"):
                    nodes.append({"id": e["id"], "type": "file",
                                  "file": e.get("file"),
                                  "x": e["x"], "y": e["y"],
                                  "width": e["width"],
                                  "height": e["height"]})
                elif t == "frame":
                    node = {"id": e["id"], "type": "group",
                            "x": e["x"], "y": e["y"],
                            "width": e["width"],
                            "height": e["height"]}
                    if e.get("label"):
                        node["label"] = e["label"]
                    colour = _canvas_colour(e.get("backgroundColor"))
                    if colour:
                        node["color"] = colour
                    nodes.append(node)
                elif t == "text" and e.get("url"):
                    nodes.append({"id": e["id"], "type": "link",
                                  "url": e["url"], "x": e["x"],
                                  "y": e["y"], "width": e["width"],
                                  "height": e.get("height") or 60})
                elif t == "text":
                    node = {"id": e["id"], "type": "text",
                            "text": render_spans(
                                e.get("spans")
                                or [{"text": e.get("text") or ""}]),
                            "x": e["x"], "y": e["y"],
                            "width": e["width"],
                            "height": e.get("height") or 60}
                    colour = _canvas_colour(e.get("backgroundColor"))
                    if colour:
                        node["color"] = colour
                    nodes.append(node)
                elif t == "arrow" and e.get("edgeFrom") \
                        and e.get("edgeTo"):
                    edge = {"id": e["id"],
                            "fromNode": e["edgeFrom"],
                            "toNode": e["edgeTo"]}
                    if e.get("label"):
                        edge["label"] = e["label"]
                    edges.append(edge)
                elif t == "arrow":
                    # a free arrow has no JSON Canvas edge form; keep
                    # it for reach instead of dropping it silently
                    report.drop(pi, "element", e)
                    dropped_arrows += 1
        if dropped_arrows:
            report.lost("arrows", "%d free arrow(s) have no JSON "
                        "Canvas edge; kept in the round-trip payload"
                        % dropped_arrows)
        scene = {"nodes": nodes, "edges": edges}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(scene, f, indent=1, ensure_ascii=False)
        report.exact("nodes", "%d node(s), %d edge(s)"
                     % (len(nodes), len(edges)))
        return report


_VECTOR = ("freedraw", "path", "rectangle", "ellipse", "diamond",
           "line", "arrow")


def _render_vectors(doc, report, base_dir):
    """Add a rendered image node for ink the canvas has no node for."""
    out = dict(doc)
    pages = []
    for number, page in enumerate(doc["pages"], 1):
        page = dict(page)
        elements = list(page.get("elements") or [])
        remaining = [e for e in elements
                     if e.get("type") in _VECTOR and not (
                         e.get("type") == "arrow" and
                         e.get("edgeFrom") and e.get("edgeTo"))]
        if remaining and base_dir:
            from .png import png_bytes, render_page
            os.makedirs(base_dir, exist_ok=True)
            name = "canvas-%02d.png" % number
            width = float((page.get("page") or {}).get("width") or 900)
            height = float((page.get("page") or {}).get("height") or 700)
            w, h, pixels, _scale = render_page(
                {"page": {"width": width, "height": height},
                 "background": None, "elements": remaining},
                base_dir=base_dir)
            with open(os.path.join(base_dir, name), "wb") as handle:
                handle.write(png_bytes(w, h, pixels))
            elements.append({
                "id": "canvas-%02d-image" % number, "type": "image",
                "x": 0, "y": 0, "width": width, "height": height,
                "angle": 0, "opacity": 100, "file": name,
                "caption": "vector canvas (rendered)"})
            report.approx("vector canvas", "page %d's ink and shapes are "
                          "a rendered image node" % number)
            report.needs_sidecar = True
        page["elements"] = elements
        pages.append(page)
    out["pages"] = pages
    return out


def _with_flow(doc, report):
    """Blocks have no coordinates; lay them out as nodes, so a text
    note becomes a canvas of readable boxes instead of an empty
    page."""
    out = dict(doc)
    pages = []
    for page in doc["pages"]:
        page = dict(page)
        if page.get("blocks"):
            page["elements"] = list(page.get("elements") or []) \
                + flow.to_elements(page, report)
            page["blocks"] = []
        pages.append(page)
    out["pages"] = pages
    return out


def _plain(text):
    return render_spans(parse_spans(text))


def _anchor(node, side):
    x = float(node.get("x") or 0)
    y = float(node.get("y") or 0)
    w = float(node.get("width") or 0)
    h = float(node.get("height") or 0)
    return {"left": (x, y + h / 2), "right": (x + w, y + h / 2),
            "top": (x + w / 2, y), "bottom": (x + w / 2, y + h)
            }.get(side, (x + w / 2, y + h / 2))


def _extent(elements):
    xs, ys = [], []
    for e in elements:
        if e["type"] in ("freedraw", "path", "line", "arrow"):
            xs += [p[0] + (e.get("x") or 0) for p in e.get("points", [])]
            ys += [p[1] + (e.get("y") or 0) for p in e.get("points", [])]
        else:
            xs += [e.get("x") or 0, (e.get("x") or 0)
                   + (e.get("width") or 0)]
            ys += [e.get("y") or 0, (e.get("y") or 0)
                   + (e.get("height") or 0)]
    if not xs:
        return 1123, 1587
    return (max(1123, max(xs) + 200), max(1587, max(ys) + 200))


register(JsonCanvas())
