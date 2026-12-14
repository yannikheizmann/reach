"""Cross-format chains: A -> reachnotes -> B -> reachnotes.

The matrix proves each adapter against one document; this file
proves the thing a note actually goes through: several formats in a
row, including the two families (ink and canvas against flow text),
with every step declaring what it could not carry and the words
surviving as long as any target in the chain can hold them.
"""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

EXT = {"reachnotes": ".reachnotes", "markdown": ".md",
       "notion": ".zip", "jsoncanvas": ".canvas",
       "excalidraw": ".excalidraw", "xournal": ".xopp",
       "goodnotes": ".goodnotes", "pdf": ".pdf",
       "enex": ".enex"}

WORDS = ("Stability", "replans", "constraints", "feasibility",
         "mind the gap", "print(1)", "Q")


def text_document():
    return model.validate({
        "type": model.KIND, "version": model.VERSION,
        "title": "Chain",
        "pages": [{"page": {"width": 800, "height": 1000},
                   "layout": "flow",
                   "blocks": [
                       {"type": "heading", "level": 1,
                        "spans": [{"text": "Stability"}]},
                       {"type": "paragraph", "spans": [
                           {"text": "A plan "},
                           {"text": "replans", "bold": True},
                           {"text": " and keeps the "},
                           {"text": "constraints", "italic": True},
                           {"text": " inside."}]},
                       {"type": "list", "ordered": False, "items": [
                           {"spans": [{"text": "feasibility"}],
                            "checked": True},
                           {"spans": [{"text": "stability"}]}]},
                       {"type": "callout",
                        "spans": [{"text": "mind the gap"}]},
                       {"type": "code", "language": "python",
                        "text": "print(1)"},
                       {"type": "table",
                        "header": [[{"text": "Q"}], [{"text": "state"}]],
                        "rows": [[[{"text": "x"}], [{"text": "y"}]]]}]}]})


def ink_document():
    return model.validate({
        "type": model.KIND, "version": model.VERSION,
        "title": "Ink",
        "pages": [{"page": {"width": 800, "height": 1000},
                   "layout": "canvas", "elements": [
                       {"id": "s1", "type": "freedraw", "x": 0, "y": 0,
                        "width": 0, "height": 0, "angle": 0,
                        "strokeColor": "#1e1e1e",
                        "backgroundColor": "transparent",
                        "strokeWidth": 2, "opacity": 100,
                        "points": [[20, 20], [80, 60], [140, 30]]},
                       {"id": "r1", "type": "rectangle", "x": 40,
                        "y": 100, "width": 120, "height": 60,
                        "angle": 0, "strokeColor": "#2563eb",
                        "backgroundColor": "transparent",
                        "strokeWidth": 2, "opacity": 100},
                       {"id": "t1", "type": "text", "x": 40, "y": 200,
                        "width": 300, "height": 30, "angle": 0,
                        "strokeColor": "#1e1e1e",
                        "backgroundColor": "transparent",
                        "strokeWidth": 1, "opacity": 100,
                        "text": "a label on the ink", "fontSize": 18}]}]})


def all_text(doc):
    out = []
    for page in doc["pages"]:
        for b in page.get("blocks") or []:
            for sp in b.get("spans") or []:
                out.append(sp.get("text") or "")
            for item in b.get("items") or []:
                out.extend(sp.get("text") or ""
                           for sp in item.get("spans") or [])
            for row in ([b.get("header")] if b.get("header") else []) \
                    + (b.get("rows") or []):
                for cell in row:
                    out.extend(sp.get("text") or "" for sp in cell)
            out.append(b.get("text") or "")
        for e in page.get("elements") or []:
            out.append(e.get("text") or "")
            for sp in e.get("spans") or []:
                out.append(sp.get("text") or "")
    return " ".join(out)


class Chain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-chain-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def step(self, doc, adapter, tag):
        d = os.path.join(self.tmp, tag)
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "note" + EXT[adapter])
        report = notes.save(doc, path, adapter)
        back, read = notes.load(path, adapter)
        for e in report.entries:
            self.assertIn(e["status"], ("exact", "approx", "lost"),
                          "%s: %s" % (adapter, e))
        return back, report, read

    def test_a_text_note_survives_every_writer_in_a_row(self):
        doc = text_document()
        for adapter in ("markdown", "goodnotes", "pdf", "xournal",
                        "excalidraw", "jsoncanvas", "notion",
                        "reachnotes"):
            doc, report, read = self.step(doc, adapter, adapter)
            text = all_text(doc)
            for word in WORDS:
                self.assertIn(word, text,
                              "%s lost %r" % (adapter, word))
        # the chain ends native: everything still exact
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])

    def test_ink_crosses_the_canvas_formats_and_says_what_it_loses(self):
        doc = ink_document()
        for adapter in ("excalidraw", "xournal", "pdf",
                        "goodnotes", "reachnotes"):
            doc, report, read = self.step(doc, adapter, "ink-" + adapter)
            kinds = [e["type"] for p in doc["pages"]
                     for e in p["elements"]]
            self.assertIn("text", kinds, adapter)
            self.assertIn("a label on the ink", all_text(doc), adapter)
            self.assertTrue(any(k in ("freedraw", "path")
                                for k in kinds), adapter)

    def test_ink_to_text_keeps_the_ink_and_returns_it_to_goodnotes(self):
        doc = ink_document()
        doc, report, _ = self.step(doc, "markdown", "ink-md")
        kinds = [e["type"] for p in doc["pages"]
                 for e in p.get("elements") or []]
        self.assertTrue(any(k in ("freedraw", "path") for k in kinds),
                        "Markdown did not restore the stroke from its "
                        "round-trip payload")
        self.assertTrue([e for e in report.entries
                         if e["capability"] == "vector canvas"
                         and e["status"] == "approx"])
        doc, report, _ = self.step(doc, "goodnotes", "ink-md-gn")
        kinds = [e["type"] for p in doc["pages"]
                 for e in p.get("elements") or []]
        self.assertTrue(any(k in ("freedraw", "path") for k in kinds),
                        "the stroke did not return to GoodNotes")
        text = all_text(doc) + " ".join(
            stre.get("text") or "" for p in doc["pages"]
            for e in p["elements"] for stre in e.get("spans") or [])
        self.assertIn("a label on the ink", text)

    def test_an_opaque_vendor_object_survives_a_markdown_detour(self):
        src = os.path.join(os.path.dirname(__file__), "fixtures",
                           "unknown-kind.goodnotes")
        doc, _ = notes.load(src, "goodnotes")
        before = sum(len(p.get("opaque") or []) for p in doc["pages"])
        self.assertGreater(before, 0)
        md = os.path.join(self.tmp, "opaque.md")
        notes.save(doc, md, "markdown")
        doc, report, _ = self.step(doc, "markdown", "opaque-md")
        after = sum(len(p.get("opaque") or []) for p in doc["pages"])
        self.assertEqual(after, before)
        out = os.path.join(self.tmp, "opaque.goodnotes")
        notes.save(doc, out, "goodnotes")
        back, _ = notes.load(out, "goodnotes")
        self.assertEqual(sum(len(p.get("opaque") or [])
                             for p in back["pages"]), before)

    def test_a_sidecar_carries_a_foreign_opaque_object(self):
        src = os.path.join(os.path.dirname(__file__), "fixtures",
                           "unknown-kind.goodnotes")
        doc, _ = notes.load(src, "goodnotes")
        before = sum(len(p.get("opaque") or []) for p in doc["pages"])
        out = os.path.join(self.tmp, "opaque.xopp")
        notes.save(doc, out, "xournal")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "xournal")
        after = sum(len(p.get("opaque") or []) for p in back["pages"])
        self.assertEqual(after, before)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_a_sidecar_carries_media_into_goodnotes(self):
        doc = model.new_document("sidecar media")
        doc["pages"][0]["layout"] = "canvas"
        doc["pages"][0]["tags"] = ["mpc"]
        doc["pages"][0]["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [40, 40]]},
            {"id": "a", "type": "audio", "x": 20, "y": 100,
             "width": 100, "height": 30, "file": "voice.m4a"}]
        out = os.path.join(self.tmp, "media.goodnotes")
        notes.save(doc, out, "goodnotes")
        back, report = notes.load(out, "goodnotes")
        self.assertEqual(back["pages"][0].get("tags"), ["mpc"])
        self.assertIn("audio", [e["type"] for e in back["pages"][0]
                                ["elements"]])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)

    def test_a_stale_sidecar_is_not_applied(self):
        doc = model.new_document("stale sidecar")
        doc["pages"][0]["layout"] = "canvas"
        doc["pages"][0]["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [40, 40]]},
            {"id": "a", "type": "audio", "x": 20, "y": 100,
             "width": 100, "height": 30, "file": "voice.m4a"}]
        out = os.path.join(self.tmp, "stale.excalidraw")
        notes.save(doc, out, "excalidraw")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        with open(out, "a", encoding="utf-8") as f:
            f.write(" ")
        back, report = notes.load(out, "excalidraw")
        self.assertNotIn("audio", [e["type"] for e in
                                   back["pages"][0]["elements"]])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "approx"), caps)

    def test_canvas_text_becomes_blocks_in_enex(self):
        doc = ink_document()
        back, report, _ = self.step(doc, "enex", "canvas-enex")
        self.assertIn("a label on the ink", all_text(back))
        self.assertFalse(
            [e for e in report.entries
             if e["capability"] == "elements"
             and e["status"] == "lost"
             and "text element" in e["detail"]],
            "enex dropped a text element instead of a block")

    def test_a_flow_note_to_a_board_and_back_to_text(self):
        doc = text_document()
        board, report, _ = self.step(doc, "jsoncanvas", "flow-canvas")
        kinds = [e["type"] for p in board["pages"]
                 for e in p["elements"]]
        # JSON Canvas has one text node kind; reach reads it as a note
        self.assertIn("note", kinds)
        back, report, _ = self.step(board, "markdown", "flow-canvas-md")
        # canvas text comes back as flow blocks
        self.assertTrue(back["pages"][0]["blocks"] or
                        back["pages"][0]["elements"])
        text = all_text(back)
        self.assertIn("Stability", text)
        self.assertIn("mind the gap", text)


if __name__ == "__main__":
    unittest.main()
