"""Flow layout: a block page on a canvas.

A flow document has no coordinates; a canvas target needs them.
This lays blocks out top to bottom in one column, at the page's
width, with the spacing a reader expects, and answers with
elements the canvas writers already draw: text boxes, sticky
notes, images, rules. It is an approximation by nature — wrapping
and font metrics are ours, not the app's — so every caller
declares it in the fidelity report.
"""
from . import model

MARGIN = 72
LINE = 24          # px per text line at the default size
SIZES = {"heading": {1: 34, 2: 28, 3: 24, 4: 20, 5: 18, 6: 16},
         "paragraph": 16, "quote": 16, "callout": 16, "code": 14,
         "math": 18, "list": 16, "table": 14, "comment": 14}


def _text(block):
    t = block.get("type")
    if t in ("heading", "paragraph", "quote", "callout", "toggle",
             "comment"):
        return "".join(sp.get("text") or ""
                       for sp in block.get("spans") or [])
    if t == "code":
        return block.get("text") or ""
    if t == "math":
        return block.get("text") or ""
    if t == "child-page":
        return block.get("title") or ""
    if t == "raw":
        return block.get("text") or ""
    if t == "embed":
        return block.get("caption") or block.get("file") or ""
    if t == "list":
        out = []
        for item in block.get("items") or []:
            box = "[x] " if item.get("checked") else \
                "[ ] " if item.get("checked") is False else "- "
            out.append(box + "".join(sp.get("text") or ""
                                     for sp in item.get("spans") or []))
            for child in item.get("children") or []:
                if child.get("type") == "list":
                    continue
                out.append("    " + _text(child))
        return "\n".join(out)
    if t == "table":
        rows = []
        for row in ([block.get("header")] if block.get("header")
                    else []) + (block.get("rows") or []):
            rows.append(" | ".join("".join(sp.get("text") or ""
                                           for sp in cell)
                                   for cell in row))
        return "\n".join(rows)
    if t == "database":
        props = [p.get("name") for p in block.get("properties") or []]
        rows = [" | ".join(props)]
        for r in block.get("rows") or []:
            cells = r.get("cells") if isinstance(r, dict) else {}
            if not cells and isinstance(r, dict):
                cells = {p: r.get(p, "") for p in props}
            rows.append(" | ".join(str(cells.get(p, "")) for p in props))
        return "\n".join(rows)
    return ""


def _spans(block):
    """A block's inline content as spans, so a canvas keeps styling."""
    t = block.get("type")
    if t in ("heading", "paragraph", "quote", "callout", "toggle",
             "comment"):
        return list(block.get("spans") or [])
    if t == "list":
        return [sp for item in block.get("items") or []
                for sp in item.get("spans") or []]
    return []


def _wrap(text, width, size):
    """Rough character wrapping: 0.52 em per character, never breaks
    a word that fits on its own."""
    per = max(8, int(width / (size * 0.52)))
    lines = []
    for raw in text.split("\n"):
        line = ""
        for word in raw.split(" "):
            if not line:
                line = word
            elif len(line) + 1 + len(word) <= per:
                line += " " + word
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def textualize(doc, report, notes_as="note"):
    """A document whose block pages are laid out as elements, so a
    canvas writer can carry a text note as real text. `notes_as`
    lets an ink target flatten sticky notes and callouts into plain
    text boxes (their fill has no place there); that is declared."""
    out = dict(doc)
    pages = []
    flattened = 0
    for page in doc["pages"]:
        page = dict(page)
        if page.get("blocks"):
            els = list(page.get("elements") or []) \
                + to_elements(page, report)
            if notes_as == "text":
                for e in els:
                    if e["type"] == "note":
                        e["type"] = "text"
                        e.pop("backgroundColor", None)
                        flattened += 1
            page["elements"] = els
            page["blocks"] = []
        pages.append(page)
    out["pages"] = pages
    if flattened and report is not None:
        report.approx("notes as text", "%d sticky note(s) and "
                      "callout(s) became plain text boxes; the "
                      "target has no note object" % flattened)
    return out


def to_elements(page, report=None):
    """The page's blocks as canvas elements, in reading order."""
    width = float(page["page"]["width"]) - 2 * MARGIN
    y = MARGIN
    elements = []
    n = 0
    for block in page.get("blocks") or []:
        t = block.get("type")
        n += 1
        eid = "flow-%s" % (block.get("id") or n)
        if t == "divider":
            elements.append({"id": eid, "type": "line",
                             "x": MARGIN, "y": y,
                             "strokeColor": "#1e1e1e",
                             "strokeWidth": 1, "opacity": 100,
                             "points": [[0, 0], [width, 0]]})
            y += LINE
            continue
        if t in ("embed", "child-page"):
            kind = block.get("kind") if t == "embed" else "note"
            target = block.get("file") or block.get("url") \
                or block.get("title")
            if kind in ("image", "audio", "video", "pdf") \
                    and block.get("file"):
                el = {"id": eid,
                      "type": {"image": "image", "audio": "audio",
                               "video": "video"}.get(kind, "file"),
                      "x": MARGIN, "y": y, "width": min(width, 480),
                      "height": 320, "file": block["file"],
                      "opacity": 100}
                elements.append(el)
                y += 340
            else:
                text = target or ""
                elements.append({"id": eid, "type": "note",
                                 "x": MARGIN, "y": y, "width": width,
                                 "height": LINE * 2, "text": text,
                                 "strokeColor": "#1e1e1e",
                                 "backgroundColor": "#f1f3f5",
                                 "spans": [{"text": text,
                                            "link": block.get("url")}
                                           if block.get("url")
                                           else {"text": text}]})
                y += LINE * 2 + 12
            continue
        if t == "raw":
            text = block.get("text") or ""
            size = 14
        elif t == "database":
            text = _text(block)
            size = 14
        else:
            text = _text(block)
            size = SIZES.get(t)
            if t == "heading":
                size = SIZES["heading"].get(block.get("level", 1), 20)
        if not text.strip():
            y += LINE / 2
            continue
        lines = _wrap(text, width, size or 16)
        block_type = "note" if t in ("callout", "code", "database",
                                     "table") else "text"
        el = {"id": eid, "type": block_type, "x": MARGIN, "y": y,
              "width": width, "height": max(LINE, len(lines) * LINE),
              "text": text, "fontSize": size or 16, "opacity": 100,
              "strokeColor": "#1e1e1e", "spans": _spans(block)}
        if block_type == "note":
            el["backgroundColor"] = {
                "callout": "#fff3bf", "code": "#f1f3f5",
                "table": "#f8f9fa", "database": "#f1f3f5"}.get(
                    t, "#f8f9fa")
        if t == "heading":
            el["spans"] = [dict(sp, bold=True) if not sp.get("bold")
                           else sp for sp in el["spans"]]
        if t == "quote":
            el["spans"] = [dict(sp, italic=True) if not sp.get("italic")
                           else sp for sp in el["spans"]]
        elements.append(el)
        y += el["height"] + 12
    if report is not None and n:
        report.approx("layout", "%d block(s) laid out top to bottom "
                      "at the page width; wrapping and font metrics "
                      "are reach's own" % n)
    return elements
