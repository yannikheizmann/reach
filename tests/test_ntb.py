"""Modern Notability .ntb: FlatBuffers op log, Bézier chains."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "ntb")


class Ntb(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-ntb-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "note.ntb")
        shutil.copyfile(os.path.join(FIX, "note.ntb"), self.path)

    def test_stroke_colour_widths_and_curve(self):
        doc, report = notes.load(self.path, "ntb")
        els = doc["pages"][0]["elements"]
        self.assertEqual(len(els), 1)
        ink = els[0]
        self.assertEqual(ink["type"], "freedraw")
        self.assertEqual(ink["strokeColor"], "#000000")
        self.assertEqual(ink["widths"][:2], [2.0, 2.0])
        # the cubic is flattened at four samples per segment
        self.assertEqual(len(ink["points"]), 4)
        self.assertGreater(ink["points"][0][0], 100)
        self.assertEqual(ink["points"][-1][1], 100.0)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("operations", "lost"), caps)
        self.assertIn(("objects", "lost"), caps)
        self.assertIn(("geometry", "approx"), caps)

    def test_detection_reads_the_bundle_not_the_extension(self):
        self.assertEqual(notes.registry.detect(self.path).name, "ntb")

    def test_a_zip_without_a_bundle_is_refused(self):
        import zipfile
        p = os.path.join(self.tmp, "empty.ntb")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("version", "1")
        with self.assertRaises(model.NoteError):
            notes.load(p, "ntb")


if __name__ == "__main__":
    unittest.main()
