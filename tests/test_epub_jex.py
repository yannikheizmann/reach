"""EPUB (read) and Joplin JEX (read, write)."""
import io
import os
import shutil
import tarfile
import tempfile
import unittest
import zipfile

from reach import notes

PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d494844520000000100000001080200000090"
    "7753de0000000c4944415408d763f8ffff3f0005fe02fea735b24b0000000049"
    "454e44ae426082")


def epub(path):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("mimetype", "application/epub+zip")
        z.writestr("META-INF/container.xml",
                   '<?xml version="1.0"?><container version="1.0" '
                   'xmlns="urn:oasis:names:tc:opendocument:xmlns:'
                   'container"><rootfiles><rootfile '
                   'full-path="OEBPS/content.opf" media-type='
                   '"application/oebps-package+xml"/></rootfiles>'
                   '</container>')
        z.writestr("OEBPS/content.opf",
                   '<?xml version="1.0"?><package xmlns="http://www.'
                   'idpf.org/2007/opf" version="2.0"><manifest>'
                   '<item id="c1" href="ch1.xhtml" media-type='
                   '"application/xhtml+xml"/><item id="c2" href='
                   '"ch2.xhtml" media-type="application/xhtml+xml"/>'
                   '<item id="i1" href="pic.png" media-type='
                   '"image/png"/></manifest><spine><itemref idref='
                   '"c1"/><itemref idref="c2"/></spine></package>')
        z.writestr("OEBPS/ch1.xhtml",
                   "<html><head><title>One</title></head><body><h1>"
                   "Stability</h1><p>text</p><img src='pic.png'/></body>"
                   "</html>")
        z.writestr("OEBPS/ch2.xhtml",
                   "<html><head><title>Two</title></head><body><p>more"
                   "</p></body></html>")
        z.writestr("OEBPS/pic.png", PNG)


def jex(path):
    with tarfile.open(path, "w") as t:
        body = ("Stability\n=========\n\nid: abc\ncreated_time: "
                "1700000000000\n\n# Stability\n\nA plan replans.\n\n"
                "![pic](:/deadbeef.png)\n").encode()
        info = tarfile.TarInfo("abc.md")
        info.size = len(body)
        t.addfile(info, io.BytesIO(body))
        info = tarfile.TarInfo("resources/deadbeef.png")
        info.size = len(PNG)
        t.addfile(info, io.BytesIO(PNG))


class Epub(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-epub-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "book.epub")
        epub(self.path)

    def test_chapters_in_spine_order_with_images(self):
        doc, report = notes.load(self.path, "epub")
        self.assertEqual([p["title"] for p in doc["pages"]],
                         ["One", "Two"])
        kinds = [b["type"] for b in doc["pages"][0]["blocks"]]
        self.assertIn("heading", kinds)
        self.assertIn("embed", kinds)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp,
                                                    "pic.png")))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("book structure", "lost"), caps)


class Jex(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-jex-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "export.jex")
        jex(self.path)

    def test_notes_resources_and_metadata(self):
        doc, report = notes.load(self.path, "jex")
        page = doc["pages"][0]
        self.assertEqual(page["title"], "Stability")
        self.assertEqual(page["frontmatter"]["created_time"],
                         "1700000000000")
        kinds = [b["type"] for b in page["blocks"]]
        self.assertEqual(kinds, ["heading", "paragraph", "embed"])
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, "export-resources", "deadbeef.png")))
        self.assertEqual(page["blocks"][-1]["file"],
                         "export-resources/deadbeef.png")

    def test_a_round_trip_keeps_notes_and_resources(self):
        doc, _ = notes.load(self.path, "jex")
        out = os.path.join(self.tmp, "back.jex")
        notes.save(doc, out, "jex")
        back, _ = notes.load(out, "jex")
        self.assertEqual([b["type"] for b in back["pages"][0]["blocks"]],
                         ["heading", "paragraph", "embed"])
        self.assertEqual(back["pages"][0]["frontmatter"]["created_time"],
                         "1700000000000")


if __name__ == "__main__":
    unittest.main()
