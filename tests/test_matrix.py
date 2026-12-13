"""The mapping matrix as a test: every element and background
through every writable adapter, plus foreign files with features
reach's own writers never produce.

The suite fails on a SILENT loss (an element absent with no fidelity
entry), so the adapters cannot regress into dropping things quietly.
"""
import json
import os
import shutil
import tempfile
import unittest

from reach.notes import matrix, registry


class Matrix(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-matrix-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.report = matrix.run(self.tmp)

    def test_no_adapter_loses_anything_silently(self):
        for name, d in self.report["adapters"].items():
            self.assertEqual(d["silent"], [],
                             "%s: %s" % (name, d["silent"]))

    def test_goodnotes_archive_check_is_separate_from_app_acceptance(self):
        goodnotes = self.report["adapters"]["goodnotes"]
        self.assertEqual(goodnotes["archive_structure"], "pass")
        self.assertEqual(goodnotes["destination_app"], "not tested by matrix")

    def test_every_element_row_is_found(self):
        for name, d in self.report["adapters"].items():
            self.assertEqual(len(d["rows"]), len(matrix.FEATURES),
                             name)
            for feat, verdict, _t in d["rows"]:
                self.assertIn(verdict,
                              ("exact", "approximate", "declared",
                               "written"),
                              "%s / %s" % (name, feat))

    def test_backgrounds_survive_or_are_declared(self):
        for name, d in self.report["adapters"].items():
            stored = bool(d["backgrounds"]) and all(
                t != "lost" for t in d["backgrounds"])
            self.assertTrue(stored or d.get("background_declared"),
                            "%s lost a background silently" % name)

    def test_a_foreign_xournal_reads_strokes_fills_text(self):
        f = self.report["foreign"]["xournal"]
        self.assertEqual(f["pages"], 1)
        self.assertEqual(f["elements"]["text"], 1)
        self.assertEqual(f["elements"]["path"], 1)
        self.assertGreaterEqual(f["elements"]["freedraw"], 2)
        # a ruled page has no field in the model; it is declared
        doc, rep = registry.load(
            os.path.join(self.tmp, "foreign", "foreign.xopp"),
            "xournal")
        self.assertIsNone(doc["pages"][0]["background"])
        self.assertIn("page style",
                      [e["capability"] for e in rep.entries])
        self.assertIn("font", [e["capability"] for e in rep.entries])

    def test_a_foreign_excalidraw_reads_every_kind(self):
        f = self.report["foreign"]["excalidraw"]
        for kind in ("rectangle", "ellipse", "diamond", "arrow",
                     "freedraw", "text"):
            self.assertEqual(f["elements"].get(kind), 1, kind)
        # the arrow keeps its middle waypoint
        doc, _ = registry.load(
            os.path.join(self.tmp, "foreign", "foreign.excalidraw"),
            "excalidraw")
        arrow = [e for e in doc["pages"][0]["elements"]
                 if e["type"] == "arrow"][0]
        self.assertEqual(len(arrow["points"]), 3)
        # roughness and other canvas styling have no model field
        _doc, rep = registry.load(
            os.path.join(self.tmp, "foreign", "foreign.excalidraw"),
            "excalidraw")
        self.assertIn("styling",
                      [e["capability"] for e in rep.entries])

    def test_a_foreign_goodnotes_reads_multibox_lists(self):
        f = self.report["foreign"]["goodnotes"]
        self.assertEqual(f["pages"], 1)
        self.assertEqual(f["elements"]["text"], 3)
        doc, _ = registry.load(
            os.path.join(self.tmp, "foreign", "foreign-lists.goodnotes"),
            "goodnotes")
        texts = sorted([e for e in doc["pages"][0]["elements"]
                        if e["type"] == "text"],
                       key=lambda e: e["y"])
        self.assertEqual([t["text"] for t in texts],
                         ["1. centered first", "2. left second",
                          "3. right third"])
        self.assertEqual([t["runs"][0]["marker"] for t in texts],
                         ["1.\t", "2.\t", "3.\t"])
        self.assertEqual([t["runs"][0].get("align") for t in texts],
                         ["center", None, "right"])
        self.assertTrue(texts[1]["runs"][1]["bold"])
        self.assertEqual([t["runs"][0]["listId"] for t in texts],
                         [1, 1, 1])

    def test_a_foreign_pdf_unflattens_paths_and_text(self):
        f = self.report["foreign"]["pdf"]
        self.assertGreaterEqual(f["elements"].get("text"), 1)
        self.assertGreaterEqual(f["elements"].get("freedraw"), 1)

    def test_an_image_is_one_page_with_a_background(self):
        doc, _ = registry.load(os.path.join(
            self.tmp, "foreign", "photo.png"), "image")
        self.assertEqual(len(doc["pages"]), 1)
        self.assertEqual(doc["pages"][0]["background"]["type"],
                         "image")


if __name__ == "__main__":
    unittest.main()
