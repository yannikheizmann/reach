"""Every vendor import records where it came from, and keeps the
source bytes: a conversion is never one-way."""
import os
import shutil
import struct
import tempfile
import unittest
import zlib

from reach import notes


def _png(w=40, h=30):
    rows = [b"\x00" + bytes([200, 30, 30] * w) for _ in range(h)]

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))


class Provenance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-prov-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_every_vendor_adapter_stamps_its_source(self):
        with open(os.path.join(self.tmp, "p.png"), "wb") as f:
            f.write(_png())
        doc, _ = notes.load(os.path.join(self.tmp, "p.png"))
        src = os.path.join(self.tmp, "src.reachnotes")
        notes.save(doc, src, "reachnotes")
        cases = [("image", src, None), ("pdf", None, None),
                 ("goodnotes", None, None), ("xournal", None, None),
                 ("excalidraw", None, None)]
        base, _ = notes.load(src)
        for name, _a, _b in cases:
            ext = {"image": "png", "pdf": "pdf",
                   "goodnotes": "goodnotes", "xournal": "xopp",
                   "excalidraw": "excalidraw"}[name]
            p = os.path.join(self.tmp, "x." + ext)
            if name == "image":
                p = os.path.join(self.tmp, "p.png")
            else:
                notes.save(base, p, name)
            back, _ = notes.load(p, name)
            conv = back.get("conversion") or {}
            self.assertEqual(conv.get("adapter"), name, name)
            self.assertTrue(conv.get("source_sha256"), name)
            self.assertTrue(conv.get("source_size"), name)
            self.assertTrue((back.get("source") or {}).get("bytes"),
                            name)


if __name__ == "__main__":
    unittest.main()
