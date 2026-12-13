"""The machine-readable schema and the normative specification agree
with the model: same element vocabulary, same version, and the
conditional required fields apply to a real document.
"""
import json
import os
import re
import unittest

from reach import notes
from reach.notes import conformance, model

ROOT = os.path.join(os.path.dirname(__file__), "..")
SCHEMA = os.path.join(ROOT, "docs", "reachnotes.schema.json")
SPEC = os.path.join(ROOT, "docs", "reachnotes-spec.md")

ELEMENT_TYPES = {"freedraw", "path", "rectangle", "ellipse",
                 "diamond", "line", "arrow", "text", "image",
                 "note", "frame", "audio", "video", "file"}
BLOCK_TYPES = {"heading", "paragraph", "list", "quote", "callout",
               "toggle", "code", "table", "math", "divider", "embed",
               "database", "child-page", "comment", "raw"}
COLOUR = re.compile(r"^(transparent|#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6})$")


class Schema(unittest.TestCase):
    def setUp(self):
        with open(SCHEMA) as f:
            self.schema = json.load(f)

    def test_the_vocabulary_and_version_match_the_model(self):
        self.assertEqual(self.schema["properties"]["type"]["const"],
                         model.KIND)
        self.assertEqual(self.schema["properties"]["version"]["const"],
                         model.VERSION)
        types = set(self.schema["$defs"]["element"]["properties"]
                    ["type"]["enum"])
        self.assertEqual(types, ELEMENT_TYPES)
        self.assertEqual(types, set(model.ELEMENT_TYPES))
        blocks = set(self.schema["$defs"]["block"]["properties"]
                     ["type"]["enum"])
        self.assertEqual(blocks, BLOCK_TYPES)
        self.assertEqual(blocks, set(model.BLOCK_TYPES))

    def test_the_specification_table_names_every_element(self):
        with open(SPEC) as f:
            spec = f.read()
        for t in ELEMENT_TYPES:
            self.assertIn("`%s`" % t, spec)
        for t in BLOCK_TYPES:
            self.assertIn("`%s`" % t, spec)

    def test_a_flow_document_and_a_canvas_with_blocks_validate(self):
        flow = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "layout": "flow",
                       "blocks": [
                           {"type": "heading", "level": 2,
                            "spans": [{"text": "History"}]},
                           {"type": "paragraph", "spans": [
                               {"text": "MPC "},
                               {"text": "replans", "bold": True},
                               {"text": " every step",
                                "wikilink": "Receding horizon"}]},
                           {"type": "list", "ordered": False,
                            "items": [
                                {"spans": [{"text": "one"}],
                                 "checked": True},
                                {"spans": [{"text": "two"}],
                                 "children": [{"type": "paragraph",
                                               "spans": [
                                                   {"text": "nested"}]}]}]},
                           {"type": "table",
                            "rows": [[[{"text": "x"}],
                                      [{"text": "y"}]]]},
                           {"type": "callout", "foldable": True,
                            "spans": [{"text": "mind the gap"}]},
                           {"type": "database",
                            "properties": [{"name": "Status",
                                            "type": "select"}],
                            "rows": [{"cells": {"Status": "done"}}]},
                           {"type": "embed", "kind": "link",
                            "url": "https://example.org"}]}]})
        page = flow["pages"][0]
        self.assertEqual(page["layout"], "flow")
        self.assertEqual(len(page["blocks"]), 7)
        self.assertEqual(page["blocks"][2]["items"][1]["children"][0]
                         ["type"], "paragraph")
        mixed = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "elements": [{"id": "a", "type": "note",
                                     "x": 10, "y": 20, "width": 200,
                                     "height": 120,
                                     "text": "beside the page"}],
                       "blocks": [{"type": "paragraph",
                                   "spans": [{"text": "a caption"}]}]}]})
        self.assertEqual(mixed["pages"][0]["layout"], "canvas")

    def test_a_real_document_meets_the_conditional_rules(self):
        doc = conformance.sample_document()
        e_schema = self.schema["$defs"]["element"]
        for page in doc["pages"]:
            self.assertGreater(page["page"]["width"], 0)
            self.assertGreater(page["page"]["height"], 0)
            for el in page["elements"]:
                self.assertIn(el["type"], ELEMENT_TYPES)
                self.assertTrue(el["id"])
                for clause in e_schema["allOf"]:
                    cond = clause["if"]["properties"]["type"]
                    if el["type"] in (cond.get("enum")
                                      or [cond.get("const")]):
                        for key in clause["then"]["required"]:
                            self.assertIn(key, el,
                                          "%s needs %s"
                                          % (el["type"], key))
                for key in ("strokeColor", "backgroundColor"):
                    if key in el:
                        self.assertRegex(el[key], COLOUR)
                for pt in el.get("points") or []:
                    self.assertGreaterEqual(len(pt), 2)
                    self.assertLessEqual(len(pt), 3)
                    self.assertIsInstance(pt[0], (int, float))
                    self.assertIsInstance(pt[1], (int, float))

    def test_every_conformance_conversion_writes_the_document_shape(self):
        import shutil
        import tempfile
        tmp = tempfile.mkdtemp(prefix="reach-schema-")
        self.addCleanup(shutil.rmtree, tmp, True)
        doc = conformance.sample_document()
        for name, ext in (("reachnotes", ".reachnotes"),
                          ("pdf", ".pdf"), ("goodnotes", ".goodnotes"),
                          ("xournal", ".xopp"),
                          ("excalidraw", ".excalidraw")):
            p = os.path.join(tmp, "x" + ext)
            notes.save(doc, p, name)
            back, _ = notes.load(p, name)
            self.assertEqual(back["type"], model.KIND)
            self.assertEqual(back["version"], model.VERSION)
            self.assertGreaterEqual(len(back["pages"]), 1)
            for page in back["pages"]:
                self.assertTrue(page["elements"])


if __name__ == "__main__":
    unittest.main()
