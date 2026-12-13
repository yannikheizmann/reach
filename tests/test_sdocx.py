"""Samsung Notes .sdocx: page geometry, layers, stroke objects."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "sdocx")


class Sdocx(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-sdocx-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "note.sdocx")
        shutil.copyfile(os.path.join(FIX, "note.sdocx"), self.path)

    def test_page_geometry_stroke_colour_and_widths(self):
        doc, report = notes.load(self.path, "sdocx")
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 1404.0,
                                        "height": 1872.0})
        els = page["elements"]
        self.assertEqual(len(els), 1)
        ink = els[0]
        self.assertEqual(ink["strokeColor"], "#ff0000")
        self.assertEqual(ink["points"], [[10.0, 10.0], [40.0, 50.0]])
        self.assertEqual(ink["widths"], [2.0, 2.8])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("objects", "lost"), caps)      # the text object
        self.assertIn(("pen names", "lost"), caps)
        self.assertIn(("page templates", "lost"), caps)

    def test_detection_needs_a_page_member(self):
        self.assertEqual(notes.registry.detect(self.path).name, "sdocx")
        import zipfile
        p = os.path.join(self.tmp, "empty.sdocx")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("end_tag.bin", b"x")
        with self.assertRaises(model.NoteError):
            notes.load(p, "sdocx")


if __name__ == "__main__":
    unittest.main()
