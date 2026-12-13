"""Foreign sources through reach: read a vendor file we did not write,
carry it to `.reachnotes`, then to a canvas and a print target.

Every case is a fixture committed in `tests/fixtures/` (some built by
a generator, some hand-built), so this exercises the readers against
files the writer did not produce. The assertions are the contract:
nothing disappears without a report entry, ink reaches a PDF, and a
text source's words reach both targets.
"""
import os
import shutil
import tempfile
import unittest

from reach import notes

FIX = os.path.join(os.path.dirname(__file__), "fixtures")

INK_CASES = [
    ("all-kinds.goodnotes", "goodnotes"),
    ("foreign-lists.goodnotes", "goodnotes"),
    ("remarkable/page.rm", "remarkable"),
    ("saber/page.sbn2", "saber"),
    ("notability/archive.note", "notability"),
    ("boox/note.note", "boox"),
    ("pencilkit/ink.pkdrawing", "pencilkit"),
    ("uim/ink.uim", "uim"),
    ("ntb/note.ntb", "ntb"),
    ("sdocx/note.sdocx", "sdocx"),
]

TEXT_CASES = [
    ("html/note.html", "html", ["Stability"]),
    ("epub/book.epub", "epub", ["Stability"]),
    ("jex/export.jex", "jex", ["Stability"]),
    ("notion/Export", "notion", ["Reading notes"]),
    ("office/x.docx", "docx", ["Stability"]),
    ("office/x.odt", "odt", ["Stability"]),
    ("office/x.rtf", "rtf", ["Stability"]),
]


class Chain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-foreign-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _copy(self, rel):
        src = os.path.join(FIX, rel)
        dst = os.path.join(self.tmp, os.path.basename(rel.rstrip("/")))
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)
        else:
            shutil.copyfile(src, dst)
        return dst

    def _report_ok(self, report, label):
        for e in report.entries:
            self.assertIn(e["status"], ("exact", "approx", "lost"),
                          "%s: %s" % (label, e))

    def _pdf_text(self, doc):
        return " ".join(e.get("text") or "" for p in doc["pages"]
                        for e in p["elements"])

    def test_every_ink_source_reaches_reachnotes_and_a_pdf(self):
        for rel, adapter in INK_CASES:
            with self.subTest(rel):
                src = self._copy(rel)
                doc, report = notes.load(src, adapter)
                self._report_ok(report, adapter)
                elements = [e for p in doc["pages"]
                            for e in p["elements"]]
                self.assertTrue(elements, "%s read no elements"
                                % adapter)
                ink = [e for e in elements
                       if e["type"] in ("freedraw", "path", "arrow",
                                        "line")]
                mid = os.path.join(self.tmp, "mid.reachnotes")
                notes.save(doc, mid, "reachnotes")
                again, _ = notes.load(mid, "reachnotes")
                self.assertEqual(len(again["pages"]), len(doc["pages"]))
                pdf = os.path.join(self.tmp, "out.pdf")
                r = notes.save(again, pdf, "pdf")
                self._report_ok(r, "pdf")
                back, _ = notes.load(pdf, "pdf")
                if ink:
                    strokes = [e for p in back["pages"]
                               for e in p["elements"]
                               if e["type"] in ("freedraw", "path")]
                    self.assertTrue(strokes, "%s lost its ink on the way "
                                    "to PDF" % adapter)
                canvas = os.path.join(self.tmp, "out.canvas")
                r2 = notes.save(again, canvas, "jsoncanvas")
                self._report_ok(r2, "jsoncanvas")
                if ink:
                    self.assertTrue([e for e in r2.entries
                                     if e["status"] == "lost"],
                                    "jsoncanvas has no ink node; the "
                                    "loss must be declared")

    def test_every_text_source_reaches_a_pdf_and_a_canvas_with_its_words(self):
        for rel, adapter, words in TEXT_CASES:
            with self.subTest(rel):
                src = self._copy(rel)
                doc, report = notes.load(src, adapter)
                self._report_ok(report, adapter)
                self.assertGreaterEqual(
                    sum(len(p["blocks"]) for p in doc["pages"]), 1)
                pdf = os.path.join(self.tmp, "t.pdf")
                notes.save(doc, pdf, "pdf")
                pdoc, _ = notes.load(pdf, "pdf")
                text = self._pdf_text(pdoc)
                for word in words:
                    self.assertIn(word, text,
                                  "%s lost %r on the way to PDF"
                                  % (adapter, word))
                canvas = os.path.join(self.tmp, "t.canvas")
                notes.save(doc, canvas, "jsoncanvas")
                cdoc, _ = notes.load(canvas, "jsoncanvas")
                words_out = " ".join(e.get("text") or ""
                                     for p in cdoc["pages"]
                                     for e in p["elements"])
                for word in words:
                    self.assertIn(word, words_out,
                                  "%s lost %r on the way to canvas"
                                  % (adapter, word))


if __name__ == "__main__":
    unittest.main()
