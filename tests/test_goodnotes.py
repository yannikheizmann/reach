"""The GoodNotes codec, proven against itself and against the
fixture archives it writes.

The format has no published schema, so these tests build archives
with reach's own writer and read them back: the round trip is the
proof, and every approximation the codec makes is asserted in the
fidelity report. (Decoder units — wire format, LZ4 frame, tpl
paths — are exercised directly too.)
"""
import math
import os
import random
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model
from reach.notes.goodnotes import archive, lz4, tpl, wire


class Units(unittest.TestCase):
    def test_wire_varints_and_records(self):
        data = wire.field_varint(1, 300) + wire.field_bytes(
            2, b"hello") + wire.field_float(3, 1.5)
        f = wire.parse(data)
        self.assertEqual(f[1], [300])
        self.assertEqual(f[2], [b"hello"])
        self.assertAlmostEqual(f[3][0], 1.5)
        stream = b"".join(wire.varint(len(r)) + r
                          for r in (b"a", b"bb", b"ccc"))
        self.assertEqual(wire.records(stream), [b"a", b"bb", b"ccc"])

    def _fixture(self, name):
        src = os.path.join(os.path.dirname(__file__), "fixtures", name)
        tmp = tempfile.mkdtemp(prefix="reach-gn-fixture-")
        self.addCleanup(shutil.rmtree, tmp, True)
        dst = os.path.join(tmp, name)
        shutil.copyfile(src, dst)
        return dst, tmp

    def test_the_synthetic_fixture_covers_every_written_kind(self):
        # built by tests/fixtures/make_all_kinds.py (reach's writer,
        # not the app): strokes with widths, fills and native shapes,
        # text with runs, a flowing paragraph, an image, a connector
        path, tmp = self._fixture("all-kinds.goodnotes")
        doc, report = notes.load(path, "goodnotes")
        els = doc["pages"][0]["elements"]
        kinds = [e["type"] for e in els]
        self.assertGreaterEqual(kinds.count("freedraw"), 2)
        self.assertEqual(kinds.count("arrow"), 1)
        # a plain line has no connector form; it comes back as ink
        self.assertTrue(any(e["type"] == "freedraw"
                            and len(e["points"]) == 2 for e in els))
        self.assertIn("text", kinds)
        self.assertIn("image", kinds)
        shapes = [e.get("shape") for e in els if e["type"] == "path"]
        self.assertIn("rectangle", shapes)
        self.assertIn("ellipse", shapes)
        self.assertIn("polygon", shapes)                    # diamond
        ink = next(e for e in els if e["type"] == "freedraw")
        # per-point widths survive; the canvas scale multiplies them,
        # so compare the shape of the sequence, not its unit
        self.assertEqual(len(ink["widths"]), 4)
        self.assertGreater(ink["widths"][1], ink["widths"][0])
        self.assertLess(ink["widths"][2], ink["widths"][1])
        self.assertGreater(ink["widths"][3], ink["widths"][2])
        runs = [e for e in els if e["type"] == "text" and e.get("runs")]
        self.assertTrue(any(r.get("bold") for e in runs
                            for r in e["runs"]))
        self.assertTrue(any("flow" in e for e in els
                            if e["type"] == "text"))
        self.assertTrue([f for f in os.listdir(tmp)
                         if f.endswith(".png")])
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])

    def test_the_mixed_fixture_keeps_its_three_pages(self):
        path, _tmp = self._fixture("mixed-pages.goodnotes")
        doc, report = notes.load(path, "goodnotes")
        self.assertEqual(len(doc["pages"]), 3)
        self.assertEqual(doc["pages"][2]["elements"], [])
        self.assertFalse([e for e in report.entries
                          if e["status"] == "lost"])

    def test_the_unknown_kind_fixture_is_preserved_and_reported(self):
        path, tmp = self._fixture("unknown-kind.goodnotes")
        doc, report = notes.load(path, "goodnotes")
        page = doc["pages"][0]
        self.assertEqual(page["elements"], [])
        self.assertEqual(len(page["opaque"]), 1)
        self.assertEqual(page["opaque"][0]["vendor"], "goodnotes")
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("unmapped objects", "approx"), caps)
        # and a write-back keeps the object, so the round trip is not
        # lossy for the one thing the model cannot draw
        out = os.path.join(tmp, "back.goodnotes")
        notes.save(doc, out, "goodnotes")
        back, _ = notes.load(out, "goodnotes")
        self.assertEqual(len(back["pages"][0]["opaque"]), 1)

    def test_an_object_kind_with_no_branch_is_kept_not_dropped(self):
        # a live record whose kind reach has no reader for must
        # survive in opaque, and be counted so the report names it
        def fake(_data):
            return iter([(99, "u1", {}, b"header", b"body", {})])
        real = archive._parse_objects
        archive._parse_objects = fake
        try:
            items, opaque, _img, _txt, unknown = archive.read_page(b"")
        finally:
            archive._parse_objects = real
        self.assertEqual(items, [])
        self.assertEqual(unknown, 1)
        self.assertEqual(len(opaque), 1)
        self.assertEqual(opaque[0]["vendor"], "goodnotes")
        self.assertEqual(opaque[0]["header"], "aGVhZGVy")
        self.assertEqual(opaque[0]["body"], "Ym9keQ==")

    def test_lz4_frames_round_trip(self):
        for payload in (b"ink", b"the pen is heavier than the page " * 4096):
            with self.subTest(size=len(payload)):
                blob = lz4.compress(payload)
                self.assertTrue(lz4.is_framed(blob))
                self.assertTrue(blob.endswith(lz4.MAGIC_END))
                self.assertEqual(lz4.decompress(blob), payload)

    def test_rtf_control_words_do_not_eat_words(self):
        rtf = (b"{\\rtf1\\pard\\sl-400 hello"
               b"\\par world\\pardirnatural}")
        runs = archive._rtf_runs(rtf)
        self.assertEqual("".join(r["text"] for r in runs),
                         "hello\nworld")

    def test_tpl_constant_and_pressure_paths(self):
        pts = [[0, 0], [10, 10], [20, 5]]
        paths, _ = tpl.decode(tpl.encode_polyline(pts, 2.0))
        self.assertEqual([[p[0], p[1]] for p in paths[0]], pts)
        self.assertAlmostEqual(paths[0][0][2], 2.0 * 11 / 12, 3)
        paths, _ = tpl.decode(tpl.encode_pressure(pts, [1.0, 2.0, 3.0]))
        self.assertEqual([[p[0], p[1]] for p in paths[0]], pts)
        self.assertAlmostEqual(paths[0][1][2], 2.0, 3)


def _sample_doc(rng, shapes=False):
    """A document of strokes and filled shapes, the parts of the
    model the GoodNotes writer carries exactly."""
    els = []
    n = 0
    for _ in range(rng.randint(3, 8)):
        n += 1
        k = rng.randint(2, 9)
        pts = [[round(rng.uniform(0, 400), 2),
                round(rng.uniform(0, 400), 2)] for _ in range(k)]
        els.append({
            "id": "s%d" % n, "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": rng.choice(["#1e1e1e", "#c0392b",
                                        "#2563eb"]),
            "backgroundColor": "transparent",
            "strokeWidth": rng.choice([1, 2, 3]),
            "opacity": rng.choice([100, 60]),
            "points": pts,
            "widths": [round(rng.uniform(0.5, 4), 2)
                       for _ in range(k)],
        })
    for _ in range(2):
        n += 1
        els.append({
            "id": "f%d" % n, "type": "path", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "#fff6d5", "fillOpacity": 10,
            "strokeWidth": 2, "opacity": 100, "closed": True,
            "points": [[10, 10], [200, 10], [200, 120],
                       [10, 120], [10, 10]],
            "widths": [4, 4, 4, 4, 4],
        })
    if shapes:
        els.append({"id": "r1", "type": "rectangle", "x": 20,
                    "y": 20, "width": 80, "height": 40,
                    "strokeColor": "#111111",
                    "backgroundColor": "transparent",
                    "strokeWidth": 1, "opacity": 100})
        els.append({"id": "t1", "type": "text", "x": 5, "y": 5,
                    "width": 10, "height": 20, "text": "typed",
                    "fontSize": 20, "strokeColor": "#111111"})
    doc = {"type": model.KIND, "version": model.VERSION,
           "pages": [{"page": {"width": 841.89, "height": 1190.55},
                      "background": None, "elements": els}]}
    return model.validate(doc)


class Codec(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-gn-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def path(self, name):
        return os.path.join(self.tmp, name)

    def test_schema25_source_archive_is_reused_only_if_unchanged(self):
        import zipfile
        from pathlib import Path

        doc = model.new_document("Native source")
        seed = self.path("seed.goodnotes")
        notes.save(doc, seed, "goodnotes")
        source = self.path("native.goodnotes")
        with zipfile.ZipFile(seed) as src, zipfile.ZipFile(source, "w") as dst:
            for name in src.namelist():
                data = (wire.field_varint(1, 25) if name == "schema.pb"
                        else src.read(name))
                dst.writestr(name, data)
            dst.writestr("vendor-only.dat", b"opaque notebook data")

        checkpoint = self.path("checkpoint.reachnotes")
        read, _ = notes.load(source, "goodnotes")
        notes.save(read, checkpoint, "reachnotes")
        imported, _ = notes.load(checkpoint, "reachnotes")
        saved = self.path("unchanged.goodnotes")
        notes.save(imported, saved, "goodnotes")
        self.assertEqual(Path(saved).read_bytes(), Path(source).read_bytes())

        imported["pages"][0]["elements"].append({
            "id": "new", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "points": [[10, 10], [40, 30]],
        })
        imported["pages"][0]["elements"].extend([
            {"id": "note", "type": "note", "x": 60, "y": 20,
             "width": 140, "height": 70, "text": "Added sticky note"},
            {"id": "image", "type": "image", "x": 240, "y": 20,
             "width": 100, "height": 70, "file": "added.png"},
        ])
        shutil.copyfile(os.path.join(os.path.dirname(__file__), "fixtures",
                                     "photo.png"), self.path("added.png"))
        edited = self.path("edited.goodnotes")
        report = notes.save(imported, edited, "goodnotes")
        self.assertIn(("source records", "exact"),
                      [(entry["capability"], entry["status"])
                       for entry in report.entries])
        with zipfile.ZipFile(source) as native, zipfile.ZipFile(edited) as archive_file:
            name = next(n for n in archive_file.namelist()
                        if n.startswith("notes/"))
            for member in native.namelist():
                if member in (name, "index.events.pb", "index.attachments.pb"):
                    continue
                self.assertEqual(archive_file.read(member), native.read(member))
            for member in ("index.events.pb", "index.attachments.pb"):
                self.assertTrue(archive_file.read(member).startswith(
                    native.read(member)))
            objects = archive._parse_objects(archive_file.read(name))
            self.assertEqual(sorted(item[0] for item in objects), [1, 7, 7, 8, 9])
            self.assertEqual(len(set(archive_file.namelist()) -
                                 set(native.namelist())), 1)
        imported["title"] = "Different title"
        rebuilt = notes.save(imported, edited, "goodnotes")
        self.assertIn(("native archive rebuild", "approx"),
                      [(entry["capability"], entry["status"])
                       for entry in rebuilt.entries])

    def test_export_has_a_document_creation_event_and_member_index(self):
        import uuid
        import zipfile

        doc = model.new_document("Import check")
        doc["pages"].append(model.new_document()["pages"][0])
        path = self.path("import.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            schema = wire.first(z.read("schema.pb"), 1)
            events = [wire.parse(r) for r in wire.records(
                z.read("index.events.pb"))]
            creation = wire.parse(events[0][30][0])
            document_id = creation[1][0]
            uuid.UUID(document_id.decode("ascii"))
            self.assertEqual(events[0][1][0], document_id)
            self.assertEqual(wire.first(creation[2][0], 1), b"Import check")
            self.assertEqual(creation[20][0], schema)
            pages = [wire.parse(e[54][0]) for e in events if 54 in e]
            positions = [wire.first(page[4][0], 1) for page in pages]
            self.assertEqual(positions, sorted(set(positions)))
            content = {e[1][0]: wire.parse(e[102][0])
                       for e in events if 102 in e}
            index = [wire.parse(r) for r in wire.records(
                z.read("index.notes.pb"))]
            self.assertEqual(len(index), len(pages))
            for entry, page in zip(index, pages):
                self.assertEqual(page[1][0], document_id)
                member_id = uuid.UUID(entry[1][0].decode("ascii"))
                self.assertEqual(member_id.int,
                                 uuid.UUID(page[2][0].decode("ascii")).int + 1)
                member = entry[2][0].decode("ascii")
                self.assertEqual(member, "notes/" + entry[1][0].decode())
                self.assertIn(member, z.namelist())
                self.assertEqual(content[entry[1][0]][16][0], document_id)
                self.assertTrue(content[entry[1][0]][11][0])
        back, _ = notes.load(path, "goodnotes")
        self.assertEqual(back["title"], "Import check")

    def test_all_canvas_kinds_write_visible_goodnotes_records(self):
        import zipfile

        photo = os.path.join(os.path.dirname(__file__), "fixtures", "photo.png")
        shutil.copyfile(photo, self.path("img.png"))
        representations = {
            "freedraw": {7}, "path": {7}, "rectangle": {7, 9},
            "ellipse": {7, 9}, "diamond": {7, 9}, "line": {7},
            "arrow": {22}, "text": {8}, "image": {1}, "note": {7, 8, 9},
            "frame": {7, 8}, "audio": {7, 8, 9}, "video": {7, 8, 9},
            "file": {7, 8, 9},
        }
        self.assertEqual(set(representations), set(model.ELEMENT_TYPES))
        pages = []
        for kind in representations:
            page = model.blank_page()
            page["elements"] = [{
                "id": kind, "type": kind, "x": 40, "y": 40,
                "width": 160, "height": 80, "points": [[40, 40], [200, 120]],
                "text": "Example", "label": "Example", "file": "img.png",
                "backgroundColor": "#ffe8a0", "strokeColor": "#212121",
            }]
            pages.append(page)
        path = self.path("all-canvas-kinds.goodnotes")
        notes.save(model.new_document(pages=pages), path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            members = [wire.first(r, 2).decode()
                       for r in wire.records(z.read("index.notes.pb"))]
            self.assertEqual(len(members), len(representations))
            for member, (kind, expected) in zip(members, representations.items()):
                with self.subTest(kind=kind):
                    objects = archive._parse_objects(z.read(member))
                    self.assertTrue(expected <= {obj[0] for obj in objects})

    def test_canvas_and_flow_share_one_page_without_losing_either(self):
        doc = model.new_document()
        page = doc["pages"][0]
        page["elements"] = [{
            "id": "sticky", "type": "note", "x": 420, "y": 300,
            "width": 180, "height": 70, "text": "Keep the sticky note",
        }]
        page["blocks"] = [
            {"type": "divider"},
            {"type": "paragraph", "spans": [{"text": "Keep the paragraph"}]},
        ]
        path = self.path("mixed.goodnotes")
        notes.save(doc, path, "goodnotes")
        visible, _ = notes.registry.by_name("goodnotes").read(path)
        elements = visible["pages"][0]["elements"]
        self.assertEqual({e["text"] for e in elements if e["type"] == "text"},
                         {"Keep the sticky note", "Keep the paragraph"})
        self.assertTrue(any(e["type"] == "path"
                            and e["backgroundColor"] != "transparent"
                            for e in elements))
        self.assertTrue(any(e["type"] == "freedraw"
                            and e["points"][0][0] < e["points"][-1][0]
                            for e in elements))
        back, _ = notes.load(path, "goodnotes")
        self.assertEqual(back["pages"][0]["blocks"], model.validate(doc)["pages"][0]["blocks"])

    def test_page_positions_override_event_creation_order(self):
        first = "00000000-0000-4000-8000-001122330000"
        second = "00000000-0000-4000-8000-004455660000"
        members = ["notes/" + uid[:-1] + "1" for uid in (first, second)]
        events = []
        for uid, key in ((first, "00002"), (second, "00001")):
            body = (wire.field_bytes(2, uid)
                    + wire.field_bytes(4, wire.field_bytes(1, key)))
            event = wire.field_bytes(54, body)
            events.append(wire.varint(len(event)) + event)
        pages = archive._page_metas(b"".join(events), members)
        self.assertEqual([page.member for page in pages], members[::-1])

    def test_search_members_and_thumbnail_match_a_native_export(self):
        import zipfile

        doc = model.new_document("Search check")
        doc["pages"].append(model.new_document()["pages"][0])
        path = self.path("search.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            search_index = [wire.parse(r) for r in wire.records(
                z.read("index.search.pb"))]
            note_index = [wire.parse(r) for r in wire.records(
                z.read("index.notes.pb"))]
            self.assertEqual(len(search_index), len(note_index))
            for entry in search_index:
                member = entry[2][0].decode("ascii")
                self.assertEqual(member,
                                 "search/" + entry[1][0].decode())
                self.assertIn(member, names)
                record = wire.parse(z.read(member))
                self.assertIn(5, record)
                self.assertIn(12, record)
                self.assertEqual(record[13][0], b"auto")
                import uuid as _uuid
                self.assertEqual(
                    _uuid.UUID(record[5][0].decode()).int + 1,
                    _uuid.UUID(entry[1][0].decode()).int)
            thumbnail = z.read("thumbnail.jpg")
            self.assertTrue(thumbnail.startswith(b"\xff\xd8"))
            self.assertGreater(len(thumbnail), 100)

    def test_every_page_gets_a_paper_and_a_native_envelope(self):
        import zipfile

        doc = model.new_document("Paper check")
        doc["pages"].append(model.new_document()["pages"][0])
        path = self.path("paper.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            papers = [n for n in z.namelist()
                      if n.startswith("attachments/")]
            self.assertEqual(len(papers), 2)
            for member in papers:
                self.assertTrue(z.read(member).startswith(b"%PDF"))
            events = [wire.parse(r) for r in wire.records(
                z.read("index.events.pb"))]
            layers = [wire.parse(e[2][0]) for e in events if 2 in e]
            pages = [wire.parse(e[54][0]) for e in events if 54 in e]
            self.assertEqual(len(layers), 2)
            self.assertEqual(len(pages), 2)
            for layer in layers:
                for field in (4, 5, 6, 7, 8, 12, 13, 17, 19):
                    self.assertIn(field, layer)
                self.assertEqual(layer[5][0], 1)
                self.assertEqual(layer[6][0], 1)
            for page in pages:
                self.assertIn(17, page)
                self.assertIn(3, page)
            notebook = wire.parse(
                next(e[30][0] for e in events if 30 in e))
            self.assertIn(19, notebook)
            self.assertIn(2, wire.parse(notebook[2][0]))
            kinds = [k for e in events for k in e if k != 1]
            self.assertEqual(kinds.count(104), 2)
            self.assertEqual(kinds.count(105), 2)

    def test_written_records_use_the_native_header_and_bv41_frame(self):
        import ctypes
        import sys
        import zipfile

        doc = model.new_document("Frame check")
        doc["pages"][0]["elements"] = [
            {"id": "s", "type": "freedraw", "x": 0, "y": 0,
             "width": 0, "height": 0, "angle": 0,
             "strokeColor": "#c0392b", "backgroundColor": "transparent",
             "strokeWidth": 4, "opacity": 100,
             "points": [[10, 20], [80, 90], [160, 60]],
             "pressures": [0.2, 0.6, 0.9]}]
        path = self.path("frame.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            member = [n for n in z.namelist()
                      if n.startswith("notes/")][0]
            records = [wire.parse(r) for r in wire.records(
                z.read(member))]
            headers = [r for r in records if 1 in r and 16 in r]
            self.assertTrue(headers)
            for header in headers:
                for field in (2, 8, 9, 14, 16):
                    self.assertIn(field, header)
                inner = wire.parse(header[2][0])
                self.assertEqual(inner[1][0], 2)
                self.assertIn(2, inner)
            ink = [r for r in records if 7 in r][0]
            body = wire.parse(ink[7][0])
            frame = body[2][0]
            self.assertTrue(frame.startswith(b"bv41"))
            self.assertTrue(frame.endswith(lz4.MAGIC_END))
            if sys.platform == "darwin":
                # Reach's decoder accepts legacy unterminated frames;
                # Apple rejects them, so round-tripping alone misses this.
                library = ctypes.CDLL("/usr/lib/libcompression.dylib")
                decode = library.compression_decode_buffer
                decode.argtypes = [
                    ctypes.c_void_p, ctypes.c_size_t,
                    ctypes.c_void_p, ctypes.c_size_t,
                    ctypes.c_void_p, ctypes.c_int]
                decode.restype = ctypes.c_size_t
                expected = lz4.decompress(frame)
                buffer = ctypes.create_string_buffer(len(expected) + 1)
                compression_lz4 = 0x100
                size = decode(buffer, len(buffer), frame, len(frame),
                              None, compression_lz4)
                self.assertEqual(size, len(expected))
                self.assertEqual(buffer.raw[:size], expected)

    def test_filled_rectangle_includes_a_drawable_native_fill(self):
        import zipfile

        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "rectangle", "type": "rectangle",
            "x": 20, "y": 30, "width": 100, "height": 60,
            "strokeColor": "#111111", "strokeWidth": 2,
            "backgroundColor": "#770022", "fillOpacity": 40,
        }]
        path = self.path("filled.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            member = next(name for name in z.namelist()
                          if name.startswith("notes/"))
            objects = {kind: (uid, fields) for kind, uid, fields, *_ in
                       archive._parse_objects(z.read(member))}
        stroke_id, stroke = objects[7]
        _, fill = objects[9]
        self.assertEqual(len(stroke[9]), 1)
        self.assertEqual(fill[5][0].decode(), stroke_id)
        self.assertEqual(archive._matrix(fill[2][0]),
                         ((20.0, 30.0), (100.0, 60.0)))
        geometry = wire.first(fill[4][0], 3)
        self.assertEqual(geometry, wire.first(stroke[9][0], 3))
        self.assertEqual(archive.shape_outline(fill[4][0])[0][0],
                         (20.0, 30.0))
        self.assertAlmostEqual(archive._rgba(fill[7][0])[3], 0.4)

    def test_pen_styles_use_matching_geometry_and_single_tool_fields(self):
        import zipfile

        doc = model.new_document()
        kinds = ("pen", "highlighter", "marker", "pencil", "fountain")
        for index, kind in enumerate(kinds):
            doc["pages"][0]["elements"].append({
                "id": kind, "type": "freedraw", "x": 0, "y": 0,
                "width": 0, "height": 0, "strokeWidth": 4,
                "points": [[10, 20 + index], [40, 50 + index]],
                "pen": {"kind": kind},
            })
        path = self.path("pens.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            name = next(n for n in z.namelist() if n.startswith("notes/"))
            objects = list(reversed(archive._parse_objects(z.read(name))))
        expected = [(None, None, b"", "vuA"), (None, 1, b"", "vuA"),
                    (None, None, b"", "vuA"), (5, None, b"", "vuA"),
                    (None, None, b"", "vuA")]
        for (_, _, stroke, _, _, _), (style, highlight, tool, prefix) in zip(
                objects, expected):
            self.assertEqual(stroke.get(3, [None]), [style])
            self.assertEqual(stroke.get(5, [None]), [highlight])
            self.assertEqual(stroke[20], [tool])
            signature, values = tpl.read_template(lz4.decompress(stroke[2][0]))
            self.assertTrue(signature.startswith(prefix + "("))
            if style == 5:
                self.assertEqual(values[0], 1)
                self.assertEqual(values[5:], [[], [], [], [], []])
        self.assertEqual(len(objects), len(expected))
        back, _ = notes.load(path, "goodnotes")
        self.assertEqual(
            [e.get("pen", {}).get("kind", "pen")
             for e in back["pages"][0]["elements"]], list(kinds))

    def test_round_trip_is_exact_for_the_elements_it_carries(self):
        rng = random.Random(3)
        for _ in range(4):
            doc = _sample_doc(rng)
            p = self.path("a.goodnotes")
            r = notes.save(doc, p, "goodnotes")
            self.assertFalse(r.losses)
            back, r2 = notes.load(p, "goodnotes")
            self.assertFalse(r2.losses)
            self.assertEqual(len(back["pages"]),
                             len(doc["pages"]))
            a = doc["pages"][0]["elements"]
            b = back["pages"][0]["elements"]
            self.assertEqual(len(a), len(b))
            for ea, eb in zip(a, b):
                self.assertEqual(ea["type"], eb["type"])
                self.assertEqual(
                    [[round(x, 1), round(y, 1)] for x, y in
                     ea["points"]],
                    [[round(x, 1), round(y, 1)] for x, y in
                     eb["points"]])
                wa = ea.get("widths") or [ea["strokeWidth"]] * len(
                    ea["points"])
                wb = eb.get("widths") or [eb["strokeWidth"]] * len(
                    eb["points"])
                for x, y in zip(wa, wb):
                    self.assertAlmostEqual(x, y, 2)
                self.assertEqual(ea["strokeColor"],
                                 eb["strokeColor"])
                if ea["type"] == "path":
                    self.assertEqual(ea["backgroundColor"],
                                     eb["backgroundColor"])
                    self.assertAlmostEqual(ea["fillOpacity"],
                                           eb["fillOpacity"], 1)

    def test_variable_width_ink_is_visible_as_native_segments(self):
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "variable", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "strokeWidth": 3, "strokeColor": "#aa3300",
            "points": [[10, 20], [90, 20]], "widths": [2, 10],
            "pen": {"kind": "fountain"},
        }]
        path = self.path("segments.goodnotes")
        notes.save(doc, path, "goodnotes")
        visible, _ = notes.registry.by_name("goodnotes").read(path)
        strokes = visible["pages"][0]["elements"]
        self.assertEqual([stroke["points"] for stroke in strokes], [
            [[10, 20], [30, 20]], [[30, 20], [50, 20]],
            [[50, 20], [70, 20]], [[70, 20], [90, 20]],
        ])
        self.assertEqual([stroke["strokeWidth"] for stroke in strokes],
                         [3, 5, 7, 9])
        restored, _ = notes.load(path, "goodnotes")
        self.assertEqual(restored["pages"][0]["elements"][0]["widths"],
                         [2, 10])

    def test_missing_image_still_writes_a_labelled_box(self):
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "missing", "type": "image", "file": "lost.png",
            "x": 20, "y": 30, "width": 180, "height": 80,
        }]
        path = self.path("placeholder.goodnotes")
        report = notes.save(doc, path, "goodnotes")
        self.assertIn("image placeholders",
                      [entry["capability"] for entry in report.approximations])
        visible, _ = notes.registry.by_name("goodnotes").read(path)
        elements = visible["pages"][0]["elements"]
        self.assertEqual([e["type"] for e in elements], ["path", "text"])
        self.assertEqual(elements[1]["text"], "Image unavailable: lost.png")
        restored, _ = notes.load(path, "goodnotes")
        self.assertEqual(restored["pages"][0]["elements"][0]["file"], "lost.png")

    def test_ids_from_the_format_survive_a_same_format_write(self):
        uid = "EA8811F8-C39B-47E7-B294-211136726BBB"
        doc = model.new_document("ids")
        doc["pages"][0]["elements"] = [{
            "id": uid, "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 2, "opacity": 100,
            "points": [[10, 10], [40, 40], [70, 20]]}]
        first = self.path("a.goodnotes")
        notes.save(model.validate(doc), first, "goodnotes")
        back, _ = notes.load(first, "goodnotes")
        self.assertEqual(back["pages"][0]["elements"][0]["id"], uid)
        second = self.path("b.goodnotes")
        notes.save(back, second, "goodnotes")
        again, _ = notes.load(second, "goodnotes")
        self.assertEqual(again["pages"][0]["elements"][0]["id"], uid)

    def _member(self, path):
        import zipfile
        with zipfile.ZipFile(path) as z:
            members = {n: z.read(n) for n in z.namelist()}
        page = sorted(n for n in members if n.startswith("notes/"))[0]
        return members, page

    def _append(self, path, header, body):
        import zipfile
        members, page = self._member(path)
        members[page] += (wire.varint(len(header)) + header
                          + wire.varint(len(body)) + body)
        with zipfile.ZipFile(path, "w") as z:
            for n, d in members.items():
                z.writestr(n, d)

    @staticmethod
    def _header(oid, cls=35):
        return (wire.field_bytes(1, oid)
                + wire.field_bytes(2, wire.field_varint(1, 1)
                                   + wire.field_varint(2, 0))
                + wire.field_varint(16, cls))

    @staticmethod
    def _point(x, y):
        return wire.field_float(1, x) + wire.field_float(2, y)

    def _char_attrs(self, size, color):
        r, g, b = color
        return (wire.field_bytes(3, wire.field_float(1, r)
                                 + wire.field_float(2, g)
                                 + wire.field_float(3, b)
                                 + wire.field_float(4, 1.0))
                + wire.field_float(40, size))

    def test_a_cocoa_text_object_is_read(self):
        import struct
        doc = _sample_doc(random.Random(1))
        p = self.path("a.goodnotes")
        notes.save(doc, p, "goodnotes")
        oid = "11111111-2222-3333-4444-555555555555"
        attrs = self._char_attrs(20.0, (0.2, 0.2, 0.2))
        run = (wire.field_bytes(1, "Cocoa text".encode())
               + wire.field_bytes(2, attrs))
        raw = wire.field_bytes(1, run)
        blob = (b"bv4-" + struct.pack("<I", len(raw)) + raw
                + b"bv4$")
        f32 = (wire.field_bytes(1, wire.field_bytes(2, blob))
               + wire.field_bytes(2, self._point(120.0, 60.0))
               + wire.field_bytes(5, wire.field_bytes(1, attrs)))
        body = (wire.field_bytes(1, oid)
                + wire.field_bytes(20, wire.field_bytes(
                    1, self._point(100.0, 50.0)))
                + wire.field_bytes(32, f32))
        self._append(p, self._header(oid), wire.field_bytes(21, body))
        back, rep = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text"]
        self.assertEqual(len(texts), 1)
        t = texts[0]
        self.assertEqual(t["text"], "Cocoa text")
        self.assertAlmostEqual(t["x"], 100.0, 1)
        self.assertAlmostEqual(t["y"], 50.0, 1)
        self.assertAlmostEqual(t["fontSize"], 20.0, 1)
        self.assertEqual(t["strokeColor"], "#333333")
        self.assertIn("text style",
                      [e["capability"] for e in rep.entries])

    @staticmethod
    def _rich_attrs(size, color, bold=False, italic=False,
                    underline=False, strike=False):
        r, g, b = color
        out = (wire.field_bytes(3, wire.field_float(1, r)
                                + wire.field_float(2, g)
                                + wire.field_float(3, b)
                                + wire.field_float(4, 1.0))
               + wire.field_float(40, size)
               + wire.field_bytes(30, b"Georgia"))
        if italic:
            out += wire.field_varint(50, 1)
        if underline:
            out += wire.field_varint(2, 1)
        if strike:
            out += wire.field_varint(1, 1)
        weight = (1 << 64) - 30 if bold else (1 << 64) - 60
        return out + wire.field_varint(60, weight)

    def _inject_rich_text(self, path, oid):
        import struct
        first = self._rich_attrs(24.0, (0.12, 0.11, 0.11))
        second = self._rich_attrs(26.0, (0.48, 0.18, 0.20),
                                  bold=True, italic=True,
                                  underline=True, strike=True)
        run1 = (wire.field_bytes(1, b"plain ") + wire.field_bytes(2, first)
                + wire.field_bytes(3, wire.field_varint(4, 2)))
        run2 = (wire.field_bytes(1, b"styled")
                + wire.field_bytes(2, second)
                + wire.field_bytes(3, wire.field_bytes(
                    3, wire.field_varint(1, 1))))
        raw = wire.field_bytes(1, run1) + wire.field_bytes(1, run2)
        blob = b"bv4-" + struct.pack("<I", len(raw)) + raw + b"bv4$"
        f32 = (wire.field_bytes(1, wire.field_bytes(2, blob))
               + wire.field_bytes(2, self._point(300.0, 40.0))
               + wire.field_bytes(5, wire.field_bytes(1, first))
               + wire.field_bytes(10, wire.field_float(1, 2.0)
                                  + wire.field_float(2, 3.0)))
        body = (wire.field_bytes(1, oid)
                + wire.field_bytes(20, wire.field_bytes(
                    1, self._point(100.0, 50.0)))
                + wire.field_bytes(32, f32))
        self._append(path, self._header(oid), wire.field_bytes(21, body))

    @staticmethod
    def _run_key(run):
        return (run.get("text"), bool(run.get("bold")),
                bool(run.get("italic")), bool(run.get("underline")),
                bool(run.get("strike")),
                (run.get("color") or "").lower(),
                round(float(run.get("size") or 0), 1),
                run.get("font") or "", run.get("list") or "",
                run.get("align") or "left", run.get("marker") or "",
                int(run.get("listId") or 0), int(run.get("level") or 0))

    def _assert_rtf_runs(self, runs, expected):
        actual = [self._run_key(run) for run in runs]
        self.assertEqual(len(actual), len(expected))
        for got, want in zip(actual, expected):
            self.assertEqual(got[:6] + got[7:], want[:6] + want[7:])
            # RTF stores sizes in half-points before page scaling.
            self.assertAlmostEqual(got[6], want[6], delta=0.2)

    def _inject_rtf_text(self, path, oid):
        rtf = (b"{\\rtf1\\ansi\\deff0{\\fonttbl"
               b"{\\f0\\fswiss Helvetica;}{\\f1 Georgia;}}"
               b"{\\colortbl;\\red30\\green30\\blue30;"
               b"\\red200\\green30\\blue40;}"
               b"\\f0\\fs32\\cf1 plain {\\b bold} "
               b"{\\i italic} {\\ul underline} {\\strike strike} "
               b"{\\f1\\fs40\\cf2 red}\\par}")
        body = (wire.field_bytes(1, oid)
                + wire.field_bytes(2, wire.field_bytes(
                    1, self._point(90.0, 90.0))
                    + wire.field_bytes(2, self._point(420.0, 60.0)))
                + wire.field_bytes(3, rtf))
        self._append(path, self._header(oid), wire.field_bytes(8, body))

    def test_rtf_styles_are_read_and_written_as_runs(self):
        import zipfile
        doc = _sample_doc(random.Random(6))
        p = self.path("a.goodnotes")
        notes.save(doc, p, "goodnotes")
        oid = "CCCCCCCC-DDDD-EEEE-FFFF-000000000000"
        self._inject_rtf_text(p, oid)
        back, rep = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text" and "plain" in (e.get("text") or "")]
        self.assertEqual(len(texts), 1)
        runs = texts[0]["runs"]
        self.assertEqual([r["text"] for r in runs],
                         ["plain ", "bold", " ", "italic", " ",
                          "underline", " ", "strike", " ", "red"])
        self.assertTrue(runs[1]["bold"])
        self.assertTrue(runs[3]["italic"])
        self.assertTrue(runs[5]["underline"])
        self.assertTrue(runs[7]["strike"])
        self.assertEqual(runs[9]["color"], "#c81e28")
        self.assertEqual(runs[9]["font"], "Georgia")
        self.assertAlmostEqual(runs[9]["size"], 20.0, 1)
        self.assertIn("text style",
                      [e["capability"] for e in rep.entries])
        before = [self._run_key(r) for r in runs]

        q = self.path("b.goodnotes")
        notes.save(back, q, "goodnotes")
        with zipfile.ZipFile(q) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            kinds = [k for k, oid2, f, h, b, hf
                     in archive._parse_objects(z.read(page))]
        self.assertIn(8, kinds)        # back to its native text box
        self.assertNotIn(21, kinds)
        again, _ = notes.load(q, "goodnotes")
        texts2 = [e for e in again["pages"][0]["elements"]
                  if e["type"] == "text" and "plain" in (e.get("text") or "")]
        self._assert_rtf_runs(texts2[0]["runs"], before)

    def _inject_list_textbox(self, path, oid):
        rtf = (b"{\\rtf1\\ansi\\ansicpg1252{\\fonttbl"
               b"{\\f0 Helvetica;}}{\\colortbl;"
               b"\\red30\\green30\\blue30;}"
               b"{\\*\\listtable{\\list\\listtemplateid1"
               b"{\\listlevel\\levelnfc23;}}}"
               b"{\\*\\listoverridetable{\\listoverride"
               b"\\listid1\\ls1}}"
               b"\\pard\\qc\\f0\\fs32\\cf1 centered "
               b"{\\b bold}\\par"
               b"\\pard\\ql\\ls1\\ilvl0\\f0\\fs32 "
               b"{\\listtext\t1.\t}1.\tfirst item\\par}")
        body = (wire.field_bytes(1, oid)
                + wire.field_bytes(2, wire.field_bytes(
                    1, self._point(80.0, 90.0))
                    + wire.field_bytes(2, self._point(420.0, 80.0)))
                + wire.field_bytes(3, rtf))
        self._append(path, self._header(oid), wire.field_bytes(8, body))

    def test_textbox_lists_and_alignment_survive(self):
        import zipfile
        doc = _sample_doc(random.Random(7))
        p = self.path("a.goodnotes")
        notes.save(doc, p, "goodnotes")
        oid = "DDDDDDDD-EEEE-FFFF-0000-111111111111"
        self._inject_list_textbox(p, oid)
        back, rep = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text" and e.get("textBox")]
        self.assertEqual(len(texts), 1)
        t = texts[0]
        self.assertTrue(t.get("rtfLists"))
        self.assertIn("first item", t["text"])
        self.assertEqual(t["runs"][0]["align"], "center")
        listed = [r for r in t["runs"] if r.get("marker")]
        self.assertEqual(len(listed), 1)
        self.assertEqual(listed[0]["marker"], "1.\t")
        self.assertEqual(listed[0]["list"], "numbered")
        self.assertEqual(listed[0]["listId"], 1)
        before = [self._run_key(r) for r in t["runs"]]
        q = self.path("b.goodnotes")
        notes.save(back, q, "goodnotes")
        with zipfile.ZipFile(q) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            kinds = [k for k, oid2, f, h, b, hf
                     in archive._parse_objects(z.read(page))]
        self.assertIn(8, kinds)        # native text box, not a run object
        self.assertNotIn(21, kinds)
        again, _ = notes.load(q, "goodnotes")
        texts2 = [e for e in again["pages"][0]["elements"]
                  if e["type"] == "text" and e.get("textBox")]
        self._assert_rtf_runs(texts2[0]["runs"], before)
        self.assertEqual(texts2[0].get("rtfLists"), t.get("rtfLists"))

    def test_rich_runs_are_written_as_rtf_text_boxes(self):
        import zipfile
        doc = _sample_doc(random.Random(4))
        p = self.path("a.goodnotes")
        notes.save(doc, p, "goodnotes")
        oid = "BBBBBBBB-CCCC-DDDD-EEEE-FFFFFFFFFFFF"
        self._inject_rich_text(p, oid)
        back, rep = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text" and e.get("runs")]
        self.assertEqual(len(texts), 1)
        runs = texts[0]["runs"]
        self.assertEqual([r["text"] for r in runs], ["plain ", "styled"])
        self.assertTrue(runs[1]["bold"])
        self.assertTrue(runs[1]["italic"])
        self.assertTrue(runs[1]["underline"])
        self.assertTrue(runs[1]["strike"])
        self.assertEqual(runs[1]["align"] if "align" in runs[1] else
                         "left", "left")
        self.assertEqual(runs[1]["list"], "numbered")
        before = [self._run_key(r) for r in runs]

        q = self.path("b.goodnotes")
        wr = notes.save(back, q, "goodnotes")
        self.assertIn("text style",
                      [e["capability"] for e in wr.entries])
        with zipfile.ZipFile(q) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            kinds = [k for k, oid2, f, h, b, hf
                     in archive._parse_objects(z.read(page))]
        self.assertIn(8, kinds)
        self.assertNotIn(21, kinds)
        again, _ = notes.load(q, "goodnotes")
        texts2 = [e for e in again["pages"][0]["elements"]
                  if e["type"] == "text" and e.get("runs")]
        self.assertEqual([self._run_key(r) for r in texts2[0]["runs"]],
                         before)

    def test_a_flow_paragraph_is_laid_out_in_reading_order(self):
        doc = _sample_doc(random.Random(2))
        p = self.path("a.goodnotes")
        notes.save(doc, p, "goodnotes")
        oid = "AAAAAAAA-BBBB-CCCC-DDDD-EEEEEEEEEEEE"
        rtf = (b"{\\rtf1\\ansi\\ansicpg1252{\\fonttbl{\\f0 "
               b"Helvetica;}}{\\colortbl;\\red0\\green0\\blue0;}"
               b"\\pard\\sl-400\\f0\\fs36 \\cf1 "
               b"{\\listtext\t1.\t}1.\tfirst {\\b paragraph}\\par}")
        body = (wire.field_bytes(1, oid)
                + wire.field_bytes(3, rtf)
                + wire.field_bytes(13, wire.field_bytes(
                    1, wire.field_varint(1, 0)))
                + wire.field_bytes(27, wire.field_varint(1, 1)))
        self._append(p, self._header(oid), wire.field_bytes(12, body))
        back, _ = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text"]
        self.assertEqual(len(texts), 1)
        self.assertEqual(texts[0]["text"], "1. first paragraph")
        self.assertAlmostEqual(texts[0]["x"], 44.0 + 31.0, 1)
        self.assertGreater(texts[0]["y"], 60.0)
        runs = texts[0]["runs"]
        self.assertEqual([r["text"] for r in runs], ["first ", "paragraph"])
        self.assertTrue(runs[1]["bold"])
        self.assertEqual(runs[0]["list"], "numbered")
        self.assertEqual(texts[0]["flow"]["index"], 0)
        self.assertEqual(texts[0]["flow"]["indent"], 1)
        self.assertEqual(texts[0]["flow"]["marker"], "1.\t")
        before = [self._run_key(r) for r in runs]
        q = self.path("b.goodnotes")
        wr = notes.save(back, q, "goodnotes")
        self.assertIn("flow text",
                      [e["capability"] for e in wr.entries])
        import zipfile
        with zipfile.ZipFile(q) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            objects = archive._parse_objects(z.read(page))
            kinds = [obj[0] for obj in objects]
            paragraph = next(obj for obj in objects if obj[0] == 12)
            self.assertEqual(paragraph[2][15], paragraph[5][2])
            self.assertEqual(paragraph[5][10], [1])
        self.assertIn(12, kinds)       # native flow, not a box
        self.assertNotIn(21, kinds)
        again, _ = notes.load(q, "goodnotes")
        texts2 = [e for e in again["pages"][0]["elements"]
                  if e["type"] == "text" and e.get("runs")]
        self.assertEqual([self._run_key(r) for r in texts2[0]["runs"]],
                         before)
        self.assertEqual(texts2[0]["flow"], texts[0]["flow"])

    def test_numbered_list_continues_across_boxes(self):
        import zipfile
        table = (r'{\*\listtable{\list\listtemplateid1'
                 r'{\listlevel\levelnfc23;}}}')
        override = (r'{\*\listoverridetable{\listoverride'
                    r'\listid1\ls1}}')

        def box(eid, y, text, marker=None, lists=None):
            run = {"text": text, "size": 20, "color": "#111111",
                   "font": "Helvetica", "list": "numbered",
                   "listId": 1}
            if marker:
                run["marker"] = marker
            el = {"id": eid, "type": "text", "x": 60, "y": y,
                  "width": 300, "height": 40, "angle": 0,
                  "strokeColor": "#111111",
                  "backgroundColor": "transparent", "strokeWidth": 1,
                  "opacity": 100, "text": text, "fontSize": 20,
                  "textBox": True, "runs": [run]}
            if lists:
                el["rtfLists"] = lists
            return el

        doc = model.new_document("lists")
        doc["pages"][0]["elements"] = [
            box("a", 50, "first", "1.\t", [table, override]),
            box("b", 100, "second", "2.\t"),
            box("c", 150, "third"),
        ]
        p = self.path("lists.goodnotes")
        r = notes.save(model.validate(doc), p, "goodnotes")
        self.assertIn("text style",
                      [e["capability"] for e in r.entries])
        with zipfile.ZipFile(p) as z:
            page = sorted(n for n in z.namelist()
                          if n.startswith("notes/"))[0]
            boxes = [o for o in archive._parse_objects(z.read(page))
                     if o[0] == 8]
            rtfs = []
            for _, _, body, _, _, header in boxes:
                self.assertIsNotNone(archive._matrix(body[3][0]))
                self.assertEqual(body[15], header[2])
                self.assertEqual(body[27], [24])
                rtfs.append(body[6][0].decode("cp1252", "replace"))
        self.assertEqual(len(rtfs), 3)
        for text, marker in (("first", "1."), ("second", "2."),
                             ("third", "3.")):
            box_rtf = next(x for x in rtfs if text + "}" in x)
            self.assertIn(marker + "\\tab", box_rtf)
            self.assertIn("listtable", box_rtf)   # borrowed where needed
            self.assertIn("listoverridetable", box_rtf)
        back, _ = notes.load(p, "goodnotes")
        texts = [e for p in back["pages"] for e in p["elements"]
                 if e["type"] == "text"]
        self.assertEqual([e["text"] for e in texts],
                         ["1. first", "2. second", "3. third"])
        self.assertEqual([e["runs"][0]["marker"] for e in texts],
                         ["1.\t", "2.\t", "3.\t"])

    def test_shapes_and_text_are_named_in_the_report(self):
        rng = random.Random(5)
        doc = _sample_doc(rng, shapes=True)
        p = self.path("b.goodnotes")
        r = notes.save(doc, p, "goodnotes")
        caps = {e["capability"]: e["status"] for e in r.entries}
        self.assertEqual(caps.get("shapes"), "exact")
        self.assertEqual(caps.get("text"), "approx")
        back, r2 = notes.load(p, "goodnotes")
        texts = [e for e in back["pages"][0]["elements"]
                 if e["type"] == "text"]
        self.assertEqual(len(texts), 1)
        self.assertEqual(texts[0]["text"], "typed")

    def test_a_shape_keeps_its_corners(self):
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "r", "type": "rectangle", "x": 10, "y": 20,
            "width": 100, "height": 50, "strokeColor": "#111111",
            "backgroundColor": "transparent", "strokeWidth": 1,
            "opacity": 100}]
        p = self.path("c.goodnotes")
        notes.save(doc, p, "goodnotes")
        back, _ = notes.load(p, "goodnotes")
        el = back["pages"][0]["elements"][0]
        self.assertEqual(el["type"], "path")
        self.assertEqual(el["shape"], "rectangle")
        pts = [[round(x, 1), round(y, 1)] for x, y in el["points"]]
        self.assertEqual(pts, [[10, 20], [110, 20], [110, 70],
                               [10, 70], [10, 20]])

    def test_paper_is_embedded_and_read_back(self):
        from reach.notes.pdf_adapter import write_pdf
        # a paper PDF beside the document becomes the page's paper
        import zipfile

        from reach.notes import registry
        base = self.path("paper-src")
        os.makedirs(base)
        paper_doc = model.new_document("paper")
        paper_doc["pages"][0]["page"] = {"width": 841.89,
                                         "height": 1190.55}
        write_pdf(paper_doc, os.path.join(base, "p.pdf"))
        doc = model.new_document("with paper")
        doc["pages"][0]["page"] = {"width": 841.89,
                                   "height": 1190.55}
        doc["pages"][0]["background"] = {"type": "pdf",
                                         "file": "p.pdf", "page": 1}
        doc["pages"][0]["elements"] = [{
            "id": "a", "type": "freedraw", "x": 0, "y": 0,
            "width": 0, "height": 0, "angle": 0,
            "strokeColor": "#111111", "backgroundColor":
            "transparent", "strokeWidth": 1, "opacity": 100,
            "points": [[10, 10], [30, 40]]}]
        p = os.path.join(base, "w.goodnotes")
        r = notes.save(doc, p, "goodnotes")
        self.assertEqual(
            [e["status"] for e in r.entries
             if e["capability"] == "paper"], ["approx"])
        with zipfile.ZipFile(p) as z:
            layer = next(wire.first(r, 2) for r in wire.records(
                z.read("index.events.pb")) if wire.first(r, 2))
            dimensions = wire.parse(wire.first(layer, 8))
            self.assertAlmostEqual(dimensions[1][0], 841.89 * 11 / 6, 3)
            self.assertAlmostEqual(dimensions[2][0], 1190.55 * 11 / 6, 3)
        back, _ = notes.load(p, "goodnotes")
        bg = back["pages"][0]["background"]
        self.assertEqual(bg["type"], "pdf")
        self.assertEqual(bg["page"], 1)
        self.assertEqual(back["pages"][0]["page"],
                         {"width": 841.89, "height": 1190.55})
        self.assertEqual(back["pages"][0]["elements"][0]["points"],
                         [[10, 10], [30, 40]])

    def test_distinct_pdf_pages_keep_their_attachments(self):
        from reach.notes.pdf_adapter import write_pdf
        import zipfile
        from pathlib import Path

        doc = model.new_document("Distinct papers")
        doc["pages"].append(model.new_document()["pages"][0])
        expected = []
        for i, page in enumerate(doc["pages"], 1):
            paper = f"source{i}.pdf"
            paper_doc = model.new_document()
            paper_doc["pages"][0]["page"]["width"] = 500 + i
            write_pdf(paper_doc, self.path(paper))
            expected.append(Path(self.path(paper)).read_bytes())
            page["background"] = {"type": "pdf", "file": paper, "page": 1}
        path = self.path("different.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            layers = [wire.first(r, 2) for r in wire.records(
                z.read("index.events.pb")) if wire.first(r, 2)]
            self.assertEqual(len(layers), 2)
            self.assertTrue(all(wire.first(layer, 9) is None for layer in layers))
        back, _ = notes.load(path, "goodnotes")
        self.assertEqual([
            Path(self.path(p["background"]["file"])).read_bytes()
            for p in back["pages"]], expected)

    def test_image_body_links_attachment_and_echoes_version(self):
        import zipfile

        photo = os.path.join(os.path.dirname(__file__), "fixtures", "photo.png")
        shutil.copyfile(photo, self.path("img.png"))
        doc = model.new_document()
        doc["pages"][0]["elements"] = [{
            "id": "image", "type": "image", "file": "img.png",
            "x": 20, "y": 40, "width": 60, "height": 80,
        }]
        path = self.path("image.goodnotes")
        notes.save(doc, path, "goodnotes")
        with zipfile.ZipFile(path) as z:
            page = next(n for n in z.namelist() if n.startswith("notes/"))
            [(kind, _, item, _, _, header)] = archive._parse_objects(z.read(page))
            self.assertEqual(kind, 1)
            self.assertEqual(item[4], header[4])
            self.assertIn("attachments/" + item[4][0].decode(), z.namelist())
            self.assertEqual(item[15], header[2])
            self.assertEqual(archive._matrix(item[2][0]), ((20, 40), (60, 80)))
            self.assertEqual(archive._matrix(item[3][0]), ((50, 80), (60, 80)))

    def test_the_source_rides_in_the_lossless_bucket(self):
        doc = _sample_doc(random.Random(9))
        p = self.path("d.goodnotes")
        notes.save(doc, p, "goodnotes")
        back, _ = notes.registry.by_name("goodnotes").read(p)
        self.assertEqual(back["conversion"]["adapter"], "goodnotes")
        self.assertEqual(back["conversion"]["source_size"],
                         os.path.getsize(p))
        import base64
        raw = base64.b64decode(back["source"]["bytes"])
        with open(p, "rb") as f:
            self.assertEqual(raw, f.read())


if __name__ == "__main__":
    unittest.main()
