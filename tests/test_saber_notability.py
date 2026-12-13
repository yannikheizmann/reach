"""Saber (.sbn2) and Notability legacy (.note): two more ink formats
read through their documented structure."""
import os
import shutil
import tempfile
import unittest

from reach import notes

FIX = os.path.join(os.path.dirname(__file__), "fixtures")


class Saber(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-saber-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "page.sbn2")
        shutil.copyfile(os.path.join(FIX, "saber", "page.sbn2"),
                        self.path)

    def test_pages_strokes_pressure_and_text(self):
        doc, report = notes.load(self.path, "saber")
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": 1000, "height": 1400})
        inks = [e for e in page["elements"] if e["type"] == "freedraw"]
        self.assertEqual(len(inks), 2)
        pen = inks[0]
        self.assertEqual(pen["pen"]["kind"], "fountain-pen")
        self.assertEqual(pen["pressures"], [0.2, 0.8, 0.5])
        self.assertEqual(pen["strokeColor"], "#ff0000")
        marker = inks[1]
        self.assertTrue(marker["pen"]["highlighter"])
        self.assertEqual(marker["strokeColor"], "#ffff00")
        self.assertEqual(marker["opacity"], 40)
        words = [e["text"] for e in page["elements"]
                 if e["type"] == "text"]
        self.assertEqual(words, ["Stability", "a line"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("width", "approx"), caps)

    def test_a_sba_zip_reads_too(self):
        import zipfile
        p = os.path.join(self.tmp, "x.sba")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("main.sbn2", open(self.path, "rb").read())
        doc, _ = notes.load(p, "saber")
        self.assertEqual(len(doc["pages"][0]["elements"]), 4)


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

    def test_a_modern_ntb_is_refused_with_its_route(self):
        import zipfile
        p = os.path.join(self.tmp, "modern.ntb")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("noteBundle", b"flatbuffers")
        with self.assertRaises(Exception) as ctx:
            notes.load(p, "notability")
        self.assertIn("PDF", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
