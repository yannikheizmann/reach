"""Image elements: written and read by every adapter that can hold
an image, with their geometry and their file preserved."""
import os
import shutil
import struct
import tempfile
import unittest
import zlib

from reach import notes
from reach.notes import model
from reach.notes.png import render_page


def _png(w=120, h=80):
    rows = []
    for y in range(h):
        row = bytearray([240] * (w * 3))
        for x in range(w):
            if abs(y - x * h // w) < 3:
                row[x * 3:x * 3 + 3] = b"\xc0\x39\x2b"
        rows.append(b"\x00" + bytes(row))

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))


class Images(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-images-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        with open(os.path.join(self.tmp, "pic.png"), "wb") as f:
            f.write(_png())

    def doc(self):
        d = model.new_document("images")
        d["pages"][0]["elements"] = [
            {"id": "i1", "type": "image", "x": 40, "y": 60,
             "width": 240, "height": 160, "angle": 0,
             "opacity": 100, "file": "pic.png"},
            {"id": "s1", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#111111", "backgroundColor":
             "transparent", "strokeWidth": 1, "opacity": 100,
             "points": [[10, 10], [80, 60]]},
        ]
        return model.validate(d)

    def test_every_writer_carries_an_image(self):
        for ad, ext in (("reachnotes", "reachnotes"),
                        ("pdf", "pdf"),
                        ("goodnotes", "goodnotes"),
                        ("excalidraw", "excalidraw"),
                        ("xournal", "xopp")):
            p = os.path.join(self.tmp, "a-" + ad + "." + ext)
            r = notes.save(self.doc(), p, ad)
            back, r2 = notes.load(p, ad)
            imgs = [e for pg in back["pages"]
                    for e in pg["elements"] if e["type"] == "image"]
            self.assertEqual(len(imgs), 1, ad)
            e = imgs[0]
            self.assertAlmostEqual(e["x"], 40, 0, ad)
            self.assertAlmostEqual(e["y"], 60, 0, ad)
            self.assertAlmostEqual(e["width"], 240, 0, ad)
            self.assertAlmostEqual(e["height"], 160, 0, ad)
            self.assertTrue(os.path.isfile(os.path.join(
                self.tmp, e["file"])), ad)

    def test_a_canvas_writes_a_png_with_the_embedded_document(self):
        out = os.path.join(self.tmp, "page.png")
        report = notes.save(self.doc(), out, "image")
        raw = open(out, "rb").read()
        self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertIn(b"reach-roundtrip", raw)
        back, read = notes.load(out, "image")
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]],
                         ["image", "freedraw"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)
        caps = {(e["capability"], e["status"]) for e in read.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)

    def test_raster_shows_text_images_and_media(self):
        page = {"page": {"width": 400, "height": 300},
                "background": None,
                "elements": [
                    {"id": "t", "type": "text", "x": 20, "y": 20,
                     "width": 300, "height": 40, "text": "Hello 123",
                     "fontSize": 24, "strokeColor": "#000000"},
                    {"id": "i", "type": "image", "x": 20, "y": 80,
                     "width": 120, "height": 80, "file": "pic.png"},
                    {"id": "a", "type": "audio", "x": 20, "y": 200,
                     "width": 120, "height": 40,
                     "file": "voice.m4a"}]}
        width, height, pixels, _scale = render_page(
            page, base_dir=self.tmp)
        self.assertGreater(width, 0)
        nonwhite = sum(1 for i in range(0, len(pixels), 3)
                       if pixels[i:i + 3] != b"\xff\xff\xff")
        self.assertGreater(nonwhite, 100)

    def test_the_image_writer_requires_a_png_target(self):
        with self.assertRaises(model.NoteError):
            notes.save(self.doc(), os.path.join(self.tmp, "page.jpg"),
                       "image")

    def test_an_image_round_trips_natively_exactly(self):
        p = os.path.join(self.tmp, "n.reachnotes")
        notes.save(self.doc(), p, "reachnotes")
        back, _ = notes.load(p)
        self.assertEqual(back, self.doc())


if __name__ == "__main__":
    unittest.main()
