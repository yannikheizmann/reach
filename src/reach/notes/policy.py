"""Writer policy: what an adapter can draw, and the honest report of
everything it cannot.

Every writer declares `draws` (the element types it emits) and
`blocks` (whether it has a block model). `prune` returns a copy of
the document the writer can actually draw, and adds one fidelity
entry per dropped kind. A vendor's own surprises are the adapter's
job; this module makes "the target cannot hold this" impossible to
forget, because the writer never sees what it cannot draw.
"""
from . import model

#: the scene vocabulary the ink writers share (GoodNotes, Xournal++,
#: Excalidraw) — everything a page of strokes and boxes can hold
INK = ("freedraw", "path", "rectangle", "ellipse", "diamond",
       "line", "arrow", "text", "image")


def _downcast(elements, draws, report, adapter):
    """Sticky notes and frames carried into a shape-and-text writer
    become a rectangle plus a text box, so their words and geometry
    survive as editable objects rather than being declared lost."""
    if not ("rectangle" in draws and "text" in draws):
        return elements
    out, notes, frames = [], 0, 0
    for e in elements:
        if e["type"] == "note" and "note" not in draws:
            rect = dict(e, type="rectangle",
                        backgroundColor=e.get("backgroundColor")
                        or "#fff3bf",
                        strokeColor=e.get("strokeColor") or "#1e1e1e",
                        strokeWidth=e.get("strokeWidth") or 1)
            text = {"id": e["id"] + "-text", "type": "text",
                    "x": (e.get("x") or 0) + 8,
                    "y": (e.get("y") or 0) + 8,
                    "width": max(20, (e.get("width") or 120) - 16),
                    "height": 24,
                    "text": e.get("text") or "",
                    "spans": e.get("spans") or [{"text":
                                                 e.get("text") or ""}],
                    "fontSize": 14, "strokeColor": "#1e1e1e",
                    "opacity": 100}
            out.append(model.normalize_element(rect, "note as a shape"))
            out.append(model.normalize_element(text, "note as text"))
            notes += 1
        elif e["type"] == "frame" and "frame" not in draws:
            rect = dict(e, type="rectangle", backgroundColor="transparent",
                        strokeColor="#9aa0a6", strokeWidth=1)
            out.append(model.normalize_element(rect, "frame as a shape"))
            if e.get("label"):
                out.append(model.normalize_element({
                    "id": e["id"] + "-label", "type": "text",
                    "x": (e.get("x") or 0) + 6,
                    "y": (e.get("y") or 0) + 6, "width": 200,
                    "height": 20, "text": e["label"],
                    "spans": [{"text": e["label"]}], "fontSize": 12,
                    "strokeColor": "#6f5252", "opacity": 100},
                    "frame label as text"))
            frames += 1
        else:
            out.append(e)
    if notes:
        report.approx("notes as shapes", "%d sticky note(s) became a "
                      "rectangle and a text box" % notes)
    if frames:
        report.approx("frames as shapes", "%d frame(s) became an "
                      "outlined rectangle%s" % (frames,
                                                " with a label"))
    return out


def prune(doc, adapter, report):
    """The document as this writer can draw it, reporting every
    element kind and every page feature it drops.

    Dropped fragments are also recorded on the report, so a writer
    that can embed a round-trip payload (Markdown, SVG) can keep
    them for reach without showing them to the target app.
    """
    draws = set(adapter.draws if adapter.draws is not None
                else model.ELEMENT_TYPES)
    blocks = bool(getattr(adapter, "blocks", False))
    keeps = set(getattr(adapter, "page_meta", ()))
    bgs = set(getattr(adapter, "backgrounds", ("pdf", "image")))
    pages = []
    for pi, page in enumerate(doc["pages"], 1):
        page = dict(page)
        keep, dropped = [], {}
        for e in _downcast(page.get("elements") or [], draws, report,
                           adapter):
            if e["type"] in draws:
                keep.append(e)
            else:
                dropped[e["type"]] = dropped.get(e["type"], 0) + 1
                if report is not None:
                    report.drop(pi, "element", e)
        page["elements"] = keep
        for kind, n in sorted(dropped.items()):
            report.lost("elements", "%d %s element(s) on page %d: %s "
                        "does not draw them" % (n, kind, pi,
                                                adapter.name))
        bg = page.get("background")
        if bg and bg.get("type") not in bgs:
            report.lost("background", "page %d: %s cannot carry a %s "
                        "background" % (pi, adapter.name, bg.get("type")))
            if report is not None:
                report.drop(pi, "background", bg)
            page["background"] = None
        if page.get("blocks"):
            if blocks:
                report.exact("blocks", "%d block(s) on page %d"
                             % (len(page["blocks"]), pi))
            else:
                report.lost("blocks", "%d block(s) on page %d: %s has "
                            "no block model" % (len(page["blocks"]),
                                                pi, adapter.name))
                if report is not None:
                    for b in page["blocks"]:
                        report.drop(pi, "block", b)
                page["blocks"] = []
        for field, label in (("frontmatter", "frontmatter"),
                             ("tags", "tags"),
                             ("cover", "cover"),
                             ("icon", "icon"),
                             ("ruling", "paper ruling")):
            if page.get(field) and field not in keeps:
                report.lost(label, "page %d: the target has no place "
                            "for it" % pi)
                if report is not None:
                    report.drop(pi, "page_meta", page[field], field=field)
        pages.append(page)
    out = dict(doc)
    out["pages"] = pages
    return out


__all__ = ["INK", "prune"]
