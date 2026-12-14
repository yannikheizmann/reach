"""The notes interchange: the canonical model, the adapters, and
the proofs that a mapping carries what it claims.

A conversion is checked in the way the rulebook promises: random
documents go through each adapter and come back canonical; the
fidelity report is checked against reality (a claimed loss must
happen, a claimed exactness must hold); unknown files are refused
with a teaching message.
"""
import json
import os
import random
import shutil
import struct
import tempfile
import unittest
import zlib

from reach import notes
from reach.notes import model, registry
from reach.notes.fidelity import Report


def _png(w=40, h=30, rgb=(200, 30, 30)):
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6))
            + chunk(b"IEND", b""))


COLORS = ["#1e1e1e", "#c0392b", "#2563eb", "#2E6B46"]


def random_doc(rng, pages=None):
    pages = pages if pages is not None else rng.randint(1, 3)
    doc = {"type": model.KIND, "version": model.VERSION,
           "pages": []}
    if rng.random() < 0.5:
        doc["title"] = "Fuzz %d" % rng.randint(1, 999)
    for p in range(pages):
        w, h = rng.choice([(841.89, 1190.55), (1123, 1587),
                           (595, 842)])
        els = []
        for i in range(rng.randint(0, 8)):
            t = rng.choice([x for x in model.ELEMENT_TYPES
                            if x not in ("image", "note", "frame",
                                         "audio", "video", "file")])
            col = rng.choice(COLORS)
            op = rng.choice([100, 100, 55, 30])
            e = {"id": "e%d-%d" % (p, i), "type": t,
                 "strokeColor": col, "strokeWidth":
                 rng.choice([0.5, 1, 2, 3]), "opacity": op}
            if t in ("freedraw", "path", "line", "arrow"):
                n = rng.randint(2, 12)
                e["points"] = [[rng.uniform(0, w / 2),
                                rng.uniform(0, h / 2)]
                               for _ in range(n)]
                e["x"] = 0
                e["y"] = 0
                if t == "freedraw" and rng.random() < 0.5:
                    e["widths"] = [rng.uniform(0.3, 4)
                                   for _ in range(n)]
                if t == "path" and rng.random() < 0.7:
                    e["closed"] = True
                    e["backgroundColor"] = rng.choice(
                        ["transparent", "#fff6d5", "#dbeafe"])
                    e["fillOpacity"] = rng.choice([100, 10, 35])
            elif t == "text":
                e.update({"x": rng.uniform(0, w), "y":
                          rng.uniform(0, h), "width": 100,
                          "height": 24, "fontSize":
                          rng.choice([16, 20, 32]),
                          "text": "row %d" % i})
            else:
                e.update({"x": rng.uniform(0, w / 2),
                          "y": rng.uniform(0, h / 2),
                          "width": rng.uniform(10, 200),
                          "height": rng.uniform(10, 200)})
                if rng.random() < 0.4 and t in (
                        "rectangle", "ellipse", "diamond"):
                    e["backgroundColor"] = "#fff6d5"
                    e["fillOpacity"] = rng.choice([100, 12])
            els.append(e)
        bg = None
        if rng.random() < 0.25:
            bg = {"type": "pdf", "file": "source.pdf",
                  "page": rng.randint(1, 3)}
        doc["pages"].append({"page": {"width": w, "height": h},
                             "background": bg, "elements": els})
    return model.validate(doc)


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-notes-format-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def path(self, name):
        return os.path.join(self.tmp, name)


class Model(Workspace):
    def test_a_document_must_hold_together(self):
        good = random_doc(random.Random(1))
        self.assertEqual(model.validate(good), good)
        bad = [
            ({"type": "other", "version": 1,
              "pages": [model.blank_page()]}, "not a"),
            ({"type": model.KIND, "version": 9,
              "pages": [model.blank_page()]}, "version"),
            ({"type": model.KIND, "version": model.VERSION,
              "pages": []}, "at least one page"),
        ]
        for doc, why in bad:
            with self.assertRaises(model.NoteError) as e:
                model.validate(doc)
            self.assertIn(why, str(e.exception))
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{"type": "nope", "id": "x"}]
        with self.assertRaises(model.NoteError):
            model.validate(doc)
        doc = model.new_document()
        doc["pages"][0]["elements"] = [
            {"id": "a", "type": "freedraw", "points": [[0, 0]]}]
        self.assertTrue(model.validate(doc))

    def test_extra_fields_ride_through(self):
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "rectangle", "x": 0, "y": 0,
            "width": 5, "height": 5, "vendorExtra": {"k": 1}}]
        out = model.validate(doc)
        self.assertEqual(out["pages"][0]["elements"][0]
                         ["vendorExtra"], {"k": 1})

    def test_the_lossless_bucket_keeps_the_source(self):
        doc = model.stamp(model.new_document("x"), "image",
                          "photo.png", b"abc")
        self.assertEqual(doc["conversion"]["adapter"], "image")
        self.assertEqual(doc["conversion"]["source_size"], 3)
        import base64
        self.assertEqual(base64.b64decode(doc["source"]["bytes"]),
                         b"abc")


class Native(Workspace):
    def test_round_trip_is_exact(self):
        rng = random.Random(7)
        for _ in range(10):
            doc = random_doc(rng)
            p = self.path("a.reachnotes")
            r = notes.save(doc, p)
            self.assertFalse(r.losses)
            self.assertFalse(r.approximations)
            back, _ = notes.load(p)
            self.assertEqual(back, doc)

    def test_a_bad_file_teaches(self):
        p = self.path("bad.reachnotes")
        with open(p, "w") as f:
            f.write("{not json")
        with self.assertRaises(model.NoteError) as e:
            notes.load(p)
        self.assertIn("not valid JSON", str(e.exception))


class PDF(Workspace):
    def test_round_trip_restores_the_document(self):
        rng = random.Random(11)
        for _ in range(6):
            doc = random_doc(rng)
            p = self.path("a.pdf")
            notes.save(doc, p, "pdf")
            back, report = notes.load(p)
            self.assertEqual(back["pages"], doc["pages"])

    def test_image_background_survives_visually(self):
        with open(self.path("bg.png"), "wb") as f:
            f.write(_png())
        doc = model.new_document()
        doc["pages"][0]["background"] = {"type": "image",
                                         "file": "bg.png"}
        doc["pages"][0]["elements"] = [{
            "id": "t", "type": "text", "x": 20, "y": 30,
            "text": "hello", "fontSize": 20,
            "strokeColor": "#111111"}]
        p = self.path("img.pdf")
        r = notes.save(doc, p, "pdf")
        self.assertEqual(r.losses, [])
        back, _ = notes.load(p)
        self.assertEqual(back["pages"], doc["pages"])
        with open(p, "rb") as f:
            self.assertIn(b"/Subtype /Image", f.read())

    def test_a_pdf_background_is_reported_lost_for_foreign_viewers(self):
        doc = model.new_document()
        doc["pages"][0]["background"] = {"type": "pdf",
                                         "file": "src.pdf", "page": 2}
        r = notes.save(doc, self.path("b.pdf"), "pdf")
        lost = [e["capability"] for e in r.losses]
        self.assertIn("pdf background", lost)
        # ... and kept for reach's own round trip
        back, _ = notes.load(self.path("b.pdf"))
        self.assertEqual(back["pages"][0]["background"],
                         doc["pages"][0]["background"])

    def test_a_foreign_pdf_names_its_limits(self):
        p = self.path("foreign.pdf")
        # a minimal pdf with one text run and no reach comments
        content = b"BT /F1 24 Tf 72 700 Td (foreign) Tj ET"
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            (b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
             b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> "
             b">> >>"),
            (b"<< /Length %d >>\nstream\n" % len(content) + content
             + b"\nendstream"),
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        ]
        out = bytearray(b"%PDF-1.4\n")
        offs = []
        for i, o in enumerate(objects, 1):
            offs.append(len(out))
            out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
        xref = len(out)
        out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
        for o in offs:
            out += b"%010d 00000 n \n" % o
        out += (b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n"
                b"%d\n%%%%EOF\n" % (len(objects) + 1, xref))
        with open(p, "wb") as f:
            f.write(out)
        doc, report = notes.load(p, "pdf")
        self.assertEqual(len(doc["pages"]), 1)
        self.assertEqual(doc["pages"][0]["background"]["type"], "pdf")
        caps = {e["capability"]: e["status"] for e in report.entries}
        self.assertIn(caps.get("identity"), ("approx", "lost"))
        self.assertEqual(caps.get("pages"), "exact")


class Image(Workspace):
    def test_a_photo_is_a_one_page_note(self):
        p = self.path("photo.png")
        with open(p, "wb") as f:
            f.write(_png(80, 60))
        doc, r = notes.load(p)
        self.assertEqual(doc["pages"][0]["page"],
                         {"width": 80, "height": 60})
        self.assertEqual(doc["pages"][0]["background"],
                         {"type": "image", "file": "photo.png"})
        self.assertEqual([e["status"] for e in r.entries],
                         ["exact", "approx"])

    def test_detection_reads_magic_over_a_wrong_extension(self):
        p = self.path("notes.dat")
        with open(p, "wb") as f:
            f.write(_png())
        a = registry.detect(p)
        self.assertEqual(a.name, "image")

    def test_an_unknown_file_is_refused(self):
        p = self.path("thing.bin")
        with open(p, "wb") as f:
            f.write(b"\x00\x01\x02")
        with self.assertRaises(model.NoteError):
            notes.load(p)


class Rulebook(unittest.TestCase):
    """The CLI lists every adapter with its capabilities; the
    rulebook must not drift from the code."""

    def test_capabilities_are_declared(self):
        caps = registry.capabilities()
        self.assertIn("reachnotes", caps)
        self.assertIn("pdf", caps)
        self.assertIn("image", caps)
        for name, c in caps.items():
            self.assertTrue(c, name)
            for cap in c:
                self.assertIn(cap, ("read", "write",
                                    "roundtrip-comments"), name)

    def test_the_rulebook_documents_every_adapter(self):
        with open(os.path.join(
                os.path.dirname(__file__), "..", "docs",
                "notes-adapters.md"), encoding="utf-8") as f:
            text = f.read()
        for name in registry.capabilities():
            self.assertIn(name, text,
                          "docs/notes-adapters.md misses %r" % name)

    def test_every_writer_declares_its_backgrounds(self):
        for a in registry.adapters():
            if "write" in a.capabilities:
                self.assertTrue(hasattr(a, "backgrounds"),
                                "%s does not declare backgrounds"
                                % a.name)

    def test_the_coverage_table_matches_the_registry(self):
        with open(os.path.join(
                os.path.dirname(__file__), "..", "docs",
                "notes-coverage.md"), encoding="utf-8") as f:
            text = f.read()
        caps = registry.capabilities()
        self.assertIn("Twenty-one core adapters", text)
        section = text.split("## Adapters today", 1)[1] \
            .split("Still refused", 1)[0]
        rows = {}
        for line in section.splitlines():
            if not line.startswith("| ") or line.startswith("| adapter"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) != 4:
                continue
            name, _ext, read, write = cells
            if name in caps:
                rows[name] = (read, write)
        self.assertEqual(set(rows), set(caps),
                         "coverage table and registry disagree")
        for name, (read, write) in rows.items():
            self.assertEqual(read.startswith("yes"),
                             "read" in caps[name], name)
            self.assertEqual(write.startswith("yes"),
                             "write" in caps[name], name)


if __name__ == "__main__":
    unittest.main()
