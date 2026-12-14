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
        for name in ("sample.reachnotes", "sample.goodnotes", "photo.png"):
            self.assertIn(name, inputs)
        verdicts = {r["adapter"]: r["verdict"] for r in report}
        self.assertEqual(verdicts, {"reachnotes": "exact", "goodnotes": "approximate"})
        gn = next(r for r in report if r["adapter"] == "goodnotes")
        self.assertTrue(gn["differences"])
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
        self.assertEqual(len(topics), len(writers))
        for slug in topics:
            notes_dir = os.path.join(reach, slug, "_notes")
            self.assertTrue(os.path.isfile(os.path.join(
                notes_dir, "converted.reachnotes")), slug)
            with open(os.path.join(notes_dir, "notes.json")) as f:
                entries = json.load(f)
            self.assertIn("converted", [e["key"] for e in entries])


if __name__ == "__main__":
    unittest.main()
