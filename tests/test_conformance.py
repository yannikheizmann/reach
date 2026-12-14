"""The conformance kit: one note in every format, converted back,
compared, and assembled into a served project."""
import json
import os
import shutil
import tempfile
import unittest

from reach.notes import conformance, registry


class Kit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-conformance-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_the_kit_builds_every_format(self):
        report = conformance.build(self.tmp)
        inputs = os.listdir(os.path.join(self.tmp, "inputs"))
        for name in ("sample.reachnotes", "sample.pdf",
                     "sample.goodnotes", "photo.png"):
            self.assertIn(name, inputs)
        verdicts = {r["adapter"]: r["verdict"] for r in report}
        for name in ("reachnotes", "pdf", "image", "xournal",
                     "excalidraw", "goodnotes"):
            self.assertIn(name, verdicts)
            self.assertIn(verdicts[name],
                          ("exact", "approximate"), name)
        self.assertEqual(verdicts["reachnotes"], "exact")
        self.assertEqual(verdicts["pdf"], "exact")
        # goodnotes cannot carry shapes as shapes nor text at all;
        # the kit must say so instead of pretending
        self.assertEqual(verdicts["goodnotes"], "approximate")
        gn = [r for r in report if r["adapter"] == "goodnotes"][0]
        self.assertTrue(gn["differences"])
        # every adapter's source and conversion are on a shelf
        # one topic per writer plus the read-only photo page; the
        # image writer also has a topic of its own
        self.assertEqual(len([r for r in report
                              if r["verdict"] != "decoded"]),
                         len(verdicts) + 1)
        self.assertTrue(os.path.isfile(
            os.path.join(self.tmp, "report.html")))
        with open(os.path.join(self.tmp, "report.json")) as f:
            self.assertEqual(len(json.load(f)), len(report))

    def test_every_topic_pairs_source_and_conversion(self):
        conformance.build(self.tmp)
        reach = os.path.join(self.tmp, "project", "_reach")
        topics = sorted(d for d in os.listdir(reach)
                        if d[0].isdigit())
        writers = [a for a in registry.adapters()
                   if "write" in a.capabilities]
        self.assertEqual(len(topics), len(writers) + 1)  # + image
        write_only = {a.name for a in registry.adapters()
                      if "read" not in a.capabilities}
        for slug in topics:
            notes_dir = os.path.join(reach, slug, "_notes")
            if slug.split("-")[-1] not in write_only:
                self.assertTrue(os.path.isfile(os.path.join(
                    notes_dir, "converted.reachnotes")), slug)
            if slug.endswith("-image"):
                self.assertTrue(os.path.isfile(os.path.join(
                    notes_dir, "photo.png")), slug)
            else:
                sources = [f for f in os.listdir(notes_dir)
                           if os.path.splitext(f)[1].lower() in (
                               ".pdf", ".jpg", ".goodnotes",
                               ".reachnotes", ".excalidraw", ".xopp",
                               ".md", ".markdown", ".canvas",
                               ".zip", ".enex", ".svg", ".note", ".ntb", ".sdocx", ".rm",
                               ".pkdrawing", ".one", ".nebo", ".noteful")
                           and f != "converted.reachnotes"]
                self.assertGreaterEqual(len(sources), 1, slug)
            with open(os.path.join(notes_dir, "notes.json")) as f:
                entries = json.load(f)
            if slug.split("-")[-1] not in write_only:
                self.assertIn("converted",
                              [e["key"] for e in entries])


if __name__ == "__main__":
    unittest.main()
