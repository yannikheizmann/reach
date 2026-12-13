"""A note through every ordered pair of formats, and back: what the
pair can carry must survive, and what it cannot must be named.

The element matrix converts reach -> format -> reach. This suite
converts reach -> A -> B -> A -> reach, the chain a person actually
takes when moving a note between two apps. Every loss declared at
any step counts; an element that disappears without one fails.
"""
import os
import shutil
import struct
import tempfile
import unittest
import zlib

from reach import notes
from reach.notes import conformance, matrix, registry


def _png(w=64, h=48, rgb=(200, 57, 43)):
    rows = [b"\x00" + bytes(list(rgb) * w) for _ in range(h)]

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))


class Pairwise(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-pair-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        with open(os.path.join(self.tmp, "photo.png"), "wb") as f:
            f.write(_png())

    def _save(self, doc, tag, adapter):
        path = os.path.join(self.tmp, tag + adapter.extensions[0])
        rep = notes.save(doc, path, adapter.name)
        return path, rep

    def test_every_format_pair_carries_or_declares(self):
        doc = conformance.sample_document()
        writers = [a for a in registry.adapters()
                   if "write" in a.capabilities
                   and "read" in a.capabilities]
        for a in writers:
            for b in writers:
                if a.name == b.name:
                    continue
                label = "%s->%s" % (a.name, b.name)
                p1, w1 = self._save(doc, "a1", a)
                first, r1 = notes.load(p1, a.name)
                declared = set()
                for rep in (w1, r1):
                    for e in rep.entries:
                        if e["status"] in ("approx", "lost"):
                            declared.add(e["capability"])
                p2, w2 = self._save(first, "b1", b)
                middle, r2 = notes.load(p2, b.name)
                for rep in (w2, r2):
                    for e in rep.entries:
                        if e["status"] in ("approx", "lost"):
                            declared.add(e["capability"])
                p3, w3 = self._save(middle, "a2", a)
                back, r3 = notes.load(p3, a.name)
                for rep in (w3, r3):
                    for e in rep.entries:
                        if e["status"] in ("approx", "lost"):
                            declared.add(e["capability"])
                els = [e for p in back["pages"] for e in p["elements"]]
                for feat in first["pages"][0]["elements"]:
                    b_el = matrix._find(els, feat)
                    verdict = matrix._verdict(
                        feat, b_el,
                        matrix._declares(feat, declared))
                    self.assertNotEqual(
                        verdict, "SILENT",
                        "%s: %s vanished without a report"
                        % (label, feat["type"]))


if __name__ == "__main__":
    unittest.main()
