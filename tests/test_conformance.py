"""The conformance kit: one note in every format, converted back,
compared, and assembled into a served project."""
import json
import os
import shutil
import tempfile
import unittest

from reach.notes import conformance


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
        self.assertEqual(verdicts["reachnotes"], "exact")
        self.assertEqual(verdicts["pdf"], "exact")
        self.assertEqual(verdicts["image"], "exact")
        # goodnotes cannot carry shapes as shapes nor text at all;
        # the kit must say so instead of pretending
        self.assertEqual(verdicts["goodnotes"], "approximate")
        gn = [r for r in report if r["adapter"] == "goodnotes"][0]
        self.assertTrue(gn["differences"])
        self.assertTrue(os.path.isfile(
            os.path.join(self.tmp, "report.html")))
        with open(os.path.join(self.tmp, "report.json")) as f:
            self.assertEqual(len(json.load(f)), len(report))

    def test_every_topic_pairs_source_and_conversion(self):
        conformance.build(self.tmp)
        reach = os.path.join(self.tmp, "project", "_reach")
        self.assertEqual(sorted(d for d in os.listdir(reach)
                                if d[0].isdigit()),
                         ["01-native", "02-pdf", "03-goodnotes",
                          "04-image"])
        for slug in ("01-native", "02-pdf", "03-goodnotes",
                     "04-image"):
            notes_dir = os.path.join(reach, slug, "_notes")
            self.assertTrue(os.path.isfile(os.path.join(
                notes_dir, "converted.reachnotes")), slug)
            sources = [f for f in os.listdir(notes_dir)
                       if os.path.splitext(f)[1].lower() in (
                           ".pdf", ".png", ".jpg", ".goodnotes",
                           ".reachnotes") and f != "converted.reachnotes"]
            self.assertEqual(len(sources), 1, slug)
            with open(os.path.join(notes_dir, "notes.json")) as f:
                entries = json.load(f)
            self.assertIn("converted",
                          [e["key"] for e in entries])


if __name__ == "__main__":
    unittest.main()
