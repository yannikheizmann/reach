"""HTML and Evernote ENEX: the exports almost every app can print.

The claims: HTML's semantic tags read into blocks and spans, a
folder of HTML pages reads as a document, ENML bodies read with
their resources extracted beside the note and `en-media` rewritten
to the files, and an export written back keeps notes, tags and
resources.
"""
import base64
import hashlib
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes.html_adapter import html_to_blocks

HTML = """<!doctype html><html><head><title>Lecture</title></head><body>
<h1>Stability</h1>
<p>A plan <strong>replans</strong> and keeps the <em>constraints</em>.</p>
<ul><li><input type="checkbox" checked> feasibility</li>
<li>stability<ul><li>nested</li></ul></li></ul>
<blockquote>mind the gap</blockquote>
<details><summary>Why?</summary><p>because</p></details>
<pre><code>print(1)</code></pre>
<table><tr><th>Q</th><th>state</th></tr><tr><td>1</td><td>2</td></tr></table>
<hr>
<p>See <a href="Papers.md">Papers</a> and <a href="https://example.org">web</a>.</p>
<img src="figure.png" alt="a figure">
</body></html>"""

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


class Html(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-html-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.path = os.path.join(self.tmp, "note.html")
        open(self.path, "w", encoding="utf-8").write(HTML)

    def test_the_blocks_and_spans(self):
        title, blocks = html_to_blocks(HTML)
        self.assertEqual(title, "Lecture")
        kinds = [b["type"] for b in blocks]
        for want in ("heading", "paragraph", "list", "quote", "toggle",
                     "code", "table", "divider", "embed"):
            self.assertIn(want, kinds)
        para = next(b for b in blocks if b["type"] == "paragraph")
        self.assertTrue(next(sp for sp in para["spans"]
                             if sp.get("bold"))["text"] == "replans")
        self.assertTrue(next(sp for sp in para["spans"]
                             if sp.get("italic"))["text"] ==
                        "constraints")
        lst = next(b for b in blocks if b["type"] == "list")
        self.assertTrue(lst["items"][0]["checked"])
        self.assertEqual(lst["items"][1]["children"][0]["type"], "list")
        last = blocks[-2]
        self.assertEqual(next(sp for sp in last["spans"]
                              if sp.get("wikilink"))["wikilink"],
                         "Papers")
        self.assertEqual(next(sp for sp in last["spans"]
                              if sp.get("link"))["link"],
                         "https://example.org")

    def test_a_file_round_trips_its_blocks(self):
        doc, report = notes.load(self.path, "html")
        out = os.path.join(self.tmp, "back.html")
        notes.save(doc, out, "html")
        back, _ = notes.load(out, "html")
        self.assertEqual([b["type"] for b in back["pages"][0]["blocks"]],
                         [b["type"] for b in doc["pages"][0]["blocks"]])
        self.assertIn("<details>", open(out).read())

    def test_a_folder_of_html_reads_as_pages(self):
        folder = os.path.join(self.tmp, "keep")
        os.makedirs(folder)
        open(os.path.join(folder, "a.html"), "w").write(
            "<html><body><p>one</p></body></html>")
        open(os.path.join(folder, "b.html"), "w").write(
            "<html><body><p>two</p></body></html>")
        doc, report = notes.load(folder, "html")
        self.assertEqual(len(doc["pages"]), 2)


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
