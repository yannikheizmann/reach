"""Cross-format fidelity: native shapes from hints, arrow heads in
stroke-only formats, pdf backgrounds redrawn, and multi-page foreign
PDFs."""
import os
import re
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-cross-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def path(self, name):
        return os.path.join(self.tmp, name)

    def hinted_doc(self):
        doc = model.new_document("shapes")
        doc["pages"][0]["elements"] = [{
            "id": "box", "type": "path", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#1e1e1e", "backgroundColor": "#f7ca1d",
            "fillOpacity": 10, "strokeWidth": 2, "opacity": 100,
            "closed": True, "shape": "rectangle",
            "points": [[40, 40], [240, 40], [240, 140], [40, 140],
                       [40, 40]],
        }]
        return model.validate(doc)


class NativeShapes(Workspace):
    def test_excalidraw_gets_a_native_rectangle(self):
        p = self.path("a.excalidraw")
        notes.save(self.hinted_doc(), p, "excalidraw")
        back, _ = notes.load(p, "excalidraw")
        shapes = [e for e in back["pages"][0]["elements"]
                  if e["type"] == "rectangle"]
        self.assertEqual(len(shapes), 1)
        e = shapes[0]
        self.assertAlmostEqual(e["x"], 40, 0)
        self.assertAlmostEqual(e["y"], 40, 0)
        self.assertAlmostEqual(e["width"], 200, 0)
        self.assertAlmostEqual(e["height"], 100, 0)
        self.assertEqual(e["backgroundColor"], "#f7ca1d")

    def test_pdf_draws_a_native_rectangle(self):
        p = self.path("a.pdf")
        notes.save(self.hinted_doc(), p, "pdf")
        with open(p, "rb") as f:
            raw = f.read()
        self.assertIn(b" re", raw)          # the rectangle path
        self.assertIn(b"rg", raw)           # with its colours
        self.assertIn(b"S", raw)


class ArrowHeads(Workspace):
    def _doc(self):
        doc = model.new_document("arrow")
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "arrow", "x": 50, "y": 100,
            "width": 200, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor": "transparent",
            "strokeWidth": 2, "opacity": 100,
            "points": [[0, 0], [200, 0]],
        }]
        return model.validate(doc)

    def test_goodnotes_writes_a_native_connector(self):
        p = self.path("a.goodnotes")
        r = notes.save(self._doc(), p, "goodnotes")
        caps = {e["capability"]: e["status"] for e in r.entries}
        self.assertEqual(caps.get("arrows"), "exact")
        back, _ = notes.load(p, "goodnotes")
        arrows = [e for e in back["pages"][0]["elements"]
                  if e["type"] == "arrow"]
        self.assertEqual(len(arrows), 1)
        self.assertEqual(arrows[0]["points"],
                         [[50, 100], [250, 100]])

    def test_goodnotes_writes_an_elbow_connector(self):
        doc = model.new_document("elbow")
        doc["pages"][0]["elements"] = [{
            "id": "b", "type": "arrow", "x": 0, "y": 0, "width": 0,
            "height": 0, "angle": 0, "strokeColor": "#7b2e33",
            "backgroundColor": "transparent", "strokeWidth": 1.5,
            "opacity": 100,
            "points": [[100, 300], [100, 420], [260, 420],
                       [260, 500]]}]
        p = self.path("b.goodnotes")
        notes.save(model.validate(doc), p, "goodnotes")
        back, _ = notes.load(p, "goodnotes")
        arrows = [e for e in back["pages"][0]["elements"]
                  if e["type"] == "arrow"]
        self.assertEqual(len(arrows), 1)
        self.assertEqual(arrows[0]["points"],
                         [[100, 300], [100, 420], [260, 420],
                          [260, 500]])

    def test_a_polyline_arrow_keeps_its_bends(self):
        doc = model.new_document("poly")
        doc["pages"][0]["elements"] = [{
            "id": "c", "type": "arrow", "x": 0, "y": 0, "width": 0,
            "height": 0, "angle": 0, "strokeColor": "#2e6b46",
            "backgroundColor": "transparent", "strokeWidth": 1.5,
            "opacity": 100,
            "points": [[300, 300], [360, 340], [420, 300],
                       [500, 360]]}]
        p = self.path("c.goodnotes")
        r = notes.save(model.validate(doc), p, "goodnotes")
        caps = {e["capability"]: e["status"] for e in r.entries}
        self.assertEqual(caps.get("arrows"), "approx")
        back, _ = notes.registry.by_name("goodnotes").read(p)
        els = back["pages"][0]["elements"]
        self.assertEqual(len([e for e in els if e["type"] == "arrow"]),
                         1)
        self.assertGreaterEqual(
            len([e for e in els if e["type"] == "freedraw"]), 2)
        restored, _ = notes.load(p, "goodnotes")
        self.assertEqual(restored["pages"][0]["elements"][0]["points"],
                         doc["pages"][0]["elements"][0]["points"])

    def test_xournal_writes_heads_as_strokes(self):
        p = self.path("a.xopp")
        notes.save(self._doc(), p, "xournal")
        back, _ = notes.load(p, "xournal")
        strokes = [e for e in back["pages"][0]["elements"]
                   if e["type"] == "freedraw"]
        self.assertEqual(len(strokes), 3)


def _chunk(t, d):
    import struct
    import zlib
    return (struct.pack(">I", len(d)) + t + d
            + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF))


def _png_of(color_type, w, h, rows, plte=b"", trns=b"", depth=8):
    import struct
    import zlib
    ihdr = struct.pack(">IIBBBBB", w, h, depth, color_type, 0, 0, 0)
    data = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr))
    if plte:
        data += _chunk(b"PLTE", plte)
    if trns:
        data += _chunk(b"tRNS", trns)
    return (data + _chunk(b"IDAT", zlib.compress(
        b"".join(b"\x00" + bytes(r) for r in rows)))
        + _chunk(b"IEND", b""))


class PDFImages(unittest.TestCase):
    def _rgb(self, png):
        from reach.notes import pdf_adapter
        w, h, rgb = pdf_adapter._png_to_rgb(png)
        return w, h, [tuple(rgb[i:i + 3]) for i in range(0, len(rgb), 3)]

    def test_grey_png(self):
        w, h, px = self._rgb(_png_of(0, 2, 1, [[10, 200]]))
        self.assertEqual((w, h), (2, 1))
        self.assertEqual(px, [(10, 10, 10), (200, 200, 200)])

    def test_placed_image_has_resources_and_does_not_transform_later_text(self):
        with tempfile.TemporaryDirectory() as directory:
            image = os.path.join(directory, "standalone.png")
            with open(image, "wb") as handle:
                handle.write(_png_of(0, 2, 1, [[10, 200]]))
            doc = model.new_document()
            doc["pages"][0]["elements"] = [
                {"id": "picture", "type": "image", "file": "standalone.png",
                 "x": 10, "y": 10, "width": 100, "height": 50},
                {"id": "label", "type": "text", "text": "Untransformed",
                 "x": 20, "y": 100, "width": 200, "height": 50},
            ]
            path = os.path.join(directory, "out.pdf")
            notes.save(doc, path, "pdf")
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertRegex(raw, rb"/XObject << /Ei1 \d+ 0 R >>")
            self.assertRegex(raw, rb"q [^\r\n]+ cm /Ei1 Do Q\r?\nq BT")

    def test_palette_png_with_transparency(self):
        plte = bytes((255, 0, 0, 0, 255, 0))
        w, h, px = self._rgb(_png_of(3, 2, 1, [[0, 1]], plte=plte,
                                     trns=b"\x00"))
        self.assertEqual(px, [(255, 255, 255), (0, 255, 0)])

    def test_sixteen_bit_grey(self):
        import struct
        row = struct.pack(">HH", 0x1234, 0xFEDC)
        w, h, px = self._rgb(_png_of(0, 2, 1, [row], depth=16))
        self.assertEqual(px, [(0x12, 0x12, 0x12),
                              (0xFE, 0xFE, 0xFE)])

    def test_an_interlaced_png_is_refused(self):
        import struct
        from reach.notes import model, pdf_adapter
        ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 1)
        png = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
               + _chunk(b"IDAT", b"") + _chunk(b"IEND", b""))
        with self.assertRaises(model.NoteError):
            pdf_adapter._png_to_rgb(png)


class PDFText(unittest.TestCase):
    def test_tj_arrays_hex_and_escapes(self):
        from reach.notes import pdf_adapter
        content = (
            b"BT /F1 24 Tf 72 700 Td [(Hello) -260 (world)] TJ ET\n"
            b"BT /F1 18 Tf 72 650 Td <00480065006c006c006f> Tj ET\n"
            b"BT /F1 12 Tf 72 600 Td (a\\(b\\)c\\101) Tj ET")
        els, _ = pdf_adapter._unflatten(content, 842)
        texts = [e["text"] for e in els if e["type"] == "text"]
        self.assertEqual(texts, ["Hello world", "Hello", "a(b)cA"])
        self.assertEqual([round(e["fontSize"]) for e in els
                          if e["type"] == "text"], [24, 18, 12])

    def test_a_quote_moves_to_the_next_line(self):
        from reach.notes import pdf_adapter
        content = (b"BT /F1 12 Tf 72 700 Td (one) Tj (two) ' ET")
        els, _ = pdf_adapter._unflatten(content, 842)
        texts = [e for e in els if e["type"] == "text"]
        self.assertEqual([e["text"] for e in texts], ["one", "two"])
        self.assertGreater(texts[1]["y"], texts[0]["y"])


class NativeGoodNotesShapes(Workspace):
    def test_shapes_are_written_as_f9_geometry(self):
        doc = model.new_document("shapes")
        doc["pages"][0]["elements"] = [
            {"id": "r", "type": "rectangle", "x": 40, "y": 40,
             "width": 200, "height": 100, "strokeColor": "#111111",
             "backgroundColor": "#f7ca1d", "fillOpacity": 100,
             "strokeWidth": 2, "opacity": 100},
            {"id": "e", "type": "ellipse", "x": 300, "y": 40,
             "width": 160, "height": 100, "strokeColor": "#2E6B46",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100},
            {"id": "d", "type": "diamond", "x": 500, "y": 40,
             "width": 120, "height": 100, "strokeColor": "#7B2E33",
             "backgroundColor": "transparent", "strokeWidth": 2,
             "opacity": 100},
        ]
        p = self.path("s.goodnotes")
        notes.save(model.validate(doc), p, "goodnotes")
        back, _ = notes.registry.by_name("goodnotes").read(p)
        kinds = sorted(e.get("shape")
                       for e in back["pages"][0]["elements"])
        self.assertEqual(kinds, ["ellipse", "polygon", "rectangle"])
        import zipfile
        from reach.notes.goodnotes import archive
        with zipfile.ZipFile(p) as z:
            m = sorted(n for n in z.namelist()
                       if n.startswith("notes/"))[0]
            f9 = [k for kind, oid, f, h, b, hf
                  in archive._parse_objects(z.read(m))
                  if kind == 7 and 9 in f for k in (1,)]
        self.assertEqual(len(f9), 3)     # three shape strokes carry f9
        # and the filled rectangle's fill rides along
        filled = [e for e in back["pages"][0]["elements"]
                  if e.get("backgroundColor") == "#f7ca1d"]
        self.assertEqual(len(filled), 1)


class PDFBackground(Workspace):
    def _paper(self):
        paper = model.new_document("paper")
        paper["pages"][0]["page"] = {"width": 600, "height": 800}
        paper["pages"][0]["elements"] = [
            {"id": "t", "type": "text", "x": 40, "y": 40,
             "width": 200, "height": 30, "text": "PAPERMARK",
             "fontSize": 24, "strokeColor": "#333333"}]
        p = self.path("paper.pdf")
        notes.save(paper, p, "pdf")
        return p

    def test_the_paper_is_redrawn_for_foreign_viewers(self):
        self._paper()
        doc = model.new_document("bg")
        doc["pages"][0]["page"] = {"width": 600, "height": 800}
        doc["pages"][0]["background"] = {
            "type": "pdf", "file": "paper.pdf", "page": 1}
        doc["pages"][0]["elements"] = [{
            "id": "s", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 2, "opacity": 100,
            "points": [[10, 300], [80, 340]]}]
        p = self.path("note.pdf")
        r = notes.save(doc, p, "pdf")
        with open(p, "rb") as f:
            raw = f.read()
        self.assertIn(b"(PAPERMARK) Tj", raw)
        self.assertIn("pdf background",
                      [e["capability"] for e in r.entries])


class ForeignPages(Workspace):
    def test_every_page_of_a_foreign_pdf_is_read(self):
        doc = model.new_document("two")
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 2, "opacity": 100,
            "points": [[10, 10], [50, 50]]}]
        doc["pages"].append({**doc["pages"][0], "elements": [
            {**doc["pages"][0]["elements"][0], "id": "b"}]})
        p = self.path("two.pdf")
        notes.save(doc, p, "pdf")
        raw = open(p, "rb").read()
        raw = re.sub(rb"% reach-page-z [A-Za-z0-9+/=]+\n", b"", raw)
        open(p, "wb").write(raw)
        back, rep = notes.load(p, "pdf")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual([pg["background"]["page"]
                          for pg in back["pages"]], [1, 2])
        self.assertIn("pages",
                      [e["capability"] for e in rep.entries])


if __name__ == "__main__":
    unittest.main()
