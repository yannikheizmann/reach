"""InkML and SVG (read/write): the W3C ink interchange and the
format every browser draws."""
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

    def test_svg_round_trip_restores_each_element(self):
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "layout": "canvas", "elements": [
                           {"id": "s", "type": "freedraw",
                            "x": 0, "y": 0, "width": 0, "height": 0,
                            "strokeColor": "#1e1e1e",
                            "backgroundColor": "transparent",
                            "strokeWidth": 2, "opacity": 100,
                            "points": [[10, 10], [50, 40], [90, 10]]},
                           {"id": "r", "type": "rectangle", "x": 20,
                            "y": 60, "width": 80, "height": 40,
                            "strokeColor": "#2563eb",
                            "backgroundColor": "#dbeafe",
                            "strokeWidth": 2, "opacity": 100},
                           {"id": "t", "type": "text", "x": 20,
                            "y": 120, "width": 200, "height": 20,
                            "text": "hello", "fontSize": 16},
                           {"id": "a", "type": "arrow", "x": 300,
                            "y": 40, "width": 100, "height": 0,
                            "points": [[0, 0], [100, 0]]}]}]})
        out = os.path.join(self.tmp, "round.svg")
        notes.save(doc, out, "svg")
        back, report = notes.load(out, "svg")
        self.assertEqual([e["id"] for e in back["pages"][0]["elements"]],
                         ["s", "r", "t", "a"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("round-trip elements", "exact"), caps)

    def test_foreign_svg_is_read_approximately(self):
        p = os.path.join(self.tmp, "foreign.svg")
        open(p, "w").write(
            '<svg xmlns="http://www.w3.org/2000/svg" width="400" '
            'height="300" viewBox="0 0 400 300">'
            '<rect x="10" y="10" width="80" height="40" '
            'fill="#ff0000" stroke="#000000" stroke-width="2"/>'
            '<ellipse cx="200" cy="60" rx="40" ry="20" fill="none" '
            'stroke="#00ff00" stroke-width="3"/>'
            '<path d="M 20 120 L 100 120 L 140 160 Z" fill="#0000ff" '
            'stroke="black"/>'
            '<text x="20" y="220" font-size="20" fill="#333333">'
            'foreign text</text></svg>')
        doc, report = notes.load(p, "svg")
        kinds = [e["type"] for e in doc["pages"][0]["elements"]]
        self.assertEqual(kinds, ["rectangle", "ellipse", "path", "text"])
        self.assertEqual(doc["pages"][0]["page"],
                         {"width": 400.0, "height": 300.0})
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("svg geometry", "approx"), caps)
        self.assertIn(("text metrics", "approx"), caps)


if __name__ == "__main__":
    unittest.main()
