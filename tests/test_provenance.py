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
        doc = notes.new_document("Provenance")
        doc["pages"][0]["background"] = {"type": "image", "file": "p.png"}
        archive = os.path.join(self.tmp, "example.goodnotes")
        notes.save(doc, archive, "goodnotes")
        back, _ = notes.load(archive)
        self.assertEqual(back["conversion"]["adapter"], "goodnotes")
        self.assertTrue(back["conversion"]["source_sha256"])
        self.assertTrue(back["conversion"]["source_size"])
        self.assertTrue(back["source"]["bytes"])


if __name__ == "__main__":
    unittest.main()
