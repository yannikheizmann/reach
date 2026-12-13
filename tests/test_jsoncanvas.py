"""JSON Canvas (Obsidian's `.canvas`): the four node kinds, the
edges, and the flow layout that puts a text note onto a canvas."""
import json
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import flow, model

SCENE = {
    "nodes": [
        {"id": "a", "type": "text", "text": "**MPC** replans",
         "x": 0, "y": 0, "width": 240, "height": 80, "color": "3"},
        {"id": "b", "type": "file", "file": "figure.png",
         "x": 300, "y": 0, "width": 200, "height": 140},
        {"id": "c", "type": "link", "url": "https://example.org",
         "x": 0, "y": 200, "width": 240, "height": 60},
        {"id": "d", "type": "group", "x": -20, "y": -20,
         "width": 560, "height": 320, "label": "Stability"},
    ],
    "edges": [
        {"id": "e1", "fromNode": "a", "fromSide": "right",
         "toNode": "b", "toSide": "left", "label": "shows"},
    ],
}


class Canvas(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-canvas-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.src = os.path.join(self.tmp, "board.canvas")
        with open(self.src, "w", encoding="utf-8") as f:
            json.dump(SCENE, f)

    def test_every_node_kind_and_the_edge_read(self):
        doc, report = notes.load(self.src, "jsoncanvas")
        els = doc["pages"][0]["elements"]
        kinds = {e["id"]: e["type"] for e in els}
        self.assertEqual(kinds["a"], "note")
        self.assertEqual(kinds["b"], "image")
        self.assertEqual(kinds["c"], "text")
        self.assertEqual(kinds["d"], "frame")
        self.assertEqual(kinds["e1"], "arrow")
        note = next(e for e in els if e["id"] == "a")
        self.assertTrue(next(sp for sp in note["spans"]
                             if sp.get("bold"))["text"] == "MPC")
        self.assertEqual(note["backgroundColor"], "#f1c40f")
        arrow = next(e for e in els if e["id"] == "e1")
        self.assertEqual((arrow["edgeFrom"], arrow["edgeTo"]),
                         ("a", "b"))
        self.assertEqual(arrow["label"], "shows")
        self.assertTrue(arrow["endArrow"])
        frame = next(e for e in els if e["id"] == "d")
        self.assertEqual(frame["label"], "Stability")

    def test_it_writes_back_as_the_same_canvas(self):
        doc, _ = notes.load(self.src, "jsoncanvas")
        out = os.path.join(self.tmp, "copy.canvas")
        report = notes.save(doc, out, "jsoncanvas")
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])
        scene = json.load(open(out, encoding="utf-8"))
        by_id = {n["id"]: n for n in scene["nodes"]}
        self.assertEqual(by_id["a"]["type"], "text")
        self.assertIn("**MPC**", by_id["a"]["text"])
        self.assertEqual(by_id["b"]["type"], "file")
        self.assertEqual(by_id["c"]["type"], "link")
        self.assertEqual(by_id["d"]["type"], "group")
        self.assertEqual(scene["edges"][0]["fromNode"], "a")

    def test_an_unknown_node_is_kept_and_reported(self):
        scene = {"nodes": [{"id": "x", "type": "video-embed",
                            "x": 0, "y": 0}], "edges": []}
        p = os.path.join(self.tmp, "odd.canvas")
        json.dump(scene, open(p, "w"))
        doc, report = notes.load(p, "jsoncanvas")
        self.assertEqual(doc["pages"][0]["opaque"][0]["vendor"],
                         "jsoncanvas")
        self.assertTrue([e for e in report.entries
                         if e["status"] == "approx"])


class Flow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-flow-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _note(self):
        return model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "layout": "flow",
                       "blocks": [
                           {"type": "heading", "level": 1,
                            "spans": [{"text": "Stability"}]},
                           {"type": "paragraph", "spans": [
                               {"text": "A plan "},
                               {"text": "replans", "bold": True},
                               {"text": " every step."}]},
                           {"type": "list", "ordered": False,
                            "items": [
                                {"spans": [{"text": "feasibility"}],
                                 "checked": True},
                                {"spans": [{"text": "stability"}]}]},
                           {"type": "callout",
                            "spans": [{"text": "mind the gap"}]},
                           {"type": "code", "language": "python",
                            "text": "print(1)"}]}]})

    def test_blocks_become_elements_in_reading_order(self):
        els = flow.to_elements(self._note()["pages"][0])
        kinds = [e["type"] for e in els]
        self.assertEqual(kinds[0], "text")
        self.assertIn("note", kinds)
        ys = [e["y"] for e in els]
        self.assertEqual(ys, sorted(ys))
        heading = els[0]
        self.assertTrue(all(sp.get("bold") for sp in heading["spans"]))

    def test_a_text_note_written_to_canvas_carries_its_words(self):
        out = os.path.join(self.tmp, "note.canvas")
        report = notes.save(self._note(), out, "jsoncanvas")
        scene = json.load(open(out, encoding="utf-8"))
        text = " ".join(n.get("text", "") for n in scene["nodes"]
                        if n["type"] == "text")
        self.assertIn("Stability", text)
        self.assertIn("replans", text)
        self.assertIn("feasibility", text)
        self.assertIn("mind the gap", text)
        self.assertTrue(any(e["capability"] == "layout"
                            for e in report.entries))

    def test_markdown_to_canvas_to_markdown_keeps_the_words(self):
        md = os.path.join(self.tmp, "n.md")
        open(md, "w", encoding="utf-8").write(
            "# Title\n\nA sentence with **bold** text.\n\n- one\n- two\n")
        canvas = os.path.join(self.tmp, "n.canvas")
        back = os.path.join(self.tmp, "back.md")
        first, _ = notes.load(md, "markdown")
        notes.save(first, canvas, "jsoncanvas")
        second, _ = notes.load(canvas, "jsoncanvas")
        notes.save(second, back, "markdown")
        text = open(back, encoding="utf-8").read()
        for word in ("Title", "A sentence with", "bold", "one", "two"):
            self.assertIn(word, text)


class Both(unittest.TestCase):
    """A vault holds .md notes and .canvas boards; the reader takes
    the markdown and reports the boards as unconverted pages."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-vault-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_a_vault_with_a_canvas_reads_both(self):
        open(os.path.join(self.tmp, "a.md"), "w").write("# A\n\ntext\n")
        json.dump(SCENE, open(os.path.join(self.tmp, "b.canvas"), "w"))
        doc, report = notes.load(self.tmp, "markdown")
        self.assertEqual(len(doc["pages"]), 2)
        layouts = sorted(p["layout"] for p in doc["pages"])
        self.assertEqual(layouts, ["canvas", "flow"])
        summary = " ".join(e["detail"] for e in report.entries)
        self.assertIn("canvas board", summary)


if __name__ == "__main__":
    unittest.main()
