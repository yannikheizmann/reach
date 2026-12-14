"""The flow page: blocks, inline spans, page metadata, media elements,
and the version gate. The canvas vocabulary is covered by
tests/test_notes_format.py; this file pins what v2 added."""
import json
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model


def doc(*blocks, **page):
    p = {"page": {"width": 800, "height": 1000}, "blocks": list(blocks)}
    p.update(page)
    return {"type": model.KIND, "version": model.VERSION,
            "pages": [p]}


def el(**fields):
    e = {"id": "e1", "type": "note", "x": 0, "y": 0,
         "width": 100, "height": 80}
    e.update(fields)
    return e


class Blocks(unittest.TestCase):
    def test_a_flow_page_normalizes_and_keeps_its_spans(self):
        d = model.validate(doc(
            {"type": "paragraph",
             "spans": [{"text": "MPC "},
                       {"text": "replans", "bold": True},
                       {"text": " each step",
                        "wikilink": "Receding horizon"}]},
            {"type": "heading", "level": 3,
             "spans": [{"text": "History"}]}))
        page = d["pages"][0]
        self.assertEqual(page["layout"], "flow")
        self.assertEqual(page["blocks"][1]["level"], 3)
        self.assertEqual(page["blocks"][0]["spans"][1]["bold"], True)
        self.assertEqual(page["blocks"][0]["spans"][2]["wikilink"],
                         "Receding horizon")

    def test_heading_levels_are_one_to_six(self):
        for level in (0, 7):
            with self.assertRaises(model.NoteError):
                model.validate(doc({"type": "heading", "level": level,
                                    "spans": [{"text": "x"}]}))
        model.validate(doc({"type": "heading",
                            "spans": [{"text": "x"}]}))

    def test_an_unknown_block_type_is_refused_with_the_vocabulary(self):
        with self.assertRaises(model.NoteError) as ctx:
            model.validate(doc({"type": "marginalia",
                                "spans": [{"text": "x"}]}))
        self.assertIn("paragraph", str(ctx.exception))

    def test_nested_list_children_validate_and_deep_nesting_is_capped(self):
        leaf = {"type": "paragraph", "spans": [{"text": "leaf"}]}
        for _ in range(13):
            leaf = {"type": "list", "items": [
                {"spans": [{"text": "x"}], "children": [leaf]}]}
        with self.assertRaises(model.NoteError) as ctx:
            model.validate(doc(leaf))
        self.assertIn("nest", str(ctx.exception).lower())

    def test_list_items_carry_a_checkbox_and_children(self):
        d = model.validate(doc({"type": "list", "ordered": True,
                                "start": 3, "items": [
                                    {"spans": [{"text": "done"}],
                                     "checked": True},
                                    {"spans": [{"text": "open"}],
                                     "checked": False,
                                     "children": [
                                         {"type": "quote",
                                          "spans": [{"text": "why"}]}]}]}))
        b = d["pages"][0]["blocks"][0]
        self.assertTrue(b["items"][0]["checked"])
        self.assertEqual(b["items"][1]["children"][0]["type"], "quote")
        self.assertEqual(b["start"], 3)

    def test_span_channels_are_checked(self):
        d = model.validate(doc({"type": "paragraph", "spans": [
            {"text": "a", "color": "#f00", "size": 14, "code": True,
             "mention": {"kind": "page", "target": "History"}}]}))
        sp = d["pages"][0]["blocks"][0]["spans"][0]
        self.assertEqual(sp["mention"]["target"], "History")
        for bad in ({"text": "a", "bold": "yes"},
                    {"text": "a", "color": "red"},
                    {"text": "a", "mention": {"kind": "page"}},
                    {"text": 5}):
            with self.assertRaises(model.NoteError):
                model.validate(doc({"type": "paragraph",
                                    "spans": [bad]}))

    def test_table_cells_are_span_lists_and_alignment_is_known(self):
        d = model.validate(doc({"type": "table",
                                "header": [[{"text": "a"}]],
                                "rows": [[[{"text": "1"}],
                                          [{"text": "2"}]]],
                                "align": ["left", "right"]}))
        self.assertEqual(d["pages"][0]["blocks"][0]["header"][0][0]
                         ["text"], "a")
        with self.assertRaises(model.NoteError):
            model.validate(doc({"type": "table", "rows": [],
                                "align": ["justify"]}))

    def test_a_database_keeps_its_schema_and_rows(self):
        d = model.validate(doc({"type": "database", "title": "Papers",
                                "properties": [
                                    {"name": "Status", "type": "select",
                                     "options": ["open", "done"]}],
                                "rows": [{"id": "r1",
                                          "cells": {"Status": "open"}}],
                                "views": [{"type": "board"}]}))
        b = d["pages"][0]["blocks"][0]
        self.assertEqual(b["properties"][0]["options"], ["open", "done"])
        self.assertEqual(b["rows"][0]["cells"]["Status"], "open")
        self.assertEqual(b["views"], [{"type": "board"}])

    def test_an_empty_flow_page_is_a_blank_note(self):
        d = model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "layout": "flow"}]})
        self.assertEqual(d["pages"][0]["blocks"], [])

    def test_a_canvas_page_may_carry_blocks_beside_its_elements(self):
        d = model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [el()],
                                       "blocks": [{"type": "paragraph",
                                                   "spans": [
                                                       {"text": "hi"}]}]}]})
        self.assertEqual(d["pages"][0]["layout"], "canvas")

    def test_unknown_fields_ride_through_blocks_and_elements(self):
        d = model.validate(doc({"type": "paragraph", "vendorFlag": 1,
                                "spans": [{"text": "x"}]},
                               vendorPage={"a": 1}))
        page = d["pages"][0]
        self.assertEqual(page["blocks"][0]["vendorFlag"], 1)
        self.assertEqual(page["vendorPage"], {"a": 1})


class PageMetadata(unittest.TestCase):
    def test_frontmatter_cover_icon_tags_ruling(self):
        d = model.validate(doc(
            {"type": "paragraph", "spans": [{"text": "x"}]},
            frontmatter={"course": "RCI", "week": 3},
            cover={"file": "cover.png"}, icon="📐", tags=["rci", "mpc"],
            ruling="grid"))
        page = d["pages"][0]
        self.assertEqual(page["frontmatter"]["week"], 3)
        self.assertEqual(page["cover"], {"file": "cover.png"})
        self.assertEqual(page["icon"], "📐")
        self.assertEqual(page["tags"], ["rci", "mpc"])
        self.assertEqual(page["ruling"], "grid")
        with self.assertRaises(model.NoteError):
            model.validate(doc({"type": "paragraph",
                                "spans": [{"text": "x"}]},
                               cover={"name": "cover.png"}))


class Media(unittest.TestCase):
    def test_note_frame_and_media_elements(self):
        d = model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [
                                           el(text="a sticky note"),
                                           {"id": "f1", "type": "frame",
                                            "x": 0, "y": 0, "width": 5,
                                            "height": 5, "label": "top"},
                                           {"id": "a1", "type": "audio",
                                            "x": 0, "y": 0, "width": 5,
                                            "height": 5,
                                            "file": "voice.m4a"},
                                           {"id": "v1", "type": "video",
                                            "x": 0, "y": 0, "width": 5,
                                            "height": 5,
                                            "file": "clip.mp4"},
                                           {"id": "d1", "type": "file",
                                            "x": 0, "y": 0, "width": 5,
                                            "height": 5,
                                            "file": "paper.pdf"}]}]})
        kinds = [e["type"] for e in d["pages"][0]["elements"]]
        self.assertEqual(kinds, ["note", "frame", "audio", "video",
                                 "file"])
        with self.assertRaises(model.NoteError):
            model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [{"id": "a",
                                                     "type": "audio",
                                                     "x": 0, "y": 0,
                                                     "width": 1,
                                                     "height": 1}]}]})

    def test_placement_and_pen_channels(self):
        d = model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [el(
                                           z=4, layer="ink",
                                           group="g1",
                                           pen={"kind": "fountain",
                                                "color": "#123456",
                                                "size": 2.4,
                                                "highlighter": True},
                                           pressures=[0.1, 0.9],
                                           tilts=[0, 1],
                                           locked=True, hidden=False,
                                           align="center",
                                           fontFamily="serif")]}]})
        e = d["pages"][0]["elements"][0]
        self.assertEqual(e["pen"]["kind"], "fountain")
        self.assertEqual(e["pressures"], [0.1, 0.9])
        self.assertEqual(e["align"], "center")
        with self.assertRaises(model.NoteError):
            model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [el(pen={"kind": 3})]}]})


class WriterPolicy(unittest.TestCase):
    """A target that cannot hold something says so, and the writer
    never meets it: no blank page, no silent loss."""

    def _doc(self):
        return model.validate({
            "type": model.KIND, "version": model.VERSION,
            "pages": [{
                "page": {"width": 800, "height": 1000},
                "elements": [el(), el(id="a1", type="audio",
                                      file="voice.m4a")],
                "blocks": [{"type": "paragraph",
                            "spans": [{"text": "a caption"}]}],
                "frontmatter": {"course": "RCI"}, "tags": ["mpc"],
                "ruling": "grid"}]})

    def test_an_ink_writer_reports_what_it_cannot_draw(self):
        from reach.notes import policy
        from reach.notes.fidelity import Report
        from reach.notes.goodnotes import GoodNotes

        report = Report("goodnotes")
        pruned = policy.prune(self._doc(), GoodNotes(), report)
        lost = [e["capability"] for e in report.entries
                if e["status"] == "lost"]
        # the sticky note and the audio element both become a
        # rectangle and a text label in an ink-only writer
        kinds = [e["type"] for e in pruned["pages"][0]["elements"]]
        self.assertEqual(kinds, ["rectangle", "text", "rectangle",
                                 "text", "text"])
        self.assertIn("frontmatter", lost)
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("notes as shapes", "approx"), caps)
        self.assertIn(("media as shapes", "approx"), caps)
        self.assertIn(("blocks as text", "approx"), caps)

    def test_a_frame_becomes_an_outlined_shape_with_its_label(self):
        from reach.notes import policy
        from reach.notes.fidelity import Report
        from reach.notes.goodnotes import GoodNotes

        d = model.validate({"type": model.KIND,
                            "version": model.VERSION,
                            "pages": [{"page": {"width": 100,
                                                "height": 100},
                                       "elements": [
                                           {"id": "f", "type": "frame",
                                            "x": 5, "y": 5,
                                            "width": 40, "height": 30,
                                            "label": "top"}]}]})
        report = Report("goodnotes")
        pruned = policy.prune(d, GoodNotes(), report)
        kinds = [e["type"] for e in pruned["pages"][0]["elements"]]
        self.assertEqual(kinds, ["rectangle", "text"])
        texts = [e["text"] for e in pruned["pages"][0]["elements"]
                 if e["type"] == "text"]
        self.assertEqual(texts, ["top"])
        self.assertIn(("frames as shapes", "approx"),
                      {(e["capability"], e["status"])
                       for e in report.entries})

    def test_the_native_writer_keeps_blocks_and_metadata(self):
        from reach.notes import policy
        from reach.notes.adapters import Native
        from reach.notes.fidelity import Report

        report = Report("reachnotes")
        kept = policy.prune(self._doc(), Native(), report)
        self.assertEqual(len(kept["pages"][0]["blocks"]), 1)
        self.assertEqual(kept["pages"][0]["tags"], ["mpc"])
        self.assertFalse([e for e in report.entries
                          if e["status"] != "exact"])

    def test_a_block_only_document_to_pdf_becomes_real_text(self):
        # the flow layout lays the blocks out; the PDF carries them
        # as text and says the layout is reach's own
        d = model.validate(doc(
            {"type": "heading", "level": 1,
             "spans": [{"text": "Only text"}]},
            {"type": "paragraph",
             "spans": [{"text": "A sentence on the page."}]}))
        tmp = tempfile.mkdtemp(prefix="reach-policy-")
        self.addCleanup(shutil.rmtree, tmp, True)
        out = os.path.join(tmp, "x.pdf")
        from reach.notes.pdf_adapter import PDFAdapter

        report = PDFAdapter().write(d, out)
        self.assertTrue(os.path.isfile(out))
        self.assertTrue([e for e in report.entries
                         if e["capability"] == "layout"
                         and e["status"] == "approx"])
        back, _ = PDFAdapter().read(out)
        text = " ".join(e.get("text") or ""
                        for p in back["pages"] for e in p["elements"])
        self.assertIn("Only text", text)
        self.assertIn("A sentence", text)


class VersionGate(unittest.TestCase):
    def test_a_version_one_document_is_refused(self):
        with self.assertRaises(model.NoteError) as ctx:
            model.validate({"type": model.KIND, "version": 1,
                            "pages": [{"page": {"width": 10,
                                                "height": 10},
                                       "elements": [el()]}]})
        self.assertIn("version", str(ctx.exception).lower())


class RoundTrip(unittest.TestCase):
    def test_reachnotes_keeps_a_flow_document_byte_for_byte(self):
        d = model.validate(doc(
            {"id": "b1", "type": "heading", "level": 1,
             "spans": [{"text": "Lecture 3", "size": 22}]},
            {"type": "list", "ordered": False, "items": [
                {"spans": [{"text": "first"}], "checked": True},
                {"spans": [{"text": "second"}], "children": [
                    {"type": "code", "language": "python",
                     "text": "print(1)"}]}]},
            {"type": "callout", "icon": "!", "spans": [
                {"text": "mind the gap"}]},
            {"type": "database", "properties": [
                {"name": "Status", "type": "select"}],
             "rows": [{"cells": {"Status": "done"}}]},
            frontmatter={"course": "RCI"}, tags=["mpc"]))
        tmp = tempfile.mkdtemp(prefix="reach-blocks-")
        self.addCleanup(shutil.rmtree, tmp, True)
        p = os.path.join(tmp, "x.reachnotes")
        notes.save(d, p, "reachnotes")
        back, report = notes.load(p, "reachnotes")
        self.assertEqual(d["pages"], back["pages"])
        self.assertEqual(report.summary().split(":")[0], "exact")
        # and the file is plain JSON any parser reads
        with open(p, encoding="utf-8") as f:
            self.assertEqual(json.load(f)["version"], model.VERSION)


if __name__ == "__main__":
    unittest.main()
