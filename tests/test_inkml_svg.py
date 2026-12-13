"""InkML (read/write) and SVG (write): the W3C ink interchange and
the format every browser draws."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

INK = """<?xml version="1.0"?><ink xmlns="http://www.w3.org/2003/InkML">
<traceFormat><channel name="X" type="decimal"/>
<channel name="Y" type="decimal"/><channel name="T" type="decimal"/>
<channel name="F" type="decimal"/></traceFormat>
<trace>10 10 0 0.2 40 50 10 0.8 80 30 20 0.5</trace>
<trace>20 60 0 0.1 60 90 10 0.4</trace></ink>"""


class Inkml(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-inkml-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "ink.inkml")
        open(self.path, "w").write(INK)

    def test_traces_become_strokes_with_widths(self):
        doc, report = notes.load(self.path, "inkml")
        els = doc["pages"][0]["elements"]
        self.assertEqual(len(els), 2)
        self.assertEqual(els[0]["points"],
                         [[10, 10], [40, 50], [80, 30]])
        self.assertEqual(len(els[0]["widths"]), 3)
        self.assertGreater(els[0]["widths"][1], els[0]["widths"][0])

    def test_a_round_trip_keeps_the_points(self):
        doc, _ = notes.load(self.path, "inkml")
        out = os.path.join(self.tmp, "back.inkml")
        notes.save(doc, out, "inkml")
        back, _ = notes.load(out, "inkml")
        self.assertEqual([e["points"] for e in back["pages"][0]
                          ["elements"]],
                         [e["points"] for e in doc["pages"][0]
                          ["elements"]])


class Svg(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-svg-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_elements_and_a_flow_note_become_svg(self):
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "layout": "flow",
                       "blocks": [{"type": "heading", "level": 1,
                                   "spans": [{"text": "Stability"}]},
                                  {"type": "paragraph",
                                   "spans": [{"text": "replans"}]}],
                       "elements": [
                           {"id": "r", "type": "rectangle", "x": 10,
                            "y": 10, "width": 50, "height": 40},
                           {"id": "a", "type": "arrow", "x": 0, "y": 0,
                            "width": 0, "height": 0,
                            "points": [[10, 10], [90, 60]]}]}]})
        out = os.path.join(self.tmp, "x.svg")
        report = notes.save(doc, out, "svg")
        svg = open(out).read()
        for want in ("<rect", "<path", "<text", "Stability", "replans"):
            self.assertIn(want, svg)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("layout", "approx"), caps)
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])

    def test_svg_is_write_only(self):
        with self.assertRaises(model.NoteError):
            notes.load(os.path.join(self.tmp, "x.svg"), "svg")


if __name__ == "__main__":
    unittest.main()
