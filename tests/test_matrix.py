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


if __name__ == "__main__":
    unittest.main()
