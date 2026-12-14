"""Noteful .noteful: TLV container, synthetic fixture and reach writer."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "noteful")


class Noteful(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-noteful-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "ink.noteful")
        shutil.copyfile(os.path.join(FIX, "ink.noteful"), self.path)

    def test_the_synthetic_notebook_reads_pen_and_highlighter(self):
        doc, report = notes.load(self.path, "noteful")
        self.assertEqual(doc["title"], "Noteful Ink")
        self.assertEqual(len(doc["pages"]), 1)
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 595.28,
                                        "height": 841.89})
        self.assertEqual(page["ruling"], "grid")
        elements = page["elements"]
        self.assertEqual(len(elements), 2)
        pen, highlighter = elements
        self.assertEqual(pen["strokeColor"], "#c0392b")
        self.assertEqual(pen["opacity"], 100)
        self.assertAlmostEqual(pen["strokeWidth"], 2.0, places=2)
        self.assertFalse(pen["pen"]["highlighter"])
        self.assertEqual(highlighter["strokeColor"], "#ffdd33")
        self.assertEqual(highlighter["opacity"], 40)
        self.assertTrue(highlighter["pen"]["highlighter"])
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        self.assertIn(("ink", "exact"), caps)

    def test_a_reach_document_round_trips_through_the_writer(self):
        doc = model.new_document("noteful writer")
        page = doc["pages"][0]
        page["layout"] = "canvas"
        page["ruling"] = "ruled"
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#123456", "backgroundColor": "transparent",
             "strokeWidth": 2, "opacity": 80,
             "points": [[10, 20], [60, 80], [120, 40]],
             "pressures": [0.2, 0.5, 0.9]}]
        page["tags"] = ["noteful-tag"]
        doc = model.validate(doc)
        path = os.path.join(self.tmp, "out.noteful")
        notes.save(doc, path, "noteful")
        self.assertTrue(os.path.isfile(path + ".reachmeta.json"))
        back, _ = notes.load(path, "noteful")
        self.assertEqual(back["title"], "noteful writer")
        self.assertEqual(back["pages"][0]["tags"], ["noteful-tag"])
        self.assertEqual(back["pages"][0]["ruling"], "ruled")
        os.remove(path + ".reachmeta.json")
        visible, report = notes.load(path, "noteful")
        elements = visible["pages"][0]["elements"]
        self.assertEqual(len(elements), 1)
        self.assertEqual(elements[0]["strokeColor"], "#123456")
        self.assertEqual(elements[0]["opacity"], 80)
        self.assertEqual(visible["pages"][0]["ruling"], "ruled")
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        self.assertIn(("ink", "exact"), caps)

    def test_pdf_paper_round_trips_without_the_sidecar(self):
        shutil.copyfile(os.path.join(
            os.path.dirname(FIX), "paper.pdf"),
            os.path.join(self.tmp, "paper.pdf"))
        doc = model.new_document("Noteful PDF")
        page = doc["pages"][0]
        page["background"] = {"type": "pdf", "file": "paper.pdf",
                              "page": 1}
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [80, 80]]}]
        out = os.path.join(self.tmp, "paper.noteful")
        notes.save(model.validate(doc), out, "noteful")
        os.remove(out + ".reachmeta.json")
        back, report = notes.load(out, "noteful")
        self.assertEqual(back["pages"][0]["background"]["type"], "pdf")
        self.assertEqual(back["pages"][0]["background"]["page"], 1)
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        self.assertIn(("pdf paper", "exact"), caps)

    def test_detection_is_the_container_magic(self):
        self.assertEqual(notes.registry.detect(self.path).name,
                         "noteful")

    def test_capabilities_include_a_writer(self):
        self.assertIn("write", notes.capabilities()["noteful"])


if __name__ == "__main__":
    unittest.main()
