"""Classic Notability (.note): the NSKeyedArchiver archive."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures")


class Notability(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-nb-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "archive.note")
        shutil.copyfile(os.path.join(FIX, "notability", "archive.note"),
                        self.path)
        for name in ("photo.png", "paper.pdf"):
            shutil.copyfile(os.path.join(FIX, name),
                            os.path.join(self.tmp, name))
        with open(os.path.join(self.tmp, "voice.m4a"), "wb") as handle:
            handle.write(b"reach audio fixture")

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
                            "points": [[10, 10], [40, 50], [80, 20]],
                            "widths": [1.0, 2.0, 1.5]},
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
        report = notes.save(self._doc(), out, "notability")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, read = notes.load(out, "notability")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in read.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_archive_holds_the_strokes(self):
        out = os.path.join(self.tmp, "visible.note")
        notes.save(self._doc(), out, "notability")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "notability")
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertIn("freedraw", kinds)
        self.assertIn("text", kinds)

    def test_text_images_notes_audio_and_pdf_paper(self):
        path = os.path.join(self.tmp, "media.note")
        shutil.copyfile(os.path.join(FIX, "notability", "media.note"),
                        path)
        doc, report = notes.load(path, "notability")
        page = doc["pages"][0]
        self.assertEqual(page["background"]["type"], "pdf")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, page["background"]["file"])))
        self.assertEqual(page["blocks"][0]["spans"][0]["text"],
                         "typed flow text")
        kinds = {e["type"]: e for e in page["elements"]}
        self.assertEqual(kinds["text"]["text"], "a text box")
        self.assertEqual(kinds["note"]["backgroundColor"], "#fff48e")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["image"]["file"])))
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["audio"]["file"])))
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        for capability in ("text", "images", "pdf paper", "audio"):
            self.assertIn((capability, "exact"), caps)

    def test_a_reach_document_writes_text_images_notes_audio_and_paper(self):
        doc = self._doc()
        page = doc["pages"][0]
        page["elements"].extend([
            {"id": "i", "type": "image", "x": 40, "y": 300,
             "width": 40, "height": 30, "file": "photo.png"},
            {"id": "n", "type": "note", "x": 100, "y": 300,
             "width": 80, "height": 40, "backgroundColor": "#fff48e",
             "text": ""},
            {"id": "a", "type": "audio", "x": 200, "y": 300,
             "width": 80, "height": 30, "file": "voice.m4a"}])
        page["background"] = {"type": "pdf", "file": "paper.pdf",
                              "page": 1}
        doc = model.validate(doc)
        out = os.path.join(self.tmp, "objects.note")
        notes.save(doc, out, "notability")
        back, report = notes.load(out, "notability")
        page = back["pages"][0]
        kinds = {e["type"]: e for e in page["elements"]}
        self.assertEqual(kinds["text"]["text"], "a note")
        self.assertEqual(kinds["note"]["backgroundColor"], "#fff48e")
        self.assertEqual(page["background"]["type"], "pdf")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["image"]["file"])))
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["audio"]["file"])))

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
        self.assertIn(("fractional widths", "approx"), caps)
        self.assertIn(("opaque channels", "approx"), caps)


if __name__ == "__main__":
    unittest.main()
