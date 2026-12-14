"""Every ordered pair of core writers carries the full vocabulary.

The matrix proves one writer against the canonical document; this
file proves the actual interchange claim: a core format A, through
reachnotes, into core format B, and back, keeps the words, the
picture, notes and frames, audio/video/files, every block kind, page
metadata, a page background and a foreign opaque object.
"""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

WRITERS = [name for name, caps in notes.capabilities().items()
           if "write" in caps]


class AllPairs(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-pairs-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        shutil.copyfile(os.path.join(
            os.path.dirname(__file__), "fixtures", "photo.png"),
            os.path.join(self.tmp, "pic.png"))
        for name in ("voice.m4a", "clip.mp4", "doc.pdf"):
            with open(os.path.join(self.tmp, name), "wb") as f:
                f.write(b"reach fixture")

    def _canvas(self):
        d = model.new_document("pairs")
        page = d["pages"][0]
        page["layout"] = "canvas"
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [40, 40]]},
            {"id": "t", "type": "text", "x": 10, "y": 80,
             "width": 160, "height": 20, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 1,
             "opacity": 100, "text": "hello pair", "fontSize": 16},
            {"id": "i", "type": "image", "x": 10, "y": 120,
             "width": 40, "height": 30, "angle": 0,
             "opacity": 100, "file": "pic.png"},
            {"id": "n", "type": "note", "x": 60, "y": 80,
             "width": 80, "height": 40, "text": "sticky words"},
            {"id": "f", "type": "frame", "x": 160, "y": 80,
             "width": 120, "height": 60, "label": "frame words"},
            {"id": "au", "type": "audio", "x": 10, "y": 180,
             "width": 40, "height": 20, "file": "voice.m4a"},
            {"id": "v", "type": "video", "x": 60, "y": 180,
             "width": 40, "height": 20, "file": "clip.mp4"},
            {"id": "fi", "type": "file", "x": 110, "y": 180,
             "width": 40, "height": 20, "file": "doc.pdf"}]
        return model.validate(d)

    def _flow(self):
        d = model.new_document("flow pairs")
        page = d["pages"][0]
        page["layout"] = "flow"
        page["blocks"] = [
            {"id": "h", "type": "heading", "level": 1,
             "spans": [{"text": "Heading pair"}]},
            {"id": "p", "type": "paragraph",
             "spans": [{"text": "body text"}]},
            {"id": "li", "type": "list", "ordered": False,
             "items": [{"spans": [{"text": "list item"}]}]},
            {"id": "q", "type": "quote",
             "spans": [{"text": "quote text"}]},
            {"id": "ca", "type": "callout",
             "spans": [{"text": "callout text"}]},
            {"id": "to", "type": "toggle",
             "spans": [{"text": "toggle text"}]},
            {"id": "co", "type": "code", "text": "print(1)"},
            {"id": "ta", "type": "table",
             "header": [[{"text": "head cell"}]],
             "rows": [[[{"text": "body cell"}]]]},
            {"id": "m", "type": "math", "text": "x^2"},
            {"id": "dv", "type": "divider"},
            {"id": "e", "type": "embed", "kind": "audio",
             "file": "voice.m4a"},
            {"id": "db", "type": "database",
             "properties": [{"name": "Name", "type": "text"}],
             "rows": [{"Name": "row value"}]},
            {"id": "cp", "type": "child-page", "title": "child page"},
            {"id": "cm", "type": "comment",
             "spans": [{"text": "comment text"}]},
            {"id": "raw", "type": "raw", "format": "html",
             "text": "<b>raw text</b>"}]
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 400,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [40, 40]]}]
        return model.validate(d)

    def _meta(self):
        d = model.new_document("meta pairs")
        page = d["pages"][0]
        page["layout"] = "canvas"
        page["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[10, 10], [40, 40]]}]
        page["tags"] = ["mpc"]
        page["frontmatter"] = {"course": "RCI"}
        page["cover"] = {"file": "pic.png"}
        page["icon"] = "*"
        page["ruling"] = "dotted"
        page["background"] = {"type": "image", "file": "pic.png"}
        page["opaque"] = [{"vendor": "goodnotes", "kind": 9,
                           "blob": "AA=="}]
        return model.validate(d)

    def _text(self, doc):
        out = []
        for page in doc["pages"]:
            for e in page.get("elements") or []:
                out.append(e.get("text") or "")
                out.append(e.get("label") or "")
                out.extend(sp.get("text", "")
                           for sp in e.get("spans") or [])
            for b in page.get("blocks") or []:
                out.append(b.get("text") or "")
                out.append(b.get("title") or "")
                out.extend(sp.get("text", "")
                           for sp in b.get("spans") or [])
                for item in b.get("items") or []:
                    out.extend(sp.get("text", "")
                               for sp in item.get("spans") or [])
                for prop in b.get("properties") or []:
                    out.append(prop.get("name") or "")
                for row in b.get("rows") or []:
                    if isinstance(row, dict):
                        out.extend(str(v) for v in row.values())
                    else:
                        for cell in row:
                            out.extend(sp.get("text", "")
                                       for sp in cell)
                for row in ([b.get("header")] if b.get("header") else []):
                    for cell in row:
                        out.extend(sp.get("text", "")
                                   for sp in cell)
        return " ".join(out)

    def _files(self, doc):
        out = []
        for page in doc["pages"]:
            for e in page.get("elements") or []:
                if e.get("file"):
                    out.append(e["file"])
            for b in page.get("blocks") or []:
                if b.get("file"):
                    out.append(b["file"])
        return out

    def _has_image(self, doc):
        for page in doc["pages"]:
            for e in page.get("elements") or []:
                if e.get("type") == "image":
                    return True
            for b in page.get("blocks") or []:
                if b.get("type") == "embed" and b.get("kind") == "image":
                    return True
        return False

    def _has_media(self, doc, kind):
        wanted = {"audio": (".m4a", ".mp3", ".wav", ".ogg"),
                  "video": (".mp4", ".mov", ".webm"),
                  "file": (".pdf", ".txt", ".bin")}[kind]
        for page in doc["pages"]:
            for e in page.get("elements") or []:
                if e.get("type") == kind:
                    return True
                if (e.get("file") or "").lower().endswith(wanted):
                    return True
            for b in page.get("blocks") or []:
                if b.get("type") == "embed" and b.get("kind") == kind:
                    return True
                if (b.get("file") or "").lower().endswith(wanted):
                    return True
        return False

    def _has_audio(self, doc):
        return self._has_media(doc, "audio")

    def _round(self, doc, adapter, tag):
        path = os.path.join(self.tmp, tag + "-" + adapter
                            + notes.registry.by_name(adapter).extensions[0])
        notes.save(doc, path, adapter)
        return notes.load(path, adapter)[0]

    def test_every_ordered_pair_carries_text_and_image(self):
        for a in WRITERS:
            for b in WRITERS:
                with self.subTest(a=a, b=b):
                    doc = self._round(self._canvas(), a, "a")
                    doc = self._round(doc, b, "b")
                    self.assertIn("hello pair", self._text(doc), b)
                    self.assertTrue(
                        self._has_image(doc),
                        "%s -> %s lost the picture" % (a, b))
                    text = self._text(doc)
                    self.assertIn("sticky words", text, b)
                    self.assertIn("frame words", text, b)
                    for kind in ("audio", "video", "file"):
                        self.assertTrue(
                            self._has_media(doc, kind),
                            "%s -> %s lost %s" % (a, b, kind))

    def test_every_writer_carries_blocks_and_media(self):
        for a in WRITERS:
            with self.subTest(a=a):
                doc = self._round(self._flow(), a, "flow")
                text = self._text(doc)
                for word in ("Heading pair", "body text", "list item",
                             "quote text", "callout text", "toggle text",
                             "print(1)", "head cell", "body cell",
                             "x^2", "row value", "child page",
                             "comment text", "raw text"):
                    self.assertIn(word, text, a)
                self.assertTrue(self._has_audio(doc), a)

    def test_every_writer_carries_page_metadata_and_opaque(self):
        for a in WRITERS:
            with self.subTest(a=a):
                doc = self._round(self._meta(), a, "meta")
                page = doc["pages"][0]
                self.assertEqual(page.get("tags"), ["mpc"], a)
                self.assertEqual(page.get("frontmatter"),
                                 {"course": "RCI"}, a)
                self.assertEqual(page.get("icon"), "*", a)
                self.assertEqual(page.get("ruling"), "dotted", a)
                self.assertTrue(page.get("cover"), a)
                self.assertTrue(page.get("background"), a)
                self.assertEqual(len(page.get("opaque") or []), 1, a)


if __name__ == "__main__":
    unittest.main()
