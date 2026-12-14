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
        self.assertEqual(len(els), 3)          # two strokes and text
        self.assertEqual(els[0]["type"], "text")
        self.assertEqual(els[0]["text"], "typed text")
        ink = els[1]
        self.assertEqual(ink["pen"]["kind"], "fineliner")
        self.assertEqual(ink["widths"], [2.0, 2.0, 2.0])
        self.assertEqual(ink["points"][0], [100.0, 100.0])
        self.assertEqual(ink["strokeColor"], "#000000")
        marker = els[2]
        self.assertTrue(marker["pen"]["highlighter"])
        self.assertEqual(marker["strokeColor"], "#ffed75")
        self.assertEqual(marker["widths"][0], 30.0)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("palette", "approx"), caps)
        self.assertIn(("templates", "lost"), caps)
        self.assertIn(("layers", "lost"), caps)


    def test_a_notebook_folder_keeps_its_order_and_template(self):
        doc, report = notes.load(os.path.join(FIX, "notebook"),
                                 "remarkable")
        self.assertEqual(doc["title"], "Lecture notes")
        self.assertEqual(len(doc["pages"]), 1)
        self.assertEqual(doc["pages"][0]["ruling"], "dotted")
        self.assertEqual(len(doc["pages"][0]["elements"]), 3)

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
                       "layout": "canvas", "ruling": "dotted",
                       "elements": [
                           {"id": "s", "type": "freedraw", "x": 0,
                            "y": 0, "width": 0, "height": 0,
                            "strokeColor": "#c0392b",
                            "backgroundColor": "transparent",
                            "strokeWidth": 3, "opacity": 100,
                            "points": [[10, 10], [40, 50],
                                      [80, 20]],
                            "widths": [1.0, 2.0, 1.5],
                            "pressures": [0.3, 0.6, 0.4]},
                           {"id": "r", "type": "rectangle", "x": 100,
                            "y": 20, "width": 40, "height": 30,
                            "strokeColor": "#2563eb",
                            "backgroundColor": "transparent",
                            "strokeWidth": 2, "opacity": 100},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 100, "text": "a note",
                            "fontSize": 16}]}, second]})

    def test_a_canvas_notebook_round_trips_through_the_sidecar(self):
        out = os.path.join(self.tmp, "notebook")
        notes.save(self._doc(), out, "remarkable")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "remarkable")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual(back["pages"][0]["ruling"], "dotted")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_notebook_holds_the_strokes(self):
        out = os.path.join(self.tmp, "visible")
        notes.save(self._doc(), out, "remarkable")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "remarkable")
        self.assertEqual(len(back["pages"]), 2)
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertIn("freedraw", kinds)
        self.assertIn("text", kinds)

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
