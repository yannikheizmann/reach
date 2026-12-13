"""draw.io and tldraw: the two open canvas formats outside JSON
Canvas, one XML with edges bound to shapes, one a snapshot of
shapes with page-space props."""
import base64
import json
import os
import shutil
import tempfile
import unittest
import urllib.parse
import zlib

from reach import notes

PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d494844520000000100000001080200000090"
    "7753de0000000c4944415408d763f8ffff3f0005fe02fea735b24b0000000049"
    "454e44ae426082")

DRAWIO = """<mxfile host="test"><diagram id="p1" name="Page-1">
<mxGraphModel dx="1123" dy="794"><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" value="Stability" style="rounded=0;whiteSpace=wrap;
html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;" vertex="1" parent="1">
<mxGeometry x="40" y="40" width="160" height="80" as="geometry"/></mxCell>
<mxCell id="b" value="ellipse" style="ellipse;whiteSpace=wrap;html=1;"
vertex="1" parent="1"><mxGeometry x="240" y="40" width="120"
height="80" as="geometry"/></mxCell>
<mxCell id="c" value="dia" style="rhombus;whiteSpace=wrap;html=1;"
vertex="1" parent="1"><mxGeometry x="400" y="40" width="120"
height="80" as="geometry"/></mxCell>
<mxCell id="d" value="a label" style="text;html=1;" vertex="1"
parent="1"><mxGeometry x="40" y="160" width="200" height="30"
as="geometry"/></mxCell>
<mxCell id="e" value="shows" style="endArrow=classic;sketch=1;"
edge="1" parent="1" source="a" target="b"><mxGeometry relative="1"
as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>"""

TLDRAW = {
    "tldrawFileFormatVersion": 1,
    "schema": {"schemaVersion": 2},
    "records": [
        {"typeName": "shape", "id": "shape:a", "type": "geo",
         "props": {"x": 10, "y": 10, "w": 160, "h": 80,
                   "geo": "rectangle", "color": "blue",
                   "fill": "solid", "text": "a box"}},
        {"typeName": "shape", "id": "shape:b", "type": "geo",
         "props": {"x": 200, "y": 10, "w": 120, "h": 80,
                   "geo": "ellipse", "color": "black",
                   "fill": "none"}},
        {"typeName": "shape", "id": "shape:c", "type": "geo",
         "props": {"x": 340, "y": 10, "w": 100, "h": 90,
                   "geo": "triangle", "color": "red",
                   "fill": "none"}},
        {"typeName": "shape", "id": "shape:d", "type": "text",
         "props": {"x": 10, "y": 120, "w": 200, "h": 30,
                   "text": "a label", "color": "black", "size": "m"}},
        {"typeName": "shape", "id": "shape:e", "type": "note",
         "props": {"x": 240, "y": 120, "w": 200, "h": 200,
                   "text": "sticky", "color": "yellow"}},
        {"typeName": "shape", "id": "shape:f", "type": "arrow",
         "props": {"start": {"x": 10, "y": 200},
                   "end": {"x": 200, "y": 200}, "color": "black",
                   "arrowheadEnd": "arrow", "bend": 10}},
        {"typeName": "shape", "id": "shape:g", "type": "draw",
         "props": {"color": "green", "segments": [
             {"points": [{"x": 300, "y": 300}, {"x": 340, "y": 330}]}]}},
        {"typeName": "asset", "id": "asset:1", "type": "image",
         "props": {"src": "data:image/png;base64,"
                   + base64.b64encode(PNG).decode()}},
        {"typeName": "shape", "id": "shape:h", "type": "image",
         "props": {"x": 400, "y": 300, "w": 120, "h": 80,
                   "assetId": "asset:1"}},
        {"typeName": "shape", "id": "shape:i", "type": "video",
         "props": {"x": 0, "y": 400, "w": 10, "h": 10}},
    ],
}


class Drawio(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-drawio-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "board.drawio")
        open(self.path, "w", encoding="utf-8").write(DRAWIO)

    def test_shapes_labels_and_a_bound_edge(self):
        doc, report = notes.load(self.path, "drawio")
        els = doc["pages"][0]["elements"]
        kinds = {e["id"]: e["type"] for e in els}
        self.assertEqual(kinds["a"], "rectangle")
        self.assertEqual(kinds["b"], "ellipse")
        self.assertEqual(kinds["c"], "diamond")
        self.assertEqual(kinds["d"], "text")
        self.assertEqual(kinds["e"], "arrow")
        rect = next(e for e in els if e["id"] == "a")
        self.assertEqual(rect["text"], "Stability")
        self.assertEqual(rect["backgroundColor"], "#dae8fc")
        edge = next(e for e in els if e["id"] == "e")
        self.assertEqual((edge["edgeFrom"], edge["edgeTo"]), ("a", "b"))
        self.assertEqual(edge["label"], "shows")
        self.assertTrue([e for e in report.entries
                         if e["capability"] == "styles"])

    def test_a_compressed_diagram_decodes(self):
        raw = ('<mxGraphModel><root><mxCell id="0"/><mxCell id="1" '
               'parent="0"/><mxCell id="x" value="zz" '
               'style="ellipse;" vertex="1" parent="1"><mxGeometry '
               'x="5" y="5" width="50" height="50" as="geometry"/>'
               '</mxCell></root></mxGraphModel>')
        co = zlib.compressobj(9, zlib.DEFLATED, -15)
        packed = co.compress(urllib.parse.quote(raw, safe="").encode()) \
            + co.flush()
        blob = base64.b64encode(packed)
        xml = ('<mxfile><diagram id="d">%s</diagram></mxfile>'
               % blob.decode())
        p = os.path.join(self.tmp, "z.drawio")
        open(p, "w").write(xml)
        doc, _ = notes.load(p, "drawio")
        self.assertEqual(doc["pages"][0]["elements"][0]["type"],
                         "ellipse")

    def test_write_and_read_again(self):
        doc, _ = notes.load(self.path, "drawio")
        out = os.path.join(self.tmp, "back.drawio")
        notes.save(doc, out, "drawio")
        back, _ = notes.load(out, "drawio")
        self.assertEqual(sorted(e["id"] for e in back["pages"][0]
                                ["elements"]),
                         ["a", "b", "c", "d", "e"])
        self.assertEqual(next(e for e in back["pages"][0]["elements"]
                              if e["id"] == "a")["text"], "Stability")


class Tldraw(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-tldr-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "board.tldr")
        json.dump(TLDRAW, open(self.path, "w"))

    def test_shapes_notes_frames_arrows_and_draw(self):
        doc, report = notes.load(self.path, "tldraw")
        els = {e["id"]: e for e in doc["pages"][0]["elements"]}
        self.assertEqual(els["shape:a"]["type"], "rectangle")
        self.assertEqual(els["shape:a"]["backgroundColor"], "#4b9fe8")
        self.assertEqual(els["shape:b"]["type"], "ellipse")
        # a triangle has no shape kind; it is a closed polygon path
        self.assertEqual(els["shape:c"]["type"], "path")
        self.assertEqual(els["shape:c"]["shape"], "polygon")
        self.assertEqual(els["shape:d"]["type"], "text")
        self.assertEqual(els["shape:e"]["type"], "note")
        self.assertEqual(els["shape:f"]["type"], "arrow")
        self.assertEqual(els["shape:g"]["type"], "freedraw")
        self.assertEqual(els["shape:h"]["type"], "image")
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, els["shape:h"]["file"])))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("shapes", "approx"), caps)
        self.assertIn(("shapes", "lost"), caps)   # the video shape
        self.assertEqual(els["shape:e"]["backgroundColor"], "#f5d90a")

    def test_a_store_snapshot_reads_too(self):
        snap = {"schema": {"schemaVersion": 2},
                "store": {r["id"]: r for r in TLDRAW["records"]}}
        p = os.path.join(self.tmp, "snap.tldr")
        json.dump(snap, open(p, "w"))
        doc, _ = notes.load(p, "tldraw")
        self.assertGreaterEqual(len(doc["pages"][0]["elements"]), 8)


if __name__ == "__main__":
    unittest.main()
