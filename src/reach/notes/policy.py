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


def prune(doc, adapter, report):
    """The document as this writer can draw it, reporting every
    element kind and every page feature it drops."""
    draws = set(adapter.draws if adapter.draws is not None
                else model.ELEMENT_TYPES)
    blocks = bool(getattr(adapter, "blocks", False))
    keeps = set(getattr(adapter, "page_meta", ()))
    bgs = set(getattr(adapter, "backgrounds", ("pdf", "image")))
    pages = []
    for pi, page in enumerate(doc["pages"], 1):
        page = dict(page)
        keep, dropped = [], {}
        for e in page.get("elements") or []:
            if e["type"] in draws:
                keep.append(e)
            else:
                dropped[e["type"]] = dropped.get(e["type"], 0) + 1
        page["elements"] = keep
        for kind, n in sorted(dropped.items()):
            report.lost("elements", "%d %s element(s) on page %d: %s "
                        "does not draw them" % (n, kind, pi,
                                                adapter.name))
        bg = page.get("background")
        if bg and bg.get("type") not in bgs:
            report.lost("background", "page %d: %s cannot carry a %s "
                        "background" % (pi, adapter.name, bg.get("type")))
            page["background"] = None
        if page.get("blocks"):
            if blocks:
                report.exact("blocks", "%d block(s) on page %d"
                             % (len(page["blocks"]), pi))
            else:
                report.lost("blocks", "%d block(s) on page %d: %s has "
                            "no block model" % (len(page["blocks"]),
                                                pi, adapter.name))
                page["blocks"] = []
        for field, label in (("frontmatter", "frontmatter"),
                             ("tags", "tags"),
                             ("cover", "cover"),
                             ("icon", "icon"),
                             ("ruling", "paper ruling")):
            if page.get(field) and field not in keeps:
                report.lost(label, "page %d: the target has no place "
                            "for it" % pi)
        pages.append(page)
    out = dict(doc)
    out["pages"] = pages
    return out


__all__ = ["INK", "prune"]
