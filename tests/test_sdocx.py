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
                                      [80, 20]],
                            "widths": [1.0, 2.0, 1.5]},
                           {"id": "r", "type": "rectangle", "x": 100,
                            "y": 20, "width": 40, "height": 30,
                            "strokeColor": "#2563eb",
                            "backgroundColor": "transparent",
                            "strokeWidth": 2, "opacity": 100},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 100, "text": "a note",
                            "fontSize": 16}]}, second]})

    def test_a_canvas_round_trips_through_the_sidecar(self):
        out = os.path.join(self.tmp, "back.sdocx")
        notes.save(self._doc(), out, "sdocx")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "sdocx")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_archive_holds_the_strokes(self):
        out = os.path.join(self.tmp, "visible.sdocx")
        notes.save(self._doc(), out, "sdocx")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "sdocx")
        self.assertEqual(len(back["pages"]), 2)
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertTrue(all(k == "freedraw" for k in kinds))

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
