"""OneNote .one: app-authored section, text reader, same-format write."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "onenote")


class OneNote(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-one-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "sample.one")
        shutil.copyfile(os.path.join(FIX, "sample.one"), self.path)

    def test_text_and_title_from_a_real_section(self):
        doc, report = notes.load(self.path, "onenote")
        self.assertEqual(len(doc["pages"]), 2)
        self.assertEqual(doc["title"], "Note 1")
        self.assertEqual(doc["pages"][0]["frontmatter"]["oneNoteTitle"],
                         "Note 1")
        self.assertEqual(doc["pages"][1]["frontmatter"]["oneNoteTitle"],
                         "Note 2")
        blocks = doc["pages"][0]["blocks"]
        self.assertTrue(blocks)

        def block_text(b):
            out = [sp.get("text", "") for sp in b.get("spans") or []]
            for item in b.get("items") or []:
                out.extend(sp.get("text", "")
                           for sp in item.get("spans") or [])
            for row in ([b.get("header")] if b.get("header") else []) \
                    + (b.get("rows") or []):
                for cell in row:
                    out.extend(sp.get("text", "") for sp in cell)
            out.append(b.get("text") or "")
            return out

        text = " ".join(t for b in blocks for t in block_text(b))
        self.assertIn("Maecenas mollis", text)
        self.assertIn("Note 1", text)
        lists = [b for b in blocks if b["type"] == "list"]
        self.assertTrue(lists)
        self.assertTrue(any("Maecenas mollis" in
                            item["spans"][0]["text"]
                            for b in lists for item in b["items"]))
        headings = [b for b in blocks if b["type"] == "heading"]
        self.assertTrue(any(b["spans"][0]["text"] == "Note 1"
                            for b in headings))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("text", "exact"), caps)
        self.assertIn(("pages", "exact"), caps)
        self.assertIn(("ink", "exact"), caps)

    def test_ink_strokes_from_a_synthetic_section(self):
        path = os.path.join(self.tmp, "ink.one")
        shutil.copyfile(os.path.join(FIX, "ink.one"), path)
        doc, report = notes.load(path, "onenote")
        self.assertEqual(len(doc["pages"]), 1)
        self.assertEqual(doc["title"], "Ink Page")
        page = doc["pages"][0]
        self.assertEqual(page["layout"], "canvas")
        self.assertEqual(page["page"], {"width": 720.0, "height": 792.0})
        self.assertEqual(page["frontmatter"]["oneNoteTitle"], "Ink Page")
        elements = page["elements"]
        self.assertEqual(len(elements), 1)
        stroke = elements[0]
        self.assertEqual(stroke["type"], "freedraw")
        self.assertEqual(stroke["strokeColor"], "#ff0000")
        self.assertAlmostEqual(stroke["strokeWidth"], 1.701, places=3)
        self.assertEqual(stroke["opacity"], 100)
        self.assertEqual(len(stroke["points"]), 4)
        self.assertAlmostEqual(stroke["points"][0][0], 283.46, places=2)
        self.assertAlmostEqual(stroke["points"][0][1], 566.93, places=2)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("ink", "exact"), caps)
        self.assertIn(("page size", "exact"), caps)

    def test_tables_and_images_from_a_real_section(self):
        path = os.path.join(self.tmp, "section2.one")
        shutil.copyfile(os.path.join(FIX, "section2.one"), path)
        doc, report = notes.load(path, "onenote")
        self.assertEqual(len(doc["pages"]), 3)
        tables = [b for p in doc["pages"] for b in p["blocks"]
                  if b["type"] == "table"]
        self.assertEqual(len(tables), 1)
        rows = tables[0]["rows"]
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[3][3][0]["text"], "Row 3 Column 4")
        images = [b for p in doc["pages"] for b in p["blocks"]
                  if b.get("kind") == "image"]
        self.assertEqual(len(images), 2)
        for image in images:
            self.assertTrue(os.path.isfile(os.path.join(
                self.tmp, image["file"])))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("tables", "exact"), caps)
        self.assertIn(("images", "exact"), caps)

    def test_detection_is_the_section_guid(self):
        self.assertEqual(notes.registry.detect(self.path).name,
                         "onenote")

    def test_the_original_section_writes_back_exactly(self):
        doc, _ = notes.load(self.path, "onenote")
        out = os.path.join(self.tmp, "back.one")
        notes.save(doc, out, "onenote")
        self.assertEqual(open(out, "rb").read(),
                         open(self.path, "rb").read())

    def test_writing_from_another_format_is_refused_with_a_route(self):
        doc = model.new_document("other")
        doc["pages"][0]["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#1e1e1e",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100, "points": [[0, 0], [10, 10]]}]
        with self.assertRaises(model.NoteError) as ctx:
            notes.save(doc, os.path.join(self.tmp, "x.one"), "onenote")
        self.assertIn("PDF", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
