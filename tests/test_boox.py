"""Onyx Boox `.note`: a zip of protobuf metadata and big-endian points."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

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
        self.assertIn(("pen types", "approx"), caps)
        self.assertIn(("images", "lost"), caps)

    def _doc(self):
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
                            "widths": [1.0, 2.0, 1.5],
                            "pressures": [0.3, 0.6, 0.4]},
                           {"id": "r", "type": "rectangle", "x": 100,
                            "y": 20, "width": 40, "height": 30,
                            "strokeColor": "#2563eb",
                            "backgroundColor": "transparent",
                            "strokeWidth": 2, "opacity": 100},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 100, "text": "a note",
                            "fontSize": 16}]}]})

    def test_a_canvas_round_trips_through_the_sidecar(self):
        out = os.path.join(self.tmp, "back.note")
        notes.save(self._doc(), out, "boox")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "boox")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_archive_holds_the_strokes_and_text(self):
        out = os.path.join(self.tmp, "visible.note")
        notes.save(self._doc(), out, "boox")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "boox")
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertIn("text", kinds)
        self.assertIn("a note", [e.get("text") for e in
                                 back["pages"][0]["elements"]
                                 if e["type"] == "text"])

    def test_layers_templates_cover_and_resources_round_trip(self):
        for name in ("photo.png", "paper.pdf"):
            shutil.copyfile(os.path.join(FIX, name),
                            os.path.join(self.tmp, name))
        with open(os.path.join(self.tmp, "voice.m4a"), "wb") as handle:
            handle.write(b"ID3 audio fixture")
        doc = model.new_document("Boox resources")
        page = doc["pages"][0]
        page["page"] = {"width": 800, "height": 1000}
        page["ruling"] = "dotted"
        page["layers"] = ["Layer 1", "Layer 2"]
        page["cover"] = {"file": "photo.png"}
        page["background"] = {"type": "pdf", "file": "paper.pdf",
                              "page": 1}
        page["elements"] = [
            {"id": "i", "type": "image", "x": 10, "y": 10,
             "width": 80, "height": 60, "file": "photo.png"},
            {"id": "a", "type": "audio", "x": 10, "y": 100,
             "width": 80, "height": 30, "file": "voice.m4a"},
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "strokeColor": "#c0392b",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [80, 80]]}]
        out = os.path.join(self.tmp, "resources.note")
        notes.save(model.validate(doc), out, "boox")
        os.remove(out + ".reachmeta.json")
        back, report = notes.load(out, "boox")
        page = back["pages"][0]
        self.assertEqual(page["ruling"], "dotted")
        self.assertEqual(page["layers"], ["Layer 1", "Layer 2"])
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, page["cover"]["file"])))
        self.assertEqual(page["background"]["type"], "pdf")
        kinds = [e["type"] for e in page["elements"]]
        self.assertIn("image", kinds)
        self.assertIn("audio", kinds)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("layers", "exact"), caps)
        self.assertIn(("templates", "exact"), caps)

    def test_the_note_extension_dispatches_on_content(self):
        self.assertEqual(notes.registry.detect(self.path).name, "boox")
        nb = os.path.join(FIX, "notability", "archive.note")
        self.assertEqual(notes.registry.detect(nb).name, "notability")


if __name__ == "__main__":
    unittest.main()
