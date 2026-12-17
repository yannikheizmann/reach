"""The Notes shelf attaches original files and never converts them."""
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit
from zipfile import ZipFile

from reach.crawler import Graph


class GoodNotesAttachmentsTest(unittest.TestCase):
    def test_only_notebooks_register_and_preview_bytes_are_unchanged(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "GOAL.md").write_text("# Test project\n")
            topic = root / "_reach" / "topic"
            shelf = topic / "_notes"
            shelf.mkdir(parents=True)
            (root / "_reach" / ".meta").write_text("# Test project\n")
            (topic / ".meta").write_text("# Topic\n")
            notebook = shelf / "Lecture.goodnotes"
            with ZipFile(notebook, "w") as archive:
                archive.writestr("schema.pb", b"\x08\x19")
            preview = shelf / "Lecture.pdf"
            preview.write_bytes(b"%PDF-1.7\nnative preview bytes\n")
            (shelf / "Standalone.pdf").write_bytes(preview.read_bytes())
            (shelf / "Old.reachnotes").write_text("{}")
            (shelf / "Sketch.excalidraw").write_text("{}")
            (shelf / "Unpreviewed.goodnotes").write_bytes(notebook.read_bytes())
            summary = shelf / "Lecture.md"
            summary.write_text("# Lecture\n\nWhat the notebook holds.\n")
            (shelf / "Orphan.md").write_text("# Orphan\n\nNo notebook.\n")

            graph = Graph(str(root), offline=True).crawl()
            out = root / "out"
            graph.write(str(out))
            bundle = "topic/_notes"
            self.assertEqual(graph.nodes[bundle]["parent"], "topic")
            # a notebook's summary belongs to the notebook, never to
            # the shelf it hangs in
            self.assertEqual(graph.nodes[bundle]["title"], "Notes")
            self.assertEqual(graph.nodes[bundle]["docText"], "")
            self.assertEqual(
                {n["id"] for n in graph.nodes.values() if n["parent"] == bundle},
                {bundle + "/Lecture", bundle + "/Unpreviewed"})
            note = graph.nodes[bundle + "/Lecture"]
            self.assertEqual((out / note["noteFile"]).read_bytes(),
                             notebook.read_bytes())
            self.assertEqual((out / urlsplit(note["notePreview"]).path).read_bytes(),
                             preview.read_bytes())
            self.assertNotIn("notePreview", graph.nodes[bundle + "/Unpreviewed"])
            self.assertIn("What the notebook holds.", note["docText"])
            self.assertIn("Lecture.md", note["files"])
            self.assertEqual(graph.nodes[bundle + "/Unpreviewed"]["docText"], "")
            self.assertNotIn(bundle + "/Orphan", graph.nodes)

    def test_notebooks_nest_in_folders_and_folders_become_pages(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "GOAL.md").write_text("# Test project\n")
            topic = root / "_reach" / "topic"
            shelf = topic / "_notes"
            (shelf / "Series" / "Deep").mkdir(parents=True)
            (shelf / "Empty").mkdir()
            (root / "_reach" / ".meta").write_text("# Test project\n")
            (topic / ".meta").write_text("# Topic\n")

            def notebook(path):
                with ZipFile(path, "w") as archive:
                    archive.writestr("schema.pb", b"\x08\x19")
                path.with_suffix(".pdf").write_bytes(
                    b"%PDF-1.7\n" + path.stem.encode() + b"\n")

            notebook(shelf / "Lecture.goodnotes")
            notebook(shelf / "Series" / "Intro.goodnotes")
            notebook(shelf / "Series" / "Deep" / "Chapter.goodnotes")
            (shelf / "A").mkdir()
            (shelf / "A" / "Notes.goodnotes").write_bytes(
                (shelf / "Lecture.goodnotes").read_bytes())
            (shelf / "B").mkdir()
            (shelf / "B" / "Notes.goodnotes").write_bytes(
                (shelf / "Lecture.goodnotes").read_bytes())

            graph = Graph(str(root), offline=True).crawl()
            out = root / "out"
            graph.write(str(out))
            bundle = "topic/_notes"
            expect = {
                bundle + "/Series": bundle,
                bundle + "/Series/Intro": bundle + "/Series",
                bundle + "/Series/Deep": bundle + "/Series",
                bundle + "/Series/Deep/Chapter": bundle + "/Series/Deep",
                bundle + "/Empty": bundle,
                bundle + "/A/Notes": bundle + "/A",
                bundle + "/B/Notes": bundle + "/B",
            }
            for nid, parent in expect.items():
                with self.subTest(node=nid):
                    self.assertEqual(graph.nodes[nid]["parent"], parent)
            self.assertTrue(graph.nodes[bundle + "/Series"]["noteFolder"])
            self.assertNotIn("noteFile", graph.nodes[bundle + "/Series"])
            self.assertNotIn("noteFile", graph.nodes[bundle + "/Empty"])
            self.assertEqual(
                graph.nodes[bundle + "/Series/Deep/Chapter"]["files"][0],
                "Chapter.goodnotes")
            intro = graph.nodes[bundle + "/Series/Intro"]
            self.assertEqual((out / urlsplit(intro["notePreview"]).path).read_bytes(),
                             b"%PDF-1.7\nIntro\n")
            chapter = graph.nodes[bundle + "/Series/Deep/Chapter"]
            self.assertEqual((out / urlsplit(chapter["notePreview"]).path).read_bytes(),
                             b"%PDF-1.7\nChapter\n")
            self.assertNotEqual(graph.nodes[bundle + "/A/Notes"]["noteFile"],
                                graph.nodes[bundle + "/B/Notes"]["noteFile"])
            self.assertNotEqual(
                (out / graph.nodes[bundle + "/A/Notes"]["noteFile"]).resolve(),
                (out / graph.nodes[bundle + "/B/Notes"]["noteFile"]).resolve())

    def test_a_folder_and_a_notebook_with_one_slug_do_not_collide(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "GOAL.md").write_text("# Test project\n")
            topic = root / "_reach" / "topic"
            shelf = topic / "_notes"
            (shelf / "lectures").mkdir(parents=True)
            (root / "_reach" / ".meta").write_text("# Test project\n")
            (topic / ".meta").write_text("# Topic\n")
            with ZipFile(shelf / "lectures.goodnotes", "w") as archive:
                archive.writestr("schema.pb", b"\x08\x19")
            inside = shelf / "lectures" / "Week 1.goodnotes"
            inside.write_bytes((shelf / "lectures.goodnotes").read_bytes())

            graph = Graph(str(root), offline=True).crawl()
            bundle = "topic/_notes"
            folder_node = graph.nodes[bundle + "/lectures"]
            self.assertTrue(folder_node.get("noteFolder"))
            self.assertNotIn("noteFile", folder_node)
            self.assertEqual(graph.nodes[bundle + "/lectures/Week 1"]["parent"],
                             bundle + "/lectures")
