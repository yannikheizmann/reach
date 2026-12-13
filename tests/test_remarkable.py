"""reMarkable v6: strokes with stored widths, colours, pages."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "remarkable")


class Remarkable(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-rm-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.page = os.path.join(self.tmp, "page.rm")
        shutil.copyfile(os.path.join(FIX, "page.rm"), self.page)

    def test_strokes_widths_colours_and_pages(self):
        doc, report = notes.load(self.page, "remarkable")
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 1620, "height": 2160})
        els = page["elements"]
        self.assertEqual(len(els), 2)          # the eraser is skipped
        ink = els[0]
        self.assertEqual(ink["pen"]["kind"], "fineliner")
        self.assertEqual(ink["widths"], [2.0, 2.0, 2.0])
        self.assertEqual(ink["points"][0], [100.0, 100.0])
        self.assertEqual(ink["strokeColor"], "#000000")
        marker = els[1]
        self.assertTrue(marker["pen"]["highlighter"])
        self.assertEqual(marker["strokeColor"], "#ffed75")
        self.assertEqual(marker["widths"][0], 30.0)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("palette", "approx"), caps)
        self.assertIn(("templates", "lost"), caps)
        self.assertIn(("layers", "lost"), caps)
        # the fixture carries a block kind reach does not read
        self.assertIn(("objects", "lost"), caps)

    def test_a_notebook_folder_keeps_its_order_and_template(self):
        doc, report = notes.load(os.path.join(FIX, "notebook"),
                                 "remarkable")
        self.assertEqual(doc["title"], "Lecture notes")
        self.assertEqual(len(doc["pages"]), 1)
        self.assertEqual(doc["pages"][0]["ruling"], "dotted")
        self.assertEqual(len(doc["pages"][0]["elements"]), 2)

    def test_the_header_is_the_detection(self):
        self.assertEqual(notes.registry.detect(self.page).name,
                         "remarkable")

    def test_a_plain_file_is_refused(self):
        p = os.path.join(self.tmp, "not.rm")
        open(p, "wb").write(b"hello")
        with self.assertRaises(model.NoteError):
            notes.load(p, "remarkable")


if __name__ == "__main__":
    unittest.main()
