"""Supernote .note: footer-first container, PNG layers and payload."""
import os
import tempfile
import unittest

from reach import notes
from reach.notes import model
from reach.notes import supernote_adapter as sn


class Supernote(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-sn-")
        self.addCleanup(__import__("shutil").rmtree, self.tmp, True)

    def _doc(self):
        second = {"page": {"width": 500, "height": 700},
                  "layout": "canvas", "elements": [
                      {"id": "s2", "type": "freedraw", "x": 0, "y": 0,
                       "width": 0, "height": 0, "angle": 0,
                       "strokeColor": "#1e1e1e",
                       "backgroundColor": "transparent",
                       "strokeWidth": 2, "opacity": 100,
                       "points": [[5, 5], [50, 50]]}]}
        return model.validate({
            "type": model.KIND, "version": model.VERSION,
            "title": "Written back",
            "pages": [{"page": {"width": 600, "height": 800},
                       "layout": "canvas", "elements": [
                           {"id": "s", "type": "freedraw", "x": 0,
                            "y": 0, "width": 0, "height": 0,
                            "strokeColor": "#c0392b",
                            "backgroundColor": "transparent",
                            "strokeWidth": 3, "opacity": 100,
                            "points": [[10, 10], [40, 50],
                                      [80, 20]]},
                           {"id": "t", "type": "text", "x": 10,
                            "y": 100, "text": "a note",
                            "fontSize": 16}]}, second]})

    def test_a_canvas_round_trips_through_the_png_payload(self):
        out = os.path.join(self.tmp, "note.note")
        report = notes.save(self._doc(), out, "supernote")
        self.assertTrue(open(out, "rb").read().startswith(
            b"noteSN_FILE_VER_"))
        back, read = notes.load(out, "supernote")
        self.assertEqual(len(back["pages"]), 2)
        self.assertEqual([e["type"] for e in back["pages"][0]
                          ["elements"]], ["freedraw", "text"])
        self.assertEqual([e["type"] for e in back["pages"][1]
                          ["elements"]], ["freedraw"])
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)
        caps = {(e["capability"], e["status"]) for e in read.entries}
        self.assertIn(("round-trip metadata", "exact"), caps)

    def test_ratta_rle_short_runs_decode(self):
        rgb = sn._ratta_rle(bytes([0x61, 2, 0x62, 5]), 8, 1)
        self.assertEqual(len(rgb), 24)
        self.assertEqual(rgb[:9], b"\x00" * 9)
        self.assertEqual(rgb[9:], b"\xff" * 15)

    def test_a_ratta_rle_layer_becomes_a_page_image(self):
        width, height = 1404, 1872
        rle = bytes([0x61, 9]) + bytes([0x62, 0xFF]) * 160
        header = sn._encode([
            ("FILE_TYPE", "NOTE"), ("APPLY_EQUIPMENT", "N6"),
            ("FILE_ID", "reach-rle")])
        out = bytearray(sn.PREFIX + sn.SIGNATURE)
        out += sn._block(header)
        bitmap_off = len(out)
        out += sn._block(rle)
        layer = sn._encode([
            ("LAYERTYPE", "NOTE"), ("LAYERPROTOCOL", "RATTA_RLE"),
            ("LAYERNAME", "MAINLAYER"), ("LAYERPATH", "0"),
            ("LAYERBITMAP", str(bitmap_off))])
        layer_off = len(out)
        out += sn._block(layer)
        page = sn._encode([
            ("PAGEID", "rle-page"), ("MAINLAYER", str(layer_off))])
        page_off = len(out)
        out += sn._block(page)
        footer = sn._encode([("FILE_FEATURE", str(sn.HEADER_OFF)),
                             ("PAGE1", str(page_off))])
        footer_off = len(out)
        out += sn._block(footer) + b"tail" + bytes(
            footer_off.to_bytes(4, "little"))
        path = os.path.join(self.tmp, "rle.note")
        with open(path, "wb") as f:
            f.write(bytes(out))
        doc, report = notes.load(path, "supernote")
        page = doc["pages"][0]
        self.assertEqual(page["page"], {"width": width, "height": height})
        self.assertTrue(page["background"])
        self.assertTrue(os.path.isfile(os.path.join(
            self.tmp, page["background"]["file"])))
        raw = open(os.path.join(self.tmp, page["background"]["file"]),
                   "rb").read()
        self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("raster", "exact"), caps)

    def test_detection_reads_the_signature(self):
        out = os.path.join(self.tmp, "note.note")
        notes.save(self._doc(), out, "supernote")
        self.assertEqual(notes.registry.detect(out).name, "supernote")


if __name__ == "__main__":
    unittest.main()
