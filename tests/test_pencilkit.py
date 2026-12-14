"""Apple PencilKit: channels, per-point widths and pressure."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "pencilkit")


class PencilKit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-pk-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "ink.pkdrawing")
        shutil.copyfile(os.path.join(FIX, "ink.pkdrawing"), self.path)

    def test_channels_become_points_widths_and_pressure(self):
        doc, report = notes.load(self.path, "pencilkit")
        page = doc["pages"][0]
        els = page["elements"]
        self.assertEqual(len(els), 1)
        ink = els[0]
        self.assertEqual(ink["points"], [[10.0, 10.0], [40.0, 50.0],
                                         [70.0, 30.0]])
        self.assertEqual(ink["widths"], [2.4, 2.4, 2.4])
        self.assertEqual(ink["pressures"], [0.5, 0.8, 0.3])
        self.assertEqual(ink["strokeColor"], "#000000")
        self.assertEqual(ink["pen"]["kind"], "pen")
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("nib aspect", "approx"), caps)
        self.assertIn(("erase masks", "lost"), caps)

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
        out = os.path.join(self.tmp, "back.pkdrawing")
        notes.save(self._doc(), out, "pencilkit")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "pencilkit")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["freedraw", "rectangle", "text"])
        self.assertEqual(back["pages"][0]["elements"][0]["widths"],
                         [1.0, 2.0, 1.5])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_the_visible_drawing_holds_the_strokes(self):
        out = os.path.join(self.tmp, "visible.pkdrawing")
        notes.save(self._doc(), out, "pencilkit")
        os.unlink(out + ".reachmeta.json")
        back, _ = notes.load(out, "pencilkit")
        kinds = [e["type"] for e in back["pages"][0]["elements"]]
        self.assertTrue(kinds)
        self.assertTrue(all(k == "freedraw" for k in kinds))

    def test_tilt_channels_round_trip_without_the_sidecar(self):
        doc = model.new_document("tilt")
        page = doc["pages"][0]
        page["elements"] = [{
            "id": "s", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "strokeColor": "#123456",
            "backgroundColor": "transparent", "strokeWidth": 2,
            "opacity": 100,
            "points": [[10, 20], [40, 50], [80, 30]],
            "pressures": [0.2, 0.5, 0.8],
            "azimuths": [0.1, -0.4, 0.7],
            "tilts": [0.8, 0.4, 0.1]}]
        out = os.path.join(self.tmp, "tilt.pkdrawing")
        notes.save(model.validate(doc), out, "pencilkit")
        os.remove(out + ".reachmeta.json")
        back, report = notes.load(out, "pencilkit")
        ink = back["pages"][0]["elements"][0]
        self.assertEqual(ink["azimuths"], [0.1, -0.4, 0.7])
        self.assertEqual(ink["tilts"], [0.8, 0.4, 0.1])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("tilt channels", "exact"), caps)

    def test_detection_is_the_magic(self):
        self.assertEqual(notes.registry.detect(self.path).name,
                         "pencilkit")


if __name__ == "__main__":
    unittest.main()
