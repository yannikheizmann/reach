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
        self.assertIn(("erase masks", "lost"), caps)
        self.assertIn(("geometry", "approx"), caps)

    def test_text_images_notes_audio_and_pdf_paper(self):
        path = os.path.join(self.tmp, "media.ntb")
        shutil.copyfile(os.path.join(FIX, "media.ntb"), path)
        doc, report = notes.load(path, "ntb")
        page = doc["pages"][0]
        self.assertEqual(page["background"]["type"], "pdf")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, page["background"]["file"])))
        self.assertIn("modern flow text",
                      page["blocks"][0]["spans"][0]["text"])
        kinds = {e["type"]: e for e in page["elements"]}
        self.assertIn("image", kinds)
        self.assertIn("note", kinds)
        self.assertIn("audio", kinds)
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["image"]["file"])))
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, kinds["audio"]["file"])))
        caps = {(entry["capability"], entry["status"])
                for entry in report.entries}
        for capability in ("text", "images", "pdf paper", "audio"):
            self.assertIn((capability, "exact"), caps)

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
                            "points": [[100, 100], [140, 150],
                                      [180, 120]],
                            "widths": [1.0, 2.0, 1.5]},
                           {"id": "r", "type": "rectangle", "x": 220,
                            "y": 100, "width": 40, "height": 30,
                            "strokeColor": "#2563eb",
                            "backgroundColor": "transparent",
                            "strokeWidth": 2, "opacity": 100},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 200, "text": "a note",
                            "fontSize": 16}]}]})

    def test_a_canvas_round_trips_through_the_sidecar(self):
        out = os.path.join(self.tmp, "back.ntb")
        notes.save(self._doc(), out, "ntb")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "ntb")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_bundle_holds_the_strokes(self):
        out = os.path.join(self.tmp, "visible.ntb")
        notes.save(self._doc(), out, "ntb")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "ntb")
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertTrue(all(k == "freedraw" for k in kinds))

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
