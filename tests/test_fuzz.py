"""Random documents through every writer: a generated note is
written, read back and checked with the same verdicts as the
element matrix. A feature that disappears must be named in the
fidelity report, whatever shape the random note takes.

The generator lays elements on a grid so matching by position is
unambiguous, and cycles every element kind with random geometry,
colour, opacity and stroke width.
"""
import os
import random
import shutil
import struct
import tempfile
import unittest
import zlib

from reach import notes
from reach.notes import matrix, model, registry


def _png(w=64, h=48, rgb=(30, 90, 160)):
    rows = [b"\x00" + bytes(list(rgb) * w) for _ in range(h)]

    def chunk(t, d):
        return (struct.pack(">I", len(d)) + t + d
                + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2,
                                         0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))


def _colour(rng):
    if rng.random() < 0.2:
        return "transparent"
    return "#%02x%02x%02x" % tuple(rng.randint(1, 240) for _ in range(3))


def _random_document(rng, tmp):
    els = []
    # generous gaps so matching an element by position is never
    # ambiguous between two neighbouring slots
    slots = [(60 + col * 350, 50 + row * 300)
             for row in range(3) for col in range(3)]
    kinds = ["freedraw", "path", "rectangle", "ellipse", "diamond",
             "line", "arrow", "text", "image"]
    rng.shuffle(kinds)
    for kind, (left, top) in zip(kinds, slots):
        colour = _colour(rng) if rng.random() > 0.1 else "#1e1e1e"
        if colour == "transparent":
            colour = "#1e1e1e"
        common = {"id": "%s-%d" % (kind, rng.randint(1, 10 ** 6)),
                  "type": kind, "x": left, "y": top,
                  "width": 0, "height": 0, "angle": 0,
                  "strokeColor": colour,
                  "backgroundColor": "transparent",
                  "strokeWidth": round(rng.uniform(0.8, 6.0), 1),
                  "opacity": rng.randint(20, 100)}
        if kind == "freedraw":
            common["points"] = [[left + rng.randint(0, 180),
                                 top + rng.randint(0, 120)]
                                for _ in range(rng.randint(3, 7))]
            common["x"] = common["y"] = 0
        elif kind == "path":
            w = rng.randint(60, 180)
            h = rng.randint(40, 120)
            common.update({"x": 0, "y": 0, "closed": True,
                           "backgroundColor": _colour(rng),
                           "fillOpacity": rng.randint(20, 100),
                           "points": [[left, top], [left + w, top],
                                      [left + w, top + h],
                                      [left, top + h], [left, top]]})
            if common["backgroundColor"] == "transparent":
                common["backgroundColor"] = "#f7ca1d"
        elif kind in ("rectangle", "ellipse", "diamond"):
            common["width"] = rng.randint(80, 200)
            common["height"] = rng.randint(50, 130)
            if rng.random() < 0.5:
                common["backgroundColor"] = _colour(rng)
                if common["backgroundColor"] == "transparent":
                    common["backgroundColor"] = "#dbeafe"
                common["fillOpacity"] = rng.randint(20, 100)
        elif kind in ("line", "arrow"):
            common["points"] = [[0, 0], [rng.randint(80, 200),
                                         rng.randint(-60, 60)]]
            common["width"] = common["points"][1][0]
            common["height"] = common["points"][1][1]
        elif kind == "text":
            common.update({"width": rng.randint(120, 220),
                           "height": 30, "fontSize": rng.randint(14, 30),
                           "text": rng.choice(["alpha", "Größe",
                                               "two words",
                                               "a longer line of text"])})
        elif kind == "image":
            common.update({"width": 120, "height": 90,
                           "file": "photo.png"})
        els.append(common)
    doc = {"type": model.KIND, "version": model.VERSION,
           "title": "Fuzz",
           "pages": [{"page": {"width": 1123, "height": 1587},
                      "background": None, "elements": els}]}
    return model.validate(doc)


class Fuzz(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-fuzz-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        with open(os.path.join(self.tmp, "photo.png"), "wb") as f:
            f.write(_png())

    def test_random_notes_never_lose_anything_silently(self):
        rng = random.Random(20261212)
        writers = [a for a in registry.adapters()
                   if "write" in a.capabilities]
        for case in range(12):
            doc = _random_document(rng, self.tmp)
            for ad in writers:
                path = os.path.join(
                    self.tmp, "case%d.%s" % (case, ad.extensions[0][1:]))
                wr = notes.save(doc, path, ad.name)
                if "read" not in ad.capabilities:
                    self.assertTrue(os.path.isfile(path), ad.name)
                    continue
                back, rd = notes.load(path, ad.name)
                els = [e for p in back["pages"] for e in p["elements"]]
                declared = matrix._declared_caps(back)
                for e in list(wr.entries) + list(rd.entries):
                    if e["status"] in ("approx", "lost"):
                        declared.add(e["capability"])
                for feat in doc["pages"][0]["elements"]:
                    b = matrix._find(els, feat)
                    v = matrix._verdict(
                        feat, b, matrix._declares(feat, declared))
                    self.assertNotEqual(
                        v, "SILENT",
                        "%s case %d: %s vanished without a report"
                        % (ad.name, case, feat["type"]))

    def test_a_second_pass_is_stable(self):
        rng = random.Random(7)
        doc = _random_document(rng, self.tmp)
        for name in ("reachnotes", "goodnotes", "xournal", "excalidraw"):
            ad = next(a for a in registry.adapters() if a.name == name)
            p1 = os.path.join(self.tmp, "a." + ad.extensions[0][1:])
            p2 = os.path.join(self.tmp, "b." + ad.extensions[0][1:])
            notes.save(doc, p1, name)
            once, _ = notes.load(p1, name)
            notes.save(once, p2, name)
            twice, _ = notes.load(p2, name)

            def shape(d):
                out = []
                for e in d["pages"][0]["elements"]:
                    pts = e.get("points") or []
                    out.append((e["type"], e.get("shape"),
                                e.get("strokeColor"),
                                e.get("backgroundColor"),
                                tuple((round(e.get("x", 0) + x, 1),
                                       round(e.get("y", 0) + y, 1))
                                      for x, y in pts)))
                return out
            self.assertEqual(shape(once), shape(twice), name)


if __name__ == "__main__":
    unittest.main()
