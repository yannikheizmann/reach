"""Evernote ENEX: notes, tags, resources and the ENML body."""
import base64
import hashlib
import os
import shutil
import tempfile
import unittest

from reach import notes

PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108020000009077"
    "53de0000000c4944415408d763f8ffff3f0005fe02fea735b24b0000000049"
    "454e44ae426082")

ENEX = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE en-export SYSTEM "http://xml.evernote.com/pub/evernote-export3.dtd">
<en-export export-date="20260101T000000Z" application="Evernote" version="10">
<note>
<title>MPC lecture</title>
<content><![CDATA[<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE en-note SYSTEM "http://xml.evernote.com/pub/enml2.dtd">
<en-note><h1>Stability</h1><div>A plan replans.</div>
<div><en-media hash="%s" type="image/png"/></div></en-note>]]></content>
<created>20260101T090000Z</created>
<tag>mpc</tag><tag>rci</tag>
<resource><data encoding="base64">%s</data><mime>image/png</mime>
<resource-attributes><file-name>figure.png</file-name></resource-attributes>
</resource>
<note-attributes><author>someone</author></note-attributes>
</note>
<note><title>Plain</title><content><![CDATA[
<!DOCTYPE en-note SYSTEM "http://xml.evernote.com/pub/enml2.dtd">
<en-note><div>just a line</div></en-note>]]></content></note>
</en-export>"""


class Enex(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-enex-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "export.enex")
        digest = hashlib.md5(PNG).hexdigest()
        open(self.path, "w", encoding="utf-8").write(
            ENEX % (digest, base64.b64encode(PNG).decode()))

    def test_notes_tags_and_resources(self):
        doc, report = notes.load(self.path, "enex")
        self.assertEqual(len(doc["pages"]), 2)
        first = doc["pages"][0]
        self.assertEqual(first["title"], "MPC lecture")
        self.assertEqual(first["tags"], ["mpc", "rci"])
        self.assertEqual(first["frontmatter"]["created"],
                         "20260101T090000Z")
        kinds = [b["type"] for b in first["blocks"]]
        for want in ("heading", "paragraph", "embed"):
            self.assertIn(want, kinds)
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, "figure.png")))
        self.assertEqual(open(os.path.join(self.tmp, "figure.png"),
                              "rb").read(), PNG)
        caps = {e["capability"] for e in report.entries}
        self.assertIn("note attributes", caps)

    def test_an_export_written_back_keeps_notes_and_resources(self):
        doc, _ = notes.load(self.path, "enex")
        out = os.path.join(self.tmp, "back.enex")
        report = notes.save(doc, out, "enex")
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])
        text = open(out, encoding="utf-8").read()
        self.assertIn("en-media", text)
        self.assertIn("MPC lecture", text)
        self.assertIn("<tag>mpc</tag>", text)
        back, _ = notes.load(out, "enex")
        self.assertEqual(len(back["pages"]), 2)
        self.assertTrue([b for b in back["pages"][0]["blocks"]
                         if b["type"] == "embed"])


if __name__ == "__main__":
    unittest.main()
