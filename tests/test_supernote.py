"""Supernote .note: footer-first container, PNG layers and payload."""
import os
import tempfile
import unittest

from reach import notes
from reach.notes import model


class Supernote(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-sn-")
        self.addCleanup(__import__("shutil").rmtree, self.tmp, True)

    def _doc(self):
        second = {"page": {"width": 500, "height": 700},
                  "layout": "canvas", "elements": [
                      {"id": "s2", "type": "freedraw", "x": 0, "y": 0,
                       "width": 0, "height": 0, "angle": 0,
                       "strokeColor": "#1e1e1e",
                       "backgroundColor": "transparent",
                       "strokeWidth": 2, "opacity": 100,
                       "points": [[5, 5], [50, 50]]}]}
        return model.validate({
            "type": model.KIND, "version": model.VERSION,
            "title": "Written back",
            "pages": [{"page": {"width": 600, "height": 800},
                       "layout": "canvas", "elements": [
                           {"id": "s", "type": "freedraw", "x": 0,
                            "y": 0, "width": 0, "height": 0,
                            "strokeColor": "#c0392b",
                            "backgroundColor": "transparent",
                            "strokeWidth": 3, "opacity": 100,
                            "points": [[10, 10], [40, 50],
                                      [80, 20]]},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 100, "text": "a note",
                            "fontSize": 16}]}, second]})

    def test_a_canvas_round_trips_through_the_png_payload(self):
        out = os.path.join(self.tmp, "note.note")
        report = notes.save(self._doc(), out, "supernote")
        self.assertTrue(open(out, "rb").read().startswith(
            b"noteSN_FILE_VER_"))
        back, read = notes.load(out, "supernote")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]], ["freedraw", "text"])
        self.assertEqual([e["type"] for e in back["pages"][1]
                          ["elements"]], ["freedraw"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)
        caps = {(e["capability"], e["status"]) for e in read.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)

    def test_detection_reads_the_signature(self):
        out = os.path.join(self.tmp, "note.note")
        notes.save(self._doc(), out, "supernote")
        self.assertEqual(notes.registry.detect(out).name, "supernote")


if __name__ == "__main__":
    unittest.main()
