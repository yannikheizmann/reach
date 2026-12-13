"""Notion: the export (Markdown + CSV, folder or zip) read into the
block model and written back. Views, formulas, rollups, relations
and synced blocks are computed by Notion and cannot exist in an
export; the adapter says so rather than pretending."""
import json
import os
import shutil
import tempfile
import unittest
import zipfile

from reach import notes
from reach.notes import model
from reach.notes.markdown_adapter import parse_markdown

PAGE = """# Reading notes

A page with a **toggle** and a callout.

<details>
<summary>Why MPC?</summary>

It carries the constraints inside the plan.

- one
- two
</details>

> 💡 Replanning is the feedback.

- [ ] read the survey
- [x] skim the intro

See [Papers](Papers.md) and [[Receding horizon]].
"""

CSV = """Name,Status,Year,Read
Hewing 2020,done,2020,Yes
Mayne 2000,open,2000,No
"""


def export(root):
    os.makedirs(root, exist_ok=True)
    open(os.path.join(root, "Reading notes.md"), "w",
         encoding="utf-8").write(PAGE)
    open(os.path.join(root, "Papers.md"), "w",
         encoding="utf-8").write("# Papers\n\nThe database lives here.\n")
    open(os.path.join(root, "Papers.csv"), "w",
         encoding="utf-8").write(CSV)
    return root


class Reading(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-notion-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.root = export(os.path.join(self.tmp, "Export"))

    def test_pages_toggles_callouts_and_links(self):
        doc, report = notes.load(self.root, "notion")
        pages = {p["metaSource"]: p for p in doc["pages"]}
        self.assertEqual(len(pages), 2)
        note = pages["Reading notes.md"]
        kinds = [b["type"] for b in note["blocks"]]
        self.assertIn("toggle", kinds)
        self.assertIn("callout", kinds)
        toggle = next(b for b in note["blocks"]
                      if b["type"] == "toggle")
        self.assertEqual("".join(sp["text"] for sp in toggle["spans"]),
                         "Why MPC?")
        self.assertIn("list", [c["type"] for c in toggle["children"]])
        callout = next(b for b in note["blocks"]
                       if b["type"] == "callout")
        self.assertEqual(callout["icon"], "💡")
        para = next(b for b in note["blocks"]
                    if b["type"] == "paragraph"
                    and any(sp.get("wikilink") for sp in b["spans"]))
        targets = [sp["wikilink"] for sp in para["spans"]
                   if sp.get("wikilink")]
        self.assertIn("Papers", targets)
        self.assertIn("Receding horizon", targets)

    def test_the_csv_becomes_a_database_with_a_schema(self):
        doc, report = notes.load(self.root, "notion")
        papers = next(p for p in doc["pages"]
                      if p["metaSource"] == "Papers.md")
        db = next(b for b in papers["blocks"]
                  if b["type"] == "database")
        kinds = {p["name"]: p["type"] for p in db["properties"]}
        self.assertEqual(kinds["Name"], "title")
        self.assertEqual(kinds["Status"], "select")
        self.assertEqual(kinds["Year"], "number")
        self.assertEqual(kinds["Read"], "checkbox")
        self.assertEqual(db["rows"][0]["cells"]["Year"], 2020)
        self.assertTrue(db["rows"][0]["cells"]["Read"])
        self.assertTrue([e for e in report.entries
                         if e["status"] == "lost"
                         and "cover" in e["capability"]])

    def test_a_zip_export_reads_the_same_way(self):
        z = os.path.join(self.tmp, "Export.zip")
        with zipfile.ZipFile(z, "w") as f:
            for name in os.listdir(self.root):
                f.write(os.path.join(self.root, name), name)
        doc, report = notes.load(z, "notion")
        self.assertEqual(len(doc["pages"]), 2)
        self.assertEqual(doc["source"]["name"], "Export.zip")


class Writing(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-notion-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.root = export(os.path.join(self.tmp, "In"))
        self.doc, _ = notes.load(self.root, "notion")

    def test_a_folder_round_trip_keeps_pages_blocks_and_csv(self):
        out = os.path.join(self.tmp, "Out")
        report = notes.save(self.doc, out, "notion")
        self.assertIn("Reading notes.md", os.listdir(out))
        self.assertIn("Papers.csv", os.listdir(out))
        back, _ = notes.load(out, "notion")
        self.assertEqual(len(back["pages"]), len(self.doc["pages"]))
        by = {p["metaSource"]: p for p in back["pages"]}
        kinds = [b["type"] for b in by["Reading notes.md"]["blocks"]]
        for want in ("toggle", "callout", "list", "paragraph"):
            self.assertIn(want, kinds)
        toggle = next(b for b in by["Reading notes.md"]["blocks"]
                      if b["type"] == "toggle")
        self.assertEqual("".join(sp["text"] for sp in toggle["spans"]),
                         "Why MPC?")
        self.assertTrue([e for e in report.entries
                         if e["capability"] == "database"
                         and e["status"] == "approx"])

    def test_a_zip_round_trip(self):
        z = os.path.join(self.tmp, "Out.zip")
        notes.save(self.doc, z, "notion")
        back, _ = notes.load(z, "notion")
        self.assertEqual(len(back["pages"]), 2)

    def test_views_and_covers_are_declared_not_silent(self):
        doc = model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{"page": {"width": 800, "height": 1000},
                       "layout": "flow", "cover": {"file": "c.png"},
                       "icon": "📐",
                       "blocks": [
                           {"type": "database",
                            "properties": [{"name": "Name",
                                            "type": "title"}],
                            "rows": [{"cells": {"Name": "a"}}],
                            "views": [{"type": "board"}]}]}]})
        out = os.path.join(self.tmp, "V")
        report = notes.save(doc, out, "notion")
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("database", "approx"), caps)
        self.assertIn(("covers and icons", "lost"), caps)


if __name__ == "__main__":
    unittest.main()
