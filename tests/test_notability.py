"""Classic Notability (.note): the NSKeyedArchiver archive."""
import os
import shutil
import tempfile
import unittest

from reach import notes

FIX = os.path.join(os.path.dirname(__file__), "fixtures")


class Notability(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-nb-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "archive.note")
        shutil.copyfile(os.path.join(FIX, "notability", "archive.note"),
                        self.path)

    def test_strokes_widths_and_translucent_colour(self):
        doc, report = notes.load(self.path, "notability")
        els = doc["pages"][0]["elements"]
        self.assertEqual(len(els), 2)
        self.assertEqual(els[0]["points"], [[10.0, 10.0], [40.0, 50.0]])
        self.assertEqual(els[0]["strokeWidth"], 3.0)
        self.assertEqual(els[1]["strokeColor"], "#ffff00")
        self.assertEqual(els[1]["opacity"], 39)
        self.assertTrue(els[1]["pen"]["highlighter"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("fractional widths", "lost"), caps)
        self.assertIn(("objects", "lost"), caps)


if __name__ == "__main__":
    unittest.main()
