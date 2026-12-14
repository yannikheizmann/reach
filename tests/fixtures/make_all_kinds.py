"""Build tests/fixtures/all-kinds.goodnotes and mixed-pages.goodnotes.

These archives are written by reach's GoodNotes writer, not by the
app: they are SYNTHETIC fixtures, one object of every kind the
writer emits (strokes with per-point widths, filled and native
shapes, text boxes with runs, a flowing paragraph, an image, a
connector, paper), plus a mixed notebook of several pages. The test
beside them proves the writer/reader pair covers the vocabulary and
that whatever it cannot carry is declared; the app's own acceptance
is a separate, owner-run check (docs/notes-app-acceptance.md).

    uv run python tests/fixtures/make_all_kinds.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from reach import notes  # noqa: E402
from reach.notes import model  # noqa: E402


def png(path, w=64, h=48):
    import struct
    import zlib
    raw = b"".join(b"\x00" + bytes([200, 220, 255] * w)
                   for _ in range(h))

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6))
            + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)


def stroke(i, x, y, colour):
    return {"id": "st%d" % i, "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": colour, "backgroundColor": "transparent",
            "strokeWidth": 2, "opacity": 100,
            "points": [[x, y], [x + 60, y + 40], [x + 140, y + 10],
                       [x + 200, y + 70]],
            "widths": [1.2, 2.6, 1.8, 3.2]}


def text(i, x, y, body, runs=None, flow=None):
    e = {"id": "tx%d" % i, "type": "text", "x": x, "y": y,
         "width": 320, "height": 40, "angle": 0,
         "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
         "strokeWidth": 1, "opacity": 100, "text": body,
         "fontSize": 18}
    if runs:
        e["runs"] = runs
    if flow:
        e["flow"] = flow
    return e


def all_kinds():
    return {
        "type": model.KIND, "version": model.VERSION,
        "title": "Every kind",
        "pages": [{
            "page": {"width": 841.89, "height": 1190.55},
            "layout": "canvas",
            "background": {"type": "pdf", "file": "paper.pdf",
                           "page": 1},
            "elements": [
                stroke(1, 40, 40, "#1e1e1e"),
                stroke(2, 300, 40, "#c0392b"),
                {"id": "pf", "type": "path", "x": 0, "y": 0,
                 "width": 0, "height": 0, "angle": 0,
                 "strokeColor": "#1e1e1e",
                 "backgroundColor": "#f7ca1d", "fillOpacity": 10,
                 "strokeWidth": 2, "opacity": 100, "closed": True,
                 "points": [[60, 200], [260, 200], [260, 320],
                            [60, 320], [60, 200]],
                 "widths": [2, 2, 2, 2, 2]},
                {"id": "rc", "type": "rectangle", "x": 320, "y": 200,
                 "width": 160, "height": 90, "angle": 0,
                 "strokeColor": "#2563eb",
                 "backgroundColor": "#dbeafe", "fillOpacity": 40,
                 "strokeWidth": 2, "opacity": 100},
                {"id": "el", "type": "ellipse", "x": 520, "y": 200,
                 "width": 140, "height": 90, "angle": 0,
                 "strokeColor": "#2E6B46",
                 "backgroundColor": "transparent", "strokeWidth": 2,
                 "opacity": 100},
                {"id": "di", "type": "diamond", "x": 680, "y": 200,
                 "width": 110, "height": 90, "angle": 0,
                 "strokeColor": "#7B2E33",
                 "backgroundColor": "transparent", "strokeWidth": 2,
                 "opacity": 100},
                text(1, 60, 380, "plain typed",
                     runs=[{"text": "plain ", "size": 18},
                           {"text": "bold", "size": 18, "bold": True},
                           {"text": " italic", "size": 18,
                            "italic": True}]),
                text(2, 60, 460, "a flowing paragraph",
                     runs=[{"text": "a flowing paragraph", "size": 18}],
                     flow={"index": 0, "indent": 0, "pitch": 24,
                           "marker": ""}),
                {"id": "im", "type": "image", "x": 480, "y": 380,
                 "width": 200, "height": 150, "angle": 0,
                 "opacity": 100, "file": "photo.png"},
                {"id": "ar", "type": "arrow", "x": 60, "y": 560,
                 "width": 240, "height": 0, "angle": 0,
                 "strokeColor": "#1e1e1e",
                 "backgroundColor": "transparent", "strokeWidth": 1.4,
                 "opacity": 100,
                 "points": [[0, 0], [240, 0]]},
                {"id": "ln", "type": "line", "x": 60, "y": 640,
                 "width": 200, "height": 30, "angle": 0,
                 "strokeColor": "#1e1e1e",
                 "backgroundColor": "transparent", "strokeWidth": 1.4,
                 "opacity": 100,
                 "points": [[0, 0], [200, 30]]},
            ],
        }],
    }


def mixed():
    return {
        "type": model.KIND, "version": model.VERSION,
        "title": "Mixed pages",
        "pages": [
            {"page": {"width": 841.89, "height": 1190.55},
             "layout": "canvas", "background": None,
             "elements": [stroke(1, 40, 40, "#1e1e1e"),
                          text(1, 40, 200, "first page")]},
            {"page": {"width": 841.89, "height": 1190.55},
             "layout": "canvas", "background": None,
             "elements": [
                 {"id": "sh", "type": "rectangle", "x": 40, "y": 40,
                  "width": 200, "height": 120, "angle": 0,
                  "strokeColor": "#2563eb", "backgroundColor":
                  "#dbeafe", "fillOpacity": 30, "strokeWidth": 2,
                  "opacity": 100},
                 text(2, 60, 220, "shape on the second")]},
            {"page": {"width": 841.89, "height": 1190.55},
             "layout": "canvas", "background": None, "elements": []},
        ],
    }


def main():
    paper = os.path.join(HERE, "paper.pdf")
    png(os.path.join(HERE, "photo.png"))
    from reach.notes.pdf_adapter import write_pdf
    write_pdf(model.new_document("paper"), paper)
    for name, doc in (("all-kinds.goodnotes", all_kinds()),
                      ("mixed-pages.goodnotes", mixed())):
        path = os.path.join(HERE, name)
        report = notes.save(model.validate(doc), path, "goodnotes")
        back, rep = notes.load(path, "goodnotes")
        kinds = [e["type"] for p in back["pages"]
                 for e in p["elements"]]
        print("wrote", name, "->", sorted(set(kinds)), "|",
              rep.summary())


if __name__ == "__main__":
    main()
