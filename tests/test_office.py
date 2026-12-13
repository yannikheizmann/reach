"""Office documents as notes: DOCX, ODT and RTF read the text layer
and say what a page layout keeps that the model does not."""
import os
import shutil
import tempfile
import unittest
import zipfile

from reach import notes

DOCX = """<?xml version="1.0"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
<w:body>
<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Stability</w:t></w:r></w:p>
<w:p><w:r><w:t>A plan </w:t></w:r><w:r><w:rPr><w:b/></w:rPr><w:t>replans</w:t></w:r></w:p>
<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/></w:numPr></w:pPr><w:r><w:t>first item</w:t></w:r></w:p>
<w:tbl><w:tr><w:tc><w:p><w:r><w:t>Q</w:t></w:r></w:p></w:tc>
<w:tc><w:p><w:r><w:t>state</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
<w:p><w:r><w:drawing><a:blip r:embed="rId5"/></w:drawing></w:r></w:p>
</w:body></w:document>"""

ODT = """<?xml version="1.0"?>
<office:document-content
 xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0">
<office:automatic-styles>
<style:style style:name="T1"><style:text-properties
 fo:font-weight="bold"/></style:style>
</office:automatic-styles>
<office:body><office:text>
<text:h text:outline-level="1">Stability</text:h>
<text:p>A plan <text:span text:style-name="T1">replans</text:span></text:p>
<text:list><text:list-item><text:p>one</text:p></text:list-item></text:list>
</office:text></office:body></office:document-content>"""

RTF = (r"{\rtf1\ansi{\fonttbl\f0\fswiss Helvetica;}\f0\fs28 "
       r"Stability\par A \b bold\b0  line\par}")


class Office(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-office-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_docx_headings_runs_lists_tables_and_images(self):
        p = os.path.join(self.tmp, "x.docx")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", DOCX)
            z.writestr("word/_rels/document.xml.rels", (
                '<Relationships xmlns="http://schemas.openxmlformats.org'
                '/package/2006/relationships"><Relationship Id="rId5" '
                'Target="media/pic.png" Type="image"/></Relationships>'))
            z.writestr("word/media/pic.png", b"\x89PNG\r\n\x1a\n")
        doc, report = notes.load(p, "docx")
        blocks = doc["pages"][0]["blocks"]
        kinds = [b["type"] for b in blocks]
        self.assertEqual(blocks[0]["type"], "heading")
        self.assertEqual(blocks[0]["level"], 1)
        self.assertEqual(blocks[1]["spans"][1]["bold"], True)
        self.assertIn("list", kinds)
        self.assertIn("table", kinds)
        self.assertIn("embed", kinds)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp,
                                                    "pic.png")))
        self.assertTrue([e for e in report.entries
                         if e["capability"] == "layout"])

    def test_odt_headings_runs_and_lists(self):
        p = os.path.join(self.tmp, "x.odt")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("content.xml", ODT)
        doc, _ = notes.load(p, "odt")
        blocks = doc["pages"][0]["blocks"]
        self.assertEqual([b["type"] for b in blocks],
                         ["heading", "paragraph", "list"])
        self.assertEqual(blocks[1]["spans"][1]["bold"], True)

    def test_rtf_paragraphs_and_runs(self):
        p = os.path.join(self.tmp, "x.rtf")
        open(p, "w").write(RTF)
        doc, report = notes.load(p, "rtf")
        blocks = doc["pages"][0]["blocks"]
        self.assertEqual(len(blocks), 2)
        self.assertIn("Stability", blocks[0]["spans"][0]["text"])
        self.assertTrue(any(sp.get("bold") for sp in blocks[1]["spans"]))

    def test_a_docx_without_a_body_is_refused(self):
        p = os.path.join(self.tmp, "bad.docx")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("readme.txt", "not a document")
        with self.assertRaises(Exception):
            notes.load(p, "docx")


if __name__ == "__main__":
    unittest.main()
