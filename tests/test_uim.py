"""Wacom UIM: a RIFF UINK file with protobuf ink data."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "uim")


class Uim(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-uim-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "ink.uim")
        shutil.copyfile(os.path.join(FIX, "ink.uim"), self.path)

    def test_strokes_colours_widths_and_brush(self):
        doc, report = notes.load(self.path, "uim")
        els = doc["pages"][0]["elements"]
        self.assertEqual(len(els), 2)
        pen = els[0]
        self.assertEqual(pen["pen"]["kind"], "pen")
        self.assertEqual(pen["strokeColor"], "#1e1e1e")
        self.assertEqual(pen["widths"], [2.0, 2.0, 2.0])
        self.assertEqual(pen["points"], [[10.0, 10.0], [40.0, 50.0],
                                         [70.0, 30.0]])
        marker = els[1]
        self.assertTrue(marker["pen"]["highlighter"])
        self.assertIn("highlighter", marker["pen"]["name"])
        self.assertEqual(marker["strokeColor"], "#fff700")
        self.assertEqual(marker["opacity"], 63)
        self.assertEqual(marker["widths"], [12.0, 12.0])
        for cap in ("ink tree", "input data", "knowledge graph"):
            self.assertIn((cap, "lost"),
                          {(e["capability"], e["status"])
                           for e in report.entries})

    def test_detection_is_the_riff_form(self):
        self.assertEqual(notes.registry.detect(self.path).name, "uim")

    def test_a_plain_riff_is_refused(self):
        p = os.path.join(self.tmp, "x.uim")
        open(p, "wb").write(b"RIFF\x10\x00\x00\x00WAVEfmt ")
        with self.assertRaises(model.NoteError):
            notes.load(p, "uim")


if __name__ == "__main__":
    unittest.main()
