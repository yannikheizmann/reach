"""Onyx Boox `.note`: a zip of protobuf metadata and big-endian points."""
import os
import shutil
import tempfile
import unittest

from reach import notes

FIX = os.path.join(os.path.dirname(__file__), "fixtures")


class Boox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-boox-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "note.note")
        shutil.copyfile(os.path.join(FIX, "boox", "note.note"),
                        self.path)

    def test_pages_strokes_widths_and_colours(self):
        doc, report = notes.load(self.path, "boox")
        self.assertEqual(doc["title"], "Boox lecture")
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 1860.0,
                                        "height": 2480.0})
        inks = [e for e in page["elements"] if e["type"] == "freedraw"]
        self.assertEqual(len(inks), 3)
        pen = inks[0]
        self.assertEqual(pen["pen"]["kind"], "ballpoint")
        self.assertEqual(pen["strokeColor"], "#000000")
        self.assertEqual(pen["widths"], [2.0, 2.0, 2.0])
        self.assertEqual(pen["points"][1], [40.0, 50.0])
        marker = inks[1]
        self.assertTrue(marker["pen"]["highlighter"])
        self.assertEqual(marker["strokeColor"], "#ffff00")
        self.assertEqual(marker["opacity"], 40)
        self.assertAlmostEqual(marker["widths"][0], 15.938, places=2)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("templates", "lost"), caps)
        self.assertIn(("pen types", "approx"), caps)
        self.assertIn(("images", "lost"), caps)

    def test_the_note_extension_dispatches_on_content(self):
        self.assertEqual(notes.registry.detect(self.path).name, "boox")
        nb = os.path.join(FIX, "notability", "archive.note")
        self.assertEqual(notes.registry.detect(nb).name, "notability")


if __name__ == "__main__":
    unittest.main()
