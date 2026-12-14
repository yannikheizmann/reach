"""Random flow notes through every writer.

The element fuzzer covers canvas documents. This one generates a
random mix of block kinds, media and page metadata, then checks every
writer keeps each marker and each media reference. It is the flow
counterpart of the seeded element fuzz and the all-pairs gate.
"""
import os
import random
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model


def _marker(case, name):
    return "mark-%d-%s" % (case, name)


def _flow_document(rng, case):
    blocks = []
    kinds = ["heading", "paragraph", "list", "quote", "callout",
             "toggle", "code", "table", "math", "divider", "embed",
             "database", "child-page", "comment", "raw"]
    rng.shuffle(kinds)
    for i, kind in enumerate(kinds):
        mark = _marker(case, kind)
        if kind == "heading":
            blocks.append({"id": "h%d" % i, "type": "heading",
                           "level": rng.randint(1, 3),
                           "spans": [{"text": mark}]})
        elif kind == "paragraph":
            blocks.append({"id": "p%d" % i, "type": "paragraph",
                           "spans": [{"text": mark}]})
        elif kind == "list":
            blocks.append({"id": "li%d" % i, "type": "list",
                           "ordered": rng.random() < 0.5,
                           "items": [{"spans": [{"text": mark + "-a"}]},
                                     {"spans": [{"text": mark + "-b"}]}]})
        elif kind in ("quote", "callout", "toggle", "comment"):
            blocks.append({"id": "%s%d" % (kind, i), "type": kind,
                           "spans": [{"text": mark}]})
        elif kind == "code":
            blocks.append({"id": "co%d" % i, "type": "code",
                           "text": mark})
        elif kind == "table":
            blocks.append({"id": "ta%d" % i, "type": "table",
                           "header": [[{"text": mark + "-h"}]],
                           "rows": [[[{"text": mark + "-r"}]]]})
        elif kind == "math":
            blocks.append({"id": "m%d" % i, "type": "math",
                           "text": mark})
        elif kind == "divider":
            blocks.append({"id": "dv%d" % i, "type": "divider"})
        elif kind == "embed":
            blocks.append({"id": "e%d" % i, "type": "embed",
                           "kind": "audio", "file": "voice.m4a"})
        elif kind == "database":
            blocks.append({"id": "db%d" % i, "type": "database",
                           "properties": [{"name": "Name",
                                           "type": "text"}],
                           "rows": [{"Name": mark}]})
        elif kind == "child-page":
            blocks.append({"id": "cp%d" % i, "type": "child-page",
                           "title": mark})
        elif kind == "raw":
            blocks.append({"id": "raw%d" % i, "type": "raw",
                           "format": "html",
                           "text": "<b>%s</b>" % mark})
    elements = [{"id": "s", "type": "freedraw", "x": 0,
                 "y": 500, "width": 0, "height": 0,
                 "angle": 0, "strokeColor": "#1e1e1e",
                 "backgroundColor": "transparent",
                 "strokeWidth": 2, "opacity": 100,
                 "points": [[10, 10], [40, 40]]}]
    for kind, ext in (("audio", ".m4a"), ("video", ".mp4"),
                      ("file", ".pdf")):
        if rng.random() < 0.4:
            elements.append({"id": kind, "type": kind, "x": 10,
                             "y": 600, "width": 40, "height": 20,
                             "file": "media" + ext})
    page = {"page": {"width": 900, "height": 1200},
            "layout": "flow", "blocks": blocks, "elements": elements,
            "tags": ["fuzz"], "frontmatter": {"case": case},
            "cover": {"file": "photo.png"}, "icon": "*",
            "ruling": "grid",
            "background": {"type": "image", "file": "photo.png"},
            "opaque": [{"vendor": "goodnotes", "kind": 9,
                        "blob": "AA=="}]}
    return model.validate({"type": model.KIND, "version": model.VERSION,
                           "title": "flow fuzz", "pages": [page]})


def _text(doc):
    out = []
    for page in doc["pages"]:
        for b in page.get("blocks") or []:
            out.append(b.get("text") or "")
            out.append(b.get("title") or "")
            out.extend(sp.get("text", "") for sp in b.get("spans") or [])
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
                        out.extend(sp.get("text", "") for sp in cell)
            for row in ([b.get("header")] if b.get("header") else []):
                for cell in row:
                    out.extend(sp.get("text", "") for sp in cell)
        for e in page.get("elements") or []:
            out.append(e.get("text") or "")
            out.append(e.get("label") or "")
    return " ".join(out)


def _has_media(doc, kind):
    exts = {"audio": (".m4a", ".mp3", ".wav"),
            "video": (".mp4", ".mov"),
            "file": (".pdf", ".bin")}[kind]
    for page in doc["pages"]:
        for e in page.get("elements") or []:
            if e.get("type") == kind:
                return True
            if (e.get("file") or "").lower().endswith(exts):
                return True
        for b in page.get("blocks") or []:
            if b.get("type") == "embed" and b.get("kind") == kind:
                return True
            if (b.get("file") or "").lower().endswith(exts):
                return True
    return False


class FlowFuzz(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-flow-fuzz-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        shutil.copyfile(os.path.join(
            os.path.dirname(__file__), "fixtures", "photo.png"),
            os.path.join(self.tmp, "photo.png"))
        for name in ("voice.m4a", "media.mp4", "media.pdf"):
            with open(os.path.join(self.tmp, name), "wb") as f:
                f.write(b"reach")

    def test_random_flow_notes_survive_every_writer(self):
        rng = random.Random(20261214)
        writers = [n for n, c in notes.capabilities().items()
                   if "write" in c]
        for case in range(3):
            doc = _flow_document(rng, case)
            for ad in writers:
                with self.subTest(case=case, adapter=ad):
                    path = os.path.join(
                        self.tmp, "case%d-%s%s" % (
                            case, ad, notes.registry.by_name(ad)
                            .extensions[0]))
                    notes.save(doc, path, ad)
                    back, _ = notes.load(path, ad)
                    text = _text(back)
                    for kind in ("heading", "paragraph", "list", "quote",
                                 "callout", "toggle", "code", "table",
                                 "math", "database", "child-page",
                                 "comment", "raw"):
                        mark = _marker(case, kind)
                        self.assertIn(mark if kind != "list"
                                      else mark + "-a", text, ad)
                    for kind, ext in (("audio", ".m4a"),
                                      ("video", ".mp4"),
                                      ("file", ".pdf")):
                        if any((e.get("file") or "").endswith(ext)
                               for e in doc["pages"][0]["elements"]):
                            self.assertTrue(_has_media(back, kind), ad)
                    page = back["pages"][0]
                    self.assertEqual(page.get("tags"), ["fuzz"], ad)
                    self.assertEqual(page.get("frontmatter"),
                                     {"case": case}, ad)
                    self.assertEqual(len(page.get("opaque") or []), 1, ad)


if __name__ == "__main__":
    unittest.main()
