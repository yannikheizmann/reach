"""Nebo .nebo: BINK v5 ink container, CC0 sample and reach writer."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "nebo")


class Nebo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-nebo-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(
            self.tmp, "nebo-ipad-pen-highlighter.nebo")
        shutil.copyfile(os.path.join(
            FIX, "nebo-ipad-pen-highlighter.nebo"), self.path)

    def test_the_cc0_sample_reads_two_strokes(self):
        doc, report = notes.load(self.path, "nebo")
        self.assertEqual(doc["title"], "My folder")
        self.assertEqual(len(doc["pages"]), 1)
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 595.28,
                                        "height": 841.89})
        elements = page["elements"]
        self.assertEqual(len(elements), 2)
        pen, highlighter = elements
        self.assertEqual(pen["strokeColor"], "#000000")
        self.assertAlmostEqual(pen["strokeWidth"], 0.709, places=3)
        self.assertEqual(pen["opacity"], 100)
        self.assertEqual(len(pen["points"]), 280)
        self.assertFalse(pen["pen"]["highlighter"])
        self.assertEqual(highlighter["strokeColor"], "#ffdd33")
        self.assertAlmostEqual(highlighter["strokeWidth"], 14.173,
                               places=3)
        self.assertEqual(highlighter["opacity"], 40)
        self.assertTrue(highlighter["pen"]["highlighter"])
        self.assertEqual(len(highlighter["points"]), 178)
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        self.assertIn(("ink", "exact"), caps)

    def test_a_reach_document_round_trips_through_the_writer(self):
        doc = model.new_document("nebo writer")
        page = doc["pages"][0]
        page["layout"] = "canvas"
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#123456", "backgroundColor": "transparent",
             "strokeWidth": 2, "opacity": 80,
             "points": [[10, 20], [60, 80], [120, 40]],
             "pressures": [0.2, 0.5, 0.9]}]
        page["tags"] = ["nebo-tag"]
        page["background"] = {"type": "image", "file": "pic.png"}
        doc = model.validate(doc)
        path = os.path.join(self.tmp, "out.nebo")
        notes.save(doc, path, "nebo")
        self.assertTrue(os.path.isfile(path + ".reachmeta.json"))
        back, _ = notes.load(path, "nebo")
        self.assertEqual(back["title"], "nebo writer")
        self.assertEqual(back["pages"][0]["tags"], ["nebo-tag"])
        self.assertEqual(back["pages"][0]["background"],
                         {"type": "image", "file": "pic.png"})
        os.remove(path + ".reachmeta.json")
        visible, report = notes.load(path, "nebo")
        elements = visible["pages"][0]["elements"]
        self.assertEqual(len(elements), 1)
        self.assertEqual(elements[0]["strokeColor"], "#123456")
        self.assertEqual(elements[0]["opacity"], 80)
        self.assertEqual(len(elements[0]["points"]), 3)
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        self.assertIn(("ink", "exact"), caps)

    def test_detection_is_the_zip_container(self):
        self.assertEqual(notes.registry.detect(self.path).name, "nebo")

    def test_capabilities_include_a_writer(self):
        self.assertIn("write", notes.capabilities()["nebo"])


if __name__ == "__main__":
    unittest.main()
