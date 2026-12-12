"""Opaque objects: what a vendor format holds and reach does not
draw must still survive a same-format round trip, and must be
reported as lost when written elsewhere.

A universal format cannot be lossless across formats (a target
cannot express what it has no concept of), but it must never lose
content inside its own format: this suite proves that for the
three vendor formats that carry unmodeled objects.
"""
import base64
import gzip
import json
import os
import shutil
import tempfile
import unittest
import zipfile

from reach import notes
from reach.notes import model, registry
from reach.notes.goodnotes import wire


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-opaque-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def path(self, name):
        return os.path.join(self.tmp, name)


class GoodNotes(Workspace):
    def _doc(self):
        doc = model.new_document("opaque")
        doc["pages"][0]["elements"] = [{
            "id": "s", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 1, "opacity": 100,
            "points": [[10, 10], [40, 40]]}]
        return doc

    def _inject_text_object(self, path):
        """Append a raw (header, body) pair of a text object (kind 8)
        to the first page member, as GoodNotes would hold it."""
        member = None
        with zipfile.ZipFile(path) as z:
            members = {n: z.read(n) for n in z.namelist()}
        page = sorted(n for n in members if n.startswith("notes/"))[0]
        header = (wire.field_bytes(1, "TEXT-OBJECT-UUID")
                  + wire.field_bytes(2, wire.field_varint(1, 1))
                  + wire.field_varint(16, 35))
        body = wire.field_bytes(8, wire.field_bytes(
            1, "TEXT-OBJECT-UUID") + wire.field_bytes(2, b"payload"))
        extra = (wire.varint(len(header)) + header
                 + wire.varint(len(body)) + body)
        members[page] += extra
        with zipfile.ZipFile(path, "w") as z:
            for n, d in members.items():
                z.writestr(n, d)
        return body

    def test_a_text_object_survives_goodnotes_in_and_out(self):
        p = self.path("a.goodnotes")
        notes.save(self._doc(), p, "goodnotes")
        body = self._inject_text_object(p)
        doc, rep = notes.load(p, "goodnotes")
        opaque = doc["pages"][0].get("opaque") or []
        self.assertEqual(len(opaque), 1)
        self.assertEqual(opaque[0]["vendor"], "goodnotes")
        self.assertIn("text", [e["capability"] for e in rep.losses])
        out = self.path("b.goodnotes")
        wr = notes.save(doc, out, "goodnotes")
        self.assertIn("opaque objects",
                      [e["capability"] for e in wr.entries])
        back, _ = notes.load(out, "goodnotes")
        self.assertEqual(len(back["pages"][0]["opaque"]), 1)
        with zipfile.ZipFile(out) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            self.assertIn(body, z.read(page))

    def test_opaque_objects_are_lost_with_a_report_elsewhere(self):
        p = self.path("c.goodnotes")
        notes.save(self._doc(), p, "goodnotes")
        self._inject_text_object(p)
        doc, _ = notes.load(p, "goodnotes")
        for target, ad in (("d.xopp", "xournal"),
                           ("d.excalidraw", "excalidraw")):
            wr = notes.save(doc, self.path(target), ad)
            self.assertIn("opaque objects",
                          [e["capability"] for e in wr.losses], ad)


class Xournal(Workspace):
    def test_an_unknown_element_survives_xournal_in_and_out(self):
        xml = """<?xml version="1.0"?>
<xournal fileversion="4"><page width="500" height="400">
<background type="solid" color="#ffffffff"/><layer>
<stroke tool="pen" color="#000000ff" width="1.0">10 10 60 40</stroke>
<audio x="10" y="10" src="take.m4a"/>
</layer></page></xournal>"""
        p = self.path("x.xopp")
        with open(p, "wb") as f:
            f.write(gzip.compress(xml.encode()))
        doc, _ = notes.load(p, "xournal")
        self.assertEqual(len(doc["pages"][0]["opaque"]), 1)
        out = self.path("y.xopp")
        notes.save(doc, out, "xournal")
        back, _ = notes.load(out, "xournal")
        self.assertEqual(len(back["pages"][0]["opaque"]), 1)
        with gzip.open(out) as f:
            self.assertIn(b"<audio", f.read())

    def test_an_image_element_is_read_as_an_image(self):
        png = b"\x89PNG\r\n\x1a\n" + b"x" * 8
        import base64
        xml = """<?xml version="1.0"?>
<xournal fileversion="4"><page width="500" height="400">
<layer><image x="100" y="100" width="80" height="60">%s</image>
</layer></page></xournal>""" % base64.b64encode(png).decode()
        p = self.path("i.xopp")
        with open(p, "wb") as f:
            f.write(gzip.compress(xml.encode()))
        doc, _ = notes.load(p, "xournal")
        imgs = [e for e in doc["pages"][0]["elements"]
                if e["type"] == "image"]
        self.assertEqual(len(imgs), 1)
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, imgs[0]["file"])))


class Excalidraw(Workspace):
    def test_an_unknown_element_survives_excalidraw_in_and_out(self):
        scene = {"type": "excalidraw", "version": 2,
                 "elements": [
                     {"id": "a", "type": "rectangle", "x": 10,
                      "y": 10, "width": 50, "height": 40,
                      "strokeColor": "#111111",
                      "backgroundColor": "transparent",
                      "strokeWidth": 1, "opacity": 100},
                     {"id": "b", "type": "embeddable", "x": 0,
                      "y": 0, "link": "https://example.org"},
                 ]}
        p = self.path("a.excalidraw")
        with open(p, "w") as f:
            json.dump(scene, f)
        doc, _ = notes.load(p, "excalidraw")
        self.assertEqual(len(doc["pages"][0]["opaque"]), 1)
        out = self.path("b.excalidraw")
        notes.save(doc, out, "excalidraw")
        back, _ = notes.load(out, "excalidraw")
        self.assertEqual(len(back["pages"][0]["opaque"]), 1)
        with open(out) as f:
            self.assertIn('"embeddable"', f.read())


if __name__ == "__main__":
    unittest.main()


class GoodNotesOpaqueImages(Workspace):
    def _image_doc(self):
        doc = model.new_document("images")
        doc["pages"][0]["elements"] = [{
            "id": "i", "type": "image", "x": 30, "y": 40,
            "width": 80, "height": 60, "angle": 0, "opacity": 100,
            "file": "photo.png"}]
        return model.validate(doc)

    def test_an_unmapped_image_keeps_its_attachment(self):
        import struct
        import zlib

        def chunk(t, d):
            return (struct.pack(">I", len(d)) + t + d
                    + struct.pack(">I",
                                  zlib.crc32(t + d) & 0xFFFFFFFF))
        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", 4, 4, 8, 2,
                                            0, 0, 0))
               + chunk(b"IDAT", zlib.compress(
                   b"".join(b"\x00" + bytes((200, 57, 43)) * 4
                            for _ in range(4))))
               + chunk(b"IEND", b""))
        with open(self.path("photo.png"), "wb") as f:
            f.write(png)
        p = self.path("a.goodnotes")
        notes.save(self._image_doc(), p, "goodnotes")
        # strip the placement matrix: the image becomes unmodeled
        with zipfile.ZipFile(p) as z:
            members = {n: z.read(n) for n in z.namelist()}
        page = sorted(n for n in members if n.startswith("notes/"))[0]
        out, seen = [], False
        for rec in wire.records(members[page]):
            top = wire.parse(rec)
            if len(top) == 1 and next(iter(top)) == 1:
                body = wire.parse(next(iter(top.values()))[0])
                oid = body.get(1, [b""])[0]
                rec = wire.field_bytes(1, wire.field_bytes(1, oid))
                seen = True
            out.append(rec)
        self.assertTrue(seen)
        members[page] = b"".join(wire.varint(len(r)) + r for r in out)
        with zipfile.ZipFile(p, "w") as z:
            for n, d in members.items():
                z.writestr(n, d)
        doc, _ = notes.load(p, "goodnotes")
        self.assertEqual([e for e in doc["pages"][0]["elements"]
                          if e["type"] == "image"], [])
        entry = doc["pages"][0]["opaque"][0]
        self.assertTrue(entry.get("attachment"))
        self.assertTrue(entry.get("data"))
        q = self.path("b.goodnotes")
        notes.save(doc, q, "goodnotes")
        with zipfile.ZipFile(q) as z:
            self.assertIn("attachments/" + entry["attachment"],
                          z.namelist())


class GoodNotesConnectorVariants(Workspace):
    """A connector shape the published format does not describe is
    not guessed at: it stays in the opaque bucket, byte for byte."""

    def test_an_unknown_connector_variant_stays_opaque(self):
        doc = model.new_document("variant")
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "arrow", "x": 0, "y": 0, "width": 0,
            "height": 0, "angle": 0, "strokeColor": "#111111",
            "backgroundColor": "transparent", "strokeWidth": 2,
            "opacity": 100, "points": [[10, 10], [110, 10]]}]
        p = self.path("a.goodnotes")
        notes.save(model.validate(doc), p, "goodnotes")
        with zipfile.ZipFile(p) as z:
            members = {n: z.read(n) for n in z.namelist()}
        page = sorted(n for n in members if n.startswith("notes/"))[0]
        out = []
        marker = None
        for rec in wire.records(members[page]):
            top = wire.parse(rec)
            if len(top) == 1 and next(iter(top)) == 22:
                body = next(iter(top.values()))[0]
                body = bytes(body) + wire.field_varint(33, 5)
                rec = wire.field_bytes(22, body)
                marker = rec
            out.append(rec)
        self.assertIsNotNone(marker)
        members[page] = b"".join(wire.varint(len(r)) + r for r in out)
        with zipfile.ZipFile(p, "w") as z:
            for n, d in members.items():
                z.writestr(n, d)
        back, _ = notes.load(p, "goodnotes")
        self.assertEqual([e["type"] for e in
                          back["pages"][0]["elements"]
                          if e["type"] == "arrow"], [])
        opaque = back["pages"][0]["opaque"]
        self.assertTrue(any(o["vendor"] == "goodnotes" for o in opaque))
        q = self.path("b.goodnotes")
        notes.save(back, q, "goodnotes")
        with zipfile.ZipFile(q) as z:
            raw = z.read(sorted(n for n in z.namelist()
                                if n.startswith("notes/"))[0])
        self.assertIn(marker, raw)
