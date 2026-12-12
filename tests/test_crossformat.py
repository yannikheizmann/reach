"""Cross-format fidelity: native shapes from hints, arrow heads in
stroke-only formats, pdf backgrounds redrawn, and multi-page foreign
PDFs."""
import os
import re
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-cross-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def path(self, name):
        return os.path.join(self.tmp, name)

    def hinted_doc(self):
        doc = model.new_document("shapes")
        doc["pages"][0]["elements"] = [{
            "id": "box", "type": "path", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#1e1e1e", "backgroundColor": "#f7ca1d",
            "fillOpacity": 10, "strokeWidth": 2, "opacity": 100,
            "closed": True, "shape": "rectangle",
            "points": [[40, 40], [240, 40], [240, 140], [40, 140],
                       [40, 40]],
        }]
        return model.validate(doc)


class NativeShapes(Workspace):
    def test_excalidraw_gets_a_native_rectangle(self):
        p = self.path("a.excalidraw")
        notes.save(self.hinted_doc(), p, "excalidraw")
        back, _ = notes.load(p, "excalidraw")
        shapes = [e for e in back["pages"][0]["elements"]
                  if e["type"] == "rectangle"]
        self.assertEqual(len(shapes), 1)
        e = shapes[0]
        self.assertAlmostEqual(e["x"], 40, 0)
        self.assertAlmostEqual(e["y"], 40, 0)
        self.assertAlmostEqual(e["width"], 200, 0)
        self.assertAlmostEqual(e["height"], 100, 0)
        self.assertEqual(e["backgroundColor"], "#f7ca1d")

    def test_pdf_draws_a_native_rectangle(self):
        p = self.path("a.pdf")
        notes.save(self.hinted_doc(), p, "pdf")
        with open(p, "rb") as f:
            raw = f.read()
        self.assertIn(b" re", raw)          # the rectangle path
        self.assertIn(b"rg", raw)           # with its colours
        self.assertIn(b"S", raw)


class ArrowHeads(Workspace):
    def _doc(self):
        doc = model.new_document("arrow")
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "arrow", "x": 50, "y": 100,
            "width": 200, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor": "transparent",
            "strokeWidth": 2, "opacity": 100,
            "points": [[0, 0], [200, 0]],
        }]
        return model.validate(doc)

    def test_goodnotes_writes_heads_as_strokes(self):
        p = self.path("a.goodnotes")
        r = notes.save(self._doc(), p, "goodnotes")
        self.assertIn("lines/arrows",
                      [e["capability"] for e in r.entries])
        back, _ = notes.load(p, "goodnotes")
        strokes = [e for e in back["pages"][0]["elements"]
                   if e["type"] == "freedraw"]
        self.assertGreaterEqual(len(strokes), 3)

    def test_xournal_writes_heads_as_strokes(self):
        p = self.path("a.xopp")
        notes.save(self._doc(), p, "xournal")
        back, _ = notes.load(p, "xournal")
        strokes = [e for e in back["pages"][0]["elements"]
                   if e["type"] == "freedraw"]
        self.assertEqual(len(strokes), 3)


class PDFBackground(Workspace):
    def _paper(self):
        paper = model.new_document("paper")
        paper["pages"][0]["page"] = {"width": 600, "height": 800}
        paper["pages"][0]["elements"] = [
            {"id": "t", "type": "text", "x": 40, "y": 40,
             "width": 200, "height": 30, "text": "PAPERMARK",
             "fontSize": 24, "strokeColor": "#333333"}]
        p = self.path("paper.pdf")
        notes.save(paper, p, "pdf")
        return p

    def test_the_paper_is_redrawn_for_foreign_viewers(self):
        self._paper()
        doc = model.new_document("bg")
        doc["pages"][0]["page"] = {"width": 600, "height": 800}
        doc["pages"][0]["background"] = {
            "type": "pdf", "file": "paper.pdf", "page": 1}
        doc["pages"][0]["elements"] = [{
            "id": "s", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 2, "opacity": 100,
            "points": [[10, 300], [80, 340]]}]
        p = self.path("note.pdf")
        r = notes.save(doc, p, "pdf")
        with open(p, "rb") as f:
            raw = f.read()
        self.assertIn(b"(PAPERMARK) Tj", raw)
        self.assertIn("pdf background",
                      [e["capability"] for e in r.entries])


class ForeignPages(Workspace):
    def test_every_page_of_a_foreign_pdf_is_read(self):
        doc = model.new_document("two")
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 2, "opacity": 100,
            "points": [[10, 10], [50, 50]]}]
        doc["pages"].append({**doc["pages"][0], "elements": [
            {**doc["pages"][0]["elements"][0], "id": "b"}]})
        p = self.path("two.pdf")
        notes.save(doc, p, "pdf")
        raw = open(p, "rb").read()
        raw = re.sub(rb"% reach-page-z [A-Za-z0-9+/=]+\n", b"", raw)
        open(p, "wb").write(raw)
        back, rep = notes.load(p, "pdf")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual([pg["background"]["page"]
                          for pg in back["pages"]], [1, 2])
        self.assertIn("pages",
                      [e["capability"] for e in rep.entries])


if __name__ == "__main__":
    unittest.main()
